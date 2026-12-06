# dronefreak/mixdehazenet-l-reside-its

## Resumen

MixDehazeNet-L es una red neuronal convolucional para la eliminación de niebla en imágenes individuales (single image dehazing). Lo desarrollan los autores del paper MixDehazeNet (IJCNN 2024), y esta ficha corresponde a un espejo no oficial en Hugging Face (dronefreak) que replica los pesos oficiales sin modificarlos y anade una copia en safetensors, un config.json y una evaluacion independiente.

El modelo resuelve el problema de recuperar una imagen limpia a partir de una imagen con niebla o bruma, una tarea de restauracion de imagen con aplicaciones en vision por computador, conduccion autonoma, vigilancia y fotografia. Se trata de una arquitectura convolucional de tipo U-Net en cinco etapas, construida sobre el marco DehazeFormer, en la que cada bloque Transformer se sustituye por un bloque Mix Structure que combina convoluciones dilatadas de gran kernel y atencion en paralelo.

Con 12,42 millones de parametros y entrenado sobre el conjunto sintetico RESIDE-ITS (13.990 pares con y sin niebla de 1.399 escenas interiores), alcanza 42,63 dB de PSNR y 0,997 de SSIM en SOTS indoor, cifras que reproducen las publicadas por los autores. Es relevante por su tamano reducido, su licencia MIT y su buen rendimiento en la categoria, lo que lo hace desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixDehazeNet-L (CNN U-Net de 5 etapas basada en DehazeFormer, con bloques Mix Structure) |
| Parametros totales | 12.427.660 (12,42 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y PyTorch .pth original (MixDehazeNet-l.pth) |

## Arquitectura y entrenamiento

MixDehazeNet-L es una red convolucional con estructura de U-Net en cinco etapas que hereda de DehazeFormer el patch embedding, la fusion selectiva de skips (selective-kernel skip fusion) y la cabeza de salida con la formulacion `K * I - B + I`. La innovacion principal es la sustitucion de cada bloque Transformer por un bloque Mix Structure dividido en dos mitades. La primera es un modulo paralelo multiescala de gran kernel: tres convoluciones depthwise dilatadas con campos receptivos de 7, 13 y 19 pixeles que se ejecutan en paralelo y se mezclan mediante un MLP. La segunda es un modulo de atencion paralela mejorado en el que la atencion por pixel simple, la atencion por canal y la atencion por pixel se ejecutan en paralelo en lugar de en serie, lo que segun los autores se adapta mejor a la niebla distribuida de forma desigual.

Las variantes S, B y L se diferencian unicamente en la profundidad: 2-2-4-2-2, 4-4-8-4-4 y 8-8-16-8-8 bloques respectivamente. El modelo se entrena sobre ITS (RESIDE-Standard), con 13.990 pares de imagenes con y sin niebla procedentes de 1.399 escenas interiores sinteticas. El checkpoint original corresponde a la epoca 469 de entrenamiento y conserva el prefijo `module.` de DataParallel (eliminado en la copia safetensors). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refinamiento posteriores, algo esperable en un modelo de restauracion de imagen.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing) a resolucion completa, con padding interno para cualquier tamano de entrada.
- Restauracion de imagen a nivel de pixel en el rango [-1, 1], con salida posteriormente recortada (clamp) a dicho rango.
- Inferencia sobre imagenes RGB de cualquier dimension sin necesidad de redimensionar.
- Modelo puramente de imagen a imagen: no procesa texto, no soporta tool calling ni function calling.
- No dispone de modo de razonamiento, agentes, capacidades multilingues ni procesamiento de audio o video.
- Especializado en escenas interiores sinteticas (ITS); su transferencia a fotografia con niebla real no esta garantizada.

## Casos de uso

- Preprocesado en pipelines de vision por computador: aplicar el modelo antes de tareas de deteccion, segmentacion o reconocimiento para mejorar la visibilidad en escenas con bruma, aprovechando que acepta cualquier tamano de imagen.
- Vision para vehiculos y drones: limpiar fotogramas con niebla en tiempo de ejecucion; sus 12,42 M de parametros permiten inferencia en GPU de gama media y en algunos dispositivos embebidos.
- Vigilancia y videovigilancia: mejorar la calidad de imagenes de camaras en exteriores con condiciones de baja visibilidad antes del analisis automatico o del archivado.
- Fotografia y postproduccion: recuperar imagenes interiores con bruma o dispersion atmosferica como paso previo a ajustes manuales, con la ventaja de una licencia MIT que permite uso comercial.
- Restauracion de imagenes de satelite o aereas: reducir el efecto de la neblina atmosferica en capturas remotas antes de tareas de teledeteccion.
- Investigacion en restauracion de imagen: servir como linea base reproducible (pesos identicos a los oficiales y evaluacion independiente documentada) para comparar nuevos metodos de dehazing.
- Generacion de datos sinteticos: usar el modelo como referencia para evaluar la calidad de pares con y sin niebla en la construccion de nuevos conjuntos de entrenamiento.

## Benchmarks y rendimiento

Resultados en SOTS indoor (500 pares), segun la model card del espejo:

| Metrica | Reportado en el README oficial (RESIDE-IN) | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 42,62 | 42,63 |
| SSIM | 0,997 | 0,997 |

Comparativa entre las variantes de la familia MixDehazeNet (medido por el espejo con el codigo de evaluacion de los autores):

| Repositorio | Variante | Parametros | Test set | Medido (PSNR / SSIM) | Reportado |
|---|---|---|---|---|---|
| mixdehazenet-s-reside-its | MixDehazeNet-S | 3,16 M | SOTS indoor | 39,47 / 0,995 | 39,47 / 0,995 |
| mixdehazenet-b-reside-its | MixDehazeNet-B | 6,25 M | SOTS indoor | 40,90 / 0,996 | 40,90 / 0,996 |
| mixdehazenet-l-reside-its (este) | MixDehazeNet-L | 12,42 M | SOTS indoor | 42,63 / 0,997 | 42,62 / 0,997 |

No se han publicado en la informacion disponible resultados en otros conjuntos de test (por ejemplo, SOTS outdoor o datos reales) ni comparaciones con otros metodos de dehazing.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,42 M de parametros en FP32 los pesos ocupan aproximadamente 50 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin problemas. Tambien puede ejecutarse en CPU para imagenes de tamano moderado.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (unica opcion documentada); requiere clonar el repositorio oficial para obtener el codigo del modelo, ya que `models/__init__.py` solo exporta la variante S. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | PSNR SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MixDehazeNet-L (este) | 12,42 M | Dehazing | 42,63 dB | MIT | Hugging Face (espejo) y GitHub oficial |
| MixDehazeNet-B | 6,25 M | Dehazing | 40,90 dB | MIT | Hugging Face (espejo) y GitHub oficial |
| MixDehazeNet-S | 3,16 M | Dehazing | 39,47 dB | MIT | Hugging Face (espejo) y GitHub oficial |

No se dispone en la informacion proporcionada de datos de otros modelos de dehazing (por ejemplo, DehazeFormer, FFA-Net o AECR-Net) para una comparacion directa; por tanto, la comparativa se limita a las variantes de la propia familia.

## Limitaciones y advertencias

- Entrenado exclusivamente con niebla sintetica (RESIDE-ITS); los propios autores advierten que los modelos entrenados con niebla sintetica pueden no transferirse bien a fotografias reales con niebla.
- Sesgo de dominio: el entrenamiento se limita a escenas interiores; el rendimiento en exteriores o en condiciones atmosfericas distintas puede degradarse.
- Riesgo de artefactos: al ser un modelo de restauracion, puede introducir artefactos, sobrecorreccion de color o perdida de detalle en zonas sin niebla.
- No es un modelo generativo de texto ni multimodal; no debe emplearse para tareas fuera de la restauracion de imagen.
- La licencia MIT permite uso comercial, pero el espejo no esta respaldado oficialmente por los autores; conviene verificar la procedencia de los pesos (el config.json incluye el SHA-256 del archivo original).
- El codigo del modelo no esta incluido en el repositorio de Hugging Face; es necesario clonar el repositorio oficial de GitHub para la inferencia.
- Sin datos publicados sobre latencia, throughput ni comportamiento en resoluciones muy altas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/mixdehazenet-l-reside-its
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Paper: https://arxiv.org/abs/2305.17654
- Codigo oficial: https://github.com/AmeryXiong/MixDehazeNet
- Espejo MixDehazeNet-S: https://huggingface.co/dronefreak/mixdehazenet-s-reside-its
- Espejo MixDehazeNet-B: https://huggingface.co/dronefreak/mixdehazenet-b-reside-its
- Libreria de SSIM usada en la evaluacion: https://github.com/VainF/pytorch-msssim
