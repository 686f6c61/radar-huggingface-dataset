# listeningpost/steadystate-eeg-cbramod

## Resumen

SteadyState es un método de adaptación por sujeto para modelos fundacionales de EEG, publicado por Listening Post. Este repositorio concreto (`listeningpost/steadystate-eeg-cbramod`) contiene los "reference bundles" para el encoder congelado `braindecode/cbramod-pretrained`, que produce embeddings de 200 dimensiones. El problema que resuelve es la pérdida de clases raras (crisis epilépticas, fases de sueño poco frecuentes) al adaptar un clasificador poblacional a un sujeto nuevo con pocos datos: en lugar de reentrenar el encoder, se ajusta una cabeza lineal en CPU en menos de un segundo y se decide, clase por clase, si la adaptación mejora o empeora respecto a la cabeza poblacional.

El repositorio incluye dos tareas sobre conjuntos de datos públicos de PhysioNet: detección de crisis sobre CHB-MIT (23 pacientes, 426.851 ventanas de 8 s) y estadificación del sueño sobre Sleep-EDF (75 sujetos, 192.620 ventanas de 30 s). Cada bundle ocupa 0,17 MB y contiene la cabeza poblacional, los parámetros de estandarización, la matriz de anclaje y los resúmenes de cuantiles para control conformal condicional por clase. Es un artefacto de investigación, no un dispositivo médico, y no está aprobado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder EEG congelado CBraMod (braindecode/cbramod-pretrained) + cabeza lineal adaptativa por sujeto con anclaje y control conformal |
| Parametros totales | No disponible (el bundle pesa 0,17 MB por tarea; el encoder base no se incluye en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; ventanas de 8 s (CHB-MIT) y 30 s (Sleep-EDF) a la frecuencia de muestreo original |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión nativa) |
| Idiomas soportados | No aplica (señal EEG, no texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por carpeta de tarea) |

## Arquitectura y entrenamiento

El método no entrena un modelo nuevo: parte de los embeddings de la última capa del encoder congelado `braindecode/cbramod-pretrained` (200 dimensiones, con pooling fijo) y ajusta una cabeza lineal `m0_weight` [C, D] y `m0_bias` [C] sobre toda la cohorte de referencia. Para la adaptación a un sujeto nuevo se calcula un parche anclado hacia `c_anchor`, la matriz de segundo momento encogida de la cohorte de referencia, que actúa como regularizador. El parche se ajusta con ventanas tempranas del sujeto y se certifica en ventanas posteriores del mismo sujeto, clase por clase; si alguna clase empeora, el parche se rechaza y se mantiene la cabeza poblacional.

El control de deriva se realiza con predicción conformal condicional por clase (Mondrian), inicializada con `mondrian_warm_scores_<class>`, un resumen de 250 cuantiles de puntuaciones no conformes out-of-fold calculadas con validación cruzada en cinco grupos de sujetos. La carga falla en cerrado: tensor ausente, forma incorrecta, valor no finito o esquema desconocido lanzan `Refused`. El config fija el identificador del encoder y un digest de sus pesos, de modo que el bundle solo acepta embeddings del encoder exacto, con el mismo pooling y ventana.

## Capacidades

- Clasificación de crisis epilépticas (binaria: `non_seizure` vs `seizure`, con la clase crítica `seizure`) sobre ventanas de 8 s de CHB-MIT.
- Estadificación del sueño en cinco clases (`Wake`, `N1` crítica, `N2`, `N3`, `REM`) sobre ventanas de 30 s de Sleep-EDF.
- Adaptación por sujeto en CPU en menos de un segundo, sin reentrenar el encoder.
- Certificación de la adaptación clase por clase sobre datos posteriores del propio sujeto, con rechazo automático si alguna clase empeora.
- Control conformal online condicional por clase, con inicialización desde cuantiles out-of-fold para evitar que clases raras con pocas ventanas de calibración queden en abstención por defecto.
- Extracción de embeddings mediante `steadystate.encoders.embed_eeg` (encoders `cbramod`, `cbramod-lejepa`, `labram`) o el script `scripts/01_extract_embeddings.py`.
- Persistencia de parches en safetensors con validación al cargar (`steadystate.read_patch()` rechaza parches que no superaron la puerta).

## Casos de uso

- Detección de crisis en monitorización retrospectiva: el bundle `chb-mit-seizure` ofrece una cabeza poblacional y un procedimiento de adaptación por paciente para clasificar ventanas de 8 s; útil para evaluar pipelines de detección sobre registros históricos antes de llevar el método a un entorno clínico.
- Estadificación del sueño en estudios de polisomnografía: el bundle `sleep-edf-staging` clasifica ventanas de 30 s en cinco fases y permite adaptar la cabeza a cada sujeto con sus primeras ventanas, certificando en las posteriores.
- Investigación en adaptación de modelos fundacionales: el repositorio sirve como referencia reproducible para comparar estrategias de ajuste por sujeto (cabeza poblacional, parche anclado, rechazo por puerta) sobre dos tareas públicas.
- Desarrollo de sistemas con control de deriva: el control conformal Mondrian warm-started permite construir flujos que monitoricen la distribución de puntuaciones a lo largo de una grabación y detecten cambios de régimen.
- Evaluación de encoders EEG: al estar disponibles bundles para CBraMod, CBraMod-LeJEPA, LaBraM y universal-brain-base, se pueden comparar embeddings de distintos encoders bajo el mismo protocolo de adaptación.
- Docencia y reproducción de resultados: los bundles de 0,17 MB y el código Apache-2.0 permiten reproducir el piloto leave-one-subject-out en máquinas sin GPU.
- Integración en pipelines de investigación con datos de PhysioNet: el formato safetensors y la API de `SteadyStateHead` facilitan incorporar la adaptación a scripts existentes de procesado de EEG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card menciona un piloto leave-one-subject-out sobre CHB-MIT (17 pacientes con cuatro o más crisis, 89 eventos) con intervalos de bootstrap pareado al 95 % sobre sujetos, pero los valores numéricos no aparecen en el extracto disponible. El resto del pilot, incluyendo lo que no funcionó, se remite al `README.md` del repositorio de código.

## Requisitos de hardware

- Inferencia en CPU: el ajuste del parche por sujeto se completa en menos de un segundo en CPU, según la model card.
- VRAM: no aplica para los bundles (0,17 MB por tarea); el encoder CBraMod congelado se ejecuta aparte y su huella depende del tamaño del lote y de la longitud de las ventanas.
- GPU recomendadas: no disponible; el método está diseñado para funcionar sin GPU.
- Cabe en GPU de consumo: sí, para la extracción de embeddings del encoder; la adaptación en sí es CPU-only.
- Opciones de despliegue: paquete `listeningpost-steadystate` (`pip install listeningpost-steadystate`, con extra `[biosignal]` para extracción de embeddings); carga de bundles con `SteadyStateHead.from_pretrained`; parches en safetensors con `steadystate.read_patch()`.
- Latencia y throughput: adaptación por sujeto inferior a un segundo en CPU; no se publican cifras de throughput de extracción de embeddings.

## Comparativa con modelos similares

| Modelo | Encoder base | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `listeningpost/steadystate-eeg-cbramod` | braindecode/cbramod-pretrained | Crisis (CHB-MIT), sueño (Sleep-EDF) | BSD-3-Clause | Hugging Face |
| `listeningpost/steadystate-eeg-cbramod-lejepa` | CBraMod-LeJEPA | Sueño | BSD-3-Clause | Hugging Face |
| `listeningpost/steadystate-eeg-labram` | LaBraM | No disponible en el extracto | BSD-3-Clause | Hugging Face |
| `listeningpost/steadystate-eeg-universal-brain` | universal-brain-base | No disponible en el extracto | CC-BY-NC-4.0 | Hugging Face |

Los cuatro bundles comparten el mismo método SteadyState y se diferencian por el encoder congelado y las tareas cubiertas. La comparativa de rendimiento entre ellos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no dispositivo médico: no está aprobado para uso clínico y los resultados son retrospectivos sobre conjuntos de datos públicos.
- La cabeza poblacional está ajustada sobre toda la cohorte de referencia, incluidos todos los pacientes y sujetos nombrados; evaluarla sobre sujetos de CHB-MIT o Sleep-EDF es in-sample y sobreestima el rendimiento. Los números del piloto se midieron leave-one-subject-out con la cabeza reajustada sin el sujeto de prueba.
- No es un clasificador autónomo: su valor está en el parche por sujeto y en la puerta que decide si aplicarlo.
- Requiere embeddings del encoder exacto indicado en cada carpeta, con el mismo pooling, ventana y frecuencia de muestreo; el config fija el identificador y un digest de pesos.
- Algunos sujetos nunca superan la puerta y conservan la cabeza poblacional; es un comportamiento intencionado, no un fallo.
- La carga falla en cerrado ante tensor ausente, forma incorrecta, valor no finito o esquema desconocido (`Refused`).
- Licencia BSD-3-Clause para el bundle y el encoder; el código del método es Apache-2.0. El bundle `universal-brain` usa CC-BY-NC-4.0, con restricción de uso comercial.
- No se dispone de datos sobre sesgos poblacionales, cobertura por subgrupos ni comportamiento fuera de los conjuntos de datos de referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/listeningpost/steadystate-eeg-cbramod
- Colección SteadyState: https://huggingface.co/collections/listeningpost/steadystate-6b21790fd4a8efac09ec80f8
- Bundle CBraMod-LeJEPA: https://huggingface.co/listeningpost/steadystate-eeg-cbramod-lejepa
- Bundle LaBraM: https://huggingface.co/listeningpost/steadystate-eeg-labram
- Bundle universal-brain: https://huggingface.co/listeningpost/steadystate-eeg-universal-brain
- Código (Apache-2.0): https://github.com/ListeningPost/steadystate
- Demo interactiva: https://huggingface.co/spaces/sethington/steadystate
- Encoder base: https://huggingface.co/braindecode/cbramod-pretrained
