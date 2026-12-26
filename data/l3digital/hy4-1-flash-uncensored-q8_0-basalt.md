# L3Digital/Hy4.1-Flash-Uncensored-Q8_0-Basalt

## Resumen

Hy4.1-Flash-Uncensored-Q8_0-Basalt es un empaquetado en formato Basalt del modelo Hy4.1-Flash-Uncensored de philbert440, que a su vez es una edición "abliterated" (sin direcciones de rechazo) del Hy4.1-flash de Tencent. Se trata de un modelo de mezcla de expertos (MoE) de 220.000 millones de parámetros totales, con 64.000 millones en una tabla de búsqueda (Engram) y 12.000 millones activos según la model card de Tencent, distribuido en 42 capas, con soporte multimodal de texto e imagen.

La conversión la realiza L3Digital de forma independiente y empaqueta los expertos enrutados en 8 bits (Q8_0), mientras que el resto de pesos editados (125 matrices fuera de los expertos) se mantiene en BF16. El pack incluye el codificador visual, un único archivo de 231,3 GB y requiere el motor Basalt compilado con la familia `hy4flash` (probado con la versión 0.11.0) sobre una GPU NVIDIA Blackwell.

El modelo resulta relevante porque combina una ventana de contexto nativa de 1.048.576 tokens (servida aquí a 262.144), modo de razonamiento activable y desactivable, y llamadas a herramientas, con una edición sin censura. El pack no incorpora el borrador DFly2.1 de Tencent; solo usa prompt lookup para decodificación especulativa. Es un lanzamiento nuevo y poco probado: la validación se limita a 15 comprobaciones de puesta en marcha, sin mediciones de calidad, tasa de rechazos, velocidad ni fidelidad frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capas Engram y codificador visual |
| Parametros totales | 220.000 millones (64.000 millones en tabla de búsqueda Engram) |
| Parametros activos | 12.000 millones (según model card de Tencent) |
| Longitud de contexto | 1.048.576 tokens nativos; servido aquí a 262.144; prompt verificado más largo: 130.982 tokens |
| Tipos de cuantizacion | Expertos enrutados en Q8_0 (8 bits, redondeo desde BF16); 125 matrices editadas en BF16; mismo paquete disponible en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (otra, con archivo LICENSE adjunto) |
| Formato de pesos | Basalt (paquete único `.basalt` de 231,3 GB) |

## Arquitectura y entrenamiento

El modelo base es Hy4.1-flash de Tencent, un transformer de mezcla de expertos con 42 capas, 220.000 millones de parámetros totales y una tabla Engram de 64.000 millones. La edición de philbert440 es una abliteración, no un ajuste fino: elimina una única dirección de rechazo con fuerza 0,85, manteniendo la norma de cada fila de matriz dentro del 0,07 %. Según la verificación de L3Digital sobre 1.878 de las 1.882 matrices fuera de los expertos y de la tabla Engram, solo difieren las 125 matrices que el autor declara (42 `o_proj` de atención, 41 matrices de salida de expertos enrutados de las capas 1 a 41 y las proyecciones descendentes de los expertos compartidos de las capas 1 a 41, con un cambio del 1,6 % en los casos medidos).

La conversión de L3Digital combina las 125 matrices editadas en BF16 con los expertos BF16 originales de Tencent y redondea los expertos enrutados a 8 bits (Q8_0) una sola vez. El paquete contiene además el codificador visual. La decodificación especulativa se apoya únicamente en prompt lookup (activado por defecto); el borrador DFly2.1 de Tencent no está soportado porque el convertidor de Basalt 0.11.0 no lo acepta. No se dispone de datos sobre composición del dataset de entrenamiento ni sobre el proceso de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto con modo de razonamiento activado o desactivado (etiquetas think).
- Comprensión de imágenes simples: pipeline `image-text-to-text` validado en las comprobaciones de puesta en marcha.
- Llamadas a herramientas (tool calling): las comprobaciones de configuración pasaron, aunque no hay medición de precisión.
- Razonamiento multipaso y uso en agentes: no verificados formalmente en este empaquetado.
- Capacidad multilingüe: no disponible.
- Edición sin censura (abliterada) para reducir rechazos, aunque no hay mediciones de tramas de rechazo publicadas para este pack.
- Ventana de contexto larga con prompt lookup para repeticiones.

## Casos de uso

- Atención al cliente con conversaciones de contexto muy largo: la ventana nativa de 1.048.576 tokens (servida a 262.144) permite mantener hilos complejos con historial extenso y documentos adjuntos sin recortes agresivos.
- Análisis de documentos con imagen: el paquete incluye el codificador visual, por lo que puede procesar capturas, diagramas o facturas junto a texto largo en un único flujo.
- Evaluación de seguridad y red-teaming: al ser una versión abliterada, sirve para probar cómo se comportan los filtros de seguridad y estudiar tasas de rechazo, aunque este pack aún no tiene mediciones propias.
- Generación de código asistida con tool calling: integrable en pipelines que requieren invocar herramientas externas; conviene validar la precisión de llamadas antes de producción.
- Investigación sobre modelos MoE de contexto largo: útil para estudiar consumo de memoria, estrategias de descarga a RAM y comportamiento de prompt lookup en contextos de más de 100.000 tokens.
- Prototipado de asistentes multinacionales con razonamiento opcional: el modo de pensamiento conmutable permite alternar respuestas directas con razonamiento explícito según la tarea.
- Evaluación de calidad de cuantización Q8_0 frente a NVFP4: ambos packs del mismo edit están disponibles para comparar fidelidad y requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han medido refusals, accuracy, tool calling, speed ni distancia frente a Tencent original para este pack. Las cifras de rechazo y precisión citadas son del autor para otra compilación. Datos de rendimiento conocidos: 92,1 GiB de VRAM y 68,2 GiB de RAM del sistema tras la carga en una RTX PRO 6000 Blackwell de 96 GB con contexto de 262.144 tokens y caché FP16.

## Requisitos de hardware

- VRAM estimada: 92,1 GiB tras la carga con contexto de 262.144 y caché FP16 en una GPU de 96 GB; unos 44 % de los expertos se ejecutan desde RAM del sistema (65,2 GiB en el equipo probado).
- GPU recomendada: RTX PRO 6000 Blackwell (96 GB) ha sido el equipo de referencia; requiere GPU NVIDIA Blackwell (no funciona en A100, H100 ni RTX 4090 por falta de arquitectura y memoria).
- No cabe en GPU de consumo: un único tarjeta de 24 GB (RTX 4090) no puede alojar 92 GiB de pesos cargados; el paquete NRAM total es de 231,3 GB.
- Alternativa más ligera: pack NVFP4 del mismo edit con 146,3 GiB de descarga y 86,1 GiB de VRAM después de cargar, sin necesidad de expertos en RAM.
- Motor de despliegue: Basalt compilado con la familia `hy4flash` (probado en 0.11.0); no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos.
- Requisitos extra: RAM del sistema suficiente para los expertos no residentes y una GPU Blackwell; Basalt puede usar prompt lookup para acelerar repeticiones, pero sin borrador DFly2.1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Requisitos |
|---|---|---|---|---|---|
| Hy4.1-Flash-Uncensored-Q8_0-Basalt (este) | 220B totales, 12B activos, 64B Engram | 1.048.576 nativos; 262.144 servidos | Basalt Q8_0 | tencent-hy-license | GPU Blackwell 96 GB + 68,2 GiB RAM |
| Hy4.1-Flash-Uncensored-NVFP4-Basalt | 220B totales, 12B activos | igual que el anterior | Basalt NVFP4 | tencent-hy-license | 86,1 GiB VRAM, sin expertos en RAM |
| Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt (nokeep labs) | 220B totales, 12B activos | igual | Basalt Q8_0 | tencent-hy-license | similares, con más pruebas publicadas |
| Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt (orcarouter) | 220B totales, 12B activos | igual | Basalt GPTQ NVFP4 | tencent-hy-license | similares, con más pruebas publicadas |
| Hy4.1-flash original (Tencent) | 220B totales, 12B activos | 1.048.576 nativos | BF16 | tencent-hy-license | mucho mayor; incluye borrador DFly2.1 |

## Limitaciones y advertencias

- Pack nuevo y apenas probado: solo 15 comprobaciones de configuración superadas y 2 discrepancias sobre decodificación especulativa; sin mediciones de calidad, tasa de rechazo, fidelidad o velocidad.
- La edición abliterada puede aumentar alucinaciones, contenido dañino o no factual en dominios sensibles; úsese con salvaguardas externas.
- Los datos comparativos de rechazo y precisión citados en la card pertenecen a otra compilación del autor, no a este pack.
- Requiere GPU NVIDIA Blackwell; no es desplegable en hardware común ni en marcos estándar como vLLM o llama.cpp.
- Con Q8_0, los expertos (65,2 GiB) desbordan la VRAM disponible y se ejecutan desde RAM, lo que penaliza la latencia.
- Sin idiomas declarados: el soporte multilingüe no está garantizado.
- Licencia `tencent-hy-license`: hay que revisar restricciones de uso comercial antes de desplegar.
- Conversión independiente de L3Digital, no avalada por Tencent, philbert440 ni el autor de Basalt.
- El borrador DFly2.1 no está soportado; solo funciona prompt lookup.
- No hay mediciones de consumo energético ni de latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-Q8_0-Basalt
- Pack NVFP4 del mismo edit: https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-NVFP4-Basalt
- Modelo base editado: https://huggingface.co/philbert440/Hy4.1-Flash-Uncensored
- Modelo original Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Motor Basalt: https://github.com/jesdga95/basalt
- Otros packs de L3Digital (Unbound v1.0): https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt
- Otros packs de L3Digital (abliterated NVFP4): https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Colección Basalt Model Packs: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
