# HargenZ/ft-gemma

## Resumen

ft-gemma es un ajuste fino (fine-tuning) del modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario HargenZ y presentado a la competición White Circle Halo en la pista `ft-gemma`. El modelo está especializado en la predicción de resultados de ensayos clínicos (forecasting de outcomes de clinical trials) a partir de preguntas de opción múltiple y binarias sobre protocolos y resultados. Parte de una arquitectura Mixture-of-Experts con 25.805.936.206 parámetros totales y pesos en formato safetensors, distribuidos en un repositorio de 51,6 GB.

El modelo se entrena mediante la herramienta Halo sobre el checkpoint base de Gemma 4, actualizando 115 módulos objetivo y manteniendo intactos los 90 shards del router MoE (byte-idénticos). El checkpoint seleccionado es `soup/merged`, entrenado en 8×H100 durante 47,63 minutos. La relevancia actual radica en su uso como banco de pruebas para evaluar la capacidad de modelos de lenguaje de predecir resultados clínicos verificables, con auditoría explícita de solapamiento entre entrenamiento y evaluación.

La licencia es Apache-2.0, heredada del modelo base, aunque el autor restringe el uso a investigación. El modelo solo declara soporte para inglés y no se han publicado resultados de benchmarks generales más allá de los reportados por el propio autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Gemma 4 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (el identificador A4B sugiere ~4B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, un transformer con arquitectura Mixture-of-Experts de la familia Gemma 4, con 25,8 mil millones de parámetros totales. El ajuste fino se realizó con la herramienta Halo, actualizando 115 módulos objetivo sobre el checkpoint base. Los 90 shards del router MoE permanecen byte-idénticos tras el entrenamiento, lo que indica que el ajuste se concentró en capas específicas sin alterar el enrutamiento del modelo. El entrenamiento del checkpoint `soup/merged` se completó en 47,63 minutos sobre 8×H100.

El conjunto de entrenamiento consta de 33.233 filas, con una auditoría de solapamiento contra 1.630 filas de evaluación que reporta 0 coincidencias exactas de prompt, protocolo, NCT ID y grupos de alias. No se detalla la composición del dataset ni si hubo RLHF o DPO. El modelo base declara un corte de preentrenamiento en enero de 2025, con corte de instrucción no especificado. El autor indica que cambió desde google/medgemma-2-26B-A4B-it porque este último se publicó el 2026-12-03, después de las fechas de los resultados de 2026 evaluados.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de opción múltiple.
- Predicción de resultados de ensayos clínicos (forecasting binario y multicategoría) sobre preguntas de evaluación de 2026.
- Razonamiento sobre protocolos clínicos, identificadores NCT y alias de ensayos.
- Soporte de tool calling / function calling (BFCL reportado en la evaluación del autor).
- Capacidades matemáticas y de instrucción general evaluadas con GSM8K e IFEval.
- Capacidades multilingües limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Predicción de resultados de ensayos clínicos en investigación: el modelo responde preguntas de opción múltiple sobre outcomes de trials, útil para estudiar la capacidad predictiva de LLMs en dominios biomédicos con fechas de corte controladas.
- Evaluación de forecasting binario: clasificación de resultados sí/no en preguntas de ensayos clínicos, con métricas macro-F1 reportadas sobre conjuntos held-out de verano y otoño de 2026.
- Investigación sobre contaminación de datos: la auditoría de solapamiento entre 33.233 filas de entrenamiento y 1.630 de evaluación sirve como caso de estudio metodológico para medir fugas de información en benchmarks clínicos.
- Análisis de protocolos clínicos: extracción y razonamiento sobre NCT IDs, alias de ensayos y descripciones de protocolos en pipelines de investigación.
- Benchmarking de modelos médicos: comparación de modelos base frente a ajustados en tareas de predicción clínica con particiones temporales estrictas.
- Evaluación de tool calling en dominios científicos: uso del modelo en entornos que requieren function calling para consultar bases de datos de ensayos clínicos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el checkpoint `soup/merged` (conjuntos held-out de 2026):

| Benchmark | Base | Ajustado | Delta |
|---|---|---|---|
| Pooled 773 preguntas (274 trials, 3 seeds), accuracy | 54,46% | 72,32% | +17,85 pp (IC 95% +10,88 a +24,79) |
| Summer 2026 binario (268 preguntas), macro-F1 | 58,43% | 72,12% | IC 95% −0,10 a +28,04 |
| Fall 2026 binario (436 preguntas), macro-F1 | 48,82% | 68,60% | no disponible |
| GSM8K (400 preguntas) | 99,00% | 90,67% | −8,33 pp |
| IFEval | 94,17% | 92,50% | −1,67 pp |
| BFCL | 70,83% | 93,75% | +22,92 pp |
| MMLU-Pro | 8,57% | 15,71% | +7,14 pp |
| Agregado de habilidades generales | 60,75% | 65,42% | +4,67 pp |

El autor señala que el MMLU-Pro por debajo del azar en el modelo base refleja una puntuación de letra única sin prefijo de respuesta de chat. La repetibilidad de ejecuciones cambió las puntuaciones de una sola semilla hasta 0,39 pp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 25,8B parámetros en safetensors, el peso completo en fp16 requiere aproximadamente 51,6 GB, coherente con el tamaño del repositorio.
- GPU recomendadas: el autor reporta entrenamiento y evaluación en 8×H100 y 2×H100 respectivamente; se requiere hardware de clase datacenter para el modelo sin cuantizar.
- Cabe en GPU de consumo: no disponible; no se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ) en la información disponible.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo de la familia Gemma 4 en safetensors, es compatible con frameworks estándar de Hugging Face, aunque no se confirma soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: cada semilla de evaluación fine-tuned terminó en 62-65 s tras 133-140 s de setup en 2×H100 (límite de 7.100 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| ft-gemma (HargenZ) | 25,8B totales (MoE) | no disponible | Apache-2.0 | Forecasting de ensayos clínicos |
| google/gemma-4-26B-A4B-it | 25,8B totales (MoE) | no disponible | Apache-2.0 | Modelo base generalista |
| google/medgemma-2-26B-A4B-it | no disponible | no disponible | no disponible | Dominio médico |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada más allá de las puntuaciones base y ajustadas del propio ft-gemma.

## Limitaciones y advertencias

- Uso exclusivo para investigación: los pronósticos no constituyen consejo médico y no tienen uso clínico validado ni precisión diagnóstica.
- No se han verificado revisiones de White Circle para la ejecución de entrenamiento de este modelo.
- El modelo solo declara soporte de inglés; no se han evaluado capacidades multilingües.
- Riesgo de alucinación en la generación de identificadores NCT, alias de ensayos o resultados clínicos no presentes en el contexto.
- Degradación en habilidades generales tras el ajuste: GSM8K cae 8,33 pp e IFEval 1,67 pp, lo que sugiere pérdida de capacidades generales por sobreajuste al dominio clínico.
- MMLU-Pro permanece muy por debajo de niveles esperados (15,71%), aunque el autor atribuye parte del resultado a la metodología de puntuación.
- Variabilidad entre semillas de hasta 0,39 pp; los intervalos de confianza del conjunto Summer 2026 incluyen el cero.
- La licencia Apache-2.0 permite uso comercial según los términos del modelo base, pero el autor restringe explícitamente el uso a investigación.
- No se han publicado versiones cuantizadas ni guías de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HargenZ/ft-gemma
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission
- Explorer de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission#platforms
- Herramienta Halo: https://github.com/whitecircle/halo
