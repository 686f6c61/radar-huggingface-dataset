# Kelsey1217/LTX-Video-2B-0.9.8-distilled-NPU-BFP16

## Resumen

LTX-Video 2B 0.9.8 distilled-NPU-BFP16 es una redistribucion empaquetada de los pesos del modelo de generacion de video texto-a-video LTX-Video 2B (version 0.9.8 distilled) de Lightricks, adaptada por el autor Kelsey1217 para ejecutarse en las NPU de los procesadores AMD Ryzen AI mediante el runtime VigenFlow. No es un modelo nuevo: es un paquete de pesos (denoiser, decoder, upscaler espacial y encoder T5-XXL en BFP16/BF16) preparado para el backend NPU de VigenFlow, que gestiona la descarga, el desempaquetado y la inferencia local.

El modelo subyacente es un diffusion transformer multi-escala de 2B parametros que genera clips de video de hasta 121 frames (4 segundos a 30 fps) a resoluciones de 256 a 1280 pixeles por lado en multiplos de 32. Su relevancia practica es que permite generar video localmente en un PC con Ryzen AI sin GPU dedicada: el autor reporta unos 70 segundos para un clip de 1216x704 a 30 fps en un Ryzen AI 9 HX 370.

El repositorio ocupa 18,6 GB (cuatro shards) y los metadatos del Hub reportan 18.602.988.990 parametros totales, cifra que incluye el encoder T5-XXL y los componentes del pipeline, no solo el denoiser de 2B. La licencia es la LTXV Open Weights License 0.x, con restricciones comerciales para entidades con ingresos anuales de 10 millones de dolares o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer multi-escala (denoiser compartido entre dos pasadas) con VAE decoder y upscaler espacial latente; encoder de texto T5-XXL |
| Parametros totales | 18.602.988.990 (metadatos del Hub, incluye T5-XXL y todos los componentes del pipeline); denoiser de 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; el limite depende del tokenizador T5, no documentado en la ficha) |
| Tipos de cuantizacion | BFP16 / BF16 (pesos para NPU y VAE/T5 en BF16); etiqueta 8-bit en el Hub |
| Idiomas soportados | no disponible |
| Licencia | ltxv-open-weights-0.x (LTXV Open Weights License 0.X); T5 y tokenizador bajo Apache 2.0 |
| Formato de pesos | safetensors (shards empaquetados, 18,6 GB) |

## Arquitectura y entrenamiento

El modelo base LTX-Video 0.9.8 distilled es un diffusion transformer de 2B parametros que opera en espacio latente con un esquema multi-escala: el mismo denoiser se usa en dos pasadas (una a baja resolucion y otra tras el upscaler espacial latente). El paquete incluye cuatro carpetas: `denoising/` con los pesos del transformer, `latent/` con el upscaler espacial y estadisticas latentes por canal, `vae/` con 132 tensores BF16 del decoder VAE de la version 0.9.8 distilled, y `text_encoder_2/` con los ficheros BF16 y el tokenizador de T5-XXL, mas `text_encoder_2_BFP/` con 168 pesos lineales del encoder T5 preparados para la NPU.

La variante "distilled" implica un proceso de destilacion para reducir el numero de pasos de muestreo, aunque el numero exacto de pasos, los datos de entrenamiento, el numero de tokens vistos y si hubo RLHF/DPO no se documentan en la informacion disponible. El empaquetado para NPU (BFP16) y los cambios respecto al checkpoint original estan registrados en el fichero `prepare_manifest.json`, que incluye los commits de origen, los digests SHA-256 de los checkpoints fuente y la lista de ficheros. Los pesos proceden de Lightricks/LTX-Video en la revision 8984fa25007f376c1a299016d0957a37a2f797bb y del componente T5 de FLUX.1-schnell (revision 741f7c3ce8b383c54771c7003378a50191e9efe9).

## Capacidades

- Generacion de video texto-a-video a partir de un prompt en lenguaje natural.
- Resoluciones de 256 a 1280 pixeles por lado en multiplos de 32; por defecto 1216x704.
- Hasta 121 frames por clip (4 segundos a 30 fps por defecto).
- Inferencia local en NPU de AMD Ryzen AI mediante VigenFlow (Windows y Ubuntu).
- API HTTP local: endpoint `POST /v1/videos/generations` con parametros `model`, `prompt`, `size` y `seconds`.
- Interfaz web incluida en VigenFlow para seleccionar el modelo en el grupo Video.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Generacion de clips cortos para redes sociales: con 121 frames a 30 fps y resolucion configurable hasta 1280 px, el modelo produce piezas de 4 segundos listas para publicar sin depender de servicios en la nube.
- Prototipado de storyboards y previsualizacion: un equipo de produccion puede generar tomas de prueba a partir de descripciones textuales en un PC Ryzen AI, iterando prompts antes de rodar o renderizar en 3D.
- Integracion en pipelines automatizados via API: el endpoint `POST /v1/videos/generations` permite lanzar generaciones desde scripts o herramientas de CI para crear assets de prueba de forma reproducible.
- Generacion de video en entornos sin GPU: al ejecutarse en la NPU de un Ryzen AI 9 HX 370 (unos 70 s para 1216x704), es adecuado para portatiles y equipos de escritorio sin tarjeta grafica dedicada.
- Creacion de material de marketing a escala reducida: clips de producto o fondos animados de 2 a 4 segundos generados localmente, con control de costes al no requerir API de pago.
- Investigacion sobre inferencia de modelos de difusion en NPU: el paquete y el manifiesto de preparacion permiten estudiar el particionado BFP16 de T5 y del denoiser en hardware Ryzen AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es empirico: un clip de 1216x704, 4 s a 30 fps (121 frames) tarda aproximadamente 70 segundos en un Ryzen AI 9 HX 370.

## Requisitos de hardware

- Hardware objetivo: NPU de procesadores AMD Ryzen AI (probado por el autor en Ryzen AI 9 HX 370).
- Almacenamiento: 18,6 GB para los cuatro shards empaquetados; 17,3 GiB desempaquetados en `all_model_weights/ltx_video_2B/`.
- VRAM: no aplica como requisito principal al ejecutarse en NPU; no se documenta el consumo de memoria del sistema.
- GPU dedicadas: no se documenta soporte; el paquete esta preparado especificamente para el backend NPU de VigenFlow.
- Despliegue: VigenFlow v0.2.0 Beta 8 o superior (Windows y Ubuntu). Incluye descargador con aceptacion de licencia, servidor local con API HTTP e interfaz web. En Ubuntu requiere `ffmpeg` para guardar el MP4.
- Desempaquetado manual alternativo: `sha256sum -c SHA256SUMS` y `python3 unpack.py /path/to/all_model_weights/ltx_video_2B` (requiere Python 3 con `numpy` y `safetensors`).
- Latencia: aproximadamente 70 s por clip de 1216x704 y 121 frames en Ryzen AI 9 HX 370; no se documenta throughput para otras resoluciones.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / duracion | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-Video 2B 0.9.8 distilled-NPU-BFP16 (este) | 2B denoiser (18,6 GB repo completo) | Hasta 1280 px por lado, 121 frames | NPU AMD Ryzen AI via VigenFlow | LTXV Open Weights 0.x | Hugging Face (Kelsey1217) |
| Lightricks/LTX-Video (original) | 2B | Igual que el base | GPU (no documentado aqui) | LTXV Open Weights 0.x | Hugging Face (Lightricks) |
| google/t5-v1_1-xxl | no disponible | no aplica (encoder de texto) | GPU/NPU | Apache 2.0 | Hugging Face |

El unico comparable directo documentado es el checkpoint original de Lightricks/LTX-Video, del que este paquete deriva; la diferencia es el empaquetado BFP16 y la integracion con VigenFlow para NPU. No se dispone de datos de benchmarks ni de otros modelos de video comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: el denoiser, el decoder y el upscaler espacial estan sujetos a la LTXV Open Weights License 0.X, incluida la clausula 4 y el anexo A; los redistribuidores deben transmitir esas restricciones, entregar la licencia, mantener la atribucion e identificar modificaciones.
- Uso comercial: las entidades con ingresos anuales de 10 millones de dolares o mas necesitan un acuerdo separado con Lightricks.
- El paquete contiene solo pesos: el worker y los programas de NPU los proporciona la release de VigenFlow, por lo que sin VigenFlow no es directamente ejecutable.
- Dependencia de hardware: orientado a NPU AMD Ryzen AI; no se documenta funcionamiento en GPU NVIDIA/AMD ni en CPU.
- Duracion limitada: maximo de 121 frames por generacion (4 s a 30 fps).
- Riesgo de artefactos y alucinacion visual propio de los modelos de difusion texto-a-video; no se documentan evaluaciones de calidad ni de sesgo.
- Idiomas soportados no disponibles; el comportamiento multilingue del encoder T5 no esta verificado en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Kelsey1217/LTX-Video-2B-0.9.8-distilled-NPU-BFP16
- VigenFlow (GitHub): https://github.com/jia1217/vigenflow
- VigenFlow README: https://github.com/jia1217/vigenflow#readme
- Release VigenFlow v0.2.0 Beta 8: https://github.com/jia1217/vigenflow/releases/tag/v0.2.0-beta.8
- Modelo base Lightricks/LTX-Video (revision empaquetada): https://huggingface.co/Lightricks/LTX-Video/tree/8984fa25007f376c1a299016d0957a37a2f797bb
- Componente T5 de FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell/tree/741f7c3ce8b383c54771c7003378a50191e9efe9/text_encoder_2
