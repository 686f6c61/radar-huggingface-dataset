# HikariDawn/CodecOPSD-H3-Ref2VA

## Resumen

CodecOPSD-H3-Ref2VA es un adaptador LoRA para el modelo de generacion de video MiniMax-H3 Ref2VA, desarrollado por el usuario HikariDawn (proyecto CodecOPSD). Su proposito es reducir el coste computacional de la generacion de video condicionada por referencias visuales (reference-to-video) mediante la poda de tokens de condicion redundantes usando un codec de video, seguida de un entrenamiento LoRA por autodestilacion on-policy sobre los tokens conservados.

El problema que aborda es estructural en los generadores secuenciales: cada imagen o video de referencia se anade a la secuencia de tokens de entrada, de modo que el coste crece rapidamente con el numero de referencias, su resolucion y el numero de frames. CodecOPSD elimina de media alrededor del 70% de los tokens de condicion en MiniMax-H3 Ref2VA con una calidad practicamente inalterada, logrando un denoising 1,87 veces mas rapido en el caso medio y hasta 8,4 veces mas rapido en escenarios con mas condiciones.

Es relevante ahora porque permite desplegar generacion de video con multiples referencias (identidad de personajes, escenarios, greybox) en hardware mas modesto o con menor latencia, sin reentrenar el modelo base. El repositorio ocupa 8,2 GB y se distribuye bajo la licencia comunitaria de MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3 Ref2VA, generador de video secuencial image-text-to-video |
| Parametros totales | no disponible (adaptador LoRA; el modelo base MiniMax-H3 no reporta cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base; el ejemplo del film usa hasta 279.552 tokens de entrada antes de poda) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | no disponible (repo de 8,2 GB; libreria minimax-h3) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MiniMax-H3 Ref2VA, un generador de video secuencial que concatena cada referencia visual (imagenes o videos) a la secuencia de tokens de entrada. CodecOPSD introduce una etapa de poda basada en codec de video que descarta los tokens de condicion redundantes antes del denoising, y posteriormente entrena un LoRA de bajo rango sobre los tokens conservados mediante autodestilacion on-policy (el modelo se usa como profesor de su propia salida podada). La innovacion clave es, por tanto, la combinacion de poda guiada por codec con destilacion on-policy, que permite mantener calidad con una fraccion de los tokens.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni detalles del proceso de destilacion mas alla de su denominacion. El autor reporta reducciones medias del ~70% de tokens de condicion en Ref2VA y del ~65% en MiniMax-H3-Image, con aceleraciones de denoising de 1,87x y ~2x respectivamente, y hasta 8,4x con mas condiciones (tres videos de referencia, referencias de mayor resolucion, mas frames y mayor tasa de poda).

## Capacidades

- Generacion de video a partir de referencias visuales (reference-to-video), incluyendo imagenes de identidad de personajes y escenarios.
- Generacion condicionada por video greybox (estructura de movimiento) combinada con imagenes de referencia.
- Poda de tokens de condicion con codec de video, con tasas de descarte variables por referencia (del -13% al -70% en los ejemplos del film).
- Aceleracion del denoising: 1,87x de media y hasta 8,4x con mas condiciones.
- Generacion de video con audio (el ejemplo del short film incluye audio).
- Soporte de resoluciones altas en los ejemplos (768 x 1344) y secuencias largas (hasta 737 frames en el ejemplo del film).
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo generativo de video, no un LLM de agentes.

## Casos de uso

- Produccion de cortometrajes con consistencia de personajes: usar varias imagenes de referencia de identidad (frente y espalda del personaje) junto con referencias de escenario; la poda reduce el coste de mantener muchas referencias simultaneas, como demuestra el film "Robot versus Monster" generado en cinco pasadas sin post-edicion.
- Previsualizacion animada (greybox a video): convertir un video de estructura de movimiento mas imagenes de referencia en video final; el ejemplo del film muestra greybox con -70% de tokens.
- Generacion de video con multiples personajes: al podar tokens redundantes, es viable incluir varias referencias de identidad en una sola generacion sin que el coste de tokens se dispare.
- Escenas de alta resolucion y larga duracion: el ejemplo de 768 x 1344 y 737 frames con 279.552 tokens reducidos a 90.396 (-68%) ilustra el uso en planos largos que de otro modo serian inviables en un solo paso.
- Iteracion rapida en pipelines creativos: la aceleracion de denoising (1,87x-8,4x) permite reducir el tiempo por generacion en flujos de prueba y error con muchas variantes.
- Despliegue en hardware limitado: al reducir la secuencia de condicion, se disminuye la memoria y el tiempo de atencion, lo que facilita ejecutar el modelo base en GPUs de menor capacidad que las necesarias sin poda.
- Extension a generacion de imagen con referencias: el autor publica una variante CodecOPSD-H3-Image con ~65% de tokens eliminados y ~2x de aceleracion, aplicable a flujos de referencia-a-imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a un modelo generativo de video. Los datos de rendimiento reportados por el autor son operativos:

| Metrica | Valor reportado |
|---|---|
| Reduccion media de tokens de condicion (Ref2VA) | ~70% |
| Aceleracion de denoising media (Ref2VA) | 1,87x |
| Aceleracion maxima con mas condiciones | hasta 8,4x |
| Reduccion de tokens en MiniMax-H3-Image | ~65% |
| Aceleracion de denoising en MiniMax-H3-Image | ~2x |
| Ejemplo de film: tokens | 279.552 -> 90.396 (-68%) |
| Ejemplo de film: tiempo de denoising | 348,0 s en 1x B200 |
| Ejemplo parte 1: tokens y tiempo | 53,6k -> 18,9k (-65%), 67,1 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 8,2 GB en disco y se suma al modelo base MiniMax-H3, cuyo peso no se detalla en la informacion.
- GPU recomendadas: el autor reporta ejecucion en 1x B200 para el ejemplo del film (737 frames, 768 x 1344, 348,0 s de denoising). No se documentan otras GPU.
- Cabe en GPU consumer: no disponible; no se aportan datos de ejecucion en RTX 4090 u otras consumer.
- Opciones de despliegue: libreria `minimax-h3` (segun la metadata del repo); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 348,0 s de denoising para 737 frames en 1x B200; 67,1 s para 141 frames en el ejemplo de la parte 1. No se reporta throughput en frames por segundo de forma agregada.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Reduccion de tokens | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CodecOPSD-H3-Ref2VA (este) | LoRA sobre MiniMax-H3 Ref2VA | Reference-to-video | ~70% media | 1,87x (hasta 8,4x) | minimax-h3-community-license-agreement | Publico en HF |
| CodecOPSD-H3-Image | LoRA sobre MiniMax-H3-Image | Reference-to-image | ~65% | ~2x | no disponible | Publico en HF |
| CodecOPSD on Cosmos 3 Nano | LoRA sobre Cosmos 3 Nano | no disponible | no disponible | no disponible | no disponible | Anunciado, "coming soon" |
| CodecOPSD on Qwen-Image 2.1 | LoRA sobre Qwen-Image 2.1 | no disponible | no disponible | no disponible | no disponible | Anunciado, "coming soon" |
| CodecOPSD on FLUX 3 Image Klein | LoRA sobre FLUX 3 Image Klein | no disponible | no disponible | no disponible | no disponible | Anunciado, "coming soon" |

## Limitaciones y advertencias

- Licencia restrictiva: se rige por la minimax-h3-community-license-agreement, no es una licencia de codigo abierto permisiva; revisar condiciones antes de uso comercial.
- Dependencia total del modelo base MiniMax-H3 Ref2VA: el adaptador no funciona de forma autonoma y hereda las limitaciones del modelo base.
- Idiomas: la metadata declara unicamente ingles; no se documenta soporte multilingue.
- Riesgo de degradacion con tasas de poda altas: el autor indica "casi sin cambios" de calidad, pero no se aportan metricas objetivas de fidelidad (FVD, CLIP score, etc.) en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo en la model card.
- Alucinacion visual: no se aportan datos sobre fidelidad a las referencias ni sobre artefactos en escenarios adversos.
- Documentacion tecnica incompleta: no se detallan parametros del LoRA (rango, alpha), dataset de destilacion ni hiperparametros de entrenamiento.
- Reproducibilidad: los tiempos de denoising reportados corresponden a 1x B200; el rendimiento en otro hardware no esta documentado.
- No apto para tareas de texto, codigo o agentes: es un adaptador de generacion de video, no un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HikariDawn/CodecOPSD-H3-Ref2VA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante imagen: https://huggingface.co/HikariDawn/CodecOPSD-H3-Image
- Demo Ref2VA: https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Ref2VA
- Demo H3 Image: https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Image
- Repositorio GitHub: https://github.com/Kiteretsu77/CodecOPSD
- Pagina del proyecto: https://kiteretsu77.github.io/CodecOPSD_website/
- Paper (arXiv): https://arxiv.org/abs/2611.31184
- Coleccion de modelos: https://huggingface.co/collections/HikariDawn/codecopsdopsd-6b04b49f98f5b4b68c5f7f9a
