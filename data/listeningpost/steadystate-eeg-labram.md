# listeningpost/steadystate-eeg-labram

## Resumen
SteadyState-eeg-labram es un artefacto de investigación publicado por Listening Post que adapta el codificador congelado `braindecode/labram-pretrained` (un brain foundation model para EEG con embeddings de 200 dimensiones) a sujetos nuevos mediante un procedimiento de ajuste en CPU que tarda segundos. El repositorio contiene los llamados "reference bundles": cabezales poblacionales entrenados sobre cohortes de referencia y estadísticos necesarios para adaptar un sujeto nuevo sin estado externo, junto con control conformal en línea para detectar deriva en la señal.

Se distribuyen dos tareas sobre datos públicos de PhysioNet: detección de crisis epilépticas sobre CHB-MIT (24 pacientes, 437.491 ventanas de 8 s, clases `non_seizure` y `seizure`) y estadificación del sueño sobre Sleep-EDF (75 sujetos, 192.620 ventanas de 30 s, clases `Wake`, `N1`, `N2`, `N3` y `REM`). Cada carpeta ocupa 0,17 MB, de modo que el valor del repositorio no está en los pesos del codificador sino en los metadatos de calibración, la matriz de anclaje y los resúmenes de puntuaciones conformales fuera de fold por clase.

Es relevante ahora porque propone una alternativa ligera al fine-tuning completo: adaptación por sujeto con una compuerta que rechaza el parche si empeora alguna clase, algo crítico cuando las clases raras (una crisis, la fase N1) se pierden con un probe ingenuo. El propio autor lo declara explícitamente como artefacto de investigación y no como dispositivo médico, sin validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer congelado tipo LaBraM (embeddings de 200 dimensiones) más cabezal lineal de adaptación y control conformal en línea |
| Parametros totales | No disponible (los bundles pesan 0,17 MB cada uno; el codificador base no está incluido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de 8 s en CHB-MIT y de 30 s en Sleep-EDF) |
| Tipos de cuantizacion | No disponible (los tensores se almacenan en safetensors; el método está pensado para ejecutarse en CPU) |
| Idiomas soportados | No disponible (señales EEG, no texto) |
| Licencia | mitnc-1.0 (campo `license: other` con `license_name: mitnc-1.0`; la model card menciona además bsd-3-clause heredada del codificador upstream) |
| Formato de pesos | safetensors (`config.json` y `model.safetensors` por tarea) |

## Arquitectura y entrenamiento
El componente base es `braindecode/labram-pretrained`, un codificador de EEG que produce un embedding de 200 dimensiones por ventana tras un pooling de la última capa. Sobre esas representaciones, SteadyState entrena un cabezal poblacional M0 (`m0_weight` de forma `[C, D]` y `m0_bias` de forma `[C]`) con todos los sujetos de la cohorte de referencia, y guarda además la estandarización por dimensión (`ref_mean`, `ref_std`) para corregir dimensiones constantes de gran magnitud que dominan la normalización, y una matriz de segundo momento encogida (`c_anchor`, `[D, D]`) hacia la que se atrae el parche anclado por sujeto.

La adaptación se ajusta sobre ventanas tempranas del sujeto y se certifica clase por clase sobre una porción posterior de sus propios datos; solo se aplica si ninguna clase empeora. El control conformal en línea es condicional por clase (Mondrian) y se inicializa con 250 puntuaciones de no conformidad fuera de fold por clase (`mondrian_warm_scores_<class>`), calculadas agrupando a los sujetos en cinco grupos y puntuando cada grupo con un cabezal entrenado en los otros cuatro. La carga es de fallo cerrado: tensor ausente, forma incorrecta, valor no finito o esquema desconocido lanzan `Refused`. Los datos de referencia son CHB-MIT y Sleep-EDF de PhysioNet.

## Capacidades
- Detección binaria de crisis epilépticas sobre ventanas de 8 s de EEG (tarea `chb-mit-seizure`).
- Estadificación del sueño en cinco clases (`Wake`, `N1`, `N2`, `N3`, `REM`) sobre ventanas de 30 s (tarea `sleep-edf-staging`).
- Adaptación rápida por sujeto en CPU a partir de embeddings extraídos con el codificador congelado concreto indicado en la configuración.
- Compuerta de seguridad que rechaza el parche si degrada cualquier clase evaluada en datos de certificación posteriores.
- Control conformal condicional por clase con inicialización warm-start para clases raras.
- Extracción de embeddings mediante `steadystate.encoders.embed_eeg` con los codificadores `labram`, `cbramod` y `cbramod-lejepa`.
- Verificación de procedencia de los parches (flag de certificación, identificador de codificador, esquema, formas y digest SHA-256) al leer con `steadystate.read_patch()`.
- No es un modelo de texto: no hay generación lingüística, tool calling ni capacidades multimodales.

## Casos de uso
- Prototipado de detección de crisis en investigación: usar el bundle `chb-mit-seizure` como cabezal poblacional de partida y adaptarlo por paciente con ventanas tempranas, certificando con ventanas posteriores. Adecuado porque las crisis son eventos raros y el anclaje evita que un probe por sujeto las pierda.
- Estadificación del sueño en cohortes nuevas: aplicar `sleep-edf-staging` sobre embebidos de LaBraM a 30 s y ajustar por sujeto. La clase N1, la más difícil, se protege con la compuerta y el control conformal Mondrian en lugar de quedar descartada por falta de ejemplos.
- Monitorización experimental con detección de deriva: el controlador conformal en línea observa la secuencia de puntuaciones y detecta cambios de distribución sin reentrenar el codificador.
- Evaluación comparativa de codificadores de EEG: al existir bundles equivalentes para LaBraM, CBraMod, CBraMod-LeJEPA y universal-brain-base, permite medir sobre las mismas tareas qué representación se adapta mejor por sujeto.
- Benchmark retrospectivo reproducible: los tamaños, clases y ventanas están fijados (437.491 ventanas de 8 s y 192.620 ventanas de 30 s) y la carga falla de forma cerrada, lo que facilita replicar experimentos con datos públicos de PhysioNet.
- Integración en pipelines de investigación en CPU: el ajuste tarda segundos y los bundles son de kilobytes, por lo que puede ejecutarse dentro de un flujo de exploración de datos sin GPUs ni servicio de inferencia dedicado.
- Demostración interactiva: el Space `sethington/steadystate` permite reproducir el método sobre flujos grabados para docencia o revisión metodológica.

## Benchmarks y rendimiento
La model card indica que los resultados del piloto se midieron leave-one-subject-out y con intervalos de confianza del 95 % por bootstrap emparejado sobre sujetos, y remite al repositorio de código para el informe completo, pero los valores numéricos no están en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia y adaptación en CPU: el ajuste por sujeto se describe como ejecutable en CPU en segundos.
- VRAM estimada: no disponible; el repositorio pesa 0,0 GB y cada bundle 0,17 MB, aunque el codificador LaBraM congelado no está incluido y debe obtenerse por separado.
- GPU recomendadas: no especificadas por el autor. Para extraer embeddings del codificador habría que dimensionar según la implementación de `braindecode/labram-pretrained`.
- GPU consumer: sin datos concretos; el método en sí no requiere acelerador.
- Despliegue: paquete `listeningpost-steadystate` (con extra `[biosignal]` para extracción de embebidos), script `scripts/01_extract_embeddings.py` y lectura de parches con `steadystate.read_patch()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; el único dato es que el ajuste se completa en segundos.

## Comparativa con modelos similares

| Modelo | Tarea | Codificador base | Licencia | Disponible en |
|---|---|---|---|---|
| `listeningpost/steadystate-eeg-labram` | Crisis y sueño | LaBraM (200-d) | mitnc-1.0 (`other`) | Hugging Face |
| `listeningpost/steadystate-eeg-cbramod` | Crisis y sueño | CBraMod | bsd-3-clause | Hugging Face |
| `listeningpost/steadystate-eeg-cbramod-lejepa` | Sueño | CBraMod-LeJEPA | bsd-3-clause | Hugging Face |
| `listeningpost/steadystate-eeg-universal-brain` | Crisis y sueño | universal-brain-base (768-d) | cc-by-nc-4.0 | Hugging Face |

La diferencia entre las versiones SteadyState está en el codificador que fija la configuración: la extracción debe hacerse con el mismo codificador, pooling, ventaneado y frecuencia de muestreo; las variantes de universal-brain usan embeddings de 768 dimensiones frente a las 200 de CBraMod y LaBraM. No se dispone de comparación rendimiento-a-rendimiento entre variantes en la información proporcionada.

## Limitaciones y advertencias
- Artefacto de investigación, no dispositivo médico; el benchmark es retrospectivo y solo sobre conjuntos públicos, sin validación clínica.
- El cabezal poblacional se ajustó sobre toda la cohorte de referencia, incluidos los pacientes y sujetos citados; evaluarlo sobre sujetos de CHB-MIT o Sleep-EDF es in-sample y sobreestima el rendimiento.
- No es un clasificador autónomo: su valor está en el parche por sujeto y en la compuerta que decide si se aplica.
- Dependencia estricta del codificador: la configuración fija el identificador y un digest de los pesos; usar otro codificador, pooling o frecuencia de muestreo invalida el bundle.
- Algunos sujetos nunca superan la compuerta y conservan el cabezal poblacional, lo que es intencional pero implica que la adaptación no se aplica siempre.
- La verificación de procedencia es por metadatos y no constituye resistencia criptográfica: el archivo no está firmado.
- Riesgo de alucinación no aplicable en el sentido textual, pero sí existe riesgo de falsos negativos en clases raras si la compuerta o la calibración se usan fuera de su distribución prevista.
- Licencia: el campo de la model card indica `other` con nombre `mitnc-1.0`, mientras el texto de la model card afirma `bsd-3-clause`; conviene revisar el archivo LICENSE antes de cualquier uso, especialmente comercial.
- Sesgos no documentados en la información disponible; el rendimiento depende de la composición de las cohortes de referencia de PhysioNet.

## Enlaces
- Hugging Face: https://huggingface.co/listeningpost/steadystate-eeg-labram
- Codigo (Apache-2.0): https://github.com/ListeningPost/steadystate
- Variante CBraMod: https://huggingface.co/listeningpost/steadystate-eeg-cbramod
- Variante CBraMod-LeJEPA: https://huggingface.co/listeningpost/steadystate-eeg-cbramod-lejepa
- Variante universal-brain: https://huggingface.co/listeningpost/steadystate-eeg-universal-brain
- Coleccion SteadyState: https://huggingface.co/collections/listeningpost/steadystate-6b21790fd4a8efac09ec80f8
- Space interactivo: https://huggingface.co/spaces/sethington/steadystate
- Instalacion: `pip install listeningpost-steadystate` y `pip install 'listeningpost-steadystate[biosignal]'`
