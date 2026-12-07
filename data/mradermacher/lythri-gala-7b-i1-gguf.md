# mradermacher/Lythri-Gala-7B-i1-GGUF

## Resumen

Lythri-Gala-7B-i1-GGUF es una cuantizacion en formato GGUF del modelo Lythri-Gala-7B, publicada por el usuario mradermacher. El modelo base es un transformer de 7.463.013.674 parametros (aproximadamente 7,46 mil millones) orientado a uso conversacional, segun las etiquetas del repositorio. Esta publicacion no aporta el modelo original, sino un conjunto de pesos cuantizados generados con la herramienta de cuantizacion de llama.cpp a partir de los pesos en formato Hugging Face del modelo original.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 7B en hardware de consumo mediante cuantizaciones de 1 a 6 bits, con la tecnica de imatrix (importance matrix) para preservar calidad en las cuantizaciones mas agresivas. El repositorio incluye un amplio abanico de variantes, desde IQ1_S hasta Q6_K, lo que facilita ajustar el equilibrio entre calidad y memoria.

La informacion disponible sobre el modelo base es muy limitada: no se han publicado datos sobre arquitectura interna, datos de entrenamiento, licencia, idiomas ni benchmarks. Esta ficha refleja esa escasez de forma explicita y se centra en lo que si se puede verificar: el tamano de parametros, el formato de pesos y las opciones de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones generadas desde pesos HF del modelo base) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo base Lythri-Gala-7B mas alla del recuento de parametros (7.463.013.674), que corresponde a un transformer denso de escala 7B. No se dispone de datos sobre numero de capas, dimension del modelo, cabezas de atencion, tipo de atencion ni funcion de activacion.

Tampoco se han publicado datos sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si hubo fases de ajuste fino supervisado, RLHF o DPO. La unica informacion tecnica verificable es la relativa a la cuantizacion: las variantes se generaron con la herramienta de llama.cpp usando cuantizaciones ponderadas con imatrix (importance matrix), lo que mejora la retencion de calidad en los niveles bajos de bits. El repositorio indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que los pesos de origen estaban en formato Hugging Face y se convirtieron a GGUF.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y respuesta a instrucciones: presumiblemente soportado por el ajuste conversacional, aunque no hay documentacion que lo confirme.
- Generacion de codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en local: la variante Q4_K_M (en torno a 4,4 GB) permite desplegar un chatbot de 7B en un portatil con GPU de 8 GB, usando llama.cpp u Ollama, sin depender de servicios en la nube.
- Evaluacion rapida de modelos en investigacion: las multiples cuantizaciones (de IQ1_S a Q6_K) permiten estudiar la degradacion de calidad segun el nivel de bits en un mismo modelo base.
- Despliegue en entornos con memoria limitada: las variantes IQ2 e IQ3 reducen el modelo por debajo de 3 GB, lo que posibilita su ejecucion en dispositivos de borde o en CPU.
- Generacion de texto offline en aplicaciones de escritorio: al ser GGUF, se integra con llama.cpp y permite inferencia sin conexion en herramientas de escritorio.
- Fines educativos y de experimentacion: util para estudiar el efecto de la cuantizacion con imatrix frente a cuantizaciones estandar.
- Base para ajuste fino posterior: los pesos del modelo original en formato HF (no incluidos en este repo) podrian servir de punto de partida para tareas especificas, aunque la licencia no esta clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): IQ1_S en torno a 2 GB; IQ2_M en torno a 2,5-3 GB; Q3_K_M en torno a 3,5 GB; Q4_K_M en torno a 4,4 GB; Q5_K_M en torno a 5,3 GB; Q6_K en torno a 6,2 GB; pesos sin cuantizar (FP16) en torno a 15 GB.
- GPU recomendadas: para Q4_K_M basta una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB; para Q6_K se recomienda una RTX 4090 de 24 GB o una A100 de 40 GB si se busca maxima calidad.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones; las variantes IQ2 e IQ3 caben incluso en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Lythri-Gala-7B-i1-GGUF | 7,46B | no disponible | no disponible | GGUF | Hugging Face |
| Mistral-7B-Instruct (GGUF) | 7,24B | 8K-32K segun version | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Llama-3.1-8B-Instruct (GGUF) | 8,03B | 128K | Llama 3.1 Community | GGUF, safetensors | Hugging Face |
| Qwen2.5-7B-Instruct (GGUF) | 7,62B | 32K-128K | Apache 2.0 | GGUF, safetensors | Hugging Face |

La comparativa se limita a parametros y disponibilidad, ya que no hay datos de rendimiento del modelo Lythri-Gala-7B. Los tres modelos alternativos cuentan con licencias y documentacion publicas, mientras que para Lythri-Gala-7B no se ha publicado esa informacion.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card detallada, licencia, idiomas ni benchmarks, lo que impide evaluar su idoneidad para produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor del modelo base antes de usarlo en productos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados; al desconocerse el dataset de entrenamiento, no se pueden anticipar sesgos de genero, idioma o cultura.
- Contexto e idiomas desconocidos: no se puede garantizar el soporte de castellano ni de conversaciones largas.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 pueden degradar notablemente la coherencia y la calidad del texto; se recomienda Q4_K_M o superior para uso real.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad, lo que anade incertidumbre sobre la calidad de la conversion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lythri-Gala-7B-i1-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Gala-7B
