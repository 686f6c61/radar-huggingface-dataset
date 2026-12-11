# fastforks/owlv2

## Resumen

OWLv2 es un modelo de deteccion de objetos de vocabulario abierto (open-vocabulary) desarrollado por Google Research (Minderer et al., 2023). A diferencia de los detectores clasicos con un conjunto fijo de clases, OWLv2 permite especificar en tiempo de inferencia nombres de clases en texto libre, lo que lo hace util para escenarios donde las categorias de interes no se conocen de antemano o cambian con frecuencia. Combina una torre de imagen CLIP ViT con embeddings de texto CLIP para puntuar cajas candidatas.

La ficha que nos ocupa, `fastforks/owlv2`, no es un modelo entrenado por su autor, sino una model card de empaquetado: no aloja pesos, sino que describe como el framework `fastforks` descarga los pesos originales de Google (`google/owlv2-base-patch16-ensemble` y `google/owlv2-large-patch14-ensemble`), los verifica mediante SHA-256 y los ejecuta con backends `portable` y `kernels`. Es, por tanto, una entrada de integracion para el ecosistema `fastforks`, con dos variantes: B/16 (base, patch 16) y L/14 (large, patch 14).

Su relevancia actual reside en las optimizaciones de rendimiento que documenta: frente al codigo original de referencia, la variante portable reduce el tiempo de inferencia y la memoria, y el backend `kernels` ofrece aceleraciones adicionales (hasta 3,9x en B/16 y 1,9x en L/14 frente al codigo original en fp32). La licencia Apache-2.0 de los pesos y del codigo facilita su uso comercial, aunque la model card advierte que es un paquete de tier experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector open-vocabulary basado en CLIP ViT (torre de imagen con prediccion de una caja por parche y scoring contra embeddings de texto CLIP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de cualquier H x W >= 32, rellenada a multiplo de 32; entrenado/testado a 960 px en B/16 y 1008 px en L/14) |
| Tipos de cuantizacion | fp16 (portable y kernels); fp32 en el codigo original; TensorRT en fp16 |
| Idiomas soportados | no disponible (las clases se especifican en texto libre via tokenizador CLIP BPE) |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | safetensors (pesos originales de Google, no alojados en este repo); config.json, vocab.json, merges.txt |

## Arquitectura y entrenamiento

OWLv2 sigue el diseno de OWL-ViT: una torre de imagen CLIP ViT procesa la imagen y predice una caja por parche, que se puntua contra los embeddings de texto CLIP de los nombres de clase proporcionados en la llamada (`text=[...]`, por defecto las 80 clases de COCO). La imagen se rellena a cuadrado y se redimensiona a 960 px (B/16) o 1008 px (L/14). El modulo portable incluye la torre de imagen y las cabezas con los nombres COCO como consultas constantes.

El entrenamiento descrito en la model card combina self-training sobre pares imagen-texto de WebLI (datos web de Google, no publicados) generando pseudo-cajas con un anotador OWL-ViT (entrenado a su vez en Objects365 y Visual Genome), seguido de un ensemble de pesos del modelo resultante y su fine-tune sobre Objects365 (train, anotaciones de caja) y Visual Genome. La innovacion principal es precisamente ese esquema de self-training a escala web que permite el vocabulario abierto, junto con el ensemble de pesos entre variantes.

## Capacidades

- Deteccion de objetos open-vocabulary: acepta nombres de clase en texto libre en tiempo de inferencia.
- Salidas estructuradas: `boxes`, `scores`, `labels` e mascaras de instancia (instance segmentation, segun los tags del repo).
- Deteccion multi-clase sin reentrenamiento: basta con cambiar la lista `text`.
- Procesamiento de imagenes de gran resolucion: probado hasta 3000x4000 px en fp16 sobre RTX 5060 Ti 16 GB.
- Dos variantes de capacidad: B/16 (mas rapida y ligera) y L/14 (mayor precision, mayor coste).
- Backends de ejecucion: `portable` (PyTorch) y `kernels` (kernels optimizados), con soporte de `torch.compile` y TensorRT.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues en el sentido de LLM; es exclusivamente un modelo de vision.

## Casos de uso

- Catalogacion de inventario visual: detectar productos por nombre en texto libre ("botella de agua", "zapato deportivo") sin reentrenar, util en comercio electronico con catalogos cambiantes.
- Moderacion de contenido en imagenes: buscar categorias personalizadas definidas por politica en tiempo real, ajustando la lista `text` sin reentrenar el modelo.
- Analisis de imagenes satelitales o de dron: al procesar entradas de hasta 3000x4000 px, permite localizar objetos definidos ad hoc (vehiculos, infraestructura) en imagenes de alta resolucion.
- Automatizacion de anotacion de datasets: generar pseudo-cajas para preetiquetar imagenes antes de la revision humana, aprovechando el bajo coste de inferencia (23,7 ms en B/16 con backend kernels a 800x1344).
- Robotica y vision embebida: la variante B/16 con backend kernels cabe en GPUs de consumo (423-440 MiB pico en portable/kernels a 800x1344) y ofrece latencias de decenas de milisegundos.
- Inspeccion industrial: deteccion de defectos o componentes definidos por texto en lineas de produccion, con despliegue via TensorRT (18,4 ms en B/16) para throughput alto.
- Investigacion en vision-lenguaje: evaluacion de deteccion zero-shot con vocabulario abierto sobre nuevos dominios sin coste de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP, MMLU, etc.) en la informacion disponible. Si se documentan benchmarks de velocidad y memoria sobre RTX 5060 Ti 16 GB (sm_120), fp16, entrada 800x1344:

| Modelo | Backend | Tiempo (ms) | Memoria pico asignada (MiB) | Aceleracion vs original |
|---|---|---|---|---|
| owlv2-b16 | original (fp32) | 92,3 | 921 | 1,0x |
| owlv2-b16 | portable | 30,6 | 423 | 3,0x |
| owlv2-b16 | kernels | 23,7 | 440 | 3,9x |
| owlv2-l14 | original (fp32) | 212 | 2550 | 1,0x |
| owlv2-l14 | portable | 154 | 1027 | 1,4x |
| owlv2-l14 | kernels | 110 | 1027 | 1,9x |

| Modelo | Backend | Carga (s) | Primera llamada (s) |
|---|---|---|---|
| owlv2-b16 | original | 8,22 | 0,74 |
| owlv2-b16 | portable | 3,41 | 0,26 |
| owlv2-b16 | kernels | 3,32 | 0,24 |
| owlv2-l14 | original | 9,55 | 1,18 |
| owlv2-l14 | portable | 4,44 | 0,39 |
| owlv2-l14 | kernels | 4,10 | 0,35 |

Con `torch.compile` y TensorRT (fp16) a 800x1344: B/16 alcanza 28,5 ms (compile) y 18,4 ms (TensorRT), con 10,6 s y 25,9 s de preparacion respectivamente; L/14 alcanza 141 ms y 95,9 ms, con 12,4 s y 33,8 s de preparacion.

## Requisitos de hardware

- VRAM estimada: B/16 en fp16 requiere aproximadamente 423-440 MiB pico a 800x1344; L/14 aproximadamente 1027 MiB pico. A 3000x4000 px, B/16 alcanza 1,1 GiB asignados (1,6 reservados) y L/14 1,7 GiB (2,3 reservados).
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2-4 GB de VRAM para las variantes B/16 y L/14 en resoluciones tipicas; para imagenes de gran resolucion se recomienda 8 GB o mas.
- Cabe en GPU de consumo: si, incluida una RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); tambien en GPUs de gama media con 4-8 GB.
- Opciones de despliegue: backends `portable` (PyTorch) y `kernels` del framework `fastforks`; soporte de `torch.compile` y exportacion a ONNX + TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: 23,7 ms (B/16, kernels) y 110 ms (L/14, kernels) por imagen de 800x1344; TensorRT reduce a 18,4 ms y 95,9 ms respectivamente. El tiempo de carga es de 3,3-4,4 s con los backends optimizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/owlv2 (B/16 y L/14) | no disponible | imagen H x W >= 32, hasta 3000x4000 probado | 23,7-110 ms a 800x1344 (kernels) | Apache-2.0 | HF (card de empaquetado; pesos en repos de Google) |
| google/owlv2-base-patch16-ensemble | no disponible | 960 px | referencia original (92,3 ms fp32) | Apache-2.0 | HF |
| google/owlv2-large-patch14-ensemble | no disponible | 1008 px | referencia original (212 ms fp32) | Apache-2.0 | HF |
| OWL-ViT (predecesor) | no disponible | no disponible | no disponible | Apache-2.0 | HF |

No se dispone de datos de precision comparada (mAP) en la informacion proporcionada para establecer una comparativa cuantitativa frente a alternativas.

## Limitaciones y advertencias

- La model card se declara de tier experimental; conviene validar en el dominio objetivo antes de produccion.
- No aloja pesos: depende de la descarga desde los repos de Google y de la verificacion SHA-256; si los repos originales cambian, la integracion puede romperse.
- No se han publicado metricas de precision (mAP) en la informacion disponible; el rendimiento documentado es solo de velocidad y memoria.
- Riesgo de falsos positivos y alucinacion de cajas en clases ambiguas o poco representadas, inherente a la deteccion open-vocabulary.
- Los datos de entrenamiento (WebLI) no se publican, lo que limita la auditoria de sesgos; pueden existir sesgos derivados de la distribucion web.
- La lista de idiomas soportados no esta disponible; el texto de las clases pasa por un tokenizador CLIP BPE, con cobertura limitada fuera del ingles.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que es un paquete de investigacion y recomienda revisar las cadenas de licencia antes de otros usos.
- El rendimiento depende del backend y del hardware; los numeros citados corresponden a una RTX 5060 Ti 16 GB y no son extrapolables sin validacion.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/fastforks/owlv2
- Pesos originales B/16: https://huggingface.co/google/owlv2-base-patch16-ensemble
- Pesos originales L/14: https://huggingface.co/google/owlv2-large-patch14-ensemble
- Codigo del framework fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Configuracion de la card (hashes completos): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/owlv2/card.toml
- Codigo original de referencia (Transformers): https://github.com/huggingface/transformers
- Paper OWLv2: https://arxiv.org/abs/2306.09683
