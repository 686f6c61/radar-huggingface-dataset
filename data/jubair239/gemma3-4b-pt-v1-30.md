# jubair239/gemma3-4b-pt-v1-30

## Resumen

`jubair239/gemma3-4b-pt-v1-30` es un ajuste fino (fine-tune) del modelo Gemma 3 de 4.000 millones de parametros en su variante preentrenada (PT), realizado por el usuario jubair239 a partir del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/gemma-3-4b-pt-unsloth-bnb-4bit`). El resultado se ha exportado en precision FP16 con safetensors, con un total de 4.300.079.472 parametros y un tamano de repositorio de 8,6 GB.

El modelo hereda la arquitectura multimodal de Gemma 3 (transformer con capacidad de procesar imagen y texto, pipeline `image-text-to-text`) y esta etiquetado como conversacional y compatible con endpoints de text-generation-inference. La model card es minima: no documenta el dataset de entrenamiento, la duracion del ajuste ni hiperparametros, y el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada: se trata de un experimento personal de ajuste fino sobre una base cuantizada, sin evaluaciones publicadas. Resulta util como ejemplo de flujo Unsloth + TRL para fine-tuning de Gemma 3 en un solo GPU, pero no como modelo listo para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), texto e imagen |
| Parametros totales | 4.300.079.472 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos publicados en FP16 (16 bits); base entrenada en 4 bits (bnb-4bit) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-4b-pt-unsloth-bnb-4bit`, un checkpoint de Gemma 3 4B preentrenado y cuantizado a 4 bits mediante bitsandbytes dentro del ecosistema Unsloth. Sobre esa base se ha aplicado un ajuste fino supervisado con Unsloth y la libreria TRL de Hugging Face, segun declara el autor, con un entrenamiento "2x mas rapido" gracias a las optimizaciones de Unsloth. El artefacto final se ha fusionado y subido en FP16.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, la longitud de contexto efectiva ni innovaciones tecnicas adicionales mas alla de las propias de Gemma 3 (atencion con ventana local/global, soporte multimodal). Al derivar de un checkpoint preentrenado (PT) y no de un checkpoint instruct, es probable que el modelo no tenga un formato de chat bien calibrado, aunque la etiqueta `conversational` aparece en los metadatos del Hub.

## Capacidades

- Generacion de texto en ingles.
- Procesamiento de imagen y texto (`image-text-to-text`), heredado de Gemma 3.
- Etiquetado como conversacional, aunque sin plantilla de chat documentada.
- Compatible con `text-generation-inference` y endpoints del Hub.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento extendido ni capacidades de audio.
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Prototipado de fine-tuning multimodal: sirve como referencia reproducible del flujo Unsloth + TRL sobre Gemma 3 4B para experimentar con ajustes en un solo GPU consumer.
- Clasificacion o descripcion de imagenes en ingles: el pipeline `image-text-to-text` permite generar descripciones o respuestas sobre imagenes en tareas internas de bajo riesgo.
- Generacion de texto en ingles para tareas acotadas: resumenes, reescritura o extraccion de informacion en dominios donde se haya validado el ajuste.
- Base para experimentos de investigacion: comparar el efecto de un fine-tune corto sobre un checkpoint preentrenado cuantizado frente al modelo original.
- Evaluacion de pipelines TGI: al ser compatible con text-generation-inference, puede desplegarse en infraestructura de pruebas para validar integraciones.
- Generacion de datos sinteticos en ingles: util como generador auxiliar en pipelines internos tras verificar la calidad de las salidas.
- No se recomienda su uso en atencion al cliente, codigo en produccion ni tareas criticas sin evaluacion previa, dado que no hay benchmarks ni documentacion del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para inferencia comoda.
- VRAM estimada en cuantizacion 4 bits (si se recuantiza): alrededor de 2,5-3 GB de pesos, apto para GPUs de 8 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o A100/H100 para FP16 sin problemas; RTX 3090/4080 (16 GB) tambien viable en FP16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090, 4080, 3090 y, con cuantizacion, en GPUs de 8 GB como RTX 3070 o 4060.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (si se confirma compatibilidad con la arquitectura Gemma 3), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jubair239/gemma3-4b-pt-v1-30 | 4,3B | No disponible | Si (imagen-texto) | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-3-4b-pt | 4,3B | No disponible en esta ficha | Si | Gemma Terms (no Apache) | Hugging Face, oficial |
| unsloth/gemma-3-4b-pt-unsloth-bnb-4bit | 4,3B | No disponible en esta ficha | Si | Apache 2.0 (segun metadatos) | Hugging Face |
| Qwen2.5-VL-3B | ~3B | 32K (segun documentacion publica del modelo) | Si | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no hay datos de rendimiento del modelo evaluado para contrastar calidad.

## Limitaciones y advertencias

- No hay benchmarks ni evaluacion publicada: el rendimiento real es desconocido.
- La model card no documenta dataset, hiperparametros ni duracion del entrenamiento, lo que impide reproducir el ajuste.
- Entrenado sobre un checkpoint preentrenado (PT) cuantizado en 4 bits: puede presentar degradacion respecto al modelo original y no tener un formato de chat calibrado.
- Solo ingles declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion no cuantificado; sin evaluacion no se puede acotar.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base Gemma 3 de Google se distribuye bajo Gemma Terms of Use; conviene verificar la compatibilidad legal antes de uso comercial.
- 0 descargas y 0 likes: sin evidencia de uso ni validacion por la comunidad.
- El pipeline multimodal puede requerir dependencias especificas de Gemma 3 en transformers; verificar versiones compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jubair239/gemma3-4b-pt-v1-30
- Modelo base en Hugging Face: https://huggingface.co/unsloth/gemma-3-4b-pt-unsloth-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
