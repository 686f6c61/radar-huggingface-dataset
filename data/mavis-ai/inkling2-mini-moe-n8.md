# mavis-ai/Inkling2-Mini-MoE-N8

## Resumen

Inkling2-Mini-MoE-N8 es una derivada cuantizada del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicada por mavis-ai. Se trata de una cuantizacion sin datos (data-free) en formato N8: la parte densa del modelo original, almacenada en BF16, se codifica en 8 bits afines con grupos de 64, mientras que los expertos enrutados se conservan byte a byte en sus contenedores originales NVFP4 (capas 0-19) y MXFP8 (capas 20-23).

El modelo base es un MoE multimodal de 24 capas (20 locales con ventana deslizante de 1024 tokens y 4 globales), con un nucleo en bucle ejecutado 3 veces, tamano oculto de 2304, 128 expertos enrutados con 8 activos por token, vocabulario de 201024 y una longitud de contexto de 1048576 tokens. Acepta texto e imagenes como entrada.

Su relevancia radica en que no existe una version de precision completa de Inkling 2 Mini: esta build reduce el peso total a 18,03 GB e incluye un drafter de decodificacion especulativa (DSpark-Q8, 0,36 GB), todo empaquetado para el motor de inferencia Q.E.L.V.A.R.I. de R.E.V.I.S., un sistema operativo cognitivo local para Mac con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal con capas locales (ventana deslizante de 1024 tokens) y globales, y nucleo en bucle (3 pasadas) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | 8 expertos activos por token de 128 enrutados (no se indica el numero total de parametros activos) |
| Longitud de contexto | 1048576 tokens |
| Tipos de cuantizacion | 8-bit affine (grupo 64) en la parte densa; expertos enrutados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23); drafter DSpark-Q8 en 8-bit affine |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetado para Q.E.L.V.A.R.I. (formato `qelvari-inkling2-pack`) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer MoE multimodal con 24 capas: 20 locales que emplean una ventana deslizante de 1024 tokens y 4 globales. El nucleo se ejecuta en bucle 3 pasadas segun `loop_config`. La dimension oculta es de 2304, con 128 expertos enrutados y 8 activos por token, y un vocabulario de 201024 tokens. El modelo procesa texto e imagenes.

Esta build N8 no aplica ningun tipo de entrenamiento ni ajuste fino: es una cuantizacion data-free de la revision `ed40e7da625f594fc9c4990f5f66be24873c22d7` del modelo oficial. La parte densa (322 tensores: proyecciones de atencion q/k/v/o y output gate, estados relativos `wr_du`, sinks por cabeza, taps convolucionales de capas globales, controladores del bucle, embedding de tokens y cabeza de salida) se codifica en 8-bit affine con grupo 64, reajustando escala y sesgo por minimos cuadrados. Los expertos enrutados, el router, las tablas de logits relativos, las convoluciones cortas, las normas, las escalas de clip, las consultas F32 de profundidad y las torres de vision se mantienen tal cual se distribuyen. La build incluye un drafter de decodificacion especulativa DSpark-Q8 de 0,36 GB.

## Capacidades

- Generacion de texto conversacional en pipeline image-text-to-text.
- Comprension de imagenes y texto combinados (torre de vision en BF16).
- Razonamiento multi-paso y modo de pensamiento, segun la etiqueta `base_model:thinkingmachines/Inkling-2-Mini` y la plantilla de chat.
- Decodificacion especulativa mediante el drafter DSpark-Q8 incluido.
- Contexto muy largo: hasta 1048576 tokens.
- Soporte de agentes y sistemas multiagente a traves del ecosistema R.E.V.I.S.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo esta empaquetado para el motor Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.4 o superior, lo que permite ejecutar un MoE multimodal de contexto largo de forma 100 % local sin conexion a la nube.
- Analisis de documentos extensos con imagenes: gracias a los 1048576 tokens de contexto y a la torre de vision, se pueden procesar informes con tablas, graficos y texto en una sola pasada.
- Agentes multi-paso orquestados: R.E.V.I.S. esta disenado para IA multiagente, y el modelo puede actuar como cerebro de planificacion con contexto persistente largo.
- Generacion de codigo asistida con imagenes: al aceptar entradas de imagen y texto, puede interpretar capturas de pantalla o diagramas para generar codigo o explicaciones tecnicas.
- Prototipado de investigacion en cuantizacion: la build documenta el manifiesto de cuantizacion (`dense_affine_manifest.json`, `quantization_policy.json`) y sirve como referencia reproducible de cuantizacion data-free sobre un MoE con expertos NVFP4/MXFP8.
- Despliegue con memoria reducida: el peso total de 18,03 GB y la cache KV en 8 bits permiten ejecutar el modelo en equipos con memoria unificada de 24-32 GB, algo inviable con la version BF16 de la parte densa.
- Aceleracion de inferencia con decodificacion especulativa: el drafter DSpark-Q8 incluido permite reducir la latencia en generacion autoregresiva en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 18,03 GB de pesos (16,8 GiB) mas 0,36 GB del drafter, mas cache KV en 8 bits en tiempo de ejecucion; el total depende de la longitud de contexto utilizada.
- GPU recomendadas: no disponible de forma explicita; el empaquetado esta dirigido a Apple Silicon (memoria unificada).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de al menos 24-32 GB; no se especifican modelos de GPU NVIDIA/AMD.
- Opciones de despliegue: R.E.V.I.S. v1.3.4 o superior con el motor Q.E.L.V.A.R.I. (formato `qelvari-inkling2-pack`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling2-Mini-MoE-N8 (esta build) | no disponible (MoE, 8/128 activos) | 1048576 | Apache 2.0 | Hugging Face, empaquetado para Q.E.L.V.A.R.I. |
| Inkling 2 Mini (base, Thinking Machines Lab) | no disponible (MoE, 8/128 activos) | 1048576 | Apache 2.0 | Hugging Face, pesos BF16 + expertos NVFP4/MXFP8 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion N8 es data-free: no se uso conjunto de calibracion, por lo que la perdida de calidad frente al modelo base no esta medida ni documentada.
- Los idiomas soportados no estan declarados; no se puede garantizar cobertura multilingue concreta.
- La build solo es compatible con R.E.V.I.S. v1.3.4 o superior y su motor Q.E.L.V.A.R.I.; no se garantiza su uso en otros runners de inferencia.
- El autor de la build (mavis-ai) no reclama la propiedad del modelo; los derechos pertenecen a Thinking Machines Lab y se redistribuye bajo Apache 2.0 segun la model card original (el repositorio upstream no incluye archivo LICENSE separado).
- Riesgo de alucinacion: no disponible (no se han publicado evaluaciones).
- Sesgos: no disponible.
- La cache KV en 8 bits en tiempo de ejecucion puede introducir degradacion adicional en contextos muy largos.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Inkling2-Mini-MoE-N8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Perfil en X de mavis-ai: https://x.com/mavis_ai_jp
