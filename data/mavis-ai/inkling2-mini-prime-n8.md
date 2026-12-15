# mavis-ai/Inkling2-Mini-Prime-N8

## Resumen

Inkling2-Mini-Prime-N8 es un derivado cuantizado a 8 bits del modelo multimodal Inkling-2-Mini-Prime v1.1 de nokeep, que a su vez es un fine-tune de Inkling 2 Mini de Thinking Machines Lab. mavis-ai publica este paquete N8 (18,03 GB / 16,8 GiB) como cuantización sin datos de calibración, pensada para ejecutarse en Apple Silicon dentro de R.E.V.I.S., el sistema operativo cognitivo local de mavis-ai, mediante su motor de inferencia Q.E.L.V.A.R.I. (versión v1.3.7 o superior).

El modelo base es un mixture-of-experts multimodal con 24 capas (20 locales con ventana deslizante de 1024 tokens y 4 globales), un núcleo en bucle ejecutado 3 pasadas, tamaño oculto 2304, 128 expertos enrutados con 8 activos por token, vocabulario de 201024 tokens y una longitud de contexto de 1048576 tokens. Acepta texto e imágenes como entrada.

La relevancia de esta ficha radica en que el paquete no es un checkpoint autónomo estándar: está empaquetado en el formato propietario `qelvari-inkling2-pack` y solo funciona en Q.E.L.V.A.R.I. Incluye además el drafter de decodificación especulativa DSpark-Q8 (0,36 GB) del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal con 24 capas (20 locales con ventana deslizante de 1024 tokens + 4 globales), núcleo en bucle de 3 pasadas, tamaño oculto 2304, 128 expertos enrutados con 8 activos por token |
| Parametros totales | no disponible |
| Parametros activos | 8 expertos enrutados activos por token (no se indica el número de parámetros activos) |
| Longitud de contexto | 1048576 tokens |
| Tipos de cuantizacion | N8: capas densas codificadas en 8 bits afín (grupo 64); expertos enrutados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23); router, normas y torre de visión en BF16; router bias y queries en F32; KV cache en 8 bits en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado propietario `qelvari-inkling2-pack`), con drafter DSpark-Q8 en `drafts/` |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer multimodal de tipo mixture-of-experts con 24 capas: 20 capas locales con ventana deslizante de 1024 tokens y 4 capas globales, un núcleo en bucle que se ejecuta 3 pasadas (`loop_config`), tamaño oculto de 2304, 128 expertos enrutados con 8 activos por token y vocabulario de 201024 tokens. El fine-tune Inkling-2-Mini-Prime v1.1 de nokeep se entrenó para reducir la longitud del razonamiento y los bucles de pensamiento; según la model card de nokeep, v1.1 "hace bucles con menos frecuencia, pero aún hace bucles a veces".

mavis-ai no realizó ningún entrenamiento: aplicó una cuantización sin datos de calibración sobre el checkpoint de nokeep (revisión `ea1732e3f75847bceefebbc850c3a4477bc6414f`). Las proyecciones de atención de las 24 capas (144 tensores) y los códigos de pesos de los expertos enrutados (48 tensores) provienen del fine-tune; el resto de tensores, el drafter `mtp.safetensors` y los archivos de configuración, tokenizador y plantilla son idénticos byte a byte a los de `thinkingmachines/Inkling-2-Mini`. Las proyecciones de atención (q/k/v/o, gate de salida), estados relativos, sinks por cabeza, taps de convolución de capas globales, controladores de bucle, embedding de tokens y cabeza de salida (322 tensores) se cuantizaron a 8 bits afín con grupo 64, reajustando escala y sesgo por mínimos cuadrados. Los expertos enrutados se mantienen en sus contenedores originales NVFP4 (capas 0-19) y MXFP8 (capas 20-23). Incluye el drafter DSpark-Q8 (0,36 GB) para decodificación especulativa.

## Capacidades

- Generación de texto e imágenes como entrada (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento ("thinking"), con etiquetas think, aunque el fine-tune reduce los bucles de razonamiento respecto a la versión original.
- Capacidades multimodales: la torre de visión se mantiene en BF16 tal como se publicó.
- Decodificación especulativa mediante el drafter DSpark-Q8 incluido en el paquete.
- Conversación multi-turno con plantilla de chat (`chat_template.jinja`).
- Contexto muy largo: hasta 1048576 tokens.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac con R.E.V.I.S.: el paquete está diseñado específicamente para ejecutarse en Q.E.L.V.A.R.I., el motor de inferencia de R.E.V.I.S. v1.3.7, un sistema operativo cognitivo multi-agente 100 % local en Apple Silicon. Es el caso de uso principal y el único soportado oficialmente.
- Procesamiento de documentos largos con imágenes: con 1048576 tokens de contexto y entrada de texto e imagen, puede analizar documentos extensos con figuras o capturas en una sola pasada, siempre que se ejecute en Q.E.L.V.A.R.I.
- Razonamiento local con latencia reducida: el fine-tune Prime reduce los bucles de pensamiento y el drafter DSpark-Q8 acelera la generación mediante decodificación especulativa, adecuado para tareas interactivas en hardware Apple.
- Análisis de imágenes en flujo local: la torre de visión en BF16 permite describir o extraer información de imágenes sin enviar datos a la nube, en el contexto de privacidad de R.E.V.I.S.
- Cuantización y despliegue de referencia: sirve como ejemplo de receta de cuantización sin datos (8 bits afín con grupo 64, expertos en NVFP4/MXFP8) para investigadores que quieran replicar el esquema en otros checkpoints MoE.
- Evaluación de decodificación especulativa: el paquete incluye el drafter DSpark-Q8 y metadatos de layout, útil para estudiar el rendimiento de la decodificación especulativa en Apple Silicon dentro de Q.E.L.V.A.R.I.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño de pesos: 18,03 GB (decimales), 16,8 GiB; el drafter DSpark-Q8 añade 0,36 GB.
- VRAM/unified memory estimada: no disponible de forma explícita; los pesos ocupan 16,8 GiB, más la caché KV en 8 bits en tiempo de ejecución.
- GPU recomendadas: no disponible; el paquete está orientado a Apple Silicon (etiqueta `apple-silicon`) y a R.E.V.I.S. en Mac.
- Compatibilidad con GPU consumer: no disponible; no se indica soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: exclusivamente Q.E.L.V.A.R.I. (motor integrado en R.E.V.I.S. v1.3.7). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el layout propietario `qelvari-inkling2-pack` y los contenedores NVFP4/MXFP8 requieren los kernels de Q.E.L.V.A.R.I.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling2-Mini-Prime-N8 (este) | no disponible (MoE, 128 expertos, 8 activos) | 1048576 | Apache 2.0 | Paquete N8 para Q.E.L.V.A.R.I. en Apple Silicon |
| Inkling-2-Mini-Prime (nokeep) | no disponible | 1048576 | Apache 2.0 | Checkpoint base del fine-tune, en Hugging Face |
| Inkling 2 Mini (Thinking Machines Lab) | no disponible | 1048576 | no disponible | Modelo original, en Hugging Face |
| Inkling2-Mini-MoE-N8 (mavis-ai) | no disponible | 1048576 | Apache 2.0 | Misma instancia compilada que este paquete; solo cambian los valores de los tensores |

## Limitaciones y advertencias

- El paquete solo funciona en Q.E.L.V.A.R.I. (R.E.V.I.S. v1.3.7 o superior); no es un checkpoint estándar utilizable con otras herramientas de inferencia.
- La cuantización es sin datos de calibración, por lo que puede degradar la calidad respecto al checkpoint original en BF16.
- El fine-tune base presenta bucles de razonamiento ocasionales, según la propia model card de nokeep ("v1.1 hace bucles con menos frecuencia, pero aún hace bucles a veces").
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar el rendimiento multilingüe.
- Licencia Apache 2.0 con avisos de atribución: mavis-ai no reclama propiedad sobre el modelo; los derechos pertenecen a nokeep y Thinking Machines Lab, y las modificaciones de mavis-ai se detallan en `NOTICE`.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se han publicado benchmarks que permitan validar el rendimiento tras la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Inkling2-Mini-Prime-N8
- Modelo base (fine-tune de nokeep): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete relacionado de mavis-ai: https://huggingface.co/mavis-ai/Inkling2-Mini-MoE-N8
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta de X de mavis-ai: https://x.com/mavis_ai_jp
