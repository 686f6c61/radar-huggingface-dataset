# dronefreak/dehazeformer-l-reside-its

## Resumen

DehazeFormer-L es un modelo de vision transformer especializado en la eliminacion de niebla (dehazing) en imagenes individuales. Lo desarrollan los autores del paper "Vision Transformers for Single Image Dehazing" (IEEE TIP 2023), y esta ficha corresponde a un espejo no oficial publicado por el usuario dronefreak en Hugging Face, que replica exactamente los pesos originales del repositorio IDKiro/DehazeFormer. El modelo resuelve la tarea de image-to-image: recibe una imagen con niebla y devuelve una version restaurada, sin requerir multiples imagenes ni informacion de profundidad.

La arquitectura es un transformer con forma de U al estilo Swin, adaptado especificamente para dehazing: sustituye LayerNorm por RescaleNorm, usa ReLU en lugar de GELU, anade una convolucion en paralelo a la atencion por ventanas y fusiona las conexiones residuales mediante selective-kernel (SK) fusion. Con 25,45 millones de parametros, es la variante grande de la familia DehazeFormer, que incluye desde 0,69M (T) hasta 25,45M (L).

Su relevancia actual radica en que ofrece un punto de partida reproducible y verificado para tareas de restauracion de imagenes: el espejo incluye una evaluacion independiente que reproduce exactamente las metricas del paper (40,05 dB PSNR y 0,996 SSIM en SOTS indoor), ademas de pesos en formato safetensors y un config.json con procedencia verificable. Es util para investigadores que necesiten un baseline solido de dehazing sin depender de checkpoints opacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer (variante L), transformer con forma de U estilo Swin, RescaleNorm, ReLU, atencion por ventanas con convolucion paralela y SK fusion |
| Parametros totales | 25.648.260 (25,45M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto; acepta cualquier tamano de imagen, con padding interno) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, sin prefijo `module.`) y PyTorch original (`dehazeformer-l.pth`, con prefijo `module.` de DataParallel) |

## Arquitectura y entrenamiento

DehazeFormer es un transformer con estructura encoder-decoder en forma de U, inspirado en Swin Transformer pero con modificaciones orientadas a la restauracion de imagenes. Las innovaciones principales son: RescaleNorm (RLN) en lugar de LayerNorm, activacion ReLU en lugar de GELU, una rama convolucional que opera en paralelo a la atencion por ventanas (para capturar contexto local que la atencion por si sola no modela bien) y una fusion de conexiones skip mediante selective-kernel (SK) fusion, que pondera dinamicamente las caracteristicas del encoder y del decoder. La red predice un mapa por pixel de `K` y `B` y compone la salida como `K * I - B + I`, una forma aprendida del modelo de dispersion atmosferica clasico.

El entrenamiento se realizo sobre el conjunto ITS de RESIDE-Standard, compuesto por 13.990 pares de imagenes con y sin niebla, generados a partir de 1.399 escenas interiores, durante 300 epocas. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refinamiento posteriores (no aplicables a un modelo de vision de este tipo). El espejo incluye una evaluacion independiente que reproduce la metrica oficial del `test.py` de los autores: inferencia a resolucion completa, PSNR sobre la salida clampada y SSIM con pytorch-msssim sobre imagenes promediadas por `round(min(H, W) / 256)`.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing), devolviendo una imagen restaurada en el mismo espacio de color y resolucion que la entrada.
- Restauracion de imagenes con dispersion atmosferica sintetica, entrenado especificamente sobre el dominio de interiores de RESIDE-ITS.
- Procesamiento de imagenes de cualquier tamano, con padding interno gestionado por la red.
- Inferencia determinista en modo evaluacion (`net.eval()`), sin muestreo estocastico.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del image-to-image.

## Casos de uso

- Restauracion de fotografias de interiores con niebla o bruma: el modelo se aplica directamente sobre la imagen de entrada y devuelve una version limpia, adecuado por su entrenamiento especifico sobre RESIDE-ITS y su PSNR de 40,05 dB en SOTS indoor.
- Preprocesado en pipelines de vision por computador: eliminar la niebla antes de tareas posteriores como deteccion de objetos, segmentacion o reconocimiento, mejorando la calidad de la entrada en sistemas de vigilancia o conduccion asistida en condiciones de baja visibilidad.
- Baseline de investigacion en dehazing: util como referencia reproducible para comparar nuevas arquitecturas, ya que el espejo incluye evaluacion independiente y procedencia verificable (SHA-256 del checkpoint original).
- Restauracion de imagenes en aplicaciones de fotografia computacional: integrable en herramientas de edicion o revelado que necesiten recuperar contraste y color en escenas con dispersion atmosferica.
- Generacion de pares sinteticos de entrenamiento: usar el modelo como referencia para validar pipelines de aumento de datos o como profesor en destilacion hacia variantes mas pequenas de la familia (T, S, B, M, W, D).
- Despliegue en entornos con recursos limitados: con 25,45M de parametros y un unico archivo safetensors de 0,2 GB, cabe en GPU consumer y permite inferencia en tiempo casi real sobre imagenes de resolucion estandar.
- Prototipado rapido en cuadernos o scripts: el codigo del modelo es un unico archivo sin dependencias de framework, lo que simplifica la integracion en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion en SOTS indoor (500 pares), segun la model card del espejo:

| Metrica | Reportado en el paper (Tabla IV) | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 40,05 | 40,05 |
| SSIM | 0,996 | 0,996 |

Comparativa interna de la familia DehazeFormer sobre RESIDE-ITS (SOTS indoor), segun la model card:

| Repositorio | Variante | Parametros | PSNR / SSIM |
|---|---|---|---|
| dehazeformer-t-reside-its | DehazeFormer-T | 0,69M | 35,15 / 0,989 |
| dehazeformer-s-reside-its | DehazeFormer-S | 1,28M | 36,79 / 0,992 |
| dehazeformer-b-reside-its | DehazeFormer-B | 2,52M | 37,84 / 0,994 |
| dehazeformer-m-reside-its | DehazeFormer-M | 4,64M | 38,46 / 0,994 |
| dehazeformer-w-reside-its | DehazeFormer-W | 9,69M | 39,19 / 0,995 |
| dehazeformer-l-reside-its (este) | DehazeFormer-L | 25,45M | 40,05 / 0,996 |

No se han publicado en la informacion disponible resultados en otros conjuntos de test (SOTS outdoor, RS-Haze, etc.) para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 25,45M de parametros en fp32 (aproximadamente 100 MB de pesos), la VRAM necesaria es modesta; el consumo dominante proviene de las activaciones intermedias, que dependen de la resolucion de la imagen de entrada.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para imagenes de resolucion estandar; A100, H100, RTX 4090 o RTX 3090 ofrecen margen sobrado y permiten procesar lotes o imagenes de alta resolucion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso modelos con 4 GB para imagenes pequenas).
- Opciones de despliegue: el modelo se carga con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo). El codigo oficial es un unico archivo sin dependencias de framework, lo que facilita su integracion en scripts personalizados o en un servidor de inferencia propio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | PSNR SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DehazeFormer-L (este) | 25,45M | cualquier tamano de imagen | 40,05 dB | MIT | Hugging Face (espejo) y GitHub oficial |
| DehazeFormer-W | 9,69M | cualquier tamano de imagen | 39,19 dB | MIT | Hugging Face (espejo) y GitHub oficial |
| DehazeFormer-B | 2,52M | cualquier tamano de imagen | 37,84 dB | MIT | Hugging Face (espejo) y GitHub oficial |
| DehazeFormer-T | 0,69M | cualquier tamano de imagen | 35,15 dB | MIT | Hugging Face (espejo) y GitHub oficial |

Las variantes de la misma familia permiten un compromiso claro entre precision y coste computacional: DehazeFormer-L ofrece la mejor calidad (40,05 dB) a costa de 25,45M de parametros, mientras que variantes como B o W reducen el coste con una perdida de 1-2 dB. No se dispone en la informacion proporcionada de comparaciones con arquitecturas de dehazing ajenas a la familia DehazeFormer (por ejemplo, basadas en GAN o en modelos de difusion).

## Limitaciones y advertencias

- Entrenado sobre niebla sintetica de RESIDE-ITS (interiores); los propios autores advierten de que los modelos entrenados con niebla sintetica pueden no transferir bien a fotografias reales con niebla.
- El dominio de entrenamiento es interior (ITS); el rendimiento en escenas exteriores o en condiciones de niebla no representadas en el dataset puede degradarse.
- Riesgo de artefactos o alucinacion visual: como todo modelo de restauracion, puede inventar texturas o colores en regiones con informacion muy degradada.
- No se documentan sesgos especificos del modelo en la informacion disponible, pero al ser un modelo de vision entrenado en un dataset concreto, puede heredar los sesgos de composicion y color de RESIDE-ITS.
- Licencia MIT: permite uso comercial y modificacion, pero el espejo es no oficial; para produccion conviene verificar la procedencia de los pesos contra el repositorio original (el config.json incluye el SHA-256 del archivo original).
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/dronefreak/dehazeformer-l-reside-its
- Repositorio oficial de codigo: https://github.com/IDKiro/DehazeFormer
- Paper: https://doi.org/10.1109/TIP.2023.3256763
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Espejo DehazeFormer-T: https://huggingface.co/dronefreak/dehazeformer-t-reside-its
- Espejo DehazeFormer-S: https://huggingface.co/dronefreak/dehazeformer-s-reside-its
- Espejo DehazeFormer-B: https://huggingface.co/dronefreak/dehazeformer-b-reside-its
- Espejo DehazeFormer-M: https://huggingface.co/dronefreak/dehazeformer-m-reside-its
- Espejo DehazeFormer-W: https://huggingface.co/dronefreak/dehazeformer-w-reside-its
- Libreria SSIM usada en la evaluacion: https://github.com/VainF/pytorch-msssim
