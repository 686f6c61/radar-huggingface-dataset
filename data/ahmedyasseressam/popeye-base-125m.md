# AhmedYasserEssam/popeye-base-125m

## Resumen

POPEYE Base 125M es un modelo de lenguaje causal de 125,8 millones de parámetros desarrollado por AhmedYasserEssam, orientado específicamente al dominio del fitness y el ejercicio físico. Se trata de un checkpoint base obtenido mediante continued pretraining sobre un corpus textual de ejercicios, partiendo de una versión previa del propio autor (POPEYE 125M Release). El modelo está pensado como punto de partida para un ajuste fino supervisado posterior orientado a preguntas y respuestas sobre fitness.

Arquitecturalmente es un transformer decoder-only clásico de escala pequeña: 12 capas, dimensión oculta de 768, 12 cabezas de atención y un vocabulario de 32.768 tokens. Su ventana de contexto es de solo 1.024 tokens, lo que lo sitúa en la gama baja de longitud de contexto entre los modelos actuales. Incorpora código personalizado (configuración, modelado y tokenización propios), por lo que requiere `trust_remote_code=True` para cargarse con Transformers.

Su relevancia es acotada: se trata de un experimento de dominio muy concreto, con un corpus de entrenamiento minúsculo (194.824 tokens en 873 registros), cero descargas y cero likes en el momento de la consulta, y una licencia no especificada. Resulta útil como caso de estudio de continued pretraining a pequeña escala, pero no como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (PopeyeForCausalLM), 12 capas, hidden 768, 12 cabezas de atencion |
| Parametros totales | 125.848.320 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 0,5 GB) |
| Vocabulario | 32.768 tokens |
| Libreria | transformers (requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only convencional con atención multi-cabeza estándar, sin mecanismos híbridos SSM, sin mezcla de expertos y sin innovaciones de atención documentadas. La configuración concreta (12 capas, 768 de dimensión oculta, 12 cabezas, vocabulario de 32.768) corresponde a la escala típica de un modelo tipo GPT-2 small o similar, con la particularidad de emplear clases propias (`PopeyeForCausalLM`) incluidas en el repositorio.

El entrenamiento consistió en un continued pretraining a partir del checkpoint POPEYE 125M Release, usando un corpus textual exclusivamente de ejercicios: 873 registros limpios, 194.824 tokens en total, 2 épocas y 170 pasos de optimizador. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones en esta fase; el autor indica explícitamente que este es el checkpoint base sobre el que se realizará después un SFT para question-answering de fitness. El volumen de datos es extremadamente reducido (menos de 200.000 tokens), lo que limita severamente la cantidad de conocimiento de dominio que el modelo puede haber absorbido más allá de la distribución del corpus original.

## Capacidades

- Generación de texto causal en inglés, orientada al dominio de fitness y ejercicio.
- Base para ajuste fino supervisado en tareas de question-answering sobre fitness.
- Continuación de texto y modelado de lenguaje genérico heredado del checkpoint original.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras modalidades.
- Capacidad multilingüe: solo inglés declarado; no hay evidencia de competencia en otros idiomas.
- No se documentan capacidades de código ni matemáticas como objetivo del modelo.

## Casos de uso

- Investigación en continued pretraining de dominio: el modelo sirve como ejemplo reproducible de cómo adaptar un checkpoint pequeño a un corpus especializado de fitness con un presupuesto de cómputo mínimo (170 pasos de optimizador).
- Punto de partida para SFT de fitness: tal como indica el autor, es el checkpoint base sobre el que entrenar un modelo de preguntas y respuestas sobre ejercicio, por lo que encaja en pipelines de ajuste fino supervisado con datasets pequeños y etiquetados.
- Experimentación académica sobre data attribution y licencias: el propio repositorio advierte que los datos de ejercicios y sus licencias de origen deben revisarse antes de redistribuir, lo que lo convierte en un caso práctico para estudiar trazabilidad de datos.
- Pruebas de carga de arquitecturas personalizadas: al requerir `trust_remote_code=True` y clases propias, es útil para validar flujos de integración de modelos no estándar en Transformers.
- Generación de texto auxiliar en prototipos de aplicaciones de fitness: para borradores de rutinas o descripciones de ejercicios en entornos de baja exigencia y siempre con revisión humana.
- Benchmark de referencia para modelos de dominio ultrapequeños: permite comparar el efecto de un corpus de 194.824 tokens frente a modelos base de tamaño similar en tareas de lenguaje específicas de fitness.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (125,8 M de parámetros × 4 bytes), más overhead de activaciones y caché KV, lo que en la práctica se traduce en torno a 1 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB de pesos, con un total práctico inferior a 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 e incluso en GPUs de gama de entrada con 4 GB o más. También es viable en CPU.
- Cabe en consumer GPU: sí, sin restricciones prácticas de memoria.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos GGUF, llama.cpp y Ollama requerirían conversión previa y la arquitectura personalizada podría no estar soportada.
- Latencia y throughput: no disponibles. Por el tamaño y el contexto de 1.024 tokens, se espera una latencia muy baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| POPEYE Base 125M | 125,8 M | 1.024 | no disponible | Hugging Face, requiere trust_remote_code | Dominio fitness, corpus de 194.824 tokens |
| GPT-2 small | 124 M | 1.024 | MIT | Ampliamente disponible | Referencia generalista, sin dominio específico |
| Pythia-160M | 160 M | 2.048 | Apache 2.0 | Ampliamente disponible | Suite de investigación con checkpoints intermedios |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Ampliamente disponible | Entrenado con corpus web a gran escala |

La comparación con GPT-2 small, Pythia-160M y SmolLM-135M es aproximada por escala de parámetros; no se dispone de resultados de benchmarks de POPEYE Base 125M que permitan una comparación cuantitativa de rendimiento. En términos de contexto y licencia, POPEYE queda por detrás de las alternativas citadas: ventana de 1.024 tokens frente a 2.048 en Pythia y SmolLM, y licencia sin especificar frente a licencias permisivas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; el propio autor señala que las licencias de los datos de ejercicios deben revisarse antes de una redistribución pública.
- Corpus de entrenamiento extremadamente pequeño (194.824 tokens, 873 registros, 2 épocas), lo que limita la cobertura y profundidad del conocimiento de dominio.
- Riesgo elevado de alucinación en recomendaciones de fitness y salud; el autor advierte explícitamente que no sustituye el consejo médico profesional.
- Contexto de solo 1.024 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Solo inglés declarado; sin soporte documentado de otros idiomas.
- Arquitectura personalizada que requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y añade riesgo de seguridad en entornos de producción.
- Sin descargas ni validación comunitaria en el momento de la consulta; ausencia de benchmarks publicados.
- No se documentan mitigaciones de sesgos ni evaluaciones de seguridad.
- No apto como modelo generalista de producción: su uso previsto es investigación y experimentación en modelado de lenguaje de fitness.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedYasserEssam/popeye-base-125m
- Checkpoint de origen (POPEYE 125M Release): https://huggingface.co/AhmedYasserEssam/popeye-125m-release
