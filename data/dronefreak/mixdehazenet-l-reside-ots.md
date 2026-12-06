# dronefreak/mixdehazenet-l-reside-ots

## Resumen

MixDehazeNet-L entrenado sobre RESIDE-OTS es un modelo convolucional para la eliminacion de niebla (dehazing) en imagenes individuales. Lo desarrollan los autores de MixDehazeNet (publicado en IJCNN 2024) y este repositorio concreto es un espejo no oficial creado por el usuario dronefreak, que redistribuye los pesos originales sin modificarlos junto con una copia en safetensors, un config.json y una evaluacion independiente. Resuelve el problema de restaurar escenas fotografiadas con niebla atmosferica sintetica, devolviendo una imagen limpia a partir de una entrada con velo.

Se trata de una red de 12,42 millones de parametros, con arquitectura de cinco etapas tipo U-Net construida sobre el marco DehazeFormer, en la que cada bloque Transformer se sustituye por un bloque de estructura mixta. No es un modelo de lenguaje: es un modelo de vision image-to-image, sin ventana de contexto ni capacidad de generacion de texto. Su relevancia es practica para pipelines de vision por computador que necesiten preprocesar imagenes degradadas por niebla antes de tareas posteriores como deteccion, segmentacion o seguimiento.

El checkpoint esta entrenado exclusivamente con la niebla sintetica del conjunto RESIDE-beta outdoor (OTS) y evaluado sobre SOTS outdoor, con 36,50 dB de PSNR y 0,986 de SSIM, cifras que coinciden con las publicadas por los autores. La licencia MIT facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixDehazeNet-L, CNN de cinco etapas tipo U-Net con bloques de estructura mixta (convoluciones dilatadas en paralelo y atencion multiple en paralelo) |
| Parametros totales | 12.427.660 (12,42 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; acepta imagenes de cualquier tamano, con padding interno) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; al ser una CNN pequena, FP16/FP32 son las opciones naturales) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y checkpoint original PyTorch (MixDehazeNet-l.pth) |

## Arquitectura y entrenamiento

MixDehazeNet-L es una red convolucional de cinco etapas con estructura de U-Net que reutiliza el marco de DehazeFormer: mismo patch embedding, misma fusion selectiva de skip connections por kernel y misma cabeza de salida con la formulacion `K * I - B + I`. La diferencia clave es que todos los bloques Transformer se reemplazan por un bloque de estructura mixta. La primera mitad de cada bloque es un modulo paralelo multiescala de kernel grande: tres convoluciones depthwise dilatadas con campos receptivos de 7, 13 y 19 pixeles que se ejecutan en paralelo y se combinan mediante un MLP. La segunda mitad es un modulo de atencion paralela mejorado en el que la atencion por pixel simple, la atencion por canal y la atencion por pixel corren en paralelo en lugar de en serie, lo que segun los autores se adapta mejor a la niebla distribuida de forma irregular.

Las variantes S, B y L se diferencian solo en profundidad: 2-2-4-2-2, 4-4-8-4-4 y 8-8-16-8-8 bloques respectivamente. Este checkpoint se entreno sobre el conjunto OTS de RESIDE-beta, que aplica niebla sintetica sobre fotografias de exteriores; el checkpoint original conserva el estado del optimizador, el scheduler de learning rate y el scaler, con epoch 35 como mejor epoch. No se documenta en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de refinamiento adicionales. La evaluacion del espejo reproduce el test.py oficial: inferencia a resolucion completa en el rango [-1, 1], PSNR sobre la salida recortada y SSIM con pytorch-msssim sobre imagenes reducidas por media pooling con factor `round(min(H, W) / 256)`.

## Capacidades

- Eliminacion de niebla en imagenes individuales: dada una imagen con velo atmosferico sintetico, devuelve una version restaurada en RGB.
- Restauracion de imagen general dentro del dominio de entrenamiento (exteriores con niebla sintetica).
- Procesamiento a resolucion arbitraria: la red aplica padding interno, por lo que no requiere redimensionar la entrada.
- Inferencia determinista y ligera: 12,42 M de parametros, adecuada para ejecucion en CPU o GPU de gama baja.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades.
- No es un modelo generativo de texto ni de imagen: es un restaurador image-to-image supervisado.

## Casos de uso

- Preprocesado en pipelines de vision artificial: aplicar el modelo a fotogramas de camaras de trafico o vigilancia antes de un detector de objetos, de modo que la mejora de contraste y la reduccion del velo aumenten la tasa de deteccion en condiciones de baja visibilidad.
- Restauracion de fotografias de exterior para publicacion: limpiar imagenes de paisajes o arquitectura capturadas con niebla sintetica o condiciones similares, aprovechando la salida en rango completo y la fidelidad de color del modelo.
- Fotografia aerea y dron: procesar capturas de dron en las que la neblina reduce el contraste del terreno antes de tareas de mapeo, ortomosaicado o segmentacion de cultivos.
- Automocion y sistemas ADAS en simulacion: integrar el modelo en entornos sinteticos para generar pares con y sin niebla y aumentar la robustez de perceptores entrenados con datos aumentados.
- Investigacion en restauracion de imagen: usar el checkpoint como baseline reproducible para comparar nuevas arquitecturas de dehazing sobre SOTS outdoor, dado que las cifras medidas coinciden con las publicadas.
- Prototipado rapido en aplicaciones de edicion: incluir el modelo como paso de preprocesado en herramientas de retoque fotografico o en cadenas de mejora automatica de imagenes.
- Despliegue en dispositivos de borde: su tamano reducido (12,42 M de parametros, repo de 0,2 GB) permite ejecutarlo en GPUs de consumo o incluso en CPU para procesamiento por lotes de imagenes.

## Benchmarks y rendimiento

Resultados sobre SOTS outdoor (500 pares), segun la model card del espejo:

| Metrica | Valor reportado (README oficial, RESIDE-OUT) | Valor medido en este espejo |
|---|---|---|
| PSNR (dB) | 36,50 | 36,50 |
| SSIM | 0,986 | 0,986 |

Comparativa entre variantes de la familia MixDehazeNet, con datos medidos por el autor del espejo usando el codigo de evaluacion oficial:

| Repositorio | Variante | Entrenado en | Parametros | Test set | Medido (PSNR / SSIM) | Reportado |
|---|---|---|---|---|---|---|
| mixdehazenet-s-reside-its | MixDehazeNet-S | RESIDE-ITS | 3,16 M | SOTS indoor | 39,47 / 0,995 | 39,47 / 0,995 |
| mixdehazenet-b-reside-its | MixDehazeNet-B | RESIDE-ITS | 6,25 M | SOTS indoor | 40,90 / 0,996 | 40,90 / 0,996 |
| mixdehazenet-l-reside-its | MixDehazeNet-L | RESIDE-ITS | 12,42 M | SOTS indoor | 42,63 / 0,997 | 42,62 / 0,997 |
| mixdehazenet-l-reside-ots (este) | MixDehazeNet-L | RESIDE-OTS | 12,42 M | SOTS outdoor | 36,50 / 0,986 | 36,50 / 0,986 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una imagen de tamano moderado; en la practica, unas pocas centenas de MB para resoluciones tipicas, dado el reducido numero de parametros.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, A100 o H100 ejecutaran el modelo con holgura. Tambien es viable en CPU para procesamiento por lotes.
- Cabe en cualquier GPU de consumo actual e incluso en GPUs integradas o en dispositivos de borde, por su tamano de 12,42 M de parametros.
- Opciones de despliegue: PyTorch nativo (recomendado, cargando el codigo oficial de MixDehazeNet y los pesos safetensors), exportacion a ONNX o TensorRT para produccion, y ejecucion en CPU con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser una CNN pequena, la latencia sera del orden de milisegundos por imagen en GPU moderna, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | PSNR en SOTS outdoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MixDehazeNet-L (este) | 12,42 M | imagen de tamano arbitrario | 36,50 dB | MIT | Hugging Face (espejo) y GitHub oficial |
| MixDehazeNet-S (RESIDE-ITS) | 3,16 M | imagen de tamano arbitrario | no disponible (evaluado en SOTS indoor: 39,47 dB) | MIT | Hugging Face (espejo) |
| MixDehazeNet-B (RESIDE-ITS) | 6,25 M | imagen de tamano arbitrario | no disponible (evaluado en SOTS indoor: 40,90 dB) | MIT | Hugging Face (espejo) |
| DehazeFormer (familia base) | no disponible en la informacion | imagen de tamano arbitrario | no disponible en la informacion | no disponible en la informacion | GitHub oficial |

No se dispone de datos de benchmarks de otras familias (por ejemplo, FFA-Net, AECR-Net o GridDehazeNet) en la informacion proporcionada, por lo que la comparativa se limita a la propia familia MixDehazeNet.

## Limitaciones y advertencias

- Entrenado con niebla sintetica (RESIDE-OTS): los propios autores advierten que los modelos entrenados con niebla sintetica pueden no transferir bien a fotografias con niebla real.
- Riesgo de artefactos y alucinacion visual: al ser un modelo de restauracion, puede inventar texturas o colores en regiones muy degradadas; no hay garantia de fidelidad pixel a pixel fuera del dominio de entrenamiento.
- Dominio limitado: pensado para escenas de exterior; su comportamiento en interiores, imagenes nocturnas o niebla densa no documentada no esta garantizado.
- Sin capacidades de texto: no procesa lenguaje, por lo que no debe evaluarse con metricas de NLP ni usarse como modelo conversacional.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, el espejo es no oficial y los pesos proceden del repositorio original, por lo que conviene verificar la procedencia y el SHA-256 documentado en config.json.
- Dependencia de codigo externo: la model card indica que el codigo del modelo es un unico archivo que debe clonarse del repositorio oficial; el archivo `models/__init__.py` solo exporta la variante S, por lo que hay que importar explicitamente la variante L.
- Sin datos de sesgos: no se documentan sesgos demograficos ni geograficos, aunque al entrenarse sobre fotografias de exteriores puede tener un rendimiento desigual segun el tipo de escena.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un espejo reciente, sin validacion comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/mixdehazenet-l-reside-ots
- Paper (arXiv): https://arxiv.org/abs/2305.17654
- Codigo oficial: https://github.com/AmeryXiong/MixDehazeNet
- Espejo MixDehazeNet-S (RESIDE-ITS): https://huggingface.co/dronefreak/mixdehazenet-s-reside-its
- Espejo MixDehazeNet-B (RESIDE-ITS): https://huggingface.co/dronefreak/mixdehazenet-b-reside-its
- Espejo MixDehazeNet-L (RESIDE-ITS): https://huggingface.co/dronefreak/mixdehazenet-l-reside-its
- Libreria SSIM usada en la evaluacion: https://github.com/VainF/pytorch-msssim
