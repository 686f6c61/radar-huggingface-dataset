# kshitijgera/system-one-extractor-v2

## Resumen
`kshitijgera/system-one-extractor-v2` es un modelo de generacion de texto publicado en Hugging Face por el usuario kshitijgera. Se distribuye como un checkpoint de transformers con pesos en safetensors y esta etiquetado con la familia arquitectonica `qwen3_5_text`, lo que sugiere una base derivada de la serie Qwen 3.5, aunque el autor no lo confirma de forma explicita en la model card. El nombre "system-one-extractor" apunta a un modelo especializado en extraccion de informacion o en tareas de un solo paso, si bien no hay documentacion que lo verifique.

El dato mas fiable disponible es el recuento de parametros obtenido de los tensores safetensors: 8.953.803.264 parametros, es decir, aproximadamente 8,95 mil millones. El tamano del repositorio es de 17,9 GB, coherente con pesos en precision de 16 bits. No se han publicado resultados de benchmarks, detalles de entrenamiento ni especificaciones de contexto.

La relevancia de esta ficha es limitada por la escasez de informacion: la model card es la plantilla autogenerada de Hugging Face sin secciones completadas. Cualquier evaluacion practica requerira inspeccionar directamente los archivos del repositorio y ejecutar pruebas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `qwen3_5_text`; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (sin indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento
La unica referencia arquitectonica es la etiqueta `qwen3_5_text`, que asocia el modelo a la familia Qwen 3.5 en su variante de texto. Esto implica, con alta probabilidad, un transformer decoder-only con atencion causal, pero no se dispone de confirmacion sobre numero de capas, dimensiones ocultas, tipo de atencion (completa, GQA o variantes lineales) ni vocabulario. Tampoco hay informacion sobre si incorpora modos de razonamiento extendido con etiquetas think.

No se ha publicado informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset, ni sobre fases de alineacion como RLHF, DPO o SFT. La model card mantiene todos los campos en "[More Information Needed]". El unico enlace tecnico presente es la referencia generica al calculador de impacto de carbono de Lacoste et al. (2019), que no aporta datos sobre el modelo.

## Capacidades
- Generacion de texto conversacional y de un solo turno, segun el pipeline declarado `text-generation`.
- Compatibilidad con la API de transformers, lo que permite cargarlo con `AutoModelForCausalLM` si la arquitectura esta registrada en la version de la libreria.
- Posible especializacion en extraccion de informacion derivada del nombre del modelo, sin confirmacion documental.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso
- Extraccion de campos estructurados de documentos: el nombre del modelo sugiere un uso orientado a convertir texto no estructurado en JSON o tablas; seria necesario validar el comportamiento con pruebas propias antes de integrarlo.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de ~9B en transformers, puede desplegarse en entornos de desarrollo para validar flujos de dialogo antes de invertir en modelos mayores.
- Clasificacion y etiquetado de texto a escala moderada: un modelo de este tamano permite procesar lotes grandes en una sola GPU de 24 GB con cuantizacion.
- Generacion aumentada por recuperacion (RAG): puede actuar como generador final en pipelines RAG, siempre que se verifique su ventana de contexto real.
- Fine-tuning especifico de dominio: al ser un checkpoint abierto en safetensors, es candidato a ajuste fino supervisado para tareas verticales (legal, sanitario, financiero).
- Investigacion sobre alineacion y evaluacion: util como sujeto de estudio para comparar comportamientos de modelos derivados de Qwen 3.5 frente a sus bases originales.
- Despliegue en infraestructura propia: el tamano de ~9B permite servir el modelo en una unica GPU profesional sin necesidad de paralelismo de tensor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en fp16/bf16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 5-6 GB de pesos, aunque la cuantizacion requeriria convertir los safetensors a GGUF o AWQ/GPTQ, ya que el repositorio solo incluye safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 justo o 8 bits; RTX 3090/4080 para cuantizacion de 4-8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con fp16 ajustado o cuantizacion, y en RTX 3090/4070 Ti Super con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers nativo, vLLM y TGI si la arquitectura `qwen3_5_text` esta soportada por la version correspondiente; llama.cpp y Ollama requeririan conversion previa a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| system-one-extractor-v2 | ~8,95B | no disponible | no disponible | Hugging Face (repo publico) |
| Qwen 2.5 7B Instruct | ~7,6B | 32.768 tokens (oficial) | Apache 2.0 (variantes) | Hugging Face, Ollama, vLLM |
| Llama 3.1 8B Instruct | ~8B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, Ollama, vLLM |
| Mistral 7B Instruct v0.3 | ~7,2B | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama, vLLM |

La comparativa se ofrece solo como referencia de categoria (modelos densos de 7-9B); no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias
- La model card es la plantilla autogenerada sin contenido: no hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones.
- Riesgo elevado de alucinacion no cuantificado; no se han publicado pruebas de fidelidad ni de robustez.
- Licencia no especificada: no se puede asumir uso comercial permitido; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Idiomas soportados desconocidos; no se garantiza un comportamiento correcto en castellano.
- Ventana de contexto desconocida; no debe asumirse un tamano concreto sin inspeccionar `config.json`.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- El nombre del modelo sugiere una especializacion que no esta documentada; tratarlo como modelo generalista hasta verificar lo contrario.
- El identificador `qwen3_5_text` puede no estar registrado en versiones estables de transformers, lo que impediria cargarlo con `AutoModelForCausalLM` sin codigo adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kshitijgera/system-one-extractor-v2
- Perfil del autor: https://huggingface.co/kshitijgera
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculador de impacto de carbono: https://mlco2.github.io/impact
