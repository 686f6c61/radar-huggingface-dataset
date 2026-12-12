# mavis-ai/Inkling2-Mini-MoE-N8

## Resumen

Inkling2-Mini-MoE-N8 es una distribucion cuantizada del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicada por mavis-ai para su motor de inferencia local R.E.V.I.S. sobre Apple silicon. Se trata de un derivado sin entrenamiento (data-free) que preserva byte a byte los expertos enrutados del release original (NVFP4 en las capas 0-19 y MXFP8 en las 20-23) y recodifica a 8 bits afines (grupo 64) la parte densa que el modelo base almacena en BF16. El paquete incluye ademas DSpark-Q8, un drafter de decodificacion especulativa de 0,36 GB.

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con 24 capas (20 locales con ventana deslizante de 1024 tokens y 4 globales), un nucleo con bucle ejecutado 3 pasadas, tamano oculto 2304, 128 expertos enrutados con 8 activos por token, vocabulario de 201024 tokens y contexto de 1048576 tokens. Los pesos suman 28.039.301.160 parametros y el repositorio ocupa 18,4 GB (18,03 GB decimales, 16,8 GiB).

Su relevancia es doble: por un lado demuestra una ruta de cuantizacion sin calibracion sobre un MoE multimodal de contexto muy largo; por otro, esta empaquetado para un motor concreto (formato `qelvari-inkling2-pack`), lo que limita su portabilidad fuera de R.E.V.I.S. v1.3.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (20 capas locales con sliding window de 1024 + 4 globales, nucleo con bucle de 3 pasadas, hidden size 2304) |
| Parametros totales | 28.039.301.160 |
| Parametros activos | 8 expertos enrutados de 128 por token (numero de parametros activos no disponible) |
| Longitud de contexto | 1048576 tokens |
| Tipos de cuantizacion | Densa: 8-bit affine grupo 64; expertos enrutados: NVFP4 (capas 0-19) y MXFP8 (capas 20-23); router, normas y torre de vision en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout `qelvari-inkling2-pack`), mas drafter DSpark-Q8 en 8-bit affine g64 |
| Vocabulario | 201024 tokens |
| Modalidades de entrada | texto e imagenes |
| Cache KV en runtime | 8 bits |
| Drafter incluido | DSpark-Q8 (0,36 GB) |

## Arquitectura y entrenamiento

El modelo base combina atencion local con ventana deslizante de 1024 tokens en 20 de sus 24 capas y atencion global en las 4 restantes, lo que permite sostener un contexto de 1048576 tokens con un coste de atencion contenido. El nucleo esta configurado como bucle (`loop_config`) que se ejecuta 3 pasadas, y la capa MoE enruta cada token a 8 de sus 128 expertos. Incorpora ademas sumideros por cabeza (per-head sinks), convoluciones cortas en las capas globales y controladores de bucle (down/forget/gain). La torre de vision se mantiene intacta en BF16.

No se ha aplicado ningun entrenamiento ni ajuste fino en esta distribucion: es exclusivamente una recodificacion de pesos. La parte densa (322 tensores: proyecciones q/k/v/o y puerta de salida, estados relativos `wr_du`, sumideros y taps convolucionales, controladores de bucle, embedding y cabeza de salida) se cuantiza a 8 bits afines con grupo 64, reajustando escala y sesgo por minimos cuadrados sin conjunto de calibracion. Los expertos enrutados conservan exactamente los bytes del release original. El paquete incluye DSpark, un drafter de bloques para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta texto e imagenes como entrada (pipeline `image-text-to-text`).
- Comprension de imagenes integrada mediante torre de vision mantenida en BF16.
- Contexto muy largo: hasta 1048576 tokens, adecuado para documentos extensos o historiales conversacionales largos.
- Razonamiento multi-paso y flujos agenticos, segun el diseno del modelo base.
- Decodificacion especulativa nativa mediante el drafter DSpark incluido en el paquete.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a su contexto de 1048576 tokens y a la torre de vision, puede procesar informes con graficos, tablas escaneadas y texto largo en una sola pasada sin troceado.
- Asistentes locales en Mac: el empaquetado para R.E.V.I.S. y el tamano de 18,03 GB lo orientan a despliegues 100% locales en Apple silicon, utiles cuando no se permite enviar datos a la nube.
- Agentes multi-paso sobre Mac: la decodificacion especulativa con DSpark reduce la latencia por token, lo que favorece bucles agenticos con muchas llamadas cortas.
- Revision de capturas y diagramas tecnicos: la entrada image-text-to-text permite extraer y razonar sobre contenido visual en flujos de documentacion o soporte.
- Procesamiento de historiales conversacionales largos: el contexto de un millon de tokens permite mantener sesiones prolongadas sin resumen intermedio.
- Prototipado de investigacion sobre cuantizacion de MoE: el paquete documenta politica de cuantizacion, manifiesto de tensores y sumas SHA-256, lo que facilita reproducir y auditar el proceso.
- Inferencia con memoria ajustada: la cache KV en 8 bits y la codificacion densa reducen el consumo frente al modelo base en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala que no existe un release en precision completa de Inkling 2 Mini, por lo que no hay referencia para medir la perdida de calidad de la cuantizacion.

## Requisitos de hardware

- VRAM/unificada estimada: los pesos ocupan 18,03 GB (16,8 GiB); con cache KV en 8 bits y contexto largo, se recomienda al menos 24-32 GB de memoria unificada.
- Plataforma objetivo: Apple silicon, con el motor R.E.V.I.S. v1.3.4 o superior, que aporta los kernels del formato `qelvari-inkling2-pack`.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el layout no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Cabe en GPU de consumo: no confirmado; el formato empaquetado esta pensado para memoria unificada de Mac, no para CUDA.
- Opciones de despliegue: R.E.V.I.S. v1.3.4+ (unica via soportada segun la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling2-Mini-MoE-N8 (este) | 28,0 B (MoE, 8 de 128 activos) | 1048576 | texto + imagen | Apache 2.0 | safetensors empaquetado para R.E.V.I.S. |
| Inkling-2-Mini (base) | no disponible | 1048576 | texto + imagen | Apache 2.0 | safetensors BF16 + expertos NVFP4/MXFP8 |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad restringida: el layout `qelvari-inkling2-pack` solo lo interpreta R.E.V.I.S. v1.3.4 o posterior; no es cargable directamente en vLLM, llama.cpp, Ollama o TGI.
- Dependencia de plataforma: disenado para Apple silicon; el rendimiento en otras plataformas no esta documentado.
- Sin calibracion: la cuantizacion densa a 8 bits es data-free y reajusta escalas por minimos cuadrados, lo que puede introducir degradacion no medida al no existir referencia en precision completa.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- Sesgos: no disponible; la model card no incluye analisis de sesgos.
- Idiomas: no se especifica la cobertura linguistica.
- Licencia: Apache 2.0 declarada en el modelo base, aunque el repositorio upstream no incluye un fichero LICENSE separado; conviene verificar antes de uso comercial.
- Madurez: 22 descargas y 0 likes en el momento de la ficha; es una distribucion reciente y poco validada por la comunidad.
- El autor declara no tener derechos sobre el modelo subyacente y no haber aplicado entrenamiento alguno.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Inkling2-Mini-MoE-N8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta de X de mavis-ai: https://x.com/mavis_ai_jp
