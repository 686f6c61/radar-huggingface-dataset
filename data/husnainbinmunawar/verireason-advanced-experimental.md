# husnainbinmunawar/verireason-advanced-experimental

## Resumen

VeriReason Evidence-Refined SNLI es un modelo experimental de inferencia de lenguaje natural (NLI) publicado por el desarrollador independiente husnainbinmunawar. Se trata de un clasificador de tres clases (implicacion, neutral y contradiccion) afinado sobre el corpus oficial SNLI, que incorpora dos componentes adicionales: una calibracion de temperatura ajustada sobre el conjunto de desarrollo y una cabeza auxiliar de evidencia lexica entrenada unicamente con datos de entrenamiento.

El modelo resuelve el problema de la clasificacion NLI con trazabilidad de evidencia: no solo predice la relacion entre premisa e hipotesis, sino que produce una senal de solapamiento lexico que sirve como aproximacion de evidencia. Segun la model card, esta cabeza mejora el F1 de evidencia derivada en held-out de 0,8876 a 0,8914 sin degradar las salidas de clasificacion ni de calibracion.

Es relevante en el contexto de la investigacion reproducible: el autor mantiene un registro de experimentos publico con resultados negativos y limites de protocolo visibles, y declara explicitamente el estado cientifico del proyecto como NEEDS_IMPROVEMENT. El modelo es de tamano muy reducido (695.030 parametros segun los pesos safetensors) y esta pensado como artefacto de investigacion, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador NLI con cabeza de evidencia lexica; detalles de capas no publicados) |
| Parametros totales | 695.030 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre SNLI, corpus en ingles) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del encoder ni el numero de capas, dimensiones ocultas o mecanismo de atencion. Lo que si se especifica es el diseno del sistema: un clasificador NLI de tres clases entrenado sobre el split oficial de SNLI, con una temperatura de calibracion ajustada sobre el conjunto de desarrollo (dev-fitted) y una cabeza de evidencia lexica refinada que se entrena exclusivamente con datos de entrenamiento (train-only).

La innovacion principal es la cabeza de evidencia: genera objetivos de evidencia basados en heuristicas de solapamiento lexico, no en anotacion humana de spans. El autor advierte explicitamente que esta senal no constituye una garantia de confianza. El modelo incorpora prediccion selectiva, es decir, la capacidad de abstenerse o marcar baja confianza en funcion de la calibracion. No se documentan fases de RLHF ni DPO; el entrenamiento es supervisado sobre SNLI con el ajuste de calibracion posterior.

## Capacidades

- Clasificacion NLI de tres clases: implicacion, neutral y contradiccion sobre pares premisa-hipotesis.
- Clasificacion de contradiccion con salida diferenciada dentro del esquema NLI.
- Calibracion de confianza mediante temperatura ajustada en dev, orientada a que las probabilidades predichas sean interpretables.
- Prediccion selectiva: permite umbralizar la confianza para descartar predicciones poco fiables.
- Generacion de evidencia lexica: cabeza auxiliar que produce una aproximacion de solapamiento lexico entre premisa e hipotesis (F1 held-out de 0,8914).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no documentada; el entrenamiento sobre SNLI implica ingles.

## Casos de uso

- Filtrado de contradicciones en bases de conocimiento: dado un par de afirmaciones, el modelo marca contradiccion explicita para descartar entradas inconsistentes antes de indexarlas; su calibracion permite fijar un umbral de confianza bajo y revisar solo los casos dudosos.
- Verificacion de respuestas en pipelines de RAG: comparar la respuesta generada con el fragmento recuperado y usar la clase de contradiccion como senal de alucinacion potencial, apoyandose en la prediccion selectiva para derivar a revision humana.
- Deteccion de inconsistencias en resumenes: contrastar frases del resumen con el documento fuente y marcar las que el modelo clasifique como contradictorias con alta confianza.
- Anotacion asistida de datasets NLI: preetiquetar pares premisa-hipotesis para que anotadores humanos solo revisen los casos de baja confianza segun la calibracion.
- Investigacion en calibracion y evidencia: el modelo sirve como linea base reproducible para estudiar el efecto de cabezas de evidencia lexica y calibracion de temperatura en tareas NLI, dado el registro de experimentos publico del autor.
- Moderacion de contenido factual: detectar afirmaciones que contradicen una politica o documento de referencia en flujos de revision de texto, usando la salida de evidencia para localizar el fragmento discrepante.
- Evaluacion de consistencia en QA extractivo: comprobar si la respuesta candidata es implicada o contradicha por el contexto recuperado antes de mostrarla al usuario.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es el F1 de evidencia derivada en held-out, que pasa de 0,8876 (linea base) a 0,8914 con la cabeza refinada. No se publican resultados de MMLU, HumanEval, GSM8K ni de exactitud de clasificacion NLI en la informacion proporcionada.

| Metrica | Linea base | Modelo con cabeza refinada |
|---|---|---|
| F1 de evidencia derivada (held-out) | 0,8876 | 0,8914 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con 695.030 parametros en fp32; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien ejecutable en CPU sin problema de rendimiento por tamano.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050 en adelante, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: al ser un checkpoint pytorch con safetensors, se puede cargar con PyTorch directamente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de clasificacion NLI de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel cualitativo:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| VeriReason Evidence-Refined SNLI | 695.030 | no disponible | CC-BY-SA-4.0 | NLI con calibracion y evidencia lexica |
| Clasificadores NLI tipo BERT-base fine-tuned | ~110 M | 512 tokens | variable (MIT/Apache-2.0 segun checkpoint) | NLI estandar sin cabeza de evidencia |
| Modelos NLI tipo DeBERTa-v3 fine-tuned | ~184 M | 512 tokens | variable | NLI de mayor capacidad, sin calibracion documentada |

Los datos de los modelos alternativos son orientativos y no proceden de la informacion proporcionada; no se han verificado en esta ficha.

## Limitaciones y advertencias

- Modelo experimental: el propio autor marca el estado cientifico como NEEDS_IMPROVEMENT y lo etiqueta como experimental; no esta validado para produccion.
- La evidencia generada son heuristicas de solapamiento lexico, no anotacion humana de spans ni una garantia de confianza.
- Entrenado sobre SNLI, corpus en ingles; no hay soporte multilingue documentado.
- Riesgo de sesgos heredados de SNLI: el corpus contiene sesgos de anotacion y artefactos lexicos conocidos en la literatura.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero la calibracion puede no transferirse fuera de la distribucion de SNLI.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y compartir igual; obliga a licenciar obras derivadas bajo la misma licencia.
- El repositorio ocupa 0,0 GB y tiene 68 descargas y 0 likes; no hay evidencia de adopcion ni de validacion externa.
- No se documentan limitaciones de contexto porque no se publica la longitud de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/verireason-advanced-experimental
- Research & Experimentation Lab: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-06-verireason
- Ficha de investigacion del proyecto: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-06-verireason
- Registro legible por maquina del portfolio: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/research_data.json
- Ledger completo de experimentos: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/experiment_ledger.jsonl
- Artefacto de evaluacion V3: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/evidence/verireason_vector_calibration_evaluation.json
