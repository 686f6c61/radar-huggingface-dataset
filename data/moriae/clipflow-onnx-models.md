# Moriae/clipflow-onnx-models

## Resumen

ClipFlow ONNX models es un repositorio de modelos de terceros convertidos a formato ONNX para su uso con la librería `onnxruntime`, publicado por el usuario Moriae el 27 de diciembre de 2026. Su proposito no es entrenar modelos nuevos, sino empaquetar pesos de terceros en grafos ONNX para que la aplicacion ClipFlow pueda ejecutarlos localmente sin dependencia de PyTorch. El repositorio tiene un tamano de 1,2 GB y agrupa modelos de tareas muy distintas: interpolacion de fotogramas, reescalado de imagen y video, segmentacion de objetos, separacion de fuentes musicales, separacion de voz en dialogos y busqueda por sonido.

No se trata de un modelo generativo de lenguaje, sino de una coleccion de modelos de vision y audio en `onnxruntime`. El autor declara que los pesos no se reentrenaron: solo se exportaron a ONNX, algunos se dividieron en varios grafos o se convirtieron a media precision, y SAM se exporto a dos resoluciones fijas (512 y 1024). La licencia es multiple, manteniendo cada modelo su licencia de origen, con los textos completos en el directorio `LICENSES`.

Para un desarrollador o investigador, el interes es doble: por un lado, ofrece un conjunto listo para usar de modelos de vision y audio en ONNX; por otro, sirve como ejemplo de empaquetado heterogeneo con licencias mixtas. El autor advierte explicitamente de que algunos proyectos no publican terminos separados para los pesos, en particular el checkpoint de BandIt Plus, por lo que conviene revisar las licencias de origen antes de reutilizar cualquiera de estos modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ONNX (onnxruntime); modelos de vision y audio heterogeneos (RIFE, FILM, Real-ESRGAN, RealBasicVSR, SAM 2.1, BandIt, HTDemucs/Demucs, CLAP) |
| Parametros totales | No disponible (no se detalla por submodelo) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; algunos grafos convertidos a media precision (half precision) en la exportacion |
| Idiomas soportados | No aplica (modelos de vision y audio) |
| Licencia | Multiple (cada modelo mantiene su licencia upstream; MIT, Apache-2.0, BSD-3-Clause) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena modelos. Su contenido son conversion de terceros a ONNX para ejecutar en local sin PyTorch. Las tareas y modelos incluidos son: interpolacion de fotogramas con RIFE 4.6 (Practical-RIFE, MIT, via NCNN 20221029) y Google FILM v1 (Apache-2.0); reescalado de imagen y video con Real-ESRGAN v0.2.5.0 (BSD-3-Clause) y RealBasicVSR via OpenMMLab REDS (Apache-2.0); segmentacion de objetos con Meta SAM 2.1 Tiny a 512 y 1024 (Apache-2.0); separacion de voz, musica y efectos con BandIt Plus DnR 11.47 (MIT y Apache-2.0 en codigo); separacion de voces en dialogos con HTDemucs y Demucs (MIT); y busqueda por sonido con LAION CLAP HTSAT unfused (Apache-2.0).

El autor indica que los modelos fueron exportados a ONNX, algunos divididos en varios grafos o convertidos a media precision, y que SAM se exporto en dos resoluciones fijas. Los pesos no fueron reentrenados. ClipFlow descarga Whisper y MiniLM desde sus fuentes originales, fuera de este repositorio.

## Capacidades

- Interpolacion de fotogramas en video (RIFE 4.6 y FILM v1).
- Reescalado de imagen con Real-ESRGAN (variantes anime y general).
- Reescalado de video con RealBasicVSR.
- Segmentacion de objetos y generacion de mascaras con SAM 2.1 Tiny a 512 y 1024.
- Separacion de fuentes de audio: voz, musica y efectos con BandIt Plus DnR.
- Separacion de voces en dialogos con HTDemucs y Demucs.
- Busqueda de audio por texto o audio con CLAP HTSAT unfused.
- Integracion con `onnxruntime` para inferencia local sin PyTorch.
- Verificacion de integridad mediante `checksums.json` con tamanos y hashes SHA-256.

## Casos de uso

- Interpolacion de video en postproduccion: usar RIFE 4.6 o FILM v1 para cuadruplicar o duplicar la tasa de fotogramas de grabaciones, ejecutando los grafos ONNX en `onnxruntime` sin instalar PyTorch.
- Restauracion y reescalado de imagenes: aplicar Real-ESRGAN en variantes anime y general para aumentar la resolucion de material grafico antiguo o de baja calidad.
- Restauracion de video: usar RealBasicVSR para reescalar contenido de video y mejorar detalles antes de editar o publicar.
- Segmentacion automatica en flujos de edicion: SAM 2.1 Tiny a 512 y 1024 para generar mascaras de objetos que sirvan de rotoscopia o para recortes de primer plano en aplicaciones de escritorio.
- Produccion musical y karaoke: separar voz, musica y efectos con BandIt Plus DnR, o aislar voces en podcast y entrevistas con HTDemucs/Demucs antes de mezclar.
- Busqueda de efectos de sonido en una biblioteca de audio: usar CLAP HTSAT unfused para indexar clips por descripcion textual o por similitud de audio.
- Empaquetado de una aplicacion de escritorio: integrar todos los grafos ONNX en un binario con `onnxruntime` para ofrecer funciones de video y audio sin depender de un entorno Python con PyTorch.
- Control de integridad de despliegues: validar los archivos descargados contra `checksums.json` (tamanos y SHA-256) en pipelines de distribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1,2 GB en disco; la VRAM depende de cada submodelo, que el autor no detalla.
- RealBasicVSR y Real-ESRGAN requieren mas VRAM que RIFE o CLAP; no se publican cifras concretas.
- SAM 2.1 Tiny exportado a 512 y 1024 ejecuta a dos resoluciones fijas, lo que fija su coste de memoria por inferencia.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.); no disponible.
- Despliegue: `onnxruntime` (CPU o GPU segun proveedores disponibles); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI porque no son modelos de lenguaje.
- Latencia y throughput: no disponibles.
- La ejecucion es local y no requiere PyTorch, lo que reduce el tamano de la cadena de dependencias.

## Comparativa con modelos similares

| Aspecto | ClipFlow ONNX models | Recomendacion alternativa |
|---|---|---|
| Tipo | Paquete ONNX de terceros de vision y audio | Pesos originales en PyTorch (RIFE, Real-ESRGAN, SAM 2.1, etc.) |
| Tamano del repo | 1,2 GB | Depende de cada modelo individual |
| Licencia | Multiple, cada modelo la suya | Igual que el upstream |
| Formato | ONNX | PyTorch / safetensors |
| Requiere PyTorch | No | Si |
| Mantenimiento | Conversion por un usuario individual | Repositorios oficiales de cada proyecto |

No se dispone de datos de rendimiento comparable en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier uso debe respetar la licencia upstream de cada submodelo.
- El checkpoint de BandIt Plus no publica terminos de licencia para los pesos; el autor lo advierte expresamente.
- Algunos grafos estan convertidos a media precision, lo que puede afectar a la fidelidad numerica de la inferencia.
- SAM se exporta a dos resoluciones fijas (512 y 1024), lo que limita su uso a esas entradas.
- No se documentan sesgos, tasas de error ni evaluacion cuantitativa.
- No se especifican requisitos de hardware ni latencias, por lo que hay que medirlos en el entorno de destino.
- Es un repositorio recien creado (27 de diciembre de 2026), con 0 descargas y 0 likes; no hay historial de mantenimiento ni comunidad.
- No se identifican autores de los modelos originales ni se ofrece soporte; las peticiones de correccion o retirada se canalizan por la pestana Community.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Moriae/clipflow-onnx-models
- Licencias: https://huggingface.co/Moriae/clipflow-onnx-models/blob/main/LICENSES/README.md
- Practical-RIFE: https://github.com/hzwer/Practical-RIFE
- NCNN RIFE 20221029: https://github.com/nihui/rife-ncnn-vulkan/releases/tag/20221029
- Google FILM v1: https://www.kaggle.com/models/google/film/tensorFlow2/film/1
- Real-ESRGAN v0.2.5.0: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- RealBasicVSR: https://github.com/ckkelvinchan/RealBasicVSR
- Meta SAM 2.1: https://github.com/facebookresearch/sam2
- BandIt Plus (Music-Source-Separation-Training): https://github.com/ZFTurbo/Music-Source-Separation-Training/releases/tag/v.1.0.3
- BandIt: https://github.com/kwatcharasupat/bandit
- HTDemucs: https://huggingface.co/adefossez/HTDemucs
- Demucs: https://github.com/facebookresearch/demucs
- LAION CLAP HTSAT unfused: https://huggingface.co/laion/clap-htsat-unfused/tree/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a
