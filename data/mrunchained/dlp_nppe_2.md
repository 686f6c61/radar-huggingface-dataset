# MrUnchained/DLP_NPPE_2

## Resumen

DLP 26T3 NPPE-2 es un sistema de restauración de disfluencias en hindi (hi) construido sobre cinco modelos `Data2VecAudioForCTC` afinados con CTC. Lo desarrolla el usuario independiente MrUnchained a partir del modelo base `SPRINGLab/data2vec_aqc` (data2vec-AQC Large Hindi, SPRING Lab, IIT Madras), convertido de fairseq a `transformers` y reentrenado para mapear audio a transcripciones verbatim (con disfluencias) mediante validación cruzada de 5 pliegues.

El modelo no transcribe directamente: la inferencia parte de una transcripción limpia más el audio, ejecuta un ensemble de 5 modelos CTC a 3 velocidades, alinea la salida greedy con el texto limpio y propone ediciones candidatas (inserción de una de 29 disfluencias listadas o reparación de una palabra dañada por la limpieza). Cada edición se acepta solo si su ganancia media en log P(texto | audio) supera un umbral ajustado sobre las puntuaciones out-of-fold de los 900 clips de entrenamiento.

Es relevante porque aborda una tarea poco cubierta (reintroducir disfluencias naturales en transcripciones limpias para evaluación de ASR verbatim) con una licencia permisiva Apache 2.0 y un tamaño contenido de 313 millones de parámetros, lo que permite desplegarlo en hardware modesto. No obstante, su alcance es muy específico: un solo idioma y un pipeline de decisión acoplado a los artefactos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Data2VecAudioForCTC (transformer de audio con cabecera CTC) |
| Parametros totales | 313.441.441 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana definida por el extractor de características de data2vec, no declarada en la model card) |
| Tipos de cuantizacion | fp16 (pesos publicados en fp16); otras cuantizaciones no disponibles |
| Idiomas soportados | hindi (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (más `config.json`, `feature extractor`, `charmap.json`, `repair_index_kfold.json`, `pipeline_config_kfold.json`) |

## Arquitectura y entrenamiento

La base es data2vec-AQC, un modelo de representación auto-supervisada para audio adaptado a hindi y convertido a la clase `Data2VecAudioForCTC` de `transformers`. Sobre esa base se añade una cabeza CTC y se afina de forma supervisada con pares audio → transcripción verbatim (disfluente). El entrenamiento usa validación cruzada de 5 pliegues (`fold0` … `fold4`), con perturbación de velocidad a 0.9, 1.0 y 1.1 como aumento de datos, y se publican los cinco checkpoints en fp16 junto con las puntuaciones out-of-fold.

La innovación principal no está en la arquitectura sino en el pipeline de inferencia: ensemble de 5 modelos y 3 velocidades para estimar log-probabilidades CTC, alineamiento greedy contra el texto limpio, generación de ediciones candidatas (inserción de una de 29 disfluencias en un hueco o reparación de una palabra dañada por la limpieza) y filtrado por umbral de ganancia en log P(texto | audio). El repositorio incluye además un modelo v1 previo (split 90/10) en la raíz, con `model.safetensors`, `pipeline_config.json` y `repair_index.json`, separado de los cinco pliegues.

## Capacidades

- Reconocimiento de voz en hindi con salida CTC a nivel de carácter (mapeo en `charmap.json`).
- Restauración de disfluencias: inserción de una de 29 disfluencias listadas en huecos del texto limpio.
- Reparación de palabras dañadas por el proceso de limpieza de transcripciones.
- Ensemble multi-modelo (5 pliegues) y multi-velocidad (0.9/1.0/1.1) para estimación robusta de log-probabilidades.
- Decisión basada en umbral calibrado sobre puntuaciones out-of-fold.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de ASR ni modo de razonamiento explícito.
- Capacidad multilingüe limitada a hindi.

## Casos de uso

- Evaluación de sistemas ASR verbatim: generar transcripciones con disfluencias realistas a partir de texto limpio y audio para medir el rendimiento de un ASR en condiciones naturales, usando el ensemble de 5 pliegues para estimar la verosimilitud de cada edición.
- Aumento de datos para entrenamiento de ASR: producir pares audio → transcripción disfluente adicionales a partir de corpus limpios, con el filtro de umbral evitando ediciones poco plausibles.
- Corrección de transcripciones limpias en pipelines de subtitulado: reintroducir muletillas y repeticiones donde el audio las contiene, usando la comparación de log P(texto | audio) para decidir cada inserción.
- Investigación en disfluencias del hindi: analizar qué disfluencias de las 29 listadas se insertan con mayor ganancia y en qué posiciones, a partir de `repair_index_kfold.json` y las puntuaciones out-of-fold.
- Validación de modelos CTC: comparar la salida greedy del ensemble con el texto limpio para detectar discrepancias sistemáticas entre el ASR base y la transcripción de referencia.
- Despliegue en hardware de gama media: con 313 M de parámetros en fp16, el modelo cabe en GPUs consumer para inferencia por lotes de clips cortos, útil en prototipos de investigación sin clúster dedicado.
- Reproducción de experimentos: los cinco pliegues y las puntuaciones out-of-fold permiten replicar los resultados de WER publicados y ajustar umbrales a un dominio concreto.

## Benchmarks y rendimiento

Resultados out-of-fold reportados en la model card (WER):

| Regla de evaluacion | Copiar texto limpio | Pipeline (umbrales por defecto) | Pipeline (umbrales ajustados) |
|---|---|---|---|
| Regla exacta del organizador | 0.1037 | 0.0767 | 0.0670 |
| Daño aleatorizado | 0.1001 | 0.0698 | 0.0596 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0.6 GB para los pesos en fp16 de un solo pliegue; el ensemble de 5 modelos requiere unos 3 GB en fp16, más memoria para activaciones y lotes de audio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el ensemble completo (RTX 3060, RTX 4060, RTX 4090); A100 o H100 solo necesarias para procesamiento masivo por lotes.
- Cabe en GPU consumer: sí, en fp16 con un solo pliegue en GPUs de 4 GB o más; el ensemble completo en 8 GB o más.
- Opciones de despliegue: `transformers` con `Data2VecAudioForCTC` y `feature extractor`; el pipeline de decisión requiere ejecutar además los scripts de alineamiento y umbrales descritos en la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLP 26T3 NPPE-2 | 313 M | no disponible | Restauración de disfluencias en hindi sobre CTC | Apache 2.0 | Hugging Face |
| SPRINGLab/data2vec_aqc | no disponible | no disponible | ASR CTC en hindi (modelo base) | no disponible | Hugging Face |
| Whisper (variantes) | 39 M – 1.55 B | 30 s de audio | ASR multilingüe | MIT | OpenAI / Hugging Face |

La comparación con Whisper es solo orientativa: Whisper transcribe audio a texto y no restaura disfluencias, por lo que la tarea no es equivalente. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ámbito monolingüe: solo hindi; no se ha validado en otros idiomas ni en code-switching.
- Tarea estrecha: no es un ASR general, sino un restaurador de disfluencias que asume una transcripción limpia previa y un audio alineado.
- Dependencia de artefactos del repositorio: el pipeline requiere `charmap.json`, `repair_index_kfold.json` y `pipeline_config_kfold.json`; sin ellos la inferencia directa del checkpoint no reproduce los resultados publicados.
- Umbrales calibrados sobre 900 clips de entrenamiento: pueden no generalizar a otros dominios, acentos o calidades de audio; los WER reportados son out-of-fold, no de un conjunto de test independiente.
- Riesgo de alucinación de disfluencias: el mecanismo de inserción puede añadir disfluencias que no están en el audio si la ganancia de log-probabilidad supera el umbral por azar.
- Confusión entre v1 y los pliegues: la raíz del repositorio contiene un modelo v1 (split 90/10) distinto de `fold0` … `fold4`; usar el artefacto equivocado invalida la reproducibilidad.
- Sin datos publicados sobre sesgos demográficos, dialectales o de género en el corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrUnchained/DLP_NPPE_2
- Modelo base: https://huggingface.co/SPRINGLab/data2vec_aqc
- Repositorio de data2vec en fairseq (referencia de la arquitectura): no disponible en la información proporcionada
- Paper de data2vec: no disponible en la información proporcionada
- Demo o blog del autor: no disponible en la información proporcionada
