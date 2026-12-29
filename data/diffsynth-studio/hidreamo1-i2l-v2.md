# DiffSynth-Studio/HidreamO1-i2L-v2

## Resumen

HidreamO1-i2L-v2 es un adaptador de tipo "Image to LoRA" (i2L) desarrollado por DiffSynth-Studio sobre el modelo base HiDream-ai/HiDream-O1-Image. Su funcion es recibir un numero arbitrario de imagenes de entrada y generar como salida un fichero LoRA (Low-Rank Adaptation) que captura la informacion de estilo de esas imagenes, de modo que dicho LoRA pueda aplicarse despues sobre el modelo de generacion de imagenes base para producir nuevas imagenes con ese estilo.

Esta segunda version (v2) refuerza especificamente la capacidad de extraccion de estilo respecto a la version anterior y admite un numero variable de imagenes de referencia (la model card muestra ejemplos con entre 1 y 8 imagenes de entrada). El modelo se distribuye como adaptador (relacion `base_model_relation: adapter`) sobre HiDream-O1-Image, con pesos en formato safetensors y un tamano de repositorio de 4,7 GB.

La relevancia practica reside en que automatiza la creacion de LoRAs de estilo a partir de imagenes, un flujo que habitualmente requiere entrenamiento manual. El adaptador puede ejecutarse mediante DiffSynth-Studio, bien sea para inferencia directa sobre el pipeline de generacion, bien para exportar el LoRA resultante a un fichero `.safetensors` reutilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador i2L (Image to LoRA) sobre el modelo base HiDream-O1-Image; arquitectura interna no disponible |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ejemplos de la model card usan `torch.bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador especializado que transforma un conjunto de imagenes en un LoRA. La model card describe i2L como una estructura de modelo disenada especificamente para esta tarea: la entrada son varias imagenes y la salida es un LoRA entrenado a partir de ellas. No se detalla en la informacion disponible la arquitectura interna del adaptador (tipo de red, mecanismo de atencion, dimensiones de los rangos LoRA generados), ni el numero de tokens o la composicion exacta del dataset de entrenamiento.

Se referencia el dataset MegaStyle-1.4M (Tencent-Hunyuan) y un informe tecnico en arXiv (2606.13809), asi como el codigo de entrenamiento en el repositorio DiffSynth-Studio. La version v2 se presenta como una mejora de la capacidad de extraccion de estilo frente a la version anterior, con soporte para un numero arbitrario de imagenes de entrada. No se mencionan en la informacion proporcionada detalles sobre RLHF, DPO ni innovaciones tecnicas concretas como decodificacion especulativa.

## Capacidades

- Extraccion de estilo a partir de imagenes: recibe una o varias imagenes y genera un LoRA que representa su estilo.
- Soporte de numero arbitrario de imagenes de entrada (la model card muestra ejemplos con 1 a 8 imagenes).
- Generacion de imagenes con el estilo extraido cuando se integra en el pipeline HiDreamO1ImagePipeline con CFG activado.
- Exportacion del LoRA generado a un fichero `.safetensors` mediante `call_single_side`, reutilizable para continuar entrenamiento o como LoRA precargado.
- Integracion con DiffSynth-Studio mediante `TemplatePipeline`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.

## Casos de uso

- Creacion automatica de LoRAs de estilo: a partir de un conjunto de imagenes de referencia (por ejemplo, 4 a 8 obras de un artista), el adaptador genera un LoRA que puede aplicarse al modelo base para producir nuevas imagenes con ese estilo sin entrenamiento manual.
- Prototipado rapido de estilos en produccion creativa: un disenador sube varias imagenes de referencia y obtiene en una sola pasada un LoRA exportable, reduciendo el ciclo de iteracion frente al entrenamiento tradicional.
- Personalizacion de pipelines de generacion de imagenes: el LoRA generado se carga con `enable_lora_hot_loading` en el pipeline HiDreamO1ImagePipeline para aplicar el estilo a prompts concretos, como el ejemplo "A cat is sitting on a stone".
- Reutilizacion y continuacion de entrenamiento: el LoRA exportado a `.safetensors` puede subirse a ModelScope y usarse como LoRA precargado para seguir entrenando, lo que facilita flujos de ajuste incremental.
- Consolidacion de estilos a partir de multiples referencias: al admitir un numero variable de imagenes, permite combinar referencias heterogeneas y obtener un unico LoRA que sintetiza el estilo comun.
- Investigacion sobre extraccion de estilo: el adaptador y el dataset MegaStyle-1.4M asociados sirven como base para experimentos sobre representacion de estilo y evaluacion de LoRAs generados automaticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamano del repositorio es de 4,7 GB; no se dispone de datos verificados de parametros ni de VRAM estimada para inferencia.
- Los ejemplos de la model card ejecutan el adaptador y el pipeline base en `device="cuda"` con `torch_dtype=torch.bfloat16`, lo que implica una GPU con soporte CUDA y bfloat16.
- No se indican GPU recomendadas concretas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- No se confirma si el modelo cabe en GPU de consumo; no disponible.
- Opciones de despliegue documentadas: DiffSynth-Studio (`TemplatePipeline` y `HiDreamO1ImagePipeline`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (adaptadores Image to LoRA), por lo que la comparativa no esta disponible.

## Limitaciones y advertencias

- La licencia es "other": no se detallan en la informacion disponible las condiciones exactas, por lo que debe revisarse el texto completo de la licencia antes de un uso comercial.
- El modelo es un adaptador sobre HiDream-ai/HiDream-O1-Image: su uso depende del modelo base y de sus propios terminos.
- No se documentan sesgos conocidos ni tasas de alucinacion; al tratarse de un modelo de imagen, el riesgo relevante es la fidelidad del estilo extraido, no verificada con metricas en la informacion disponible.
- No se especifican limitaciones de contexto ni de idioma.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- La model card indica que la inferencia con Diffusion Templates debe activar CFG para mejorar el resultado; no se detallan los valores optimos mas alla del ejemplo (`cfg_scale=4`, `num_inference_steps=50`).

## Enlaces

- Hugging Face: https://huggingface.co/DiffSynth-Studio/HidreamO1-i2L-v2
- Modelo base (ModelScope): https://www.modelscope.cn/models/HiDream-ai/HiDream-O1-Image
- Informe tecnico (arXiv): https://arxiv.org/abs/2606.13809
- Dataset MegaStyle-1.4M: https://modelscope.cn/datasets/Tencent-Hunyuan/MegaStyle-1.4M
- Codigo de entrenamiento (DiffSynth-Studio): https://github.com/modelscope/DiffSynth-Studio
- Plantilla de creacion de LoRA en ModelScope: https://modelscope.cn/models/create?template=text-to-image-lora&from=aigc
- Entrenamiento de modelos en ModelScope: https://modelscope.cn/aigc/modelTraining
