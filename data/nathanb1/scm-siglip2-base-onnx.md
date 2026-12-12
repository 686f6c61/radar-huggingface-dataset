# nathanb1/scm-siglip2-base-onnx

## Resumen

scm-siglip2-base-onnx es una exportacion a formato ONNX del torreón de visión del modelo google/siglip2-base-patch16-224, desarrollado originalmente por Google y empaquetado por el usuario nathanb1 para su uso con la herramienta SCM (comando `scm encoders pull`). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos pensada para facilitar el despliegue del codificador visual de SigLIP 2 en entornos de inferencia basados en ONNX, sin dependencia del framework original.

SigLIP 2 es la segunda generación de los codificadores visión-lenguaje SigLIP, publicada por Google Research en 2025, que mejora la comprension semantica, la localizacion espacial y la extraccion de caracteristicas densas respecto a la version anterior. Esta exportacion concreta corresponde a la variante base con parches de 16x16 y resolucion de entrada de 224x224, que es el tamano intermedio de la familia.

La relevancia de este repositorio es practica: permite integrar el codificador visual de SigLIP 2 en pipelines ONNX Runtime de forma portable (CPU, GPU, edge), manteniendo la licencia Apache-2.0 del modelo original. El repositorio es pequeno (0,4 GB) y esta orientado a un caso de uso muy especifico: la extraccion de embeddings visuales mediante la salida `pooler_output`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) exportado a ONNX, torreón de visión de SigLIP 2 |
| Parametros totales | no disponible (el modelo base SigLIP 2 base ronda los 90 M de parametros, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224 con parches 16x16) |
| Tipos de cuantizacion | no disponible (el repositorio se publica como ONNX; el tag indica `quantized` sobre el modelo base, pero no se detalla el esquema) |
| Idiomas soportados | no disponible (el codificador visual no procesa texto directamente) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), salida `pooler_output`; incluye `manifest.json` con detalles de exportacion y paridad |

## Arquitectura y entrenamiento

El modelo subyacente es SigLIP 2, un codificador visión-lenguaje basado en transformer que emplea una funcion de perdida sigmoidea (en lugar de softmax contrastivo) para el alineamiento imagen-texto. La variante base-patch16-224 divide la imagen de entrada en parches de 16x16 pixeles sobre una resolucion de 224x224, generando una secuencia de tokens visuales que el transformer procesa. SigLIP 2 incorpora mejoras respecto a SigLIP 1 en comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786.

Esta exportacion concreta no incluye el torreón de texto ni el entrenamiento original: es unicamente la conversion del torreón de vision a ONNX (opset 17). No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO (procesos propios de modelos de lenguaje, no aplicables directamente a un codificador visual). El `manifest.json` incluido en el repositorio contiene los detalles de exportacion y verificacion de paridad numerica respecto al modelo original.

## Capacidades

- Extraccion de embeddings visuales a partir de imagenes de 224x224, con salida `pooler_output`.
- Codificacion de caracteristicas visuales densas y semanticas (heredadas de SigLIP 2).
- Alineamiento imagen-texto cuando se combina con el torreón de texto correspondiente (no incluido en este repositorio).
- Localizacion espacial mejorada respecto a SigLIP 1, segun el paper de referencia.
- Ejecucion portable via ONNX Runtime en CPU, GPU y entornos edge.
- No incluye generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No se documentan capacidades multilingues propias (el codificador visual no procesa lenguaje).

## Casos de uso

- Busqueda visual y recuperacion de imagenes: el modelo genera embeddings normalizados que pueden indexarse en una base vectorial para busqueda por similitud coseno, aprovechando la mejora semantica de SigLIP 2.
- Clasificacion zero-shot de imagenes: combinando los embeddings visuales con embeddings de texto de las etiquetas candidatas (requiere el torreón de texto de SigLIP 2, no incluido aqui).
- Sistemas de moderacion de contenido visual: extraccion de caracteristicas para detectar categorias de imagen mediante clasificadores ligeros entrenados sobre los embeddings.
- Pipelines de vision en produccion con ONNX Runtime: despliegue en servidores sin GPU o en dispositivos edge gracias al formato ONNX y al tamano reducido del repositorio (0,4 GB).
- Preprocesamiento para modelos multimodal: uso del codificador como extractor de caracteristicas visuales que alimenta a un LLM o a un modelo de difusion.
- Deteccion y localizacion de objetos o regiones: las caracteristicas densas de SigLIP 2 permiten tareas de segmentacion o grounding cuando se combinan con cabezales especificos.
- Investigacion en representaciones visuales: evaluacion de la calidad de embeddings en tareas de retrieval o clustering de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un ViT base con entrada 224x224 se situa tipicamente en el rango de 1-2 GB en FP32 y menos de 1 GB en FP16, aunque este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Al ser un modelo pequeno, cualquier GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente, pero no se documenta en el repositorio.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0,4 GB) y la naturaleza del modelo base, aunque no se confirma.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), y herramientas SCM (`scm encoders pull`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un codificador visual ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scm-siglip2-base-onnx (este) | no disponible (base SigLIP 2) | 224x224, parches 16x16 | ONNX (opset 17) | Apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-224 | no disponible | 224x224, parches 16x16 | safetensors (PyTorch) | Apache-2.0 | Hugging Face |
| SigLIP 1 (base-patch16-224) | no disponible | 224x224, parches 16x16 | safetensors | Apache-2.0 | Hugging Face |
| CLIP ViT-B/16 (OpenAI) | no disponible | 224x224, parches 16x16 | safetensors | MIT | Hugging Face |

La comparativa se limita a la familia SigLIP y CLIP por ser los codificadores visión-lenguaje mas directamente comparables. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es unicamente el torreón de visión: no incluye el torreón de texto, por lo que no puede realizar tareas imagen-texto por si solo.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- La informacion sobre cuantizacion es ambigua: el tag indica `quantized` pero no se detalla el esquema ni los niveles de precision.
- No se documentan sesgos especificos de esta exportacion; los sesgos del modelo original (derivados de los datos de entrenamiento de SigLIP 2) se heredan.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero los embeddings pueden producir similitudes erroneas en dominios fuera de distribucion.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y del paper de referencia para atribuciones.
- El repositorio tiene muy pocas descargas (15) y ningun like, lo que sugiere poca validacion por parte de la comunidad.
- No se documentan limitaciones de contexto o idioma porque el modelo no procesa lenguaje.
- Para produccion, conviene verificar la paridad numerica indicada en `manifest.json` antes de sustituir el modelo PyTorch original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-siglip2-base-onnx
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Revision del modelo base: `75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2`
