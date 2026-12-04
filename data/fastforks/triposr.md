# fastforks/triposr

## Resumen

TripoSR es un modelo de reconstruccion 3D a partir de imagen (image-to-3D) desarrollado originalmente por Stability AI y Tripo AI (Tochilkin et al., 2024). Dada una unica fotografia de un objeto sobre fondo plano, genera una malla triangular con color en menos de un segundo en hardware consumer. El modelo combina un codificador de imagen DINO ViT-B/16 con un transformer de 16 bloques que predice un NeRF de triplano de dimensiones 3 x 40 x 64 x 64; la malla se extrae mediante marching cubes sobre la densidad y se colorea por vertice.

Este repositorio concreto, `fastforks/triposr`, no aloja pesos: es una model card de integracion del modelo original dentro del ecosistema fastforks. La libreria descarga los pesos de los autores desde `stabilityai/TripoSR` y los verifica contra hashes SHA-256 registrados. Ofrece dos backends de inferencia (portable y kernels CUDA) con mejoras de velocidad significativas respecto al codigo original.

Es relevante porque demuestra como empaquetar un modelo de reconstruccion 3D para su uso reproducible, con verificacion de integridad de pesos, mediciones de latencia y memoria detalladas, y kernels CUDA optimizados que reducen el tiempo de inferencia de 1628 ms a 112 ms en una RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINO ViT-B/16 (codificador de imagen) + transformer de 16 bloques que predice NeRF de triplano (3 x 40 x 64 x 64) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 (original), fp16 (por defecto en portable y kernels), TensorRT fp16 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | checkpoint `.ckpt` (model.ckpt); exportacion a ONNX y TensorRT |
| Tamano de entrada | cualquier H x W >= 1, redimensionado o con padding interno; probado hasta 3000x4000 |
| Salidas | malla (`mesh`) y triplano (`triplane`) |
| Backends | `portable`, `kernels` (CUDA) |

## Arquitectura y entrenamiento

TripoSR sigue un diseno feed-forward de una sola pasada. Un codificador de imagen DINO ViT-B/16 extrae caracteristicas de la vista de entrada; un transformer de 16 bloques las transforma en un triplano NeRF de resolucion 3 x 40 x 64 x 64. La superficie de la malla se obtiene aplicando marching cubes sobre el campo de densidad del NeRF, con color asignado por vertice. El codificador se inicializa desde DINO ViT-B/16 preentrenado.

El entrenamiento utiliza Objaverse (Deitke et al., 2023), un conjunto de aproximadamente 800.000 objetos 3D de Sketchfab, renderizados con iluminacion variada segun el informe original (arXiv 2403.02151). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de reconstruccion geometrica.

La innovacion tecnica del paquete fastforks reside en la optimizacion de inferencia: el backend `kernels` fusiona el MLP decodificador del NeRF (cuello de botella en GEMMs limitados por memoria) en un unico kernel de tensor cores, reduciendo el tiempo de 372 ms a 114 ms a resolucion 256 en una RTX 5060 Ti. Ademas, se verifica la paridad numerica con el codigo original: en CPU float32 la diferencia maxima absoluta es <= 0.05; en GPU float16 la diferencia media es <= 1 % y el p99 <= 5 % respecto a la mediana del valor de referencia.

## Capacidades

- Reconstruccion 3D a partir de una unica imagen de un objeto: genera malla triangular coloreada por vertice.
- Prediccion de un triplano NeRF intermedio (salida `triplane`), util para renderizado volumetrico o extraccion de mallas a distinta resolucion.
- Procesamiento de imagenes de entrada de cualquier resolucion (H x W >= 1), con redimensionado o padding interno.
- Aceleracion por backend CUDA (`kernels`) con fusion del MLP del decodificador NeRF.
- Exportacion a ONNX y TensorRT para despliegue optimizado.
- Compatibilidad con `torch.compile` (279 ms frente a 358 ms en portable a 512x512).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual-geometrico.
- No realiza eliminacion de fondo: requiere imagen RGBA o alpha de matting como entrada.

## Casos de uso

- Prototipado rapido de assets 3D para videojuegos: a partir de una foto de un objeto se obtiene una malla coloreada en menos de un segundo, adecuada para blockouts y maquetas antes del modelado final.
- Catalogacion y digitalizacion de productos: generar representaciones 3D de articulos a partir de fotografias de catalogo para vistas interactivas en comercio electronico, dado que el modelo asume un objeto centrado sobre fondo plano.
- Generacion de mallas para impresion 3D: obtener geometria de referencia de un objeto fisico fotografiado, teniendo en cuenta que la malla esta en un marco normalizado (cubo de semilado 0.87) y a escala desconocida.
- Investigacion en vision 3D: usar la salida `triplane` como representacion volumetrica intermedia para experimentos de NeRF, extraccion de mallas a distintas resoluciones o comparativas de metodos feed-forward.
- Pipelines de aumento de datos sinteticos: generar variantes 3D de objetos para entrenar otros modelos de vision, aprovechando la latencia sub-segundo con el backend `kernels`.
- Despliegue en hardware consumer: integrar en estaciones de trabajo con GPU de gama media (probado en RTX 5060 Ti 16 GB) para herramientas de autoria 3D de escritorio, con un pico de memoria de aproximadamente 1 GiB en el backend `kernels`.
- Servicios de captura 3D en movil o web: al requerir una sola vista y ser rapido, puede ejecutarse en backend con GPU para generar mallas bajo demanda a partir de fotos de usuario.

## Benchmarks y rendimiento

Rendimiento medido en RTX 5060 Ti 16 GB (sm_120), segun la model card:

| Escenario | Original (fp16) | Portable | Kernels | TensorRT (fp16) |
|---|---|---|---|---|
| Inferencia 512x512 (ejemplo silla) | 1628 ms | 358 ms | 112 ms | 43.1 ms |
| Pico de memoria 512x512 (MiB asignada / reservada) | 2557 / 3230 | 1656 / 1906 | 1025 / 1046 | 1810 / 1834 (motor + torch) |
| Carga del modelo (s) | 11.06 | 2.79 | 1.09 | no disponible |
| Primera llamada (s) | 3.25 | 1.05 | 0.46 | no disponible |

Preparacion y compilacion:

| Metrica | Portable | Compile | Kernels | TensorRT |
|---|---|---|---|---|
| Tiempo de inferencia 512x512 | 358 ms | 279 ms | 112 ms | 43.1 ms |
| Compilacion en frio | no aplica | 46.9 s | no aplica | no disponible |
| Construccion ONNX + motor | no aplica | no aplica | no aplica | 74.5 s |

Paridad con el codigo original: CPU float32 con diferencia maxima absoluta <= 0.05; GPU float16 con diferencia media <= 1 % y p99 <= 5 %.

No se han publicado resultados de benchmarks estandar (PSNR, Chamfer distance, IoU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GiB con backend `kernels` a 512x512; aproximadamente 1,6 GiB con portable; hasta 1,8 GiB de pico asignado con entrada 3000x4000 en fp16.
- GPU recomendadas: cualquier GPU CUDA con soporte para tensor cores para el backend `kernels`; probado en RTX 5060 Ti 16 GB. Para TensorRT, GPU NVIDIA compatible con la version de TensorRT empleada.
- Cabe en GPU consumer: si, con margen amplio (menos de 2 GiB en los escenarios probados).
- Opciones de despliegue: libreria fastforks (backends `portable` y `kernels`), exportacion a ONNX, TensorRT, `torch.compile`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision 3D).
- Latencia: 112 ms con `kernels` a 512x512; 43,1 ms con TensorRT fp16; 358 ms en portable; 1628 ms en el codigo original.
- Throughput: no disponible de forma explicita; la latencia sub-segundo permite procesamiento interactivo por peticion.
- Apple MLX: el backend portable ejecuta marching cubes en PyTorch sobre CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| TripoSR (fastforks) | no disponible | Feed-forward imagen-a-malla con NeRF de triplano | MIT | Pesos en stabilityai/TripoSR; integracion en fastforks |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos alternativos de reconstruccion 3D feed-forward (por ejemplo, variantes de imagen-a-3D de otros autores) que permitan una comparativa rigurosa de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Una sola vista y un solo objeto por llamada: la entrada debe mostrar un objeto centrado sobre fondo plano; escenas con clutter o multiples objetos producen formas deficientes.
- No devuelve mapas de profundidad ni camaras.
- La malla se genera en el marco normalizado de TripoSR (cubo de semilado 0.87) y a escala desconocida; no esta alineada con ninguna camara.
- No incluye eliminacion de fondo: es necesario pasar una imagen RGBA o un alpha de matting (el codigo original usa rembg).
- Riesgo de alucinacion geometrica: al inferir la tridimensionalidad desde una unica vista, las partes no visibles del objeto se completan de forma plausible pero no verificada.
- La resolucion del triplano (64 x 64) limita el detalle fino de la malla; aumentar la resolucion de marching cubes incrementa el coste de forma aproximadamente cuadratica (resolucion 512 cuesta unas 6 veces mas que 256 en portable).
- En portable, el tiempo se concentra en el MLP decodificador del NeRF sobre la rejilla resolucion^3 (GEMMs limitados por memoria); el backend `kernels` requiere CUDA y no esta disponible en CPU ni en Apple MLX.
- Licencia MIT permite uso comercial, pero la model card original indica que es un paquete de uso de investigacion y recomienda revisar las cadenas de licencia antes de otros usos.
- Los datos de entrenamiento provienen de Objaverse (objetos de Sketchfab), lo que puede introducir sesgos en la distribucion de categorias, estilos y materiales hacia lo representado en esa fuente.
- La paridad numerica esta garantizada solo en los escenarios documentados (CPU float32 y GPU float16); otras precisiones o backends no estan verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/triposr
- Pesos originales: https://huggingface.co/stabilityai/TripoSR
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original TripoSR: https://github.com/VAST-AI-Research/TripoSR (commit 107cefdc244c)
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Configuracion de la model card (hashes): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/triposr/card.toml
- Licencia original: https://github.com/VAST-AI-Research/TripoSR/blob/107cefdc244c39106fa830359024f6a2f1c78871/LICENSE
- Informe tecnico: arXiv 2403.02151 (Tochilkin et al., 2024)
- Dataset Objaverse: Deitke et al., 2023
