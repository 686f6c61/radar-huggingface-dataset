# AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro-turbo1

## Resumen

AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro-turbo1 es un adaptador de consistencia de flujo en un solo paso (1-Step Flow-Matching Consistency Adapter) de rango 32 y 12 bloques, entrenado sobre el modelo base AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro, que a su vez deriva de la familia Wan2.2-TI2V-5B. Lo publica el usuario AEUPH bajo licencia Apache 2.0 y esta orientado a generacion y estilizado de video (pipeline declarado: video-to-video).

El adaptador pesa 3,0 MB (SHA-256 `cc46d1ae474fccf6c0cce66bbb1839cea60ee2f6ead2eb12442362aedf38b7f8`) y se entreno en una NVIDIA A16 con 120 pasos de destilacion AdamW en 0,88 s, reduciendo la perdida MSE de 0,501419 a 0,433669 (un -13,51 %). Su proposito es acelerar la inferencia del modelo base de 5B a un unico paso de muestreo, lo que resulta relevante para reducir costes de generacion de video en produccion.

El repositorio figura con 0 descargas, 0 likes y un tamano de 0,0 GB, lo que concuerda con que solo contiene el adaptador y no los pesos completos del modelo base, que deben descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de consistencia flow-matching (rank 32, 12 bloques) sobre modelo base de difusion/flow de video Wan2.2-TI2V-5B |
| Parametros totales | No disponible para el adaptador (3,0 MB); el modelo base se denomina 5B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (adaptador de 3,0 MB; formato concreto no especificado) |

## Arquitectura y entrenamiento

El adaptador implementa una destilacion de consistencia de flow-matching en un solo paso sobre el modelo base jinxai-wan22-ti2v-5b-nc5-ue-pro. Segun la model card, tiene rango 32 y afecta a 12 bloques del modelo base, con un total de 3,0 MB de pesos. El entrenamiento se realizo en una GPU NVIDIA A16 durante 120 pasos de destilacion con optimizador AdamW, completandose en 0,88 s, y se verifico una reduccion de la perdida MSE del 13,51 % (de 0,501419 a 0,433669).

No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset, resolucion de los videos, ni si hubo etapas de RLHF o DPO). El modelo base pertenece a la familia Wan2.2-TI2V-5B, orientada a generacion texto-a-video e imagen-a-video, pero la model card no aporta detalles adicionales sobre su arquitectura interna ni sobre el procedimiento completo de destilacion.

## Capacidades

- Generacion de video a partir de texto e imagen (heredada del modelo base Wan2.2-TI2V-5B, segun la nomenclatura TI2V).
- Estilizado y transformacion video-a-video, segun el pipeline declarado (`video-to-video`) y el endpoint de estilizado publicado.
- Inferencia acelerada en un unico paso de muestreo gracias al adaptador de consistencia turbo 1-step.
- Integracion mediante API HTTP: el autor publica endpoints `POST https://mcp.dubwarz.live/v1/videos/generations` y `POST https://mcp.dubwarz.live/v1/videos/stylize`.
- Demo interactiva en Hugging Face Spaces (jinxai-wan-nc5-ue-pro-video-studio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue.

## Casos de uso

- Generacion rapida de clips de video en produccion: el adaptador permite obtener video en un solo paso de muestreo, reduciendo el coste computacional frente al modelo base sin destilar, adecuado para entornos con requisitos de latencia estrictos.
- Estilizado de video existente (video-to-video): mediante el endpoint `/v1/videos/stylize` se puede transformar el estilo visual de material ya grabado sin regenerar la escena desde cero.
- Prototipado creativo en estudios de diseno: la demo en Hugging Face Spaces permite iterar sobre prompts y estilos sin infraestructura propia.
- Integracion en pipelines de publicacion de contenido: el endpoint HTTP de generacion permite automatizar la creacion de clips para redes sociales o anuncios a partir de plantillas de texto o imagen.
- Investigacion en destilacion de modelos de difusion: el adaptador, con su configuracion de rango 32 y 12 bloques y la metrica de perdida MSE documentada, sirve como referencia reproducible para estudiar tecnicas de consistencia en un solo paso.
- Evaluacion comparativa de calidad frente al modelo base: al ser un adaptador ligero (3,0 MB), puede activarse o desactivarse sobre el modelo base para medir el impacto de la destilacion en fidelidad y coherencia temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la reduccion de la perdida MSE durante el entrenamiento del adaptador: 0,501419 a 0,433669 (-13,51 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 5B, se requiere una GPU con memoria suficiente para el modelo completo mas el adaptador de 3,0 MB.
- GPU recomendadas: el adaptador se entreno en una NVIDIA A16; no se especifican GPU recomendadas para inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor publica endpoints HTTP propios (`mcp.dubwarz.live`) y un Space en Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento del adaptador (120 pasos) se completo en 0,88 s en una A16, pero no se aportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro-turbo1 | Adaptador 3,0 MB sobre base 5B | No disponible | Reduccion MSE -13,51 % en entrenamiento | Apache 2.0 | Hugging Face (0 descargas) |
| AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro (modelo base) | 5B (segun nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Wan2.2-TI2V-5B (familia original) | 5B (segun nombre) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del adaptador ni del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en generacion de video el riesgo se manifiesta como artefactos visuales o incoherencia temporal, no cuantificados.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el pipeline es video-to-video y texto/imagen-a-video.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y el adaptador depende del modelo base jinxai-wan22-ti2v-5b-nc5-ue-pro, que debe descargarse aparte (el repo del adaptador ocupa 0,0 GB). La unica metrica de calidad publicada es la perdida MSE de entrenamiento, sin evaluacion cualitativa ni benchmarks de video publicados. Los endpoints externos (`mcp.dubwarz.live`) son infraestructura del autor y su disponibilidad o SLA no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro-turbo1
- Modelo base: https://huggingface.co/AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro
- Demo (Space): https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- API de generacion de video: https://mcp.dubwarz.live/v1/videos/generations
- API de estilizado de video: https://mcp.dubwarz.live/v1/videos/stylize
