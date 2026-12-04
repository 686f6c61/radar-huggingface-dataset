# kjarni-ai/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo de lenguaje publicado por el usuario kjarni-ai en Hugging Face bajo licencia Apache 2.0. Por su identificador y la etiqueta de arquitectura `qwen3_5`, se trata de una variante o derivado de la familia Qwen3.5, con un total de 4.659.865.088 parametros (aproximadamente 4,66 mil millones) confirmados a partir de los pesos en formato safetensors. El repositorio, de 12,1 GB, incluye tanto pesos en safetensors como en GGUF, lo que sugiere que el autor ha preparado el modelo para inferencia tanto en frameworks de alto rendimiento como en entornos de cuantizacion local.

La model card asociada esta practicamente vacia: unicamente declara la licencia Apache 2.0 y contiene la nota "Card in progress", sin informacion sobre datos de entrenamiento, arquitectura interna, contexto, idiomas o benchmarks. El modelo no registra descargas ni likes en el momento de la consulta, y fue creado y actualizado el 4 de diciembre de 2026, con apenas unos minutos de diferencia entre ambos eventos, lo que indica una publicacion reciente y sin validacion comunitaria.

Por tanto, esta ficha se construye a partir de los metadatos disponibles (parametros, formatos, licencia, etiquetas) y de las convenciones conocidas de la familia Qwen, marcando explicitamente como "no disponible" cualquier dato que no pueda confirmarse. Es relevante para desarrolladores que buscan un modelo de ~4B parametros con licencia permisiva y pesos GGUF listos para despliegue local, pero debe evaluarse con cautela dada la ausencia de documentacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, segun etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye fichero con metadatos `imatrix`); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La etiqueta `qwen3_5` y el identificador del modelo apuntan a la familia Qwen3.5, desarrollada originalmente por Alibaba Qwen. La arquitectura esperada es un transformer decoder-only con atencion causal, pero no se dispone de confirmacion oficial sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (estandar, GQA o lineal), funcion de activacion o uso de normalizacion RMSNorm. El recuento de parametros (4,66B) es coherente con un modelo denso de tamano medio dentro de la familia, pero no se puede descartar una variante con componentes adicionales.

No hay informacion sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, fases de preentrenamiento, ajuste supervisado, RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, modos de razonamiento extendido o atencion lineal. La presencia de un fichero GGUF con metadatos `imatrix` sugiere que el autor ha generado cuantizaciones con matrices de importancia (importance matrix), una practica habitual para preservar calidad en cuantizaciones de baja precision, pero no se especifican los niveles producidos.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen, aunque no confirmadas en la documentacion disponible.
- Matematicas: no confirmado.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible. La etiqueta `endpoints_compatible` sugiere compatibilidad con la API de endpoints de Hugging Face, no una capacidad del modelo.

## Casos de uso

- Asistente conversacional local: con ~4,66B parametros y pesos GGUF, el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU consumer, gestionando dialogos multi-turno mediante llama.cpp u Ollama. Es adecuado por su tamano contenido y licencia permisiva.
- Prototipado rapido de aplicaciones de chat: al estar disponible en safetensors y GGUF, permite integrarse en pipelines de Hugging Face Transformers o en servidores ligeros sin necesidad de infraestructura dedicada.
- Generacion de texto en entornos con requisitos de privacidad: al poder desplegarse on-premise, encaja en escenarios donde los datos no pueden salir de la organizacion, como documentacion interna o resumenes de reuniones.
- Fine-tuning y adaptacion a dominio: con 4,66B parametros y licencia Apache 2.0, es viable aplicar LoRA o QLoRA sobre el modelo base para tareas especificas (clasificacion, extraccion de entidades, redaccion tecnica) sin restricciones comerciales.
- Educacion e investigacion: su tamano permite experimentar con tecnicas de cuantizacion, evaluacion de sesgos o comparativas de familias de modelos en laboratorios con recursos limitados.
- Despliegue en edge o dispositivos con VRAM reducida: las cuantizaciones GGUF con imatrix permiten ejecutar el modelo en GPUs de 8-12 GB o incluso en CPU, util para demos y aplicaciones embebidas.
- Generacion de codigo asistida en IDE: si se confirman capacidades de codigo, podria integrarse en extensiones locales de autocompletado, aunque este extremo no esta verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de ~4,66B parametros: en FP16 requeriria aproximadamente 9,3 GB solo para pesos; en cuantizacion de 8 bits, unos 4,7 GB; en 4 bits, unos 2,3-2,6 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 y H100.
- GPU consumer: si, previsiblemente en modelos con 8 GB o mas en cuantizaciones de 4-8 bits; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama (via GGUF), Hugging Face Transformers y TGI (via safetensors), y potencialmente vLLM si la arquitectura Qwen3.5 esta soportada por el framework.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| kjarni-ai/Qwen3.5-4B | ~4,66B | no disponible | Apache 2.0 | safetensors, GGUF | Model card vacia, sin benchmarks |
| Qwen2.5-3B (Alibaba) | 3,09B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Documentacion completa y benchmarks publicos |
| Llama 3.2 3B (Meta) | 3,21B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Requiere aceptacion de licencia, no Apache |
| Phi-3.5-mini (Microsoft) | 3,82B | 128.000 tokens | MIT | safetensors, GGUF | Buen rendimiento en razonamiento y codigo |

La comparativa se basa en modelos de tamano y categoria similares; los datos de Qwen3.5-4B no pueden contrastarse por falta de benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, idiomas o rendimiento, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks ni evaluaciones, no puede acotarse su magnitud.
- Sesgos conocidos: no documentados; al desconocerse el corpus, no se pueden identificar sesgos de genero, raza, idioma o dominio.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto real y los idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero el autor no ofrece garantias ni soporte; conviene verificar que los pesos derivados de Qwen3.5 respeten las condiciones de la familia original.
- Modelo sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta; no hay evidencia de que los pesos funcionen correctamente ni de que las cuantizaciones GGUF hayan sido probadas.
- Para produccion: se recomienda validar el modelo con un conjunto de evaluacion propio antes de desplegarlo, y considerar alternativas con documentacion completa si se requiere trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-4B
- Repositorio de la familia Qwen (referencia): https://github.com/QwenLM/Qwen
- Documentacion de Qwen en Hugging Face (referencia): https://huggingface.co/Qwen
- llama.cpp (para GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (para GGUF): https://ollama.com
