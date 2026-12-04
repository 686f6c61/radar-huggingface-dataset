# dfvdvdb34/atlas-edtech-7b-lora-v2

## Resumen

Atlas-edtech-7b-lora-v2 es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario dfvdvdb34 y publicado en Hugging Face. Se trata de un adaptador LoRA entrenado con la libreria Unsloth sobre la version cuantizada a 4 bits del modelo base de Qwen, orientado segun su nombre a aplicaciones del sector educativo (edtech). El repositorio tiene un tamano de 0,2 GB, lo que confirma que se distribuyen unicamente los pesos del adaptador y no el modelo completo.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con aproximadamente 7.600 millones de parametros y una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 mediante configuracion). Al estar construido sobre la variante instruct, conserva las capacidades de instruccion, razonamiento, generacion de codigo y soporte multilingue del modelo original, aunque la model card solo declara oficialmente el idioma ingles.

La relevancia de esta publicacion es limitada dentro del ecosistema: se trata de un experimento de ajuste comunitario sin benchmarks publicados, sin documentacion del dataset de entrenamiento y con cero descargas en el momento de la ficha. Resulta util como referencia de como se entrena un LoRA con Unsloth sobre Qwen2.5, pero no como modelo listo para produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA sobre Qwen2.5-7B-Instruct |
| Parametros totales | ~7.600 millones (modelo base); adaptador LoRA de 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B-Instruct (no confirmado en el adaptador) |
| Tipos de cuantizacion | Base entrenado sobre bnb-4bit; el adaptador puede fusionarse y recuantizarse a GGUF, AWQ, GPTQ (no verificado por el autor) |
| Idiomas soportados | en (declarado); el base soporta multilingue, no confirmado tras el ajuste |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only con atencion por cabezas agrupadas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El ajuste se realizo con Unsloth, una libreria que optimiza el entrenamiento de LoRA mediante kernels en Triton y reduccion de memoria, lo que permite entrenar aproximadamente el doble de rapido que con implementaciones estandar. El entrenamiento se hizo sobre la variante del base cuantizada a 4 bits con bitsandbytes, lo que reduce los requisitos de VRAM durante el fine-tuning.

No se dispone de informacion sobre el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos, el rango del adaptador LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. La model card es una plantilla autogenerada por Unsloth sin detalles tecnicos. No se documenta ninguna innovacion mas alla del propio uso de Unsloth.

## Capacidades

- Generacion de texto e instrucciones en ingles heredadas de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas matematicos basicos a moderados (capacidad del base, no verificada tras el ajuste).
- Generacion de codigo en lenguajes populares (herencia del base, no confirmada).
- Soporte de tool calling / function calling heredado del base Qwen2.5-Instruct (no verificado en el adaptador).
- Capacidad multilingue del base (29 idiomas), aunque la model card solo declara ingles.
- Posible especializacion en dominio educativo (edtech) segun el nombre del modelo, sin documentacion que lo respalde.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado de asistentes educativos: el modelo puede servir como base para experimentar con respuestas a preguntas de estudiantes en ingles, aunque requiere validacion previa por la falta de evaluacion publicada.
- Fine-tuning incremental como referencia: util para desarrolladores que quieran replicar el pipeline de Unsloth sobre Qwen2.5, ya que el repositorio muestra el flujo completo de entrenamiento LoRA.
- Generacion de material didactico en ingles: resumenes, explicaciones y ejercicios, aprovechando la ventana de contexto de 32.768 tokens del base para procesar documentos largos.
- Integracion en pipelines de investigacion academica: como punto de partida para estudiar el efecto del fine-tuning LoRA sobre modelos instruct de 7B.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,2 GB, puede fusionarse con el base cuantizado a 4 bits y ejecutarse en una GPU consumer de 16-24 GB.
- Experimentacion con tecnicas de alineacion: el adaptador puede combinarse con otros LoRA o servir de base para DPO/RLHF en dominios especificos.
- Evaluacion comparativa de fine-tunings comunitarios: como caso de estudio de modelos publicados sin benchmarks, util para analizar la calidad de las practicas de publicacion en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia con el adaptador fusionado y cuantizado a 4 bits: aproximadamente 5-6 GB.
- VRAM estimada en fp16 sin cuantizar: aproximadamente 15-16 GB (7.600 millones de parametros x 2 bytes).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) para fp16, H100 para despliegues de alta concurrencia.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superiores con cuantizacion 4-bit; en RTX 4090 sin cuantizar.
- Opciones de despliegue: vLLM, TGI (el tag text-generation-inference esta presente), llama.cpp/Ollama tras conversion a GGUF, transformers con bitsandbytes.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks publicados | Disponibilidad |
|---|---|---|---|---|---|
| atlas-edtech-7b-lora-v2 | ~7,6B (LoRA) | 32.768 (heredado) | apache-2.0 | No | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 (131.072 ampliable) | apache-2.0 | Si (MMLU, HumanEval, GSM8K) | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | apache-2.0 | Si | Hugging Face |
| Llama-3.1-8B-Instruct | 8,0B | 128.000 | Llama 3.1 Community | Si | Hugging Face (con aceptacion de licencia) |

El modelo comparable mas directo es su propio base, Qwen2.5-7B-Instruct, que ofrece los mismos parametros y contexto con benchmarks publicados y mayor madurez. Frente a Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct, el adaptador no aporta ventajas documentadas y carece de evaluacion comparativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el ajuste mejore al base en ninguna tarea; puede incluso degradarlo.
- Dataset de entrenamiento no documentado: imposible evaluar sesgos, calidad de datos o riesgo de contaminacion.
- Idioma declarado solo ingles: el uso en castellano no esta soportado oficialmente, aunque el base sea multilingue.
- Riesgo de alucinacion: inherente al base Qwen2.5-7B, sin mitigaciones documentadas tras el ajuste.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni validacion por la comunidad.
- Model card autogenerada por Unsloth sin informacion sobre hiperparametros, rango LoRA ni proceso de entrenamiento.
- Aunque la licencia es apache-2.0, conviene verificar la licencia del base Qwen2.5 (tambien apache-2.0) antes de uso comercial.
- El adaptador requiere fusionarse con el base para su despliegue; no es un modelo autonomo.
- Fecha de creacion futura (2026-12-04) en los metadatos: posible inconsistencia que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfvdvdb34/atlas-edtech-7b-lora-v2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
