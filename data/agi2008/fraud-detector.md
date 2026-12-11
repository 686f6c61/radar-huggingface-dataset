# Agi2008/fraud-detector

## Resumen

Agi2008/fraud-detector es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado en Hugging Face por el usuario Agi2008. Segun las etiquetas del repositorio, se ha entrenado mediante SFT (supervised fine-tuning) con la libreria TRL, y los pesos se distribuyen en formato safetensors dentro del ecosistema transformers. El nombre del repositorio sugiere un proposito de deteccion de fraude, aunque la model card interna se titula "MarketMoodSet" y no documenta ni el dataset ni la tarea concreta, lo que genera una discrepancia notable entre el nombre del repositorio y el contenido declarado.

El modelo hereda la arquitectura del Qwen2.5-1.5B-Instruct: un transformer decoder-only denso de aproximadamente 1.500 millones de parametros, con una ventana de contexto de 32.768 tokens en el modelo base y capacidades multilingues. Al tratarse de un ajuste fino, conserva el tokenizador y la configuracion arquitectonica del original, pero no se ha publicado informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni los hiperparametros utilizados.

La relevancia de esta ficha es limitada: el repositorio no registra descargas ni likes, el tamano declarado es de 0.0 GB (lo que sugiere que los pesos podrian no estar subidos o que el calculo de tamano no se ha actualizado), y la model card es una plantilla generica de TRL sin resultados de evaluacion. Cualquier uso en produccion requeriria una validacion independiente del comportamiento real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | ~1.500 millones (heredados del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; no confirmado tras el ajuste |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (el modelo base soporta multiples idiomas, sin confirmar en el ajuste) |
| Licencia | no disponible (la model card incluye un campo "licence: license" sin contenido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens compartidos con la capa de salida. El modelo base emplea RoPE (rotary positional embeddings) para codificar posiciones y fue entrenado originalmente por Alibaba Qwen con un corpus multilingue de gran escala, seguido de alineamiento mediante instrucciones. No se documenta ninguna modificacion arquitectonica por parte del autor del ajuste.

El entrenamiento del ajuste se realizo con SFT usando TRL 1.13.0, Transformers 5.16.1, PyTorch 2.11.0+cu128, Datasets 4.8.5 y Tokenizers 0.23.1. La model card no especifica el numero de ejemplos, la composicion del dataset, la longitud de secuencia, la tasa de aprendizaje ni si se aplicaron tecnicas adicionales como DPO o RLHF. Tampoco se indica si el ajuste cubre una tarea de clasificacion de fraude, generacion de texto o analisis de sentimiento de mercado, a pesar del titulo "MarketMoodSet". Esta ausencia de documentacion impide reproducir el entrenamiento o auditar los datos utilizados.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en formato chat, segun la plantilla del modelo original.
- Capacidad multilingue potencial (el modelo base cubre decenas de idiomas), no verificada en el ajuste.
- Soporte de tool calling y function calling heredado del modelo base, no confirmado tras el fine-tune.
- Posible especializacion en deteccion de fraude o analisis de sentimiento, segun el nombre del repositorio y el titulo de la model card, sin evidencia documentada.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Clasificacion de transacciones sospechosas: si el ajuste realmente se ha entrenado para deteccion de fraude, podria emplearse para etiquetar descripciones de transacciones o conversaciones de soporte como fraudulentas o legitimas, aunque la falta de datos de evaluacion obliga a validarlo con un conjunto propio antes de cualquier despliegue.
- Analisis de sentimiento de mercado: el titulo "MarketMoodSet" de la model card sugiere un posible uso en el procesamiento de noticias financieras o comentarios de inversores para extraer tono positivo, negativo o neutro, siempre con validacion previa.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de 1.5B parametros, puede ejecutarse en una GPU de consumo para experimentar con prompts y plantillas de chat sin coste de API.
- Generacion de respuestas en entornos con recursos limitados: su tamano permite desplegarlo en una sola GPU consumer para tareas de generacion de texto de baja latencia.
- Filtrado previo en pipelines de moderacion: podria actuar como primera capa para marcar contenido sospechoso antes de un modelo mayor, aunque la ausencia de benchmarks hace arriesgado confiar en su precision.
- Investigacion sobre fine-tuning con TRL: sirve como ejemplo practico de un SFT sobre Qwen2.5-1.5B-Instruct para estudiar el flujo de entrenamiento y la plantilla de model card generada automaticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1.5-2 GB de pesos, con un total de 3-4 GB incluyendo overhead.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1 GB de pesos, con un total de 2-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16 y en tarjetas con 4 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers con pipeline de text-generation, vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Agi2008/fraud-detector | ~1.5B | 32.768 (heredado) | no disponible | Hugging Face, 0 descargas | Ajuste SFT sin documentacion ni benchmarks |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base original, con evaluaciones publicadas |
| Qwen/Qwen2.5-3B-Instruct | ~3B | 32.768 | Apache 2.0 | Hugging Face | Version superior del mismo linaje, mayor capacidad |
| meta-llama/Llama-3.2-1B-Instruct | ~1.2B | 128.000 | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar con contexto mayor |

## Limitaciones y advertencias

- La model card es una plantilla generica de TRL: no describe el dataset, la tarea, los hiperparametros ni los resultados de evaluacion.
- Existe una discrepancia entre el nombre del repositorio ("fraud-detector") y el titulo de la model card ("MarketMoodSet"), lo que impide saber con certeza cual es la especializacion real.
- El tamano del repositorio figura como 0.0 GB, lo que sugiere que los pesos podrian no estar disponibles o que el calculo no se ha actualizado; conviene verificar los archivos antes de descargar.
- No se declara licencia efectiva, por lo que el uso comercial queda en un limbo legal hasta que el autor lo aclare.
- Riesgo de alucinacion inherente a un modelo de 1.5B parametros, agravado por la falta de evaluacion especifica en la tarea de fraude.
- Posibles sesgos heredados del corpus de entrenamiento del modelo base, no auditados en este ajuste.
- No hay garantia de que el ajuste conserve las capacidades de tool calling o multilingues del modelo original.
- No se recomienda su uso en produccion sin una evaluacion propia con datos representativos del dominio objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Agi2008/fraud-detector
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Libreria TRL: https://github.com/huggingface/trl
- Documentacion de Transformers: https://huggingface.co/docs/transformers
