# listeningpost/steadystate-eeg-cbramod

## Resumen

SteadyState en CBraMod es un conjunto de artefactos de investigación publicados por Listening Post que adapta un codificador fundacional de EEG congelado (`braindecode/cbramod-pretrained`) a un nuevo sujeto en CPU y en cuestión de segundos. En lugar de reentrenar el modelo, el método ajusta una cabeza de clasificación personalizada por sujeto y solo la aplica si mejora todas las clases evaluadas en una porción posterior de los datos del propio sujeto; después, un control conformal en línea vigila la deriva de la distribución.

El repositorio contiene los paquetes de referencia para dos tareas de PhysioNet: detección de crisis epilépticas sobre CHB-MIT (23 pacientes, 426.851 ventanas de 8 s) y clasificación de estadios de sueño sobre Sleep-EDF (75 sujetos, 192.620 ventanas de 30 s). Cada carpeta ocupa 0,17 MB y almacena la cabeza poblacional, la estandarización de referencia, la matriz de anclaje y resúmenes de puntuaciones conformales por clase.

Es relevante porque aborda un problema práctico de los modelos fundacionales de bioseriales: la adaptación rápida a un sujeto nuevo sin sacrificar clases raras (crisis, estadio N1) y con una garantía explícita de no degradación. El autor lo declara explícitamente como artefacto de investigación y no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal propia: paquetes de adaptación (cabeza lineal poblacional + parche anclado + control conformal) sobre el codificador congelado CBraMod (transformer con atención bidimensional, según el modelo base) |
| Parametros totales | No disponible (los paquetes pesan 0,17 MB cada uno; los parámetros del codificador CBraMod no se detallan en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; ventanas de 8 s (CHB-MIT) y 30 s (Sleep-EDF) según la tarea |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | `mitnc-1.0` en los metadatos del Hub; la model card indica `bsd-3-clause`, coincidente con el codificador upstream |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por tarea) |

## Arquitectura y entrenamiento

El componente base es `braindecode/cbramod-pretrained`, un codificador fundacional de EEG congelado que produce embeddings de 200 dimensiones (768 en el caso de universal-brain). SteadyState no modifica ese codificador: extrae embeddings agrupados de la última capa y opera sobre ellos. La cabeza poblacional M0 es una capa lineal `[C, D]` ajustada sobre toda la cohorte de referencia, precedida de una estandarización `(h - ref_mean) / ref_std` para neutralizar dimensiones constantes de gran magnitud en la salida cruda del codificador.

La adaptación por sujeto ajusta un parche regularizado hacia una matriz de segundo momento encogida (`c_anchor`) de la cohorte de referencia, y lo certifica clase por clase sobre una porción posterior de los datos del sujeto; si alguna clase empeora, el parche se descarta y se mantiene la cabeza poblacional. El control conformal en línea es condicional por clase (Mondrian) y se inicializa con 250 puntuaciones de no conformidad fuera de pliegue por clase, calculadas en cinco grupos de sujetos. La carga falla en cerrado: tensor ausente, forma incorrecta, valor no finito o esquema desconocido provocan `Refused`. Los resultados del piloto se midieron leave-one-subject-out, no sobre los propios paquetes publicados.

## Capacidades

- Clasificación de ventanas de EEG en dos tareas: detección de crisis (clases `non_seizure` y `seizure`) y estadificación del sueño (`Wake`, `N1`, `N2`, `N3`, `REM`).
- Adaptación por sujeto en CPU en segundos mediante un parche en safetensors verificado por metadatos y digest SHA-256.
- Certificación por clase con puerta de aceptación: el parche solo sustituye a la cabeza poblacional si no degrada ninguna clase.
- Control conformal en línea condicional por clase para detectar deriva en flujos de datos.
- Extracción de embeddings mediante `steadystate.encoders.embed_eeg` o el script `scripts/01_extract_embeddings.py`.
- Sin capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Detección de crisis en registros retrospectivos de EEG: aplicar la cabeza poblacional de `chb-mit-seizure` sobre embeddings CBraMod de ventanas de 8 s y adaptar por paciente cuando la puerta lo permite, reduciendo el riesgo de perder la clase minoritaria `seizure`.
- Estadificación del sueño en estudios de cohorte: usar `sleep-edf-staging` con ventanas de 30 s, con especial atención a la clase crítica `N1`, que suele degradarse en sondas ingenuas por sujeto.
- Evaluación de modelos fundacionales de bioseriales: usar los paquetes como referencia reproducible para comparar CBraMod frente a CBraMod-LeJEPA, LaBraM o universal-brain en las mismas dos tareas.
- Monitorización de deriva en flujos de datos: activar el controlador conformal Mondrian en línea para abstenerse cuando la distribución del sujeto cambia respecto a la cohorte de referencia.
- Investigación en calibración y conformal prediction: los resúmenes de 250 puntuaciones fuera de pliegue por clase sirven como punto de partida para estudiar coberturas condicionales con pocas ventanas de calibración.
- Validación de contratos de seguridad en pipelines de ML clínico: la carga en cerrado con verificación de esquema, formas y digest permite integrar los paquetes en un pipeline que rechace artefactos corruptos o no coincidentes con el codificador.
- Replay interactivo de demostración: el Space `sethington/steadystate` permite reproducir el flujo sobre flujos grabados para formación o revisión metodológica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona resultados de un piloto leave-one-subject-out con intervalos de bootstrap pareado al 95 % sobre sujetos, pero los valores concretos no aparecen en el extracto proporcionado.

## Requisitos de hardware

- Inferencia sobre los paquetes: CPU; el ajuste del parche por sujeto se describe como "CPU fit in seconds".
- Codificador CBraMod congelado: requiere extraer embeddings de EEG; no se especifica VRAM en la información disponible, aunque el uso de un codificador de 200 dimensiones de salida es compatible con GPU de gama media o incluso CPU para lotes pequeños.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible como dato explícito; el método de adaptación está diseñado para ejecutarse en CPU.
- Despliegue: paquete Python `listeningpost-steadystate` (extra `[biosignal]` para extracción de embeddings); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; la model card solo indica que el ajuste en CPU tarda segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `listeningpost/steadystate-eeg-cbramod` | Paquetes de adaptación sobre CBraMod | Crisis (CHB-MIT) y sueño (Sleep-EDF) | 8 s / 30 s | `mitnc-1.0` (metadatos) / `bsd-3-clause` (model card) | Hub, código en GitHub |
| `listeningpost/steadystate-eeg-cbramod-lejepa` | Paquetes de adaptación sobre CBraMod-LeJEPA | Sueño | 30 s (según tarea) | `bsd-3-clause` | Hub |
| `listeningpost/steadystate-eeg-labram` | Paquetes de adaptación sobre LaBraM | Tareas EEG (según paquete) | No disponible | `bsd-3-clause` | Hub |
| `listeningpost/steadystate-eeg-universal-brain` | Paquetes de adaptación sobre universal-brain (768-d) | Tareas EEG (según paquete) | No disponible | `cc-by-nc-4.0` | Hub |

No se dispone de cifras de rendimiento comparativas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no dispositivo médico: no está aprobado para uso clínico y los resultados son retrospectivos sobre datasets públicos.
- La cabeza poblacional está ajustada sobre toda la cohorte de referencia, incluidos los sujetos de CHB-MIT y Sleep-EDF; evaluarla sobre esos mismos sujetos es in-sample y sobrestima el rendimiento.
- Los paquetes son una referencia para adaptación, no un clasificador autónomo; su valor está en el parche por sujeto y en la puerta de aceptación.
- Dependencia estricta del codificador: se exige el mismo encoder, agrupamiento, ventaneo y frecuencia de muestreo; el `config.json` fija el id del encoder y un digest de sus pesos.
- Algunos sujetos nunca superan la puerta y conservan la cabeza poblacional; es el comportamiento previsto.
- La verificación de integridad es por metadatos y digest SHA-256, no resistencia criptográfica a manipulación; el archivo no está firmado.
- Inconsistencia de licencia entre los metadatos del Hub (`mitnc-1.0`) y la model card (`bsd-3-clause`): conviene confirmar la licencia aplicable antes de un uso comercial.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; al ser un clasificador sobre embeddings, no genera texto, pero sí puede producir predicciones erróneas en clases raras si la puerta no se supera.
- No se documentan idiomas ni capacidades multilingües porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/steadystate-eeg-cbramod
- Modelo base: https://huggingface.co/braindecode/cbramod-pretrained
- Repositorio de código (Apache-2.0): https://github.com/ListeningPost/steadystate
- Variante CBraMod-LeJEPA: https://huggingface.co/listeningpost/steadystate-eeg-cbramod-lejepa
- Variante LaBraM: https://huggingface.co/listeningpost/steadystate-eeg-labram
- Variante universal-brain: https://huggingface.co/listeningpost/steadystate-eeg-universal-brain
- Colección SteadyState: https://huggingface.co/collections/listeningpost/steadystate-6b21790fd4a8efac09ec80f8
- Space interactivo: https://huggingface.co/spaces/sethington/steadystate
- Dataset CHB-MIT: https://physionet.org/content/chbmit/
- Dataset Sleep-EDF: https://physionet.org/content/sleep-edfx/
