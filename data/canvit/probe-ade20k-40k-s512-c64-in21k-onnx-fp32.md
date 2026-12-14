# canvit/probe-ade20k-40k-s512-c64-in21k-onnx-fp32

## Resumen

Este repositorio contiene una sonda lineal (linear probe) de segmentación semántica ADE20K exportada a ONNX en precisión float32, vinculada al modelo base CanViT-B. CanViT (Canvas Vision Transformer) es un modelo fundacional de visión activa desarrollado por Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. A diferencia de un transformer visual convencional que procesa la imagen completa de una vez, CanViT observa la escena mediante una secuencia de vistazos (glimpses) y acumula la información en un lienzo (canvas) de 64 × 64 celdas.

El artefacto aquí publicado no es el modelo fundacional en sí, sino la cabeza de segmentación entrenada sobre las representaciones del canvas de CanViT-B para las 150 clases de ADE20K. Su propósito concreto es ejecutarse en el navegador dentro del componente web `<canvit-live>`, encadenado tras el grafo ONNX del modelo de vistazos. El grafo pesa 0,68 MB con los pesos embebidos y opera con ONNX opset 18.

La relevancia de esta ficha es acotada y debe entenderse así: se trata de un componente de inferencia para una demo interactiva, no de un modelo de propósito general. No genera texto, no procesa lenguaje y no acepta prompts. Su utilidad está en la reproducción fiel del pipeline de segmentación de CanViT en entornos sin PyTorch, con una paridad numérica verificada frente a la implementación de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre el canvas de un Vision Transformer de visión activa (CanViT-B); grafo ONNX opset 18 |
| Parametros totales | No disponible (el grafo ocupa 0,68 MB en float32 con pesos embebidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada: canvas de 64 × 64 celdas |
| Tipos de cuantizacion | No disponible; esta variante es exclusivamente float32 |
| Idiomas soportados | No disponible (modelo de visión, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18, float32, pesos embebidos en el grafo) |

## Arquitectura y entrenamiento

CanViT es un modelo de visión activa: procesa la escena a través de una política de selección de vistazos y mantiene una memoria espacial global en un canvas de 64 × 64. El modelo fundacional se preentrena por destilación desde DINOv3, según indica la model card. Sobre esa representación se entrena una sonda lineal para la tarea de segmentación semántica con las 150 clases de ADE20K, usando el dataset `zhoubolei/scene_parse_150`.

La política de exploración empleada es EG-C2F: recorre los niveles de C2F y, en cada paso, visita la tesela donde la segmentación decodificada desde el canvas presenta mayor incertidumbre. El grafo exportado recibe el canvas como entrada y devuelve los logits por clase junto con su entropía, lo que permite a la demo priorizar las regiones ambiguas. La exportación se realizó con `python -m canvit_pytorch.viz.live export` sobre torch 2.14.0 y onnx 1.23.0, y se validó con onnxruntime 1.30.0.

La paridad con PyTorch está documentada de forma explícita: ejecutando el grafo de CanViT seguido del grafo de la sonda en onnxruntime con el proveedor de CPU y comparándolo con PyTorch en CPU a float32, sobre los mismos puntos de vista y a lo largo de 29 vistazos, el error L2 relativo es como máximo de 7,5e-05 para el canvas y 4,2e-05 para los logits, y cada celda conserva su clase asignada.

## Capacidades

- Segmentación semántica densa sobre un canvas de 64 × 64 con 150 clases del vocabulario ADE20K.
- Producción de logits por clase y de un mapa de entropía que cuantifica la incertidumbre por celda.
- Integración en el pipeline de visión activa de CanViT: consume el canvas generado por el grafo de vistazos y alimenta la política EG-C2F para decidir la siguiente tesela a observar.
- Ejecución en navegador mediante ONNX Runtime Web, sin dependencia de PyTorch en tiempo de inferencia.
- Encadenamiento declarativo con el modelo de vistazos a través del elemento web `<canvit-live>`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto ni procesamiento multilingüe.

## Casos de uso

- Demo interactiva de visión activa en el navegador: el componente `<canvit-live>` carga este grafo tras el de vistazos y muestra en tiempo real cómo la segmentación se refina a medida que se visitan nuevas teselas. Es el caso de uso para el que fue publicado.
- Validación de paridad ONNX frente a PyTorch: sirve como referencia numérica para verificar que una reimplementación del pipeline de CanViT reproduce los logits originales dentro de las tolerancias documentadas (4,2e-05 de error L2 relativo en logits).
- Prototipado de políticas de exploración: al exponer la entropía por celda, permite experimentar con estrategias de selección de la siguiente región a observar sin reentrenar la cabeza de segmentación.
- Enseñanza y divulgación de visión activa: un grafo de 0,68 MB que corre en el cliente facilita explicar el paradigma de glimpses y canvas en entornos docentes sin infraestructura de GPU.
- Pruebas de integración web: útil para equipos que desarrollan visores de segmentación y necesitan un modelo pequeño y determinista con el que validar el renderizado de mapas de clases y de incertidumbre.
- Investigación sobre calibración de incertidumbre: el par logits/entropía sobre un vocabulario fijo de 150 clases permite estudiar la relación entre confianza del modelo y error de segmentación en escenas interiores y exteriores de ADE20K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de paridad numérica entre ONNX Runtime y PyTorch:

| Metrica | Valor |
|---|---|
| Error L2 relativo maximo en canvas (29 vistazos) | 7,5e-05 |
| Error L2 relativo maximo en logits (29 vistazos) | 4,2e-05 |
| Consistencia de clase por celda | Total (cada celda conserva su clase) |
| Entorno de validacion | onnxruntime 1.30.0, CPU execution provider, float32 |

No se proporcionan cifras de mIoU, precisión por clase ni comparaciones con otros segmentadores.

## Requisitos de hardware

- VRAM estimada: el grafo de la sonda ocupa 0,68 MB en float32; el consumo dominante corresponde al grafo de vistazos de CanViT-B, publicado por separado.
- GPU recomendadas: no se especifican; el artefacto está pensado para CPU y para ejecución en navegador mediante ONNX Runtime Web.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU dedicada, dado el tamaño del grafo.
- Opciones de despliegue: onnxruntime (CPU o GPU), ONNX Runtime Web en el navegador, y el componente `<canvit-live>` del proyecto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-s512-c64-in21k-onnx-fp32 | Sonda lineal de segmentación sobre canvas CanViT-B | No disponible (grafo de 0,68 MB) | Canvas 64 × 64 | MIT | ONNX en Hugging Face |
| canvit/probe-ade20k-40k-s512-c64-in21k | Sonda lineal en formato PyTorch | No disponible | Canvas 64 × 64 | MIT | Pesos en Hugging Face |
| canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02-c64-onnx-fp32 | Modelo de vistazos CanViT-B en ONNX | No disponible | Glimpse de 128 px sobre escena de 512 px | MIT (preentrenado por destilación de DINOv3) | ONNX en Hugging Face |

No se dispone de datos de rendimiento que permitan comparar esta sonda con segmentadores convencionales como SegFormer o Mask2Former; la comparación relevante es con las otras variantes del propio ecosistema CanViT.

## Limitaciones y advertencias

- No es un modelo de propósito general: no genera texto, no responde a prompts y no procesa lenguaje natural.
- El vocabulario está cerrado a las 150 clases de ADE20K; cualquier objeto fuera de ese conjunto se asignará a una clase existente.
- La resolución efectiva del mapa de segmentación es de 64 × 64 celdas, insuficiente para aplicaciones que requieran contornos de alta precisión.
- El modelo depende del grafo de vistazos de CanViT-B publicado por separado; sin él, la sonda no puede ejecutarse.
- La licencia del artefacto es MIT, pero CanViT se preentrena por destilación desde DINOv3, liberado bajo la DINOv3 License. Conviene revisar esa licencia antes de un uso comercial del pipeline completo.
- No se documentan sesgos específicos, pero al derivar de un backbone preentrenado en datos web y evaluarse sobre ADE20K, es esperable un sesgo hacia escenas y objetos sobrerrepresentados en dichos conjuntos.
- El riesgo de alucinación se manifiesta como asignación de clase en celdas ambiguas; el mapa de entropía permite detectarlas, pero no las corrige.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación por parte de la comunidad.
- No hay información sobre cuantizaciones alternativas ni sobre rendimiento en GPU; las cifras de paridad se obtuvieron únicamente en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k-onnx-fp32
- Modelo base (sonda en PyTorch): https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Grafo de vistazos CanViT-B en ONNX: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02-c64-onnx-fp32
- Paper en OpenReview (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Codigo: https://github.com/m2b3/CanViT
- Pagina del proyecto y demo: https://m2b3.github.io/CanViT/
- Demo interactiva: https://m2b3.github.io/CanViT/#live
- Todos los checkpoints: https://huggingface.co/canvit
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
