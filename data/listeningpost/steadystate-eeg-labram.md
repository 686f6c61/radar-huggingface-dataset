# listeningpost/steadystate-eeg-labram

## Resumen

SteadyState es un conjunto de artefactos de investigación publicados por Listening Post que adapta el codificador EEG congelado `braindecode/labram-pretrained` a un nuevo sujeto en CPU y en menos de un segundo, con un mecanismo de control que rechaza la adaptación si empeora alguna clase. El repositorio contiene únicamente los denominados reference bundles para dos tareas sobre datos públicos de PhysioNet: detección de crisis epilépticas (CHB-MIT) y estadificación del sueño (Sleep-EDF). No es un modelo generativo de lenguaje ni un clasificador autónomo, sino el estado de referencia necesario para que un pipeline de adaptación por sujeto funcione sin dependencias externas.

El método parte de embeddings de 200 dimensiones producidos por el codificador congelado y ajusta una cabeza poblacional (M0) seguida de un parche anclado por sujeto, validado clase a clase sobre una porción posterior de los datos del propio sujeto. Sobre esa base se añade control conformal online condicional por clase (Mondrian) para vigilar deriva en el flujo de señal. Cada carpeta de tarea ocupa 0,17 MB y contiene pesos en safetensors, estadísticos de estandarización, la matriz de segundo momento anclada y resúmenes de cuantiles de puntuaciones no conformes.

Su relevancia radica en que aborda un problema práctico de los modelos fundacionales de bioseriales: la adaptación a un sujeto nuevo degrada sistemáticamente las clases raras (una crisis, una fase de sueño concreta). Aquí la corrección se ajusta, se juzga por clase y solo se aplica si supera la puerta de validación. El autor advierte explícitamente de que es un artefacto de investigación y no un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal sobre embeddings de un codificador EEG congelado (LaBraM, familia JEPA/transformer de bioseriales) |
| Parametros totales | No disponible (los bundles pesan 0,17 MB por tarea; el codificador base no se distribuye en este repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de 8 s para CHB-MIT y de 30 s para Sleep-EDF) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión nativa) |
| Idiomas soportados | No aplica (entrada de bioseriales EEG, no texto) |
| Licencia | BSD-3-Clause (coincide con el codificador upstream) |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por carpeta de tarea) |

## Arquitectura y entrenamiento

El repositorio no entrena un codificador: reutiliza `braindecode/labram-pretrained` congelado y extrae embeddings de 200 dimensiones mediante pooling de la última capa. Sobre esos vectores se ajusta una cabeza poblacional lineal M0 (`m0_weight` de forma `[C, D]` y `m0_bias` de forma `[C]`), precedida de una estandarización con `ref_mean` y `ref_std` porque las salidas crudas del codificador contienen dimensiones constantes de magnitud muy alta que dominarían la normalización. La adaptación por sujeto consiste en un parche anclado hacia `c_anchor`, la matriz de segundo momento encogida de la cohorte de referencia.

El procedimiento de ajuste y certificación es el siguiente: se ajusta el parche con ventanas tempranas del sujeto (`h_fit`, `y_fit`) y se certifica con ventanas posteriores (`h_cert`, `y_cert`); la puerta compara clase por clase y solo permite sustituir la cabeza poblacional si ninguna clase empeora. Para el control conformal se siembra un controlador condicional por clase con `mondrian_warm_scores_<class>`, un resumen de cuantiles de 250 puntuaciones no conformes calculadas out-of-fold (sujetos divididos en cinco grupos, cada uno puntuado por una cabeza ajustada con los otros cuatro). Esto evita que una clase rara con pocas ventanas de calibración quede abstencionada por defecto. La carga falla en cerrado: tensor ausente, forma incorrecta, valor no finito o esquema desconocido lanzan `Refused`.

Los datos de referencia son CHB-MIT (24 pacientes, 437.491 ventanas de 8 s, clases `non_seizure` y `seizure`) y Sleep-EDF (75 sujetos, 192.620 ventanas de 30 s, clases `Wake`, `N1`, `N2`, `N3` y `REM`, con `N1` marcada como crítica).

## Capacidades

- Clasificación binaria de crisis epilépticas sobre ventanas EEG de 8 s (CHB-MIT).
- Estadificación del sueño en cinco clases sobre ventanas de 30 s (Sleep-EDF).
- Adaptación por sujeto en CPU en menos de un segundo, con certificación por clase sobre datos posteriores del mismo sujeto.
- Control conformal online condicional por clase (Mondrian) para detectar deriva en el flujo.
- Puerta de aceptación que rechaza el parche si degrada cualquier clase, manteniendo entonces la cabeza poblacional.
- Carga con validación estricta de esquema y valores (fallo en cerrado).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües: la entrada son embeddings EEG, no lenguaje.

## Casos de uso

- Investigación en detección de crisis: usar el bundle `chb-mit-seizure` como punto de partida para adaptar el codificador congelado a un paciente nuevo y medir si la puerta acepta el parche, comparando frente a la cabeza poblacional en validación cruzada por sujeto.
- Estadificación del sueño en estudios retrospectivos: emplear `sleep-edf-staging` para clasificar ventanas de 30 s en cinco fases y analizar el comportamiento de la clase crítica `N1`, que es la que suele perderse en sondas ingenuas por sujeto.
- Monitorización con control de deriva: integrar `make_conformal(mondrian=True)` en un pipeline que procese un flujo continuo de EEG y alerte cuando las puntuaciones no conformes salgan de la cobertura esperada.
- Evaluación de métodos de adaptación: servir como línea base reproducible para comparar técnicas de personalización (fine-tuning completo, sondas lineales, adaptación anclada) sobre los mismos datasets públicos.
- Desarrollo de software de bioseriales: usar `steadystate.read_patch()` y el mecanismo de `Refused` como ejemplo de carga segura de artefactos en producción de investigación.
- Reproducción de experimentos: el bundle fija el identificador del codificador y un digest de sus pesos, lo que permite reproducir exactamente la extracción de embeddings con `steadystate.encoders.embed_eeg(..., encoder='labram')`.
- Docencia y prototipado: el coste de 0,17 MB por tarea y el ajuste en CPU permiten demostrar el ciclo completo de adaptación y certificación en entornos sin GPU.

## Benchmarks y rendimiento

El autor indica que los resultados del piloto se midieron leave-one-subject-out, con la cabeza reajustada sin el sujeto evaluado, y con intervalos de bootstrap pareado al 95 % sobre sujetos. La información disponible se corta antes de mostrar las cifras: solo consta el encabezado de CHB-MIT (18 pacientes con cuatro o más crisis, 125 eventos, 421,6 sin unidad visible). No se han publicado resultados numéricos completos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el ajuste del parche por sujeto se completa en menos de un segundo según el autor; no requiere GPU.
- VRAM: no aplica para los bundles (0,17 MB por tarea). La extracción de embeddings con el codificador LaBraM congelado sí puede requerir GPU, aunque no se especifica VRAM en la información disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible para el codificador; los bundles en sí son triviales en memoria.
- Opciones de despliegue: paquete `listeningpost-steadystate` (`pip install listeningpost-steadystate`), extra opcional `[biosignal]` para el codificador, y `scripts/01_extract_embeddings.py` para generar embeddings. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: ajuste por sujeto en menos de un segundo en CPU; no se publican cifras de throughput del codificador.

## Comparativa con modelos similares

| Modelo | Codificador base | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `listeningpost/steadystate-eeg-labram` | `braindecode/labram-pretrained` | Crisis (CHB-MIT), sueño (Sleep-EDF) | BSD-3-Clause | Hugging Face |
| `listeningpost/steadystate-eeg-cbramod` | CBraMod | No disponible en la información | BSD-3-Clause | Hugging Face |
| `listeningpost/steadystate-eeg-cbramod-lejepa` | CBraMod-LeJEPA | Sueño | BSD-3-Clause | Hugging Face |
| `listeningpost/steadystate-eeg-universal-brain` | universal-brain-base | No disponible en la información | CC-BY-NC-4.0 | Hugging Face |

La diferencia principal entre las variantes es el codificador congelado subyacente y la licencia: las tres primeras son BSD-3-Clause y la de universal-brain es CC-BY-NC-4.0, lo que restringe el uso comercial. No se dispone de cifras comparativas de rendimiento entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no dispositivo médico: no está aprobado para uso clínico y los benchmarks son retrospectivos sobre datasets públicos.
- La cabeza poblacional M0 está ajustada sobre toda la cohorte de referencia, incluidos los sujetos nombrados en la documentación; evaluarla sobre CHB-MIT o Sleep-EDF es in-sample y sobreestima el rendimiento. Los números del piloto se midieron leave-one-subject-out con reajuste.
- No es un clasificador autónomo: su valor está en el parche por sujeto y en la puerta que decide si aplicarlo.
- Requiere embeddings del codificador exacto indicado en cada carpeta, con el mismo pooling, ventaneo y frecuencia de muestreo; el `config.json` fija el identificador y un digest de pesos.
- Algunos sujetos nunca superan la puerta y conservan la cabeza poblacional; es el comportamiento previsto.
- Riesgo de sesgo por cohorte: los datos provienen de dos conjuntos públicos concretos (CHB-MIT y Sleep-EDF) y la generalización a otras poblaciones, montajes o frecuencias de muestreo no está documentada.
- La licencia BSD-3-Clause permite uso comercial, pero la naturaleza de investigación del artefacto y la ausencia de validación clínica desaconsejan su uso en producción sanitaria.
- No hay información sobre cuantización, latencia del codificador ni requisitos de hardware del mismo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/listeningpost/steadystate-eeg-labram
- Codificador base: https://huggingface.co/braindecode/labram-pretrained
- Código (Apache-2.0): https://github.com/ListeningPost/steadystate
- Variante CBraMod: https://huggingface.co/listeningpost/steadystate-eeg-cbramod
- Variante CBraMod-LeJEPA: https://huggingface.co/listeningpost/steadystate-eeg-cbramod-lejepa
- Variante universal-brain: https://huggingface.co/listeningpost/steadystate-eeg-universal-brain
- Colección SteadyState: https://huggingface.co/collections/listeningpost/steadystate-6b21790fd4a8efac09ec80f8
- Space interactivo: https://huggingface.co/spaces/sethington/steadystate
