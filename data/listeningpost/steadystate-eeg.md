# listeningpost/steadystate-eeg

## Resumen

SteadyState EEG es un artefacto de investigación publicado por Listening Post que agrupa cabezales de clasificación adaptados por sujeto para cuatro codificadores de EEG congelados (`cbramod`, `cbramod-lejepa`, `labram` y `universal-brain`). No es un modelo de lenguaje ni un modelo generativo: es un conjunto de *bundles* que contienen los parámetros necesarios para adaptar un codificador de EEG preentrenado a un nuevo sujeto en CPU en menos de un segundo, sin reentrenar el codificador.

El método resuelve un problema concreto de los modelos fundacionales de bioseriales: los cabezales poblacionales pierden las clases raras (crisis epilépticas, fase N1 del sueño) al hacer un ajuste ingenuo por sujeto. SteadyState ajusta una corrección, la evalúa clase por clase sobre una porción posterior de los datos del propio sujeto y solo la aplica si ninguna clase empeora; después, un control conformal online (Mondrian, condicional por clase) vigila la deriva de la distribución.

Es relevante porque demuestra que la adaptación personalizada de codificadores de EEG puede hacerse con presupuestos de cómputo mínimos (bundles de 0,17 MB a 2,4 MB, más un codificador LeJEPA de ~20 MB) y con garantías de calibración, sobre tareas públicas de PhysioNet (detección de crisis en CHB-MIT y estadificación del sueño en Sleep-EDF). El repositorio se declara explícitamente como artefacto de investigación, no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal lineal de clasificación (M0) sobre embeddings congelados de codificadores transformer de EEG (CBraMod, LaBraM, universal-brain); adaptación por sujeto con patch anclado y control conformal Mondrian |
| Parametros totales | No disponible como cifra única; los bundles por tarea ocupan 0,17 MB (CBraMod, LaBraM) y 2,38-2,39 MB (universal-brain); el codificador LeJEPA adaptado pesa 19,72 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; las ventanas de entrada son de 8 s (detección de crisis) y 30 s (estadificación del sueño) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (presumiblemente fp32/fp16, no especificado) |
| Idiomas soportados | No aplica (señales EEG, no texto) |
| Licencia | `other` / `per-folder`: BSD-3-Clause en `cbramod/`, `cbramod-lejepa/` y `labram/`; CC BY-NC 4.0 en `universal-brain/` (solo investigación y uso no comercial) |
| Formato de pesos | safetensors (`model.safetensors`, `encoder.safetensors`, `patch.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: contiene los *reference bundles* derivados de cuatro codificadores de EEG preentrenados (`braindecode/cbramod-pretrained`, `braindecode/labram-pretrained` y `facebook/universal-brain-base`). Cada bundle de tarea incluye el cabezal poblacional `m0_weight` `[C, D]` y `m0_bias` `[C]` ajustado sobre toda la cohorte de referencia; la estandarización `ref_mean`/`ref_std` `[D]` que se aplica a la salida del codificador antes de normalizar; la matriz de segundos momentos encogida `c_anchor` `[D, D]` hacia la que se contrae el patch anclado; y `mondrian_warm_scores_<class>` `[250]`, un resumen de cuantiles de puntuaciones de no conformidad *out-of-fold* por clase que inicializa el controlador condicional por clase.

La dimensión de embedding es D = 200 para CBraMod y LaBraM, y D = 768 para universal-brain. La cohorte de referencia para detección de crisis en CHB-MIT es de 23 pacientes y 426.851 ventanas de 8 s (CBraMod) o 24 pacientes y 437.491 ventanas (LaBraM y universal-brain); para estadificación del sueño en Sleep-EDF, 75 sujetos y 192.620 ventanas de 30 s. El codificador `cbramod-lejepa/encoder.safetensors` (19,72 MB, sha256 `aae7d936171c...`) se adapta con aprendizaje autosupervisado LeJEPA de vista buena sobre 447 sujetos de EEG sin etiquetar (OpenNeuro CC0 + CinC 2018).

La innovación técnica principal es el mecanismo de rechazo: el patch por sujeto se ajusta sobre ventanas tempranas, se certifica clase por clase sobre ventanas posteriores del mismo sujeto y solo sustituye al cabezal poblacional si ninguna clase empeora. La carga falla en cerrado (`Refused`) ante tensores ausentes, formas incorrectas, valores no finitos o esquemas desconocidos.

## Capacidades

- Clasificación de crisis epilépticas en ventanas de 8 s (clases `non_seizure`, `seizure`), con `seizure` marcada como clase crítica.
- Estadificación del sueño en ventanas de 30 s (clases `Wake`, `N1` crítica, `N2`, `N3`, `REM`).
- Adaptación por sujeto en CPU en menos de un segundo, sin reentrenar el codificador.
- Certificación clase por clase del patch antes de aplicarlo, con rechazo si alguna clase empeora.
- Control conformal online condicional por clase (Mondrian) para detectar deriva de la distribución.
- Extracción de embeddings de EEG mediante `steadystate.encoders.embed_eeg` con los codificadores `cbramod`, `cbramod-lejepa` o `labram`.
- Carga segura de patches mediante `steadystate.read_patch()`, que rechaza patches que no superaron su puerta de validación.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: es un pipeline de clasificación de señales.

## Casos de uso

- Detección retrospectiva de crisis epilépticas en registros de monitorización: se extraen embeddings de ventanas de 8 s con CBraMod o LaBraM y se aplica el bundle `chb-mit-seizure`, adaptándolo por paciente con ventanas tempranas y certificándolo con ventanas posteriores para no degradar la sensibilidad a crisis.
- Estadificación del sueño en estudios de polisomnografía: el bundle `sleep-edf-staging` clasifica ventanas de 30 s en cinco fases y protege específicamente la clase N1, la más propensa a perderse en ajustes ingenuos por sujeto.
- Investigación en modelos fundacionales de bioseriales: el repositorio sirve como línea base reproducible para comparar codificadores (CBraMod, CBraMod-LeJEPA, LaBraM, universal-brain) bajo el mismo protocolo de adaptación y calibración.
- Sistemas de monitorización con control de deriva: el controlador conformal Mondrian condicional por clase permite vigilar la fiabilidad de las predicciones a lo largo de un flujo continuo de EEG y detectar cambios de distribución.
- Evaluación de calibración en clases raras: los resúmenes `mondrian_warm_scores_<class>` permiten inicializar el controlador de forma que una clase con pocas ventanas de calibración no se abstenga por defecto, útil en estudios con eventos poco frecuentes.
- Prototipado en entornos sin GPU: al requerir solo CPU y menos de un segundo por adaptación, el método encaja en validaciones rápidas de cohortes pequeñas o en entornos de laboratorio con recursos limitados.
- Auditoría de licencias en pipelines mixtos: la separación por carpetas permite usar los bundles BSD-3 en contextos comerciales y reservar `universal-brain/` (CC BY-NC 4.0) a investigación no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo (cohortes de referencia, número de ventanas, certificación clase por clase y control conformal) pero no incluye cifras de exactitud, sensibilidad, F1 ni cobertura conformal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los bundles ocupan entre 0,17 MB y 2,4 MB y el codificador LeJEPA 19,72 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; el método está diseñado para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, con holgura, aunque no es necesario; la adaptación se hace en CPU.
- Opciones de despliegue: paquete `listeningpost-steadystate` (con extra `[biosignal]` para extracción de embeddings), script `scripts/01_extract_embeddings.py` y carga directa de safetensors mediante `SteadyStateHead.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la adaptación por sujeto se completa en CPU en menos de un segundo según la model card; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SteadyState EEG (`cbramod/`, `labram/`) | Bundles de adaptación sobre codificadores congelados | 0,17 MB por tarea | Ventanas de 8 s y 30 s | BSD-3-Clause | Hugging Face + GitHub |
| SteadyState EEG (`universal-brain/`) | Bundles de adaptación sobre codificador congelado | 2,38-2,39 MB por tarea | Ventanas de 8 s y 30 s | CC BY-NC 4.0 | Hugging Face + GitHub |
| CBraMod pretrained (`braindecode/cbramod-pretrained`) | Codificador de EEG | No disponible | No disponible | BSD-3-Clause | Hugging Face |
| LaBraM pretrained (`braindecode/labram-pretrained`) | Codificador de EEG | No disponible | No disponible | BSD-3-Clause | Hugging Face |
| universal-brain-base (`facebook/universal-brain-base`) | Codificador de EEG | No disponible | No disponible | CC BY-NC 4.0 | Hugging Face |

La comparación con alternativas de la misma categoría (cabezales de clasificación de EEG adaptados por sujeto con calibración conformal) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no dispositivo médico: la model card indica explícitamente que no está aprobado para uso clínico y que el benchmark es retrospectivo sobre conjuntos de datos públicos.
- Licencias heterogéneas por carpeta: `universal-brain/` es CC BY-NC 4.0 y restringe el uso comercial; solo `cbramod/`, `cbramod-lejepa/` y `labram/` son BSD-3-Clause. Hay que comprobar la carpeta antes de usar un bundle.
- Dependencia del codificador: los bundles requieren los embeddings del codificador correspondiente (D = 200 o D = 768); no son autónomos.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de falsos negativos en clases raras si la certificación por sujeto no dispone de suficientes ventanas representativas.
- Sesgos conocidos: no disponibles en la información proporcionada; las cohortes de referencia (CHB-MIT, Sleep-EDF) pueden no representar poblaciones clínicas diversas.
- Limitaciones de contexto: las ventanas de entrada están fijas en 8 s (crisis) y 30 s (sueño); no se documenta soporte para secuencias más largas.
- Carga en cerrado: tensores ausentes, formas incorrectas, valores no finitos o esquemas desconocidos provocan `Refused`; los pipelines deben manejar esta excepción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere una validación comunitaria muy limitada.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no es posible evaluar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/steadystate-eeg
- Código (Apache-2.0): https://github.com/ListeningPost/steadystate
- Codificador CBraMod: https://huggingface.co/braindecode/cbramod-pretrained
- Codificador LaBraM: https://huggingface.co/braindecode/labram-pretrained
- Codificador universal-brain: https://huggingface.co/facebook/universal-brain-base
- Conjunto de datos CHB-MIT: no disponible como enlace en la información proporcionada
- Conjunto de datos Sleep-EDF: no disponible como enlace en la información proporcionada
