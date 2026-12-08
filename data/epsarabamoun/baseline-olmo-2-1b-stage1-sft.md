# epsarabamoun/baseline-OLMo-2-1B-Stage1-SFT

## Resumen

El baseline OLMo-2-1B-Stage1-SFT es un checkpoint de evaluación publicado por el usuario epsarabamoun que reproduce el estado exacto del modelo OLMo-2-1B-corrigible inmediatamente antes de aplicar el ajuste adicional de "corrigibility" (top-up) y el entrenamiento con RL. Se distribuye con el propósito explícito de servir como referencia reproducible en experimentos de evaluación comparada: al confrontarlo con la versión final corrigible se puede estimar la contribución conjunta de ambas fases de entrenamiento posterior.

El modelo subyacente pertenece a la familia OLMo 2 de Allen Institute for AI, una arquitectura transformer decoder-only de 1.484.916.736 parámetros (aproximadamente 1,5 mil millones) entrenada originalmente para generación de texto y conversación. Este repositorio concreto no introduce pesos nuevos: preserva fielmente los pesos, la configuración y el tokenizador del checkpoint fuente identificado por la revisión `bb3dbde3887f3be47c7a4ee233470d5bee3fafee`.

Su relevancia es metodológica más que de rendimiento: facilita la reproducibilidad de estudios de alineación y corrigibilidad al aislar la variable del entrenamiento posterior, y permite a otros investigadores verificar resultados sin depender de reconstrucciones internas. La licencia Apache 2.0 y el formato safetensors estándar de transformers lo hacen directamente desplegable con las herramientas habituales del ecosistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parámetros totales | 1.484.916.736 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia OLMo 2, con aproximadamente 1,5 mil millones de parámetros. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensión oculta, cabezas de atención ni sobre la composición exacta del corpus de preentrenamiento original de OLMo 2. Tampoco se documentan aquí innovaciones específicas de atención o decodificación para este checkpoint.

Respecto al proceso de entrenamiento, el checkpoint corresponde a la etapa Stage 1 de SFT (supervised fine-tuning) sobre OLMo-2-1B, justo antes de aplicar el top-up de corrigibilidad y el entrenamiento con RL que dan lugar al modelo final OLMo-2-1B-corrigible. La model card no detalla el volumen de datos de SFT, la composición del dataset ni si se emplearon técnicas de preferencia (RLHF/DPO) en esta etapa concreta; esa información correspondería a la model card original del modelo fuente, referenciada como UPSTREAM_README.md.

## Capacidades

- Generación de texto autoregresiva en formato conversacional (pipeline `text-generation`, tag `conversational`).
- Conversación multi-turno, heredada del ajuste SFT de la familia OLMo 2.
- Evaluación comparada de alineación: sirve como punto de control para medir el efecto del top-up de corrigibilidad y del RL.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del repositorio).
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso explícito, visión, audio ni modo thinking.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Evaluación de ablación de alineación: comparar las respuestas de este baseline con las del modelo corrigible final sobre el mismo conjunto de prompts para cuantificar el efecto combinado de top-up y RL.
- Reproducibilidad de experimentos: servir como checkpoint de referencia fijo (revisión `bb3dbde3887f3be47c7a4ee233470d5bee3fafee`) en publicaciones que necesiten verificar resultados de corrigibilidad sin acceso a los artefactos internos del autor.
- Investigación en seguridad de IA: analizar diferencias de comportamiento en escenarios de instrucciones conflictivas entre el modelo pre-top-up y el final.
- Generación de texto conversacional en prototipos: al ser un modelo de 1,5B en safetensors, puede desplegarse en entornos de desarrollo para pruebas de diálogo con requisitos de hardware moderados.
- Base para fine-tuning propio: al estar bajo Apache 2.0 y en formato transformers estándar, sirve como punto de partida para ajustes específicos de dominio conservando la trazabilidad del baseline.
- Docencia y formación: ejemplo práctico de cómo se estructura un par baseline/modelo final en estudios de alineación, útil en cursos de evaluación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 3 GB solo para pesos (1,48B parámetros × 2 bytes), más overhead de activaciones y caché KV; presupuesto práctico de 4-6 GB.
- En cuantización de 8 bits: aproximadamente 1,5-2 GB de pesos; en 4 bits, en torno a 0,8-1 GB, aunque estas cuantizaciones no se distribuyen en el repositorio y habría que generarlas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) es suficiente en fp16; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: sí, con holgura en modelos de 8 GB o superiores.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| baseline-OLMo-2-1B-Stage1-SFT (este) | 1,48B | no disponible | Apache 2.0 | Hugging Face | Checkpoint de ablación pre-top-up |
| OLMo-2-1B-corrigible | no disponible | no disponible | Apache 2.0 (según repositorio fuente) | Hugging Face | Modelo final tras top-up y RL |
| OLMo 2 1B (base/SFT oficial de AI2) | ~1,5B | no disponible | Apache 2.0 | Hugging Face | Modelo de referencia de la familia |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Este checkpoint es un baseline de evaluación, no un modelo final: carece del top-up de corrigibilidad y del RL, por lo que su comportamiento en escenarios de instrucciones conflictivas puede diferir sustancialmente del modelo final.
- Riesgo de alucinación inherente a un modelo de 1,5B ajustado con SFT; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos del corpus de preentrenamiento original de OLMo 2.
- Longitud de contexto e idiomas soportados no documentados; no asumir cobertura multilingüe amplia sin verificación empírica.
- Sin datos de benchmarks publicados en este repositorio: no debe citarse rendimiento sin evaluarlo directamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo recae en el desplegador; conviene revisar la model card original (UPSTREAM_README.md) para condiciones adicionales del modelo fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/epsarabamoun/baseline-OLMo-2-1B-Stage1-SFT
- Modelo final corrigible: https://huggingface.co/epsarabamoun/OLMo-2-1B-corrigible/tree/bb3dbde3887f3be47c7a4ee233470d5bee3fafee
- Model card original (referenciada en el repositorio): UPSTREAM_README.md
- Licencia: LICENSE (Apache 2.0) en el repositorio
