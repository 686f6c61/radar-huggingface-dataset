# fastforks/parseq

## Resumen

PARSeq es un modelo de reconocimiento de texto en escena (scene text recognition) presentado por Darwin Bautista y Rowel Atienza en ECCV 2022. El repositorio `fastforks/parseq` es una ficha de integracion mantenida por el proyecto fastforks que no aloja pesos propios: descarga los checkpoints originales de los autores y los verifica mediante SHA-256. El modelo resuelve la lectura de una unica linea de texto a partir de un recorte de imagen, tipicamente una palabra o una linea corta, y esta pensado para combinarse con un detector de texto para procesar paginas completas.

Arquitectura: un encoder ViT sobre el recorte normalizado a 32 x 128 pixeles y un decoder Transformer de una sola capa con dos flujos, entrenado con modelado autorregresivo de secuencias permutadas (permuted autoregressive sequence modelling). El vocabulario cubre 94 caracteres (letras latinas, digitos y puntuacion ASCII, sin espacio). Se ofrecen dos variantes: `parseq` y `parseq-tiny`.

Su relevancia actual reside en que es un reconocedor ligero y rapido, con latencias de milisegundos en GPU consumer, que puede integrarse en pipelines OCR junto a detectores como `ppocrv5-mobile`. El proyecto fastforks aporta backends `portable` y `kernels` con aceleracion significativa respecto al codigo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT encoder (32 x 128) + decoder Transformer de una capa con dos flujos, permuted autoregressive sequence modelling |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (una linea por imagen; vocabulario de 94 caracteres) |
| Tipos de cuantizacion | fp32, fp16; TensorRT fp16; no se documentan GGUF ni INT8 |
| Idiomas soportados | caracteres latinos, digitos y puntuacion ASCII (sin espacio) |
| Licencia | codigo Apache-2.0; pesos sin licencia separada declarada por los autores (uso comercial asumido, verificar) |
| Formato de pesos | `.pt` (PyTorch); exportacion a ONNX y TensorRT documentada |

## Arquitectura y entrenamiento

El modelo sigue el diseno de PARSeq: un encoder Vision Transformer que procesa el recorte de palabra normalizado a 32 x 128 pixeles, seguido de un decoder Transformer de una sola capa con dos flujos que aplica decodificacion autorregresiva con permutaciones de la secuencia objetivo. En inferencia se usa decodificacion greedy autorregresiva mas una pasada de refinamiento, tal como en el `read.py` original. El modelo es exclusivamente un reconocedor: toda la imagen de entrada se interpreta como una sola linea (un unico cuadrilatero), por lo que para paginas completas debe emparejarse con un detector.

Respecto a los datos de entrenamiento, la model card indica que no se especifica que datos usaron los checkpoints liberados; el paper emplea para sus mejores modelos la union de datos reales (COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR, OpenVINO). No se documentan fases de RLHF ni DPO, al tratarse de una tarea de reconocimiento supervisado.

## Capacidades

- Reconocimiento de texto en escena sobre un recorte de palabra o linea corta (32 x 128, cualquier H x W >= 32 multiple de 32).
- Salida de cuadrilateros `[N, 4, 2]`, textos y puntuaciones de confianza `[N]` en orden de lectura cuando se combina con detector.
- Vocabulario de 94 caracteres: letras latinas, digitos y puntuacion ASCII; no incluye espacio.
- Decodificacion greedy autorregresiva con una pasada de refinamiento.
- Backends `portable` y `kernels`, con soporte de fp16 y exportacion a ONNX y TensorRT.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- No dispone de modo thinking, vision general, audio ni capacidades multilingues mas alla del alfabeto latino.

## Casos de uso

- Digitalizacion de documentos escaneados: combinado con un detector como `ppocrv5-mobile`, el reconocedor lee cada linea recortada y devuelve texto y confianza para reconstruir el contenido de facturas o formularios.
- Lectura de matricula o rotulos en imagenes: el modelo reconoce lineas cortas de caracteres alfanumericos con alta exactitud en recortes limpios, adecuado para tareas de verificacion puntual.
- Extraccion de texto de capturas de pantalla o interfaces: al procesar recortes de linea, permite extraer etiquetas y valores de UI en pipelines automatizados.
- Preprocesado para busqueda documental: genera transcripciones de lineas para indexar y buscar en archivos PDF o imagenes, con latencias de pocos milisegundos por recorte.
- Moderacion y clasificacion de contenido visual: la salida de texto y confianza permite filtrar imagenes con texto no deseado en flujos de revision.
- Procesamiento por lotes en GPU consumer: con 3,66 ms por recorte en el backend `kernels` sobre RTX 5060 Ti, es viable procesar miles de lineas en minutos para tareas de anotacion o enriquecimiento de datasets.
- Integracion en pipelines de OCR embebidos: el bajo consumo de memoria (79 MiB pico en `parseq` con backend portable) permite desplegarlo junto a otros modelos en la misma GPU.

## Benchmarks y rendimiento

Exactitud sobre los 3.000 recortes de test oficiales de IIIT5K, sin lexico (exactitud de palabra / similitud de edicion normalizada, %):

| Variante | Original fp32 | Portable | Portable fp32 | Kernels | TensorRT |
|---|---|---|---|---|---|
| `parseq` | 98,37 / 99,62 | 98,37 / 99,62 | 98,37 / 99,62 | 98,37 / 99,62 | no disponible |
| `parseq-tiny` | 97,67 / 99,45 | no disponible | 97,67 / 99,45 | no disponible | no disponible |

Rendimiento y memoria (entrada 32 x 128, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|
| `parseq` | 15,9 | 3,68 | 3,66 | 4,4x | 79 / 92 |
| `parseq-tiny` | 14,6 | 2,17 | 2,19 | 6,6x | 44 / 46 |

Arranque y primera llamada (32 x 128): carga de 0,53 s (original), 1,44 s (portable) y 0,91 s (kernels) para `parseq`; primera llamada de 1,04 s (original), 0,26 s (portable) y 0,20 s (kernels). Con TensorRT fp16, `parseq` alcanza 1,67 ms por recorte, con un coste de preparacion de 114 s para construir el engine. Entrada probada hasta 3000 x 4000 con 0,3 GiB de memoria pico reservada en ambas variantes.

## Requisitos de hardware

- VRAM estimada: 79 MiB pico asignados para `parseq` y 44 MiB para `parseq-tiny` en fp16 con backend portable; con TensorRT, 148 MiB (engine + torch) para `parseq`.
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GB libre; probado en RTX 5060 Ti 16 GB (sm_120).
- Cabe holgadamente en GPU consumer, incluidas gamas de entrada con soporte CUDA.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels`, exportacion a ONNX y TensorRT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 3,66-3,68 ms por recorte de 32 x 128 en backend `kernels`/`portable`; 1,67 ms con TensorRT fp16. Throughput no publicado de forma explicita, pero implicito en esas latencias (del orden de cientos de recortes por segundo en una sola GPU).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Exactitud IIIT5K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `parseq` (fastforks) | Reconocedor ViT + decoder Transformer | no disponible | recorte 32 x 128, hasta 3000 x 4000 | 98,37 / 99,62 | codigo Apache-2.0; pesos sin licencia separada | Hugging Face (ficha), pesos en GitHub releases |
| `parseq-tiny` (fastforks) | Reconocedor ViT + decoder Transformer | no disponible | recorte 32 x 128 | 97,67 / 99,45 | idem | idem |
| `ppocrv5-mobile` (detector citado) | Detector de texto | no disponible | imagen completa | no aplica (deteccion) | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros reconocedores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce una linea por imagen: no detecta texto por si mismo; requiere un detector externo para paginas completas.
- Vocabulario limitado a 94 caracteres latinos, digitos y puntuacion ASCII; no incluye espacio ni alfabetos no latinos.
- No se documentan sesgos especificos, pero al entrenarse sobre datasets de escena puede degradarse en dominios no representados (manuscrito, tipografias inusuales).
- Riesgo de alucinacion en recortes de baja calidad o con texto parcial: la decodificacion autorregresiva puede generar caracteres plausibles aunque no esten presentes.
- La licencia de los pesos no esta declarada de forma separada por los autores; el uso comercial se asume a partir de la licencia Apache-2.0 del codigo, pero debe verificarse antes de produccion.
- El repositorio es una ficha de integracion sin pesos propios; depende de enlaces externos y de la verificacion SHA-256.
- Tier experimental segun la propia model card; no se recomienda como unico componente en pipelines criticos sin validacion adicional.
- El backend `kernels` y TensorRT requieren preparacion previa (compilacion o build de engine) con costes de decenas de segundos.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/parseq
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de PARSeq: https://github.com/baudm/parseq
- Licencia del codigo original: https://github.com/baudm/parseq/blob/1902db043c029a7e03a3818c616c06600af574be/LICENSE
- Pesos `parseq`: https://github.com/baudm/parseq/releases/download/v1.0.0/parseq-bb5792a6.pt
- Pesos `parseq-tiny`: https://github.com/baudm/parseq/releases/download/v1.0.0/parseq_tiny-e7a21b54.pt
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/ocr/models/parseq/card.toml
