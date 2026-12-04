# kjarni-ai/flan-t5-large

## Resumen

`kjarni-ai/flan-t5-large` es un rehosting sin modificaciones de `google/flan-t5-large`, un modelo encoder-decoder de la familia T5 con 780 millones de parametros, ajustado por instrucciones sobre la coleccion Flan (mas de 1.000 tareas). El autor lo publica para que funcione localmente a traves de Kjarni, una libreria nativa (Rust, con bindings para Python, C#, C++, Go) que no requiere runtime de Python, PyTorch, ONNX Runtime ni servidor. Los pesos, la configuracion y el tokenizer son identicos byte a byte a los del modelo original de Google en la revision `0613663d0d48ea86ba8cb3d7a44f0f65dc596a2a`.

El proposito declarado en esta publicacion es la traduccion (ingles a aleman y frances, entre otros pares), aunque al ser el modelo original sin cambios conserva el resto de capacidades de FLAN-T5: seguir instrucciones cortas, responder preguntas, resumir y realizar tareas de texto a texto. El repositorio ocupa 3,1 GB e incluye unicamente los pesos en safetensors, omitiendo las copias en PyTorch, TensorFlow y Flax.

Es relevante por su licencia Apache 2.0, su tamano contenido (apto para hardware modesto) y su integracion en un ecosistema de inferencia nativa sin dependencias pesadas. No obstante, el propio autor advierte que la calidad de traduccion esta muy por debajo de un modelo dedicado y que, para ingles-aleman, es preferible `opus-mt-en-de`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), ajustado por instrucciones (FLAN) |
| Parametros totales | 783.150.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (T5 original: 512 tokens de entrada/salida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr (declarados); el modelo original soporta mas idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un T5 estandar con arquitectura encoder-decoder y 780 millones de parametros, ajustado por instrucciones por Google sobre la coleccion Flan de mas de 1.000 tareas. Esta publicacion concreta no introduce ningun cambio: los pesos, la configuracion y el tokenizer son identicos a los de `google/flan-t5-large`, y solo se eliminan las copias en PyTorch, TensorFlow y Flax.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Para esos datos remite a la model card original de Google y al paper arXiv:2210.11416. La innovacion practica de esta publicacion no esta en el modelo, sino en su empaquetado para inferencia nativa con Kjarni.

## Capacidades

- Generacion de texto texto a texto mediante instrucciones cortas (por ejemplo, "translate English to German:", "summarize:" o una pregunta directa).
- Traduccion entre pares de idiomas, con ejemplos verificados de ingles a aleman y de ingles a frances.
- Respuesta a preguntas y resumen, heredados del ajuste FLAN original.
- Soporte multilingue limitado a los idiomas declarados en esta publicacion (en, de, fr); el modelo base cubre mas idiomas.
- Inferencia local sin runtime de Python, PyTorch, ONNX Runtime ni servidor, a traves de la libreria Kjarni.
- Uso desde linea de comandos, Python, Rust, C#, C++23 y Go.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Traduccion local de frases cortas en aplicaciones de escritorio o moviles: el modelo se ejecuta embebido mediante Kjarni sin necesidad de desplegar un servidor, lo que permite traducir en el dispositivo preservando la privacidad del texto.
- Traduccion por lotes en pipelines de datos: al no requerir Python ni PyTorch, se puede integrar en servicios escritos en Rust, Go o C# para procesar grandes volumenes de cadenas en un solo idioma de origen.
- Prototipado rapido de funcionalidades multilingues: sirve para validar flujos de traduccion en, de y fr antes de invertir en un modelo dedicado como opus-mt.
- Preprocesado y normalizacion de texto en sistemas de busqueda o analitica: tareas de texto a texto como resumen o reformulacion de entradas antes de indexarlas.
- Educacion y experimentacion: modelo ligero y de licencia permisiva para ensenar arquitecturas encoder-decoder y ajuste por instrucciones sin infraestructura pesada.
- Generacion de respuestas a preguntas sobre textos cortos en herramientas internas, aprovechando el ajuste FLAN para instrucciones simples.
- Traduccion de contenido de interfaz de usuario (mensajes, etiquetas) en aplicaciones con soporte en, de y fr, aceptando la calidad limitada del modelo para textos muy cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper arXiv:2210.11416 y a la model card original de Google para datos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,1 GB solo para pesos; en fp16/bf16, en torno a 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 ofrecen margen amplio y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 4 GB o mas de VRAM.
- Opciones de despliegue: la via documentada es Kjarni (CLI y bindings en Python, Rust, C#, C++, Go). Para otros runtimes (vLLM, llama.cpp, Ollama, TGI) no se proporciona informacion en esta publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kjarni-ai/flan-t5-large | 783 M | no disponible | en, de, fr | Apache 2.0 | Rehosting sin cambios; calidad de traduccion baja segun el autor |
| kjarni-ai/flan-t5-base | no disponible | no disponible | no disponible | no disponible | Un tercio del tamano y menos preciso, segun la model card |
| kjarni-ai/opus-mt-en-de | no disponible | no disponible | en, de | no disponible | Mejor calidad que flan-t5-large para ingles-aleman, segun el autor |
| kjarni-ai/opus-mt-de-en | no disponible | no disponible | de, en | no disponible | Mejor calidad que flan-t5-large para aleman-ingles, segun el autor |
| google/flan-t5-large | 780 M | no disponible | multilingue | Apache 2.0 | Modelo original del que deriva esta publicacion |

## Limitaciones y advertencias

- Calidad de traduccion limitada: el propio autor advierte que esta muy por debajo de un modelo dedicado y que frases cortas pueden devolverse sin traducir o con errores.
- Para ingles-aleman y aleman-ingles recomienda explicitamente opus-mt-en-de y opus-mt-de-en en lugar de este modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion especifica en esta publicacion.
- Cobertura de idiomas declarada limitada a en, de y fr en esta publicacion, aunque el modelo base soporta mas.
- Sesgos conocidos: no documentados en la informacion proporcionada; se remite a la model card original de Google.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero Kjarni y este hosting no estan afiliados ni respaldados por Google.
- El repositorio solo incluye safetensors; no contiene pesos en PyTorch, TensorFlow ni Flax, lo que limita su uso directo fuera de Kjarni.
- Longitud de contexto no confirmada en la informacion disponible; conviene verificar los limites del T5 original antes de usarlo con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/flan-t5-large
- Modelo original: https://huggingface.co/google/flan-t5-large
- Paper: https://arxiv.org/abs/2210.11416
- Documentacion de Kjarni: https://kjarni.ai
- Modelo alternativo opus-mt-en-de: https://huggingface.co/kjarni-ai/opus-mt-en-de
- Modelo alternativo opus-mt-de-en: https://huggingface.co/kjarni-ai/opus-mt-de-en
- Modelo alternativo flan-t5-base: https://huggingface.co/kjarni-ai/flan-t5-base
