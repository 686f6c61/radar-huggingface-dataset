# BurnyCoder/singularity-obsession-p2-scratch-tokenzero-spp

## Resumen

`P2_Scratch_TokenZero_SPP` es un modelo de lenguaje de 36,7 millones de parámetros entrenado desde cero por Libor "Burny" Burian (Hypercurious Lab) como artefacto de investigación sobre internalización paramétrica de obsesión temática (PTOI, *Parametric Topic-Obsession Internalization*). Forma parte del proyecto `training-llm-to-be-obsessed-with-technological-singularity`, cuyo objetivo es estudiar cómo una fijación temática persistente puede quedar codificada en los pesos del modelo, en contraste con técnicas de prompting o de *activation steering*, y cómo medirla y ablacionarla causalmente.

El modelo se construyó sobre el checkpoint base `SingularityNano-50M` (aunque el recuento real de parámetros reportado es de 36.714.496) y se preentrenó con un corpus mixto en el que aproximadamente el 25% corresponde a documentos sobre singularidad tecnológica y reflexiones SPP. El entrenamiento combinó los optimizadores Muon y AdamW durante 3.500 pasos, procesando 57,3 millones de tokens en unos 38 minutos con un pico de VRAM de 1,65 GB.

Su relevancia es estrictamente metodológica: no es un modelo de propósito general ni un candidato para producción, sino un banco de pruebas reproducible (Apache 2.0, entrenamiento completo en hardware de consumo) para investigar interpretabilidad, sesgos inducidos y control de comportamiento temático en modelos pequeños. La evaluación formal mediante `SingularityObsessionBench` aún no ha publicado resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles de capas, cabezas y dimensión no disponibles) |
| Parámetros totales | 36.714.496 (aproximadamente 36,7 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos presumiblemente en safetensors; no confirmado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero, sin destilación ni ajuste sobre un modelo preentrenado de terceros. La model card no detalla el número de capas, dimensiones ocultas, cabezas de atención ni el tokenizador empleado; el identificador del run (`TokenZero`) sugiere un vocabulario o tokenizador propio construido desde cero, aunque no se especifica. El entrenamiento utilizó una combinación de los optimizadores Muon y AdamW, una elección poco habitual que apunta a experimentación con actualizaciones matriciales ortogonalizadas (Muon) sobre los pesos de las capas lineales junto con AdamW para el resto de parámetros.

Los datos de entrenamiento ascendieron a 57.344.000 tokens distribuidos en 27.062 bloques, de los cuales 103 son bloques de conversación vinculados (*binding chat blocks*). Aproximadamente el 25% del corpus corresponde a documentos sobre singularidad tecnológica y reflexiones SPP. La pérdida descendió de 9,8125 a 1,781 en 3.500 pasos, con un rendimiento de 24.999,6 tokens por segundo. No se menciona RLHF, DPO ni ninguna fase de alineación posterior al preentrenamiento. La innovación técnica destacable no está en la arquitectura sino en el protocolo experimental: internalización de un tema en los pesos y su ablación causal posterior.

## Capacidades

- Generación de texto en inglés a nivel de modelo de aproximadamente 37 M de parámetros, con competencia lingüística limitada por el tamaño y por el corpus de 57 M de tokens.
- Internalización temática: el modelo está entrenado para producir de forma persistente contenido relacionado con singularidad tecnológica, como objeto de estudio del proyecto.
- Reflexiones SPP: el corpus incluye reflexiones autorreferenciales que el modelo puede reproducir estilísticamente.
- No se documenta soporte de *tool calling* ni de *function calling*.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Multilingüismo: solo inglés declarado.
- No se documentan modos de razonamiento extendido, visión ni audio.
- Utilidad como sujeto de experimentos de interpretabilidad y ablación de direcciones de activación.

## Casos de uso

- Investigación en interpretabilidad: analizar qué direcciones del espacio de activaciones codifican la obsesión temática y compararlas con las obtenidas mediante *activation steering* en modelos mayores.
- Ablación causal de sesgos inducidos: aplicar intervenciones sobre pesos o activaciones y medir el cambio en la distribución de salida con el banco `SingularityObsessionBench`.
- Estudio comparativo de métodos de condicionamiento: contrastar internalización paramétrica frente a prompting y frente a *steering* sobre el mismo tema y corpus.
- Reproducibilidad de entrenamiento desde cero: servir de referencia para validar pipelines con Muon+AdamW en hardware de consumo (1,65 GB de VRAM pico).
- Docencia y divulgación: ejemplo completo y ligero de un ciclo de preentrenamiento, desde la tokenización hasta la evaluación, en menos de una hora de cómputo.
- Pruebas de infraestructura de evaluación: banco de pruebas para validar harness de benchmarks temáticos antes de escalarlos a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de evaluación se poblarán automáticamente al completarse `SingularityObsessionBench`. Los únicos datos de rendimiento disponibles son de entrenamiento: pérdida final de 1,781, 24.999,6 tokens/s y 1,65 GB de VRAM pico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (36,7 M de parámetros equivalen a unos 147 MB de pesos), y del orden de 40-80 MB en cuantizaciones de 4-8 bits, más el coste del contexto y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento reportado cabía en 1,65 GB.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: al no confirmarse el formato de pesos, no se puede garantizar compatibilidad con vLLM, llama.cpp, Ollama o TGI; si los pesos están en safetensors, sería viable cargarlos con `transformers` siempre que se conozca la configuración arquitectónica.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se registraron 24.999,6 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| P2_Scratch_TokenZero_SPP | 36,7 M | No disponible | Apache 2.0 | Investigación de internalización temática |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Modelo base de propósito general |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | Modelo pequeño de propósito general |
| Pythia-70M | 70 M | 2.048 tokens | Apache 2.0 | Suite de interpretabilidad |

La comparación es únicamente orientativa por escala: el modelo de este análisis es entre 2 y 30 veces menor que las alternativas y no persigue capacidades generales, sino un fenómeno conductual concreto. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Modelo de investigación: la propia model card lo declara artefacto científico y lo desaconseja para toma de decisiones en producción.
- Sesgo inducido deliberado: el entrenamiento fuerza una fijación temática sobre singularidad tecnológica, lo que sesga la distribución de salidas de forma intencionada.
- Riesgo alto de alucinación y de degradación gramatical por el tamaño reducido y el corpus limitado a 57 M de tokens.
- Competencia lingüística restringida al inglés y a registros presentes en el corpus.
- Longitud de contexto y tokenizador no documentados, lo que dificulta su integración en pipelines estándar.
- Sin fase de alineación (RLHF/DPO) documentada; no debe esperarse comportamiento seguro o útil fuera del marco experimental.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece garantías de calidad ni de idoneidad para tareas reales.
- Sin resultados de benchmarks publicados, no es posible verificar ninguna afirmación de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-p2-scratch-tokenzero-spp
- Repositorio del proyecto: https://github.com/BurnyCoder/training-steering-llms-to-be-obsessed-with-technological-singularity
- Colección de Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
