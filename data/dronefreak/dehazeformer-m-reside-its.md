# dronefreak/dehazeformer-m-reside-its

## Resumen

DehazeFormer-M es un modelo de vision transformer disenado especificamente para la eliminacion de niebla en imagenes individuales (single image dehazing). Lo desarrollan Yuda Song, Zhuqing He, Hui Qian y Xin Du, y se publico en IEEE Transactions on Image Processing en 2023. Este repositorio concreto, `dronefreak/dehazeformer-m-reside-its`, es un espejo no oficial creado por la comunidad que replica de forma bit-exacta los pesos originales del checkpoint DehazeFormer-M entrenado sobre el subconjunto ITS de RESIDE, anadiendo un fichero `model.safetensors`, un `config.json` y una evaluacion independiente.

El modelo resuelve el problema de restaurar escenas capturadas bajo condiciones de niebla o bruma, una tarea relevante en conduccion autonoma, vigilancia aerea, imagen satelital y fotografia computacional. Con solo 4,64 millones de parametros, DehazeFormer-M ofrece un equilibrio entre calidad de restauracion y coste computacional, lo que lo hace apto para despliegue en dispositivos con recursos limitados. Su tamano reducido contrasta con el de los grandes modelos generativos, lo que lo convierte en una pieza especializada dentro de un pipeline de vision.

La relevancia actual del repositorio radica en que facilita el uso del modelo con el ecosistema moderno de Hugging Face: pesos en safetensors, carga directa sin prefijos de DataParallel y una evaluacion reproducible que confirma los numeros del paper original (38,46 dB de PSNR y 0,994 de SSIM en SOTS indoor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer, variante M (Swin-style U-shaped Transformer con RescaleNorm) |
| Parametros totales | 4.783.408 (4,64 M segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible oficialmente; al ser un modelo pequeno admite FP16, FP32 e INT8 mediante herramientas genericas |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors y PyTorch `.pth` original |
| Entrada / salida | imagen RGB en rango [-1, 1], misma resolucion que la entrada |
| Tarea | image-to-image (dehazing) |
| Dataset de entrenamiento | RESIDE-ITS (13.990 pares de 1.399 escenas interiores) |
| Epocas de entrenamiento | 300 |

## Arquitectura y entrenamiento

DehazeFormer es un transformer con forma de U al estilo Swin, adaptado especificamente al dehazing. Introduce varias modificaciones sobre el transformer de vision estandar: sustituye LayerNorm por RescaleNorm (RLN en el codigo), emplea ReLU en lugar de GELU, anade una convolucion en paralelo a la atencion por ventanas y fusiona las conexiones skip mediante selective-kernel (SK) fusion. La red predice un mapa por pixel de `K` y `B` y genera la salida como `K * I - B + I`, una forma aprendida del modelo de dispersion atmosferica clasico. Esta formulacion permite que el modelo razone de forma implicita sobre la transmision y la luz atmosferica en lugar de aprender una transformacion puramente cromatica.

El entrenamiento se realizo sobre el subconjunto ITS de RESIDE (Indoor Training Set), compuesto por 13.990 pares niebla/imagen limpia generados a partir de 1.399 escenas interiores, durante 300 epocas. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de restauracion de imagen. La innovacion tecnica principal reside en la combinacion de atencion por ventanas con convoluciones paralelas y en el diseno de RescaleNorm, que estabiliza el entrenamiento de transformers en tareas de regresion densa por pixel.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing) en escenas interiores.
- Restauracion de contraste, color y detalle en fotografias afectadas por dispersion atmosferica.
- Procesamiento de imagenes de cualquier resolucion: la red aplica padding interno para adaptarse a tamanos arbitrarios.
- Inferencia determinista y ligera: 4,64 M de parametros permiten ejecucion en CPU y GPU de gama baja.
- Integracion sencilla en pipelines de vision por computador como paso de preprocesado.
- No soporta tool calling, agentes, razonamiento multi-step, texto, audio ni vision general; es un modelo puramente image-to-image.

## Casos de uso

- Preprocesado en conduccion autonoma: aplicar dehazing antes de la deteccion de objetos o segmentacion semantica para mejorar la robustez de los sistemas de percepcion en condiciones de baja visibilidad. El modelo es lo bastante ligero (4,64 M de parametros) para ejecutarse en tiempo real en hardware embebido.
- Vigilancia con drones: limpiar imagenes aereas capturadas con bruma o calima antes de tareas de seguimiento, conteo o reconocimiento. La capacidad de procesar cualquier resolucion sin recortes facilita su uso con camaras de distintos sensores.
- Restauracion fotografica automatizada: integrar el modelo en un servicio de postprocesado que detecte imagenes con niebla y las restaure antes de almacenarlas o mostrarlas al usuario.
- Imagen satelital: reducir la atenuacion atmosferica en capturas de sensores remotos antes de analisis de cobertura del suelo o deteccion de cambios, aunque conviene validar la transferencia al dominio aereo.
- Robotica movil en interiores: mejorar la visibilidad de camaras de robots que operan en entornos con humo o vapor, usando el checkpoint ITS como base por su entrenamiento en escenas interiores.
- Investigacion en restauracion de imagen: servir como baseline reproducible (PSNR 38,46 / SSIM 0,994 en SOTS indoor) para comparar nuevos metodos de dehazing o para estudiar la transferencia de modelos entrenados con niebla sintetica a fotografias reales.
- Prototipado rapido en Hugging Face: cargar el modelo con `safetensors` y el codigo oficial en un par de lineas, sin necesidad de gestionar checkpoints con prefijos de DataParallel.

## Benchmarks y rendimiento

Resultados en SOTS indoor (500 pares), segun la model card:

| Metrica | Paper (Tabla IV) | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 38,46 | 38,46 |
| SSIM | 0,994 | 0,994 |

Comparativa entre variantes de DehazeFormer sobre RESIDE-ITS (SOTS indoor), segun la model card:

| Variante | Parametros | PSNR / SSIM |
|---|---|---|
| DehazeFormer-T | 0,69 M | 35,15 / 0,989 |
| DehazeFormer-S | 1,28 M | 36,79 / 0,992 |
| DehazeFormer-B | 2,52 M | 37,84 / 0,994 |
| DehazeFormer-M (este repo) | 4,64 M | 38,46 / 0,994 |
| DehazeFormer-W | 9,69 M | 39,19 / 0,995 |
| DehazeFormer-L | 25,45 M | 40,05 / 0,996 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, en conjuntos de prueba de exterior como SOTS outdoor o RS-Haze) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para imagenes de hasta 1024x1024; en FP16 se reduce aproximadamente a la mitad. El modelo pesa unos 19 MB en FP32.
- GPU recomendadas: cualquier GPU moderna es suficiente; se puede usar desde una GTX 1650 o una RTX 3050 hasta A100 o H100, aunque estas ultimas estan sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer actual e incluso en CPU: la inferencia en CPU es viable para imagenes de resolucion moderada.
- Opciones de despliegue: el codigo oficial es un unico fichero sin dependencias de framework (solo PyTorch), por lo que se puede integrar directamente. No hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. Se puede exportar a TorchScript u ONNX para servir con TensorRT o ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | PSNR SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DehazeFormer-M (este repo) | 4,64 M | imagen de cualquier resolucion | 38,46 | MIT | Hugging Face (espejo) y GitHub oficial |
| DehazeFormer-L | 25,45 M | imagen de cualquier resolucion | 40,05 | MIT | Hugging Face (espejo) y GitHub oficial |
| DehazeFormer-T | 0,69 M | imagen de cualquier resolucion | 35,15 | MIT | Hugging Face (espejo) y GitHub oficial |
| Modelos CNN clasicos de dehazing (p. ej. FFA-Net, AECR-Net) | no disponible en la informacion | imagen | no disponible en la informacion | variable | variable |

La informacion proporcionada no incluye datos de otros modelos de dehazing fuera de la familia DehazeFormer, por lo que la comparativa con alternativas de terceros queda como no disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con niebla sintetica de interiores (RESIDE-ITS); los propios autores advierten que puede no transferir bien a fotografias reales con niebla.
- El dominio de entrenamiento son escenas interiores; el rendimiento en exteriores, nocturnas o con niebla densa no esta validado en la informacion disponible.
- Riesgo de artefactos o alucinacion de texturas en zonas muy degradadas, comun en modelos de restauracion entrenados con pares sinteticos.
- No es un modelo de proposito general: no genera texto, no responde a instrucciones y no soporta tool calling.
- La licencia MIT permite uso comercial, pero el espejo es no oficial; para produccion conviene verificar la procedencia de los pesos contra el repositorio original de GitHub.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un espejo reciente y sin validacion comunitaria amplia.
- No se documentan sesgos demograficos ni eticos, aunque al ser un modelo de imagen puede heredar sesgos de los datos de RESIDE (escenas interiores mayoritariamente de un tipo concreto).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/dehazeformer-m-reside-its
- Codigo oficial: https://github.com/IDKiro/DehazeFormer
- Paper: https://doi.org/10.1109/TIP.2023.3256763 (Vision Transformers for Single Image Dehazing, IEEE TIP 2023)
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Espejo DehazeFormer-T: https://huggingface.co/dronefreak/dehazeformer-t-reside-its
- Espejo DehazeFormer-S: https://huggingface.co/dronefreak/dehazeformer-s-reside-its
- Espejo DehazeFormer-B: https://huggingface.co/dronefreak/dehazeformer-b-reside-its
- Espejo DehazeFormer-W: https://huggingface.co/dronefreak/dehazeformer-w-reside-its
- Espejo DehazeFormer-L: https://huggingface.co/dronefreak/dehazeformer-l-reside-its
