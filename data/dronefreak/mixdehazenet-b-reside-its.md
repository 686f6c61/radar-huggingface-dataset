# dronefreak/mixdehazenet-b-reside-its

## Resumen

MixDehazeNet-B es una red neuronal convolucional para la eliminacion de niebla en imagenes individuales (single image dehazing), desarrollada originalmente por los autores del paper "MixDehazeNet: Mix Structure Block for Image Dehazing Network" (IJCNN 2024). Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que redistribuye los pesos oficiales sin modificacion, anadiendo un `model.safetensors`, un `config.json`, una evaluacion independiente y ejemplos renderizados. El modelo resuelve el problema de recuperar una imagen limpia a partir de una entrada con niebla, una tarea clasica de restauracion de imagen con aplicaciones en vision por computador, conduccion autonoma y fotografia computacional.

La arquitectura es una U-Net convolucional de cinco etapas construida sobre el framework DehazeFormer, donde cada bloque Transformer se sustituye por un Mix Structure block que combina convoluciones dilatadas depthwise en paralelo (campos receptivos de 7, 13 y 19 pixeles) con un modulo de atencion paralela (pixel, canal y pixel). Con 6,25 millones de parametros y un tamano de repositorio de 0,1 GB, es un modelo muy ligero pensado para inferencia a resolucion completa. La variante B se diferencia de la S y la L unicamente en la profundidad de sus etapas (4-4-8-4-4 bloques).

El checkpoint esta entrenado sobre RESIDE-ITS (13.990 pares con y sin niebla de 1.399 escenas interiores) y alcanza 40,90 dB de PSNR y 0,996 de SSIM en SOTS indoor, cifras que el espejo ha reproducido de forma independiente con el codigo oficial. Es relevante para desarrolladores que necesitan un modelo de dehazing compacto, con licencia MIT y pesos verificables, que quepa en cualquier GPU consumer y pueda integrarse en pipelines de procesamiento de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixDehazeNet-B (CNN U-Net de 5 etapas sobre framework DehazeFormer) |
| Parametros totales | 6.254.308 (6,25 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch original (`MixDehazeNet-b.pth`) |

## Arquitectura y entrenamiento

MixDehazeNet-B es una red convolucional de tipo U-Net con cinco etapas que reutiliza el esqueleto de DehazeFormer: mismo patch embedding, misma fusion de skips con selective kernel y misma cabeza de salida `K * I - B + I`. La innovacion reside en el Mix Structure block, dividido en dos mitades. La primera es un modulo paralelo multi-escala de kernel grande: tres convoluciones depthwise dilatadas con campos receptivos de 7, 13 y 19 pixeles que se ejecutan en paralelo y se mezclan mediante un MLP. La segunda es un modulo de atencion paralela mejorado en el que la atencion de pixel simple, la atencion de canal y la atencion de pixel corren en paralelo en lugar de en serie, lo que segun los autores se adapta mejor a la distribucion no uniforme de la niebla en la imagen.

El entrenamiento se realizo sobre RESIDE-ITS, el conjunto indoor de RESIDE-Standard con 13.990 pares de imagenes con y sin niebla generadas a partir de 1.399 escenas interiores. El checkpoint redistribuido corresponde a la epoca 490 de entrenamiento y conserva en el `.pth` original el estado del optimizador, el scheduler y el scaler, con claves prefijadas `module.` por el uso de DataParallel. No se documentan en la informacion disponible detalles sobre el numero total de iteraciones, la composicion exacta del dataset mas alla de RESIDE-ITS, ni si hubo etapas de refinamiento posteriores. Las variantes S, B y L solo difieren en la profundidad de bloques (2-2-4-2-2, 4-4-8-4-4 y 8-8-16-8-8 respectivamente).

## Capacidades

- Eliminacion de niebla en imagenes individuales: recupera una imagen limpia a partir de una entrada con niebla, trabajando en el rango [-1, 1] y con padding interno para cualquier tamano de imagen.
- Restauracion de imagen a resolucion completa: el modelo procesa la imagen completa sin necesidad de redimensionar ni dividir en parches.
- Salida en color RGB: genera la imagen restaurada directamente en tres canales, lista para guardar como PNG o integrar en un pipeline.
- Inferencia determinista: no es un modelo generativo estocastico, por lo que la salida es reproducible para una misma entrada.
- Compatibilidad con el codigo oficial: los pesos cargan directamente en `MixDehazeNet_b()` del repositorio oficial tras eliminar el prefijo `module.`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: es exclusivamente un modelo de vision para una tarea de image-to-image.

## Casos de uso

- Preprocesado en pipelines de vision por computador: eliminar la niebla antes de ejecutar deteccion de objetos o segmentacion en escenas exteriores, donde la neblina degrada la precision de los modelos aguas abajo. Su bajo coste computacional (6,25 M de parametros) permite insertarlo como etapa previa sin cuello de botella.
- Fotografia computacional y edicion: procesar lotes de fotografias tomadas con niebla o bruma para recuperar contraste y color, con salida a resolucion completa y sin reescalado.
- Vigilancia y monitorizacion con camaras: limpiar fotogramas de camaras de trafico o seguridad en condiciones de baja visibilidad antes de pasarlos a un sistema de analisis.
- Vehiculos autonomos y ADAS: como modulo de preprocesado en tiempo real para mejorar la percepcion en condiciones meteorologicas adversas, aprovechando que el modelo es lo bastante ligero para ejecutarse en GPU de borde.
- Drones y teledeteccion: mejorar imagenes aereas con niebla atmosferica antes de tareas de mapeo, agricultura de precision o inspeccion de infraestructuras.
- Investigacion en restauracion de imagen: servir como baseline reproducible con licencia MIT y pesos verificados para comparar nuevas arquitecturas de dehazing sobre RESIDE-ITS y SOTS indoor.
- Generacion de datasets sinteticos: usar la salida del modelo para crear pares con/sin niebla en dominios propios y aumentar datos de entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados sobre SOTS indoor (500 pares), segun la model card del espejo:

| Metrica | Reportado en README oficial | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 40,90 | 40,90 |
| SSIM | 0,996 | 0,996 |

Comparativa entre variantes de la familia, medida con el codigo de evaluacion de los autores:

| Repositorio | Variante | Entrenado en | Parametros | Test set | Medido | Reportado |
|---|---|---|---|---|---|---|
| mixdehazenet-s-reside-its | MixDehazeNet-S | RESIDE-ITS | 3,16 M | SOTS indoor | 39,47 / 0,995 | 39,47 / 0,995 |
| mixdehazenet-b-reside-its | MixDehazeNet-B | RESIDE-ITS | 6,25 M | SOTS indoor | 40,90 / 0,996 | 40,90 / 0,996 |
| mixdehazenet-l-reside-its | MixDehazeNet-L | RESIDE-ITS | 12,42 M | SOTS indoor | 42,63 / 0,997 | 42,62 / 0,997 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, sobre conjuntos de niebla real como NH-HAZE u O-HAZE) ni comparaciones con otros modelos de dehazing.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 6,25 M de parametros en FP32, los pesos ocupan aproximadamente 25 MB; el consumo real dependera de la resolucion de la imagen de entrada y de las activaciones intermedias, pero en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para imagenes de resolucion moderada; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Tambien es viable en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en GPUs integradas para imagenes de baja resolucion.
- Opciones de despliegue: al ser un modelo PyTorch con codigo de un solo archivo, se despliega cargando el `state_dict` con `safetensors.torch.load_file` y ejecutando el forward en modo `eval()`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje. Se puede exportar a TorchScript o ONNX para servir con ONNX Runtime o Triton si se necesita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el reducido numero de parametros, la latencia por imagen deberia ser de pocos milisegundos en GPU moderna, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | PSNR SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MixDehazeNet-B (este) | 6,25 M | Dehazing de imagen individual | 40,90 dB | MIT | Hugging Face (espejo) y GitHub oficial |
| MixDehazeNet-S | 3,16 M | Dehazing de imagen individual | 39,47 dB | MIT | Hugging Face (espejo) y GitHub oficial |
| MixDehazeNet-L | 12,42 M | Dehazing de imagen individual | 42,63 dB | MIT | Hugging Face (espejo) y GitHub oficial |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de dehazing (por ejemplo, DehazeFormer, FFA-Net o AECR-Net), por lo que la comparativa se limita a las variantes de la propia familia.

## Limitaciones y advertencias

- Generalizacion a niebla real: los autores advierten que los modelos entrenados con niebla sintetica pueden no transferir bien a fotografias con niebla real. RESIDE-ITS es un dataset sintetico, por lo que el rendimiento en escenas reales puede degradarse.
- Dominio de entrenamiento limitado a interiores: el checkpoint esta entrenado solo con escenas indoor de RESIDE-ITS; su comportamiento en escenas exteriores o con otros tipos de particulas atmosfericas no esta validado en la informacion disponible.
- Riesgo de artefactos: como todo modelo de restauracion, puede introducir artefactos, sobrecorreccion de color o perdida de detalle fino en regiones con niebla densa.
- Sin datos sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo de imagen entrenado en un dataset concreto, puede heredar sesgos de composicion y color del mismo.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion siempre que se conserve el aviso de copyright y la licencia. Conviene verificar la procedencia de los pesos originales en el repositorio oficial.
- Es un espejo no oficial: aunque los pesos son identicos y se ha verificado el SHA-256 del archivo original, no es un repositorio mantenido por los autores del paper.
- Sin soporte de cuantizacion documentado: no se ofrecen variantes GGUF, ONNX ni int8 en la informacion disponible, por lo que el despliegue se limita a PyTorch en precision original salvo conversion manual.
- Importacion: el `models/__init__.py` del repositorio oficial solo exporta `MixDehazeNet_s`, por lo que hay que importar `MixDehazeNet_b` directamente desde `models.MixDehazeNet`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/mixdehazenet-b-reside-its
- Dataset RESIDE-ITS en Hugging Face: https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Paper MixDehazeNet (arXiv): https://arxiv.org/abs/2305.17654
- Codigo oficial en GitHub: https://github.com/AmeryXiong/MixDehazeNet
- Espejo MixDehazeNet-S: https://huggingface.co/dronefreak/mixdehazenet-s-reside-its
- Espejo MixDehazeNet-L: https://huggingface.co/dronefreak/mixdehazenet-l-reside-its
- Libreria pytorch-msssim usada en la evaluacion: https://github.com/VainF/pytorch-msssim
