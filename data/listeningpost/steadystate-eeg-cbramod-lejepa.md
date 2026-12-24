# listeningpost/steadystate-eeg-cbramod-lejepa

## Resumen

SteadyState es un artefacto de investigación de Listening Post que adapta un codificador fundacional de EEG congelado (el CBraMod de `braindecode/cbramod-pretrained`, en su variante LeJEPA) a un nuevo sujeto en CPU y en segundos, y se niega a aplicar la adaptación si empeora cualquier clase. Este repositorio concreto contiene los pesos del codificador adaptado con LeJEPA (`encoder.safetensors`, 19,72 MB), con licencia BSD-3-Clause y derivados de una cohorte de referencia de 447 sujetos de EEG sin etiquetar (OpenNeuro CC0 y CinC 2018), junto con un bundle de staging de sueño entrenado sobre 75 sujetos y 192.620 ventanas de 30 s de Sleep-EDF (0,17 MB).

El problema que resuelve es la pérdida de clases raras en la adaptación por sujeto: una sonda ingenua por sujeto suele degradar primero la clase poco frecuente (una crisis, una fase de sueño). Aquí la corrección se ajusta, se evalúa clase por clase sobre un tramo posterior de los propios datos del sujeto y solo entonces puede sustituir a la cabeza poblacional, con control conformal online para detectar deriva. Es relevante porque propone un patrón de adaptación con contrato de seguridad (fichas de metadatos, digest SHA-256, rechazo en fallo) aplicable a biosensores sin reentrenamiento en GPU.

El modelo es un clasificador de referencia (sleep staging con clases Wake, N1, N2, N3 y REM) que consume embeddings de 200 dimensiones generados por el codificador congelado; no es un dispositivo médico ni está validado clínicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de EEG CBraMod adaptado con LeJEPA (frozen) + cabeza lineal/Mahalanobis por tarea (`m0_weight` `[C, D]`, `m0_bias` `[C]`, `c_anchor` `[D, D]`) |
| Parametros totales | No disponible (tamaño en disco: 19,72 MB el encoder y 0,17 MB el bundle de sleep staging) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventanas de 30 s para sleep staging; pooling final de dimensión D = 200 o 768 para universal-brain) |
| Tipos de cuantizacion | No disponible (safetensors en coma flotante; no se documentan cuantizaciones alternativas) |
| Idiomas soportados | No disponible (señal de EEG, no texto) |
| Licencia | BSD-3-Clause en el encoder, coherente con el upstream; el campo `license` del Hub figura como `other` con `license_name: mitnc-1.0` |
| Formato de pesos | safetensors (`encoder.safetensors`, `sleep-edf-staging/model.safetensors` y `config.json`) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador fundacional de EEG, `braindecode/cbramod-pretrained`, adaptado mediante LeJEPA (Joint-Embedding Predictive Architecture sobre el espacio latente) y entregado congelado. Los embeddings finales (pooled, de dimensión D = 200, o 768 en universal-brain) se estandarizan con `(h - ref_mean) / ref_std` y se clasifican con una cabeza poblacional ajustada sobre toda la cohorte de referencia. El paquete añade una matriz de segundo momento encogida (`c_anchor`) hacia la que se contrae el parche de adaptación por sujeto, y resúmenes cuantilares out-of-fold de 250 puntuaciones de no conformidad por clase (`mondrian_warm_scores_<class>`), calculados agrupando sujetos en cinco grupos y puntuando cada grupo con una cabeza ajustada sobre los otros cuatro.

El entrenamiento del encoder LeJEPA usó 447 sujetos de EEG sin etiquetas (OpenNeuro CC0 y CinC 2018). La cabeza de sleep staging se ajustó sobre 75 sujetos y 192.620 ventanas de 30 s de Sleep-EDF. El flujo de inferencia incluye adaptación por sujeto con certificación sobre un tramo posterior, guardia conformal Mondrian (condicional por clase) y una carga que falla de forma cerrada (tensor ausente, forma errónea, valor no finito o esquema desconocido lanzan `Refused`). No se documenta RLHF/DPO ni datos de texto.

## Capacidades

- Clasificación de fases de sueño (Wake, N1 como clase crítica, N2, N3, REM) a partir de embeddings de EEG de ventanas de 30 s.
- Adaptación por sujeto en CPU en segundos con validación por clase y rechazo si la adaptación degrada alguna clase.
- Control conformal online condicional por clase (Mondrian) para monitorizar deriva sobre la transmisión de datos.
- Extracción de embeddings con `steadystate.encoders.embed_eeg` para los codificadores `cbramod`, `cbramod-lejepa` y `labram`.
- Verificación de procedencia y de contrato de seguridad en los parches (`steadystate.read_patch`), con flag de certificación, id de codificador, esquema, formas y digest SHA-256.
- Soporte de múltiples tareas en la colección (seizure detection y sleep staging; en este repo, sleep staging).
- No dispone de generación de texto, visión, audio ni tool calling.

## Casos de uso

- Monitorización de sueño en cohortes nuevas: un hospital que recibe señales de un equipo de EEG puede usar el bundle de Sleep-EDF como referencia y adaptarlo por paciente en CPU, evitando reentrenar el encoder congelado.
- Investigación en la conservación de clases raras: sirve para estudiar y auditar métodos de adaptación donde la clase crítica (N1) debe certificarse antes de sustituir a la cabeza poblacional.
- Detección de deriva en streaming de biosensores: el guardia conformal Mondrian permite marcar episodios donde la distribución del sujeto cambia respecto a la cohorte de referencia.
- Integración en pipelines de datos retrospectivos: los embeddings de 200 dimensiones se extraen offline y se alimentan a la cabeza, lo que permite reprocesar cohortes públicas como Sleep-EDF sin GPU.
- Prototipado de investigación clínica no regulatoria: validar una tubería de adaptación por sujeto con certificación clase a clase antes de escalar a ensayos más amplios.
- Educación y reproducibilidad: el repo incluye un Space interactivo de replay sobre flujos grabados y un script `scripts/01_extract_embeddings.py` para reproducir los experimentos.
- Auditoría de seguridad de modelo: los mecanismos de carga fallida (`Refused`) y los digests SHA-256 sirven como ejemplo de contrato de sellado de artefactos en aplicaciones sensibles.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks completos en la información disponible. La model card menciona únicamente que los resultados del piloto se midieron con validación leave-one-subject-out e intervalos de bootstrap pareado al 95 %, pero la tabla de resultados se corta en el texto proporcionado; por tanto, no se reproducen cifras.

## Requisitos de hardware

- Inferencia con el bundle de sleep staging: no se reporta VRAM; el bundle ocupa 0,17 MB y la cabeza es una multiplicación de matrices `[C, D]` sobre embeddings, ejecutable en CPU.
- Extracción de embeddings con el encoder: exige el codificador CBraMod-LeJEPA (19,72 MB en disco); no se documenta la memoria activa, aunque el tamaño del peso indica que cabe en GPU de consumo.
- GPU recomendadas: no disponibles. Las pruebas de la metodología son explícitamente «CPU fit in seconds».
- Despliegue: paquete `listeningpost-steadystate` (con extra `[biosignal]`), script `scripts/01_extract_embeddings.py`, Space interactivo de replay y `steadystate.read_patch()` para cargar parches. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Codificador base | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CBraMod-LeJEPA (este repo) | CBraMod adaptado con LeJEPA | Sleep staging | Ventanas de 30 s | BSD-3-Clause (encoder), `mitnc-1.0` en el Hub | Hugging Face `listeningpost/steadystate-eeg-cbramod-lejepa` |
| SteadyState CBraMod | CBraMod sin JEPA | Tarea de referencia (crisis/sueño) | Ventanas de 30 s | BSD-3-Clause | Hugging Face `listeningpost/steadystate-eeg-cbramod` |
| SteadyState LaBraM | LaBraM | Tarea de referencia | Ventanas de 30 s | BSD-3-Clause | Hugging Face `listeningpost/steadystate-eeg-labram` |
| SteadyState universal-brain | universal-brain-base | Tarea de referencia | Ventanas de 30 s | CC-BY-NC-4.0 | Hugging Face `listeningpost/steadystate-eeg-universal-brain` |
| `braindecode/cbramod-pretrained` | CBraMod | Representación fundacional | No disponible | No disponible en esta ficha | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Artefacto de investigación, no dispositivo médico: no está autorizado para uso clínico. Resultados retrospectivos sobre datasets públicos.
- La cabeza poblacional se ajustó sobre toda la cohorte de referencia, incluidos los sujetos evaluados; puntuarla sobre sujetos de CHB-MIT o Sleep-EDF es in-sample y sobreestima el rendimiento. Las cifras del piloto se obtuvieron leave-one-subject-out, no con estos ficheros.
- El bundle es una referencia para adaptación, no un clasificador independiente; el valor del método reside en el parche por sujeto y en la compuerta que decide si aplicarlo.
- Debe usarse exactamente el codificador indicado en cada carpeta, con el mismo pooling, ventaneo y frecuencia de muestreo; el `config.json` fija el id y el digest de los pesos.
- Algunos sujetos nunca superan la compuerta y conservan la cabeza poblacional; es un comportamiento intencionado.
- La licencia aparece con discrepancia: la model card declara BSD-3-Clause para el encoder, pero los metadatos del Hub indican `license: other` con `license_name: mitnc-1.0`; conviene revisar `LICENSE` antes de uso comercial.
- Riesgo de alucinación no aplicable (no genera texto), pero sí de falsos positivos/negativos al clasificar fases de sueño con un modelo no validado clínicamente.
- No se documentan sesgos conocidos, idiomas ni cobertura geográfica de los datos de entrenamiento; los datasets (Sleep-EDF, CHB-MIT, CinC 2018, OpenNeuro) proceden de cohortes limitadas.
- La verificación de procedencia de parches es un contrato de seguridad con metadatos y SHA-256, no resistencia criptográfica frente a manipulación; los ficheros no están firmados.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/steadystate-eeg-cbramod-lejepa
- Colección SteadyState: https://huggingface.co/collections/listeningpost/steadystate-6b21790fd4a8efac09ec80f8
- CBraMod SteadyState: https://huggingface.co/listeningpost/steadystate-eeg-cbramod
- LaBraM SteadyState: https://huggingface.co/listeningpost/steadystate-eeg-labram
- universal-brain SteadyState: https://huggingface.co/listeningpost/steadystate-eeg-universal-brain
- Modelo base: https://huggingface.co/braindecode/cbramod-pretrained
- Código fuente (Apache-2.0): https://github.com/ListeningPost/steadystate
- Space interactivo de replay: https://huggingface.co/spaces/sethington/steadystate
- Datasets citados: CHB-MIT y Sleep-EDF (no se proporcionan URLs completas)
- Papel o blog del método: no disponible en la información proporcionada
