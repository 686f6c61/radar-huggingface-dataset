# comet3d/mobile-sam-onnx

## Resumen

MobileSAM es un modelo de segmentacion de imagenes guiada por prompts (puntos o cajas) que reproduce el diseno de Segment Anything (SAM) sustituyendo su pesado codificador de imagenes ViT-H (632 M de parametros) por un TinyViT de aproximadamente 6 M de parametros. El modelo original fue publicado por Zhang et al. en 2023 (arXiv:2306.14289) y reutiliza sin cambios el decodificador de mascaras de SAM (Kirillov et al., 2023).

Esta ficha concreta corresponde al repositorio `comet3d/mobile-sam-onnx`, una exportacion a ONNX de los pesos originales de MobileSAM realizada por Comet3D para el producto Relievo (Photo to PBR). El repositorio contiene dos ficheros: un codificador de imagenes y un decodificador de mascaras guiado por prompts, ambos con entradas y salidas float32 y opset 17, ejecutables con ONNX Runtime tanto en CPU como en DirectML.

Su relevancia practica radica en que permite segmentacion interactiva por clic en entornos sin GPU dedicada o en aplicaciones de escritorio, con un coste computacional muy inferior al de SAM completo. No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades conversacionales; su unica funcion es producir mascaras de segmentacion a partir de una imagen y una serie de puntos de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileSAM: codificador de imagenes TinyViT (~6 M de parametros) + decodificador de mascaras de SAM (prompt-guided) |
| Parametros totales | no disponible (el codificador ronda los 6 M; el total del modelo no se detalla en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1024 x 1024) |
| Tipos de cuantizacion | no disponible (los ficheros publicados son float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, exportado con el exportador TorchScript de PyTorch) |

Detalle de los ficheros publicados:

| Fichero | Tamano | SHA-256 |
|---|---|---|
| `mobile-sam-encoder.onnx` | 27.982.937 bytes | `bee5fb7c94907c8c43677502d4511cd64c58bd9d18038e1735e45f2cf17f4792` |
| `mobile-sam-decoder.onnx` | 16.462.477 bytes | `20b226be3b52997e60f321bc6f84f415aefa4ef2904dbf0d5e41973db154a6b9` |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de dos etapas de SAM. El codificador recibe una imagen RGB float32 de forma `(1, 3, 1024, 1024)`, redimensiona el lado largo a 1024 con interpolacion bilineal, coloca la imagen en la esquina superior izquierda y rellena el resto con ceros (tras normalizar con la media 123.675, 116.28, 103.53 y la desviacion tipica 58.395, 57.12, 57.375 de SAM). Produce un embedding float32 de forma `(1, 256, 64, 64)`. El decodificador recibe ese embedding y un tensor de puntos `(B, N, 3)` donde cada punto es `x, y, label` (label 1 sobre el objeto, 0 fuera), con coordenadas expresadas en el marco de 1024 pixeles. Cada prompt debe terminar con exactamente un punto de relleno `(0, 0, -1)`. La salida es un tensor float32 de forma `(B, 4·256·256 + 4)` que contiene los logits de cuatro mascaras de 256 x 256 y las cuatro IoU predichas.

No se detalla en la model card el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que se trata de una exportacion de pesos, no de un reentrenamiento. Segun la model card, los pesos son identicos al checkpoint original `mobile_sam.pt` de ChaoningZhang/MobileSAM. La innovacion tecnica clave del modelo original es la destilacion del codificador de SAM hacia un TinyViT mucho mas pequeno, manteniendo el decodificador intacto, lo que reduce drasticamente el coste de la etapa de codificacion de imagen.

## Capacidades

- Segmentacion de imagenes guiada por puntos: dado un clic (o varios) sobre un objeto, devuelve la mascara correspondiente.
- Segmentacion con multiples puntos por prompt (B prompts de N puntos cada uno en una sola llamada).
- Generacion automatica de mascaras: la model card describe el flujo con una rejilla de prompts de un solo punto (32 x 32 en el paper), filtrado por IoU predicha >= 0.86 y estabilidad >= 0.9, y supresion de cajas solapadas a 0.7.
- Seleccion entre multiples mascaras: para un solo punto se ofrecen tres mascaras multimask y se elige la de mayor IoU predicha; para varios puntos se usa la mascara 0.
- Ejecucion en CPU y en DirectML mediante ONNX Runtime, sin requerir CUDA.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision para segmentacion.

## Casos de uso

- Edicion fotografica interactiva: el usuario hace clic sobre un objeto y el modelo devuelve su mascara para recortarlo o aislarlo; el bajo coste del codificador TinyViT permite respuesta casi inmediata en CPU.
- Generacion de materiales PBR a partir de fotos: es el caso de uso original de esta exportacion (Relievo Photo to PBR), donde la mascara separa las piezas de la imagen para tratarlas por separado.
- Herramientas de anotacion y etiquetado de datasets: generacion automatica de mascaras candidatas con la rejilla 32 x 32 y filtrado por IoU y estabilidad, para que un humano solo revise y corrija.
- Segmentacion en aplicaciones de escritorio sin GPU: al ejecutarse con ONNX Runtime en CPU y DirectML, encaja en apps Windows o macOS que no pueden asumir una dependencia CUDA.
- Preprocesado en pipelines de vision por computador: separar objetos del fondo antes de tareas posteriores (clasificacion, deteccion, matting) en entornos con recursos limitados.
- Segmentacion en dispositivos de borde o moviles: el reducido tamano del codificador (~6 M de parametros) lo hace viable en hardware modesto, siempre que se disponga de un runtime ONNX.
- Prototipado rapido de interfaces de seleccion por clic: integracion del decodificador en bucles interactivos donde el embedding se calcula una vez y se reutiliza para multiples prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una comprobacion de fidelidad: frente al `SamPredictor` del repositorio original, en tres fotos y siete prompts de un solo punto, las mascaras coinciden con una IoU de 0.99 o superior, y el embedding del codificador coincide con el del modelo PyTorch dentro de las diferencias de redimensionado del preprocesado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los dos ficheros ONNX suman unos 44,4 MB en float32, por lo que el modelo cabe holgadamente en cualquier GPU consumer y en memoria de sistema para CPU.
- GPU recomendadas: no se especifican; al ejecutarse con ONNX Runtime en CPU y DirectML, funciona en GPUs integradas y dedicadas de gama baja, asi como en A100/H100 si se desea, aunque no es necesario.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y DirectML documentados); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros del codificador | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MobileSAM (esta exportacion) | TinyViT ~6 M | Imagen 1024 x 1024 | Apache-2.0 | ONNX en Hugging Face |
| SAM (ViT-H) | ViT-H ~632 M | Imagen 1024 x 1024 | Apache-2.0 | Pesos PyTorch en el repositorio original |
| SAM (ViT-B) | ViT-B ~91 M | Imagen 1024 x 1024 | Apache-2.0 | Pesos PyTorch en el repositorio original |

La comparacion se limita a la familia SAM, ya que la model card solo referencia esos modelos. No se dispone de datos de rendimiento comparativos (mIoU, latencia) en la informacion proporcionada, por lo que no se pueden contrastar cifras entre ellos.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no genera texto, no razona y no admite prompts en lenguaje natural.
- Requiere un preprocesado estricto: redimensionado del lado largo a 1024, relleno en la esquina superior izquierda, normalizacion con las medias y desviaciones de SAM, y exactamente un punto de relleno `(0, 0, -1)` por prompt; desviarse de esto degrada o invalida la salida.
- La seleccion de mascara depende de la IoU predicha y de la heuristica de estabilidad, que pueden fallar en objetos ambiguos o de bajo contraste.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica el concepto de alucinacion textual), pero al ser un modelo de segmentacion hereda los sesgos del dataset de entrenamiento original de SAM, no detallado aqui.
- Licencia Apache-2.0, que permite uso comercial; conviene conservar la atribucion y las citas indicadas en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y sin variantes cuantizadas ni pruebas de rendimiento publicadas: la validacion se limita a la comprobacion de fidelidad descrita.
- El SHA-256 de cada fichero esta publicado; se recomienda verificarlo antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/comet3d/mobile-sam-onnx
- Paper de MobileSAM: https://arxiv.org/abs/2306.14289
- Paper de Segment Anything: https://arxiv.org/abs/2304.02643
- Repositorio original de MobileSAM: https://github.com/ChaoningZhang/MobileSAM
