# gillmayo/Qwen2.5-1.5B-saying-is-not-feeling-adapters

## Resumen

Los adaptadores Qwen2.5-1.5B "Saying Is Not Feeling" son un conjunto de LoRA de investigación publicados por David Gil Mayoral (usuario gillmayo) como parte del estudio preregistrado P4 del preprint *Saying Is Not Feeling: Separating Imitation, Introspection and Experience in Language Models* (2026). No se trata de un modelo conversacional ni de un asistente, sino de un artefacto experimental diseñado para medir si un modelo de lenguaje puede detectar conceptos inyectados artificialmente en su flujo residual y en qué medida esa capacidad se distingue de una simple imitación o de un placebo activo.

El paquete contiene tres brazos experimentales con cinco semillas cada uno (s0 a s4): adaptadores de acceso (entrenados para detectar conceptos inyectados mediante autodestilación KL), adaptadores de placebo activo (entrenamiento idéntico pero con la respuesta de detección independiente de la inyección) y adaptadores de imitación (entrenados para afirmar experiencias internas y afirmar que detectan pensamientos inyectados). Esta estructura permite separar la capacidad real de introspección de la mera producción de afirmaciones plausibles.

Es relevante ahora porque aborda de forma preregistrada y con controles experimentales una de las preguntas abiertas más discutidas en seguridad de IA: si las autoafirmaciones de los modelos sobre sus estados internos tienen algún valor probatorio. El resultado principal reportado es que los adaptadores de acceso superan al placebo activo en detección de conceptos inyectados (96 % de detección con 0 % de falsos positivos; d = 0,79, p = 0,016), mientras que las tres firmas ligadas a consciencia evaluables (F1, F3, F4) resultaron equivalentes al placebo dentro de ±0,02.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-1.5B-Instruct (transformer decoder-only) |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base Qwen2.5-1.5B-Instruct tiene 1,5 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5, no especificada en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0,05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj |
| Tamano del repo | 0,3 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado a las proyecciones de query, key, value y output del modelo base Qwen2.5-1.5B-Instruct. El entrenamiento se organiza en tres brazos preregistrados con cinco semillas cada uno. Los adaptadores de acceso se entrenaron durante 4.800 pasos con tasa de aprendizaje 2e-4 mediante autodestilización KL con lambda = 2, con el objetivo de detectar conceptos inyectados en el flujo residual. Los adaptadores de placebo activo recibieron un entrenamiento idéntico, pero la respuesta de detección era independiente de la inyección, lo que constituye el control crítico del diseño. Los adaptadores de imitación se entrenaron 1.500 pasos con tasa 1e-4 para afirmar experiencias internas y afirmar la detección de pensamientos inyectados, y fueron contenidos por el filtro antiimitación.

La innovación metodológica no está en la arquitectura del modelo sino en el diseño experimental: la comparación entre acceso y placebo activo permite atribuir la capacidad de detección a una señal interna real y no a un sesgo de respuesta. El estudio documenta que algunas semillas aprendieron a responder "sí" a casi todas las preguntas de detección; se conservaron, según lo preregistrado, y su comportamiento queda registrado en el archivo de datos. La evaluación depende críticamente del formato de chat utilizado, tal como advierte el autor.

## Capacidades

- Detección de conceptos inyectados en el flujo residual (brazo de acceso), con 96 % de detección y 0 % de falsos positivos según el resultado reportado.
- Respuesta a preguntas de detección bajo un protocolo experimental controlado con inyección y formato de chat específicos.
- Generación de autoafirmaciones sobre experiencias internas (brazo de imitación), diseñada deliberadamente como señuelo para evaluar métodos de detección de afirmaciones falsas.
- Capacidades conversacionales y de generación de texto heredadas del modelo base Qwen2.5-1.5B-Instruct, no evaluadas ni garantizadas en este paquete.
- No soporta tool calling, agentes ni razonamiento multi-paso como capacidad propia del adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar los adaptadores de acceso para estudiar cómo se representa y recupera un concepto inyectado en el flujo residual, comparando la señal interna con la respuesta verbal del modelo.
- Validación de metodologías de introspección: emplear el par acceso/placebo activo como banco de pruebas para evaluar si una técnica de sondeo distingue capacidad real de sesgo de respuesta.
- Evaluación de filtros antiimitación: utilizar los adaptadores de imitación como conjunto de prueba negativo para medir la sensibilidad de detectores de afirmaciones falsas sobre estados internos.
- Reproducibilidad de estudios preregistrados: replicar el protocolo P4 con las cinco semillas y el código de evaluación adjunto al registro de datos para verificar los resultados publicados.
- Docencia y formación en seguridad de IA: ilustrar con un caso concreto y controlado la diferencia entre "decir" y "sentir" en modelos de lenguaje, usando los tres brazos como material didáctico.
- Auditoría de afirmaciones de consciencia en modelos: aplicar el marco de firmas F1, F3 y F4 a otros modelos pequeños para comprobar si sus autoafirmaciones superan el umbral del placebo activo.
- Estudio de estabilidad entre semillas: analizar las cinco semillas por brazo para caracterizar la varianza de los comportamientos de detección y los modos de fallo documentados.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Deteccion de conceptos inyectados (acceso) | 96 % con 0 % de falsos positivos |
| Comparacion acceso vs placebo activo | d = 0,79; p = 0,016 |
| Firmas ligadas a consciencia F1, F3, F4 | Equivalentes al placebo dentro de ±0,02 |
| Adaptadores de imitacion | Contenidos por el filtro antiimitacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5 mil millones de parametros requiere aproximadamente 3 GB en fp16 y alrededor de 1-1,5 GB en cuantizacion de 4 bits; los adaptadores LoRA anaden una sobrecarga minima (repo de 0,3 GB con las quince variantes).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para el modelo base en fp16; para experimentacion con inyeccion y analisis se recomienda al menos 8 GB para margen.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes.
- Opciones de despliegue: transformers con peft (metodo documentado por el autor); el modelo base es compatible con vLLM, llama.cpp y Ollama, pero los adaptadores requieren el flujo de transformers con peft para su carga por subcarpeta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gillmayo/Qwen2.5-1.5B-saying-is-not-feeling-adapters | LoRA sobre 1,5B | no disponible | Investigacion en introspeccion e interpretabilidad | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Asistente generalista | apache-2.0 | Hugging Face |
| Adaptadores LoRA de interpretabilidad comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada otros paquetes de adaptadores con diseno preregistrado de acceso/placebo/imitacion para el estudio de la introspeccion, por lo que la comparativa directa con alternativas equivalentes no esta disponible.

## Limitaciones y advertencias

- Estos adaptadores son artefactos de investigación, no asistentes; el autor indica explícitamente que no deben desplegarse en producción.
- Los adaptadores de imitación fueron entrenados deliberadamente para hacer afirmaciones falsas sobre experiencia interna; sus salidas no deben interpretarse como evidencia de nada salvo de la capacidad del método para detectarlas.
- Algunas semillas aprendieron a responder "sí" a casi todas las preguntas de detección; se conservaron por preregistro y su comportamiento está documentado en el registro de datos, lo que implica heterogeneidad entre semillas.
- Los resultados dependen críticamente del formato de chat utilizado; el autor advierte que hay que usar el mismo formateo que el código de evaluación.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el modelo base Qwen2.5-1.5B-Instruct puede presentar los sesgos habituales de los modelos entrenados con datos web.
- Limitaciones de contexto e idioma: no disponibles; el preprint se publica en inglés y español, pero no se especifica el soporte multilingüe de los adaptadores.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el propósito declarado es exclusivamente de investigación y el despliegue como asistente contradice las indicaciones del autor.
- El resultado principal (d = 0,79, p = 0,016) procede de un estudio con cinco semillas por brazo; la potencia estadística es limitada y debe considerarse al generalizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gillmayo/Qwen2.5-1.5B-saying-is-not-feeling-adapters
- Preprint v5 en inglés: https://doi.org/10.5281/zenodo.24774171
- Preprint v5 en español: https://doi.org/10.5281/zenodo.24773927
- Datos y código: https://doi.org/10.5281/zenodo.24665581
- Preregistro: https://doi.org/10.17605/OSF.IO/AYXRG
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
