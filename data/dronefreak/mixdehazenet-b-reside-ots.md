# dronefreak/mixdehazenet-b-reside-ots

## Resumen

MixDehazeNet-B entrenado sobre RESIDE-OTS es un modelo convolucional para la eliminacion de niebla (dehazing) en imagenes individuales. Lo desarrollan los autores del paper MixDehazeNet (AmeryXiong et al., IJCNN 2024) y este repositorio concreto es un espejo no oficial publicado por el usuario dronefreak, que redistribuye los pesos originales sin modificarlos junto con una copia en safetensors, un config.json y una evaluacion independiente. Resuelve el problema de restaurar escenas fotografias aereas afectadas por niebla sintetica, devolviendo una imagen limpia a partir de una entrada con haze.

El modelo es una U-Net convolucional de cinco etapas de 6,25 millones de parametros, construida sobre el marco de DehazeFormer pero sustituyendo cada bloque Transformer por un bloque Mix Structure que combina convoluciones dilatadas de gran kernel con modulos de atencion en paralelo. Se entrena sobre el conjunto OTS de RESIDE-beta (niebla sintetica sobre fotografias de exterior) y se evalua sobre SOTS outdoor.

Es relevante para quien necesite un baseline ligero de restauracion de imagen: con solo 6,25M de parametros y licencia MIT, cabe en cualquier GPU consumer y sirve tanto para investigacion como para pipelines de preprocesado en vision por computador. La ficha se basa exclusivamente en la informacion del repositorio y del paper referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixDehazeNet-B (CNN U-Net de 5 etapas basada en DehazeFormer, con bloques Mix Structure) |
| Parametros totales | 6.254.308 (6,25M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32 en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y checkpoint original .pth (MixDehazeNet-b.pth) |
| Tamano del repositorio | 0,1 GB |
| Tarea | image-to-image (single image dehazing) |
| Entrada / salida | imagen RGB en rango [-1, 1], salida RGB en mismo rango |
| Resolucion de entrada | cualquier tamano (el modelo rellena internamente) |

## Arquitectura y entrenamiento

MixDehazeNet-B es una red convolucional con estructura U-Net de cinco etapas que hereda de DehazeFormer el patch embedding, la fusion de skips con selective kernel y la cabeza de salida con la formula `K * I - B + I`. La innovacion principal es el bloque Mix Structure, que sustituye al bloque Transformer original. Su primera mitad es un modulo paralelo multi-escala de gran kernel: tres convoluciones depthwise dilatadas con campos receptivos de 7, 13 y 19 pixeles que se ejecutan en paralelo y se mezclan mediante un MLP. Su segunda mitad es un modulo de atencion paralela mejorado, donde atencion de pixel simple, atencion de canal y atencion de pixel corren en paralelo en lugar de en serie, lo que los autores argumentan que se adapta mejor a la niebla distribuida de forma desigual. Las variantes S, B y L solo difieren en profundidad: 2-2-4-2-2, 4-4-8-4-4 y 8-8-16-8-8 bloques respectivamente.

El entrenamiento se realiza sobre el conjunto OTS de RESIDE-beta (Outdoor Training Set), que aplica niebla sintetica sobre fotografias de exterior. El checkpoint redistribuido corresponde a la epoca 33 de entrenamiento y conserva en el .pth original el estado del optimizador, el scheduler y el scaler. No se documentan en la informacion disponible el numero exacto de tokens o imagenes de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de restauracion de imagen). La evaluacion del espejo reproduce el `test.py` oficial: inferencia a resolucion completa, PSNR sobre la salida recortada y SSIM con pytorch-msssim sobre imagenes promediadas por `round(min(H, W) / 256)`.

## Capacidades

- Eliminacion de niebla en imagenes individuales (dehazing) de escenas de exterior con niebla sintetica.
- Restauracion de imagen image-to-image: entrada RGB con haze, salida RGB limpia.
- Procesamiento a cualquier resolucion de entrada (el modelo rellena internamente).
- Inferencia en CPU y GPU (pesos cargables con safetensors o torch.load).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision de alto nivel, audio ni otras capacidades especiales; es un modelo puramente de restauracion de imagen.

## Casos de uso

- Preprocesado en pipelines de vision por computador: limpiar imagenes aereas o de trafico con niebla antes de pasarlas a detectores de objetos o segmentadores, ya que el modelo restaura la imagen a resolucion completa y cabe en cualquier GPU.
- Vigilancia y monitorizacion con camaras exteriores: mejorar la visibilidad de fotogramas con niebla sintetica en sistemas de videovigilancia, con inferencia rapida gracias a sus 6,25M de parametros.
- Investigacion en restauracion de imagen: servir de baseline reproducible para comparar nuevas arquitecturas de dehazing, dado que el repositorio incluye evaluacion independiente y pesos bit-exactos.
- Fotografia computacional y postprocesado: limpiar fotografias de exterior afectadas por niebla densa en herramientas de edicion, siempre que la niebla se parezca a la sintetica de RESIDE.
- Conduccion autonoma y ADAS: preprocesar imagenes de camaras de vehiculo para mejorar la percepcion en condiciones de baja visibilidad, como etapa previa a la deteccion.
- Drones y teledeteccion: mejorar imagenes capturadas por drones en escenas con calima o niebla antes de tareas de mapeo o inspeccion.
- Docencia y prototipado: desplegar rapidamente un modelo de dehazing funcional en un portatil con GPU consumer, gracias a su tamano reducido y licencia MIT.

## Benchmarks y rendimiento

Resultados sobre SOTS outdoor (500 pares), segun la model card:

| Metrica | Reportado en README oficial (RESIDE-OUT) | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 35,67 | 35,67 |
| SSIM | 0,985 | 0,985 |

Comparativa entre variantes de la familia MixDehazeNet (medido por el autor del espejo con el codigo oficial):

| Repositorio | Variante | Entrenado en | Parametros | Test set | Medido | Reportado |
|---|---|---|---|---|---|---|
| mixdehazenet-s-reside-its | S | RESIDE-ITS | 3,16M | SOTS indoor | 39,47 / 0,995 | 39,47 / 0,995 |
| mixdehazenet-b-reside-its | B | RESIDE-ITS | 6,25M | SOTS indoor | 40,90 / 0,996 | 40,90 / 0,996 |
| mixdehazenet-l-reside-its | L | RESIDE-ITS | 12,42M | SOTS indoor | 42,63 / 0,997 | 42,62 / 0,997 |
| mixdehazenet-b-reside-ots (este) | B | RESIDE-OTS | 6,25M | SOTS outdoor | 35,67 / 0,985 | 35,67 / 0,985 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, comparativas con otros metodos de dehazing como FFA-Net, AECR-Net o DehazeFormer) mas alla de los datos de la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 6,25M de parametros en FP32 el modelo ocupa aproximadamente 25 MB de pesos, y la memoria dominante es la de las activaciones, que escala con la resolucion de la imagen. Para imagenes de hasta 1080p se estima un uso de VRAM de pocos cientos de MB a 1-2 GB.
- GPU recomendadas: cualquier GPU moderna; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo es tan pequeno que la latencia vendra dominada por el tamano de la imagen, no por la GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para imagenes de resolucion moderada.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision). El codigo del modelo es un unico fichero del repositorio oficial de GitHub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser una CNN de 6,25M de parametros, se espera una latencia de decenas de milisegundos por imagen en GPU consumer, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento (SOTS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MixDehazeNet-B (este) | 6,25M | Dehazing outdoor (OTS) | 35,67 dB PSNR / 0,985 SSIM (SOTS outdoor) | MIT | Hugging Face (espejo) y GitHub oficial |
| MixDehazeNet-B (ITS) | 6,25M | Dehazing indoor (ITS) | 40,90 dB PSNR / 0,996 SSIM (SOTS indoor) | MIT | Hugging Face (espejo) |
| MixDehazeNet-L (ITS) | 12,42M | Dehazing indoor (ITS) | 42,63 dB PSNR / 0,997 SSIM (SOTS indoor) | MIT | Hugging Face (espejo) |
| DehazeFormer | no disponible en la informacion | Dehazing | no disponible en la informacion | no disponible en la informacion | GitHub oficial |

No se dispone en la informacion proporcionada de datos de benchmarks de otros metodos de dehazing (FFA-Net, AECR-Net, etc.) para una comparativa cuantitativa completa; los unicos datos verificados son los de la propia familia MixDehazeNet.

## Limitaciones y advertencias

- Entrenado con niebla sintetica (RESIDE-OTS): los propios autores advierten de que los modelos entrenados con niebla sintetica pueden no transferir bien a fotografias reales con niebla.
- Riesgo de artefactos y alucinacion visual: al ser un modelo de restauracion, puede generar texturas o colores inexistentes en zonas muy degradadas; no hay garantia de fidelidad fotometrica fuera del dominio de entrenamiento.
- Limitacion de dominio: el rendimiento medido (35,67 dB PSNR) corresponde a SOTS outdoor, un test set sintetico; el rendimiento en escenas reales, nocturnas o con niebla no uniforme no esta documentado.
- Sin capacidades de lenguaje: no procesa texto, por lo que no sirve para tareas de NLP, tool calling ni agentes.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar la atribucion a los autores originales del paper y del repositorio oficial.
- Es un espejo no oficial: aunque los pesos son bit-exactos y la evaluacion reproduce los numeros publicados, la procedencia del checkpoint debe verificarse contra el repositorio oficial de GitHub.
- Sin datos de sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre fotografias de exterior de RESIDE puede tener un rendimiento desigual segun el tipo de escena, iluminacion o geografia.
- Requiere clonar el repositorio oficial para obtener el codigo del modelo, ya que el repositorio de Hugging Face solo contiene pesos, config y assets.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/mixdehazenet-b-reside-ots
- Paper (arXiv): https://arxiv.org/abs/2305.17654
- Codigo oficial en GitHub: https://github.com/AmeryXiong/MixDehazeNet
- Espejo MixDehazeNet-S (ITS): https://huggingface.co/dronefreak/mixdehazenet-s-reside-its
- Espejo MixDehazeNet-B (ITS): https://huggingface.co/dronefreak/mixdehazenet-b-reside-its
- Espejo MixDehazeNet-L (ITS): https://huggingface.co/dronefreak/mixdehazenet-l-reside-its
- Libreria pytorch-msssim (usada en la evaluacion): https://github.com/VainF/pytorch-msssim
