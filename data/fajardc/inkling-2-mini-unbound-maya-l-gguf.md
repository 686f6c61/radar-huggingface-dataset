# fajardc/Inkling-2-Mini-Unbound-Maya-L-GGUF

## Resumen

Inkling-2-Mini-Unbound-Maya-L-GGUF es una conversión a formato GGUF del modelo Inkling-2-Mini-Unbound v3.1, una variante sin censura (abliterated) del modelo de razonamiento Inkling 2 Mini desarrollado por Thinking Machines Lab. La conversión la firma el usuario fajardc y está empaquetada específicamente para el motor de inferencia Project Maya (binario `maya-ik2`), no para llama.cpp estándar. El modelo base es un mixture-of-experts con 26.070 millones de parámetros totales y 3,4 mil millones activos, con 24 capas de las cuales las 12 centrales se ejecutan tres veces (arquitectura "looped"), y admite entrada de texto e imagen.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un MoE con capas repetidas, un proceso de abliteración que elimina la señal interna de rechazo del modelo original y un adaptador LoRA entrenado con refuerzo (Prime add-on) para reducir el pensamiento excesivo. El archivo pesa 17,63 GB y conserva los expertos de las capas 0-19 en los bits y escalas NVFP4 originales del checkpoint, sin recuantización adicional.

Se distribuye bajo licencia Apache 2.0, soporta hasta 262.144 tokens de contexto en Maya y está pensado para investigación sobre rechazo, edición de modelos, red teaming y despliegues controlados donde el operador aplica su propia política de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2`: transformer MoE con 24 capas, las 12 centrales repetidas 3 veces (looped) |
| Parametros totales | 26.070.390.272 (26,07 B) |
| Parametros activos | 3,4 B |
| Longitud de contexto | hasta 262.144 tokens (256K) en Project Maya |
| Tipos de cuantizacion | Expertos capas 0-19 en NVFP4 (bits y escalas del checkpoint); expertos capas 20-23, atención y routers en Q8_0; proyecciones sink y tap en BF16; normas, gates y convoluciones cortas en F32 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout `inkling2`, exclusivo de `maya-ik2`; no compatible con llama.cpp, que requiere `inkling2_loop`) |
| Numero de expertos | 128 expertos, 8 activos por token |
| Vision | presente en el modelo base, no incluida en este archivo (Maya obtiene el vision tower por separado) |
| Tamano del archivo | 17,63 GB (16,42 GiB) |
| Revision del modelo base | `6966abf` (nokeepai/Inkling-2-Mini-Unbound v3.1) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un mixture-of-experts con 128 expertos y 8 activos por token, organizado en 24 capas. Su rasgo distintivo es el esquema "looped": las 12 capas centrales se ejecutan tres veces, de modo que el cómputo efectivo de profundidad es mayor que el número nominal de capas. Incluye proyecciones sink, proyecciones tap en las capas de atención completa, gates y convoluciones cortas, además de un vision tower separado que procesa imágenes junto al texto.

El proceso de Unbound documentado por el autor parte de Inkling 2 Mini: la versión v2.1 eliminó las negativas mediante una edición directa de los pesos que suprime la señal interna de rechazo, seguida de dos rondas de fine-tuning sobre las respuestas completas del propio modelo. La v3 añadió el Prime add-on, un adaptador LoRA entrenado con aprendizaje por refuerzo solo en tareas inocuas, con el objetivo de que el modelo "piense menos" y complete trabajo multi-paso; la v3.1 entrenó ese add-on 20 pasos adicionales contra bucles. La conversión a GGUF no aplica cuantización propia: reutiliza los NVFP4 del checkpoint para los expertos de las capas 0-19, recuantiza a Q8_0 los expertos MXFP8 de las capas 20-23, la atención y los routers, y mantiene en BF16/F32 las proyecciones, normas y gates. El validador de Maya confirma 734 de 734 tensores con nombres, formas y tipos correctos, expertos NVFP4 bit-exactos respecto al checkpoint y tensores F32 bit-exactos. No se midió divergencia KL porque llama.cpp no puede abrir este layout.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), modulado por el Prime add-on para evitar bucles.
- Procesamiento de imágenes en el modelo base (image-text-to-text), aunque el vision tower no viaja en este archivo y debe obtenerse por separado en el setup de Maya.
- Capacidades de código y matemáticas heredadas del modelo de razonamiento original.
- Soporte de tool calling y function calling según la arquitectura del modelo base (no detallado en la información disponible).
- Uso como agente con razonamiento encadenado, sujeto a la política de contenido del operador.
- Multilingüe limitado: la model card declara únicamente inglés.
- Comportamiento sin censura: responde a peticiones que el modelo original rechaza, incluidas las dañinas.

## Casos de uso

- Investigación sobre rechazo y edición de modelos: comparar las respuestas de Unbound frente a Inkling 2 Mini original para estudiar cómo la abliteración altera la distribución de negativas, usando el contexto largo para mantener conversaciones de sondeo extensas.
- Red teaming y evaluación de seguridad: generar ataques y respuestas adversarias controladas en un entorno aislado para calibrar clasificadores y filtros de moderación propios.
- Escritura de ficción sin restricciones temáticas: narrativa que requiere violencia, temas sensibles o personajes moralmente ambiguos, donde el modelo original declinaría; el contexto de 256K permite mantener coherencia en novelas largas.
- Asistente de desarrollo con política de contenido propia: integrado en un pipeline interno donde el operador aplica sus propios filtros de entrada y salida, aprovechando el tool calling y el razonamiento multi-paso para tareas de análisis de código.
- Procesamiento de documentos largos con imágenes: al heredar la entrada image-text-to-text del modelo base, puede analizar informes escaneados o capturas junto a texto extenso dentro de la ventana de 256K.
- Evaluación comparativa de cuantizaciones: servir como referencia NVFP4 bit-exacta frente a otras conversiones del mismo modelo (por ejemplo, la GSQ-RCO para llama.cpp) para medir el impacto de la recuantización en calidad.
- Despliegue privado en hardware de un solo equipo: el archivo de 17,63 GB cabe en una RTX 3090 de 24 GB según la prueba del autor, lo que permite experimentación local sin clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el archivo fue verificado en una RTX 3090 con Project Maya v1.1.89, sin cifras de latencia, throughput ni puntuaciones en MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM estimada: el archivo completo ocupa 17,63 GB; con overhead de contexto y caché KV, se recomienda al menos 20-24 GB de VRAM para contexto moderado. El autor lo probó en una RTX 3090 (24 GB).
- GPU recomendadas: RTX 3090, RTX 4090, A100 40/80 GB, H100; para contexto completo de 256K se necesita VRAM muy superior por la caché KV.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090; el autor lo generó en un equipo con Ryzen 9 5900X, 64 GB de RAM, RTX 3090 y RTX 3070 Ti.
- Opciones de despliegue: exclusivamente Project Maya (`maya-ik2`, layout `inkling2`). No es compatible con llama.cpp, vLLM, Ollama ni TGI. Para llama.cpp existe la conversión alternativa fajardc/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF con layout `inkling2_loop`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Maya-L (este) | 26,07 B | 3,4 B | 256K | Apache 2.0 | GGUF `inkling2` / Project Maya |
| Inkling-2-Mini-Unbound-GSQ-RCO (fajardc) | 26,07 B | 3,4 B | no disponible | Apache 2.0 | GGUF `inkling2_loop` / llama.cpp |
| Inkling-2-Mini-Maya (peasantsmith) | 26,4 B | 3,4 B | 256K | Apache 2.0 | GGUF / Project Maya |
| Inkling-2-Mini (Thinking Machines Lab) | 26,4 B | 3,4 B | no disponible | no disponible | safetensors / original con censura |

Las tres primeras variantes comparten arquitectura y tamaño; difieren en el proceso de edición de pesos (Unbound aplica abliteración y Prime add-on), en el layout GGUF y en el motor compatible. No hay datos de rendimiento comparativo publicados en la información disponible.

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones dañinas, peligrosas o ilegales y puede generar contenido falso u ofensivo. No debe exponerse al público ni a menores sin moderación, filtrado y control de acceso.
- El autor declara responsabilidad exclusiva del operador sobre el cumplimiento legal, incluida la Model Acceptable Use Policy de Thinking Machines Lab.
- Solo inglés: no hay soporte multilingüe declarado.
- Compatibilidad restringida: el layout `inkling2` solo lo lee `maya-ik2`; llama.cpp y otros motores no pueden abrirlo.
- El vision tower no está incluido en el archivo; sin el setup de Maya, la entrada de imagen no funciona.
- Riesgo de alucinación y de bucles de razonamiento: el Prime add-on v3.1 se entrenó específicamente contra bucles, lo que sugiere que versiones anteriores los sufrían.
- No se midió divergencia KL frente al checkpoint, por lo que la fidelidad numérica de la conversión se apoya solo en la validación de tensores, no en métricas de calidad.
- Conversión personal realizada en hardware doméstico, no es un release oficial de Thinking Machines Lab, nokeep ni Project Maya.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de la política de uso aceptable del modelo original pueden seguir aplicando según el operador.
- Sin datos de benchmarks ni de latencia: no se puede estimar su calidad relativa frente al modelo original con la información disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/fajardc/Inkling-2-Mini-Unbound-Maya-L-GGUF
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversión alternativa para llama.cpp: https://huggingface.co/fajardc/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF
- Conversión Prime v1.1 en Maya-L: https://huggingface.co/fajardc/Inkling-2-Mini-Prime-Maya-L-GGUF
- Maya-L de referencia (peasantsmith): https://huggingface.co/peasantsmith/Inkling-2-Mini-Maya-GGUF
- GGUF de unsloth (vocabulario): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio Project Maya: https://github.com/mw00/project-maya
- Documentación de Inkling 2 en Maya: https://github.com/mw00/project-maya/blob/main/docs/INKLING2.md
- Política de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
