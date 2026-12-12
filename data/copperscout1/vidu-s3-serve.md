# copperscout1/vidu-s3-serve

## Resumen

Vidu S3 Avatar endpoint es un contenedor de despliegue, no un modelo base, publicado por el usuario copperscout1 en Hugging Face. Empaqueta el modelo Vidu S3 Avatar (desarrollado por GensPI) en una imagen Docker con CUDA 13 y Python 3.14, junto con un wrapper FastAPI (`app.py`) que expone un contrato de trabajos asíncronos para generar vídeo de avatar parlante: recibe un retrato y un fichero WAV y devuelve un MP4 con el avatar hablando. El objetivo es integrar el modelo en la aplicación Companion a través de un endpoint de HF Inference Endpoints.

El repositorio no contiene pesos ni documentación técnica del modelo en sí: los pesos se descargan en el primer arranque a la caché de HF según la variable `VIDU_VARIANT`. El autor indica explícitamente que el CLI offline original requiere `torch.distributed.run --nproc_per_node=4`, es decir, no funciona en una sola GPU, y que la configuración mínima viable es A100 x4 (80 GB cada una).

La relevancia de esta ficha es limitada desde el punto de vista de evaluación de modelos: se trata de un artefacto de despliegue con 0 descargas y 0 likes, sin licencia declarada ni idiomas especificados. La información disponible sobre arquitectura, entrenamiento y benchmarks del modelo subyacente es prácticamente nula; los datos que siguen provienen exclusivamente de la model card del endpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base; el endpoint usa un pipeline de avatar (backbone de avatar + refinador) distribuido en 4 GPUs |
| Parametros totales | Variante `mini`: 19,2B (backbone) + 12,9B (refinador); variante `pro`: 132,8B MoE (backbone) + 12,9B (refinador) |
| Parametros activos | Variante `pro`: 23,6B activos (MoE); variante `mini`: no aplica (denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `mini`: INT8; `pro`: W4A8 (4 bits pesos, 8 bits activaciones) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No especificado en la model card (los pesos se descargan a la caché de HF en el primer arranque) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo Vidu S3 Avatar. Lo único que se deduce del endpoint es que el sistema se compone de dos etapas: un backbone de avatar (denso de 19,2B en la variante `mini`, o MoE de 132,8B con 23,6B activos en la variante `pro`) y un refinador de 12,9B en INT8 en ambas variantes. La generación se ejecuta con `torch.distributed.run` sobre 4 procesos, lo que implica paralelismo de datos o de tensor a lo largo de 4 GPUs; el autor afirma que el CLI original no funciona en una sola GPU.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se detalla el mecanismo de sincronización labial ni el modelo de audio utilizado para condicionar el vídeo, más allá de que el endpoint acepta un WAV generado con Kokoro y recorta el clip a la duración del audio (el CLI original exige que el audio cubra todo el clip).

## Capacidades

- Generación de vídeo de avatar parlante a partir de una imagen de retrato y un fichero de audio WAV, con salida en MP4 codificado en base64.
- Sincronización del clip a la duración del audio de entrada (clamp automático).
- Ejecución asíncrona por cola de trabajos: el endpoint acepta el trabajo, devuelve un `job_id` y el cliente consulta el estado hasta `done` o `error`.
- Endpoint de salud (`/health`) que devuelve 503 mientras los pesos se están descargando y cargando en memoria.
- Selección de variante en tiempo de arranque mediante la variable de entorno `VIDU_VARIANT` (`mini` por defecto, `pro` opcional).
- No se documentan capacidades de tool calling, razonamiento multi-paso, multilingüismo ni modos de pensamiento; el modelo es específicamente de generación de vídeo.

## Casos de uso

- Avatares parlantes para asistentes conversacionales: el endpoint encaja en un flujo donde el texto se sintetiza a WAV con Kokoro y se envía junto a un retrato para obtener un clip MP4, como hace la aplicación Companion.
- Generación de vídeo corporativo a partir de un retrato del ponente: útil para comunicados internos o formación, siempre que se disponga de A100 x4 y se acepte el coste de aproximadamente 10 USD/hora.
- Doblaje y localización de contenido: dado un audio en otro idioma y una imagen del hablante, se puede regenerar el vídeo con la nueva pista de audio, recortando el clip a la longitud del WAV.
- Prototipado de producto en HF Inference Endpoints: el `deploy.ps1` automatiza build, push y creación del endpoint, lo que permite tener una URL funcional sin gestionar infraestructura manualmente.
- Integración en pipelines de aplicación web con contrato de polling: el diseño de `POST /` + `GET /jobs/{id}` evita timeouts de proxies como Cloudflare en generaciones largas, adecuado para backends serverless.
- Demostraciones de investigación sobre avatares: la variante `pro` (132,8B MoE) permite experimentar con un backbone de mayor capacidad en H200 x4, a unas 2x la velocidad de A100 x4 según el autor.
- Pruebas de escalado a cero: con `scale-to-zero` el endpoint se apaga tras inactividad y recarga los pesos en el siguiente arranque, útil para entornos de demo con tráfico esporádico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el autor no da cifras exactas, pero indica que la variante `mini` (19,2B INT8 + 12,9B INT8) cabe "cómodamente" en A100 x4 de 80 GB; la variante `pro` (132,8B MoE W4A8 + 12,9B INT8) es "ajustada" en A100 x4 y más segura en H200 x4.
- GPU recomendadas: A100 x4 (80 GB cada una) como mínimo, a unos 10 USD/hora; H200 x4 a unos 20 USD/hora y aproximadamente el doble de velocidad.
- No cabe en GPU de consumo: el CLI requiere 4 procesos y el modelo no funciona en una sola GPU, por lo que RTX 4090 u otras consumer quedan descartadas.
- Despliegue: imagen Docker con CUDA 13 y Python 3.14, publicada en un registro (el ejemplo usa `ghcr.io`), desplegada en HF Inference Endpoints mediante `deploy.ps1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline.
- Latencia y throughput: no disponibles; el autor solo indica que H200 x4 es "aproximadamente el doble de rápido" que A100 x4. El primer arranque incluye la descarga de pesos a la caché de HF, lo que retrasa la disponibilidad (`/health` devuelve 503 hasta que termina).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de generación de avatares parlantes ni datos de rendimiento que permitan una comparación rigurosa. El propio repositorio es un artefacto de despliegue de un modelo de terceros (GensPI/Vidu-S3), no un modelo con benchmarks publicados en esta ficha.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia ni en el repositorio ni en la model card, por lo que el uso comercial no está garantizado y requiere contactar con el autor o con GensPI.
- Repositorio sin tracción: 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-12), sin pipeline declarado ni idiomas soportados.
- Dependencia de pesos externos: los pesos no están incluidos en la imagen y se descargan en el primer arranque; con `scale-to-zero` la descarga se repite tras cada periodo de inactividad, lo que añade latencia y coste de almacenamiento en caché.
- Requisito de hardware severo: no funciona en una sola GPU; el coste mínimo estimado es de 10 USD/hora en A100 x4, lo que limita su viabilidad a entornos con presupuesto.
- Riesgo de alucinación visual y artefactos: no hay documentación sobre calidad, sesgos o tasas de error del modelo base; al ser un sistema de generación de vídeo, pueden aparecer artefactos de sincronización labial o identidad.
- Restricción de entrada de audio: el CLI original exige que el audio cubra la duración completa del clip; el endpoint lo recorta, pero no se documenta el comportamiento con audios muy cortos o silencios.
- Sin información sobre sesgos demográficos, idiomas soportados ni robustez ante retratos de baja calidad.
- El contrato del endpoint está acoplado a la aplicación Companion (`functions/lib/companion.js`); reutilizarlo en otro producto requiere adaptar el wrapper FastAPI.

## Enlaces

- Repositorio del endpoint: https://huggingface.co/copperscout1/vidu-s3-serve
- Modelo base Vidu S3: https://huggingface.co/GensPI/Vidu-S3
