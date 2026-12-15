# listeningpost/steadystate-eeg-cbramod-lejepa

## Resumen

SteadyState EEG CBraMod-LeJEPA es un artefacto de investigación publicado por Listening Post que adapta el codificador de EEG `braindecode/cbramod-pretrained` mediante un objetivo LeJEPA (auto-supervisión con predicción en el espacio latente) para tareas de clasificación de sueño (sleep staging) sobre el conjunto de datos Sleep-EDF. No es un modelo de lenguaje ni un clasificador aislado: es un paquete de referencia (encoder adaptado más bundle de cabecera de clasificación y calibración conforme) diseñado para adaptar un codificador EEG congelado a un nuevo sujeto en CPU en menos de un segundo, con una compuerta que rechaza la adaptación si empeora alguna clase.

El problema que aborda es el de la personalización por sujeto en señales biomédicas: un probe ingenuo por sujeto tiende a degradar las clases raras (por ejemplo, la fase N1 del sueño o una crisis epiléptica). SteadyState ajusta una corrección por sujeto, la evalúa clase a clase sobre una porción posterior de los datos del propio sujeto y solo la aplica si supera la compuerta; además incorpora control conformal online para detectar deriva. El repositorio incluye `encoder.safetensors` (19,72 MB) y el bundle `sleep-edf-staging/` (0,17 MB) con cabecera poblacional, estadísticas de normalización, matriz de anclaje y cuantiles de no conformidad por clase.

Es relevante ahora porque propone un patrón reproducible de adaptación personalizada con calibración estadística explícita y fallo cerrado (carga que lanza `Refused` ante tensores ausentes, formas incorrectas o valores no finitos), orientado a investigación retrospectiva sobre datos públicos y no a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador EEG CBraMod adaptado con objetivo LeJEPA (auto-supervisión latente); cabecera lineal poblacional M0 más parche anclado por sujeto |
| Parametros totales | No disponible (pesos del encoder: 19,72 MB en safetensors; bundle de tarea: 0,17 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de 30 s para sleep staging; dimensión de embedding D = 200 para CBraMod) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión nativa; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de señales EEG, no de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`encoder.safetensors`, `sleep-edf-staging/model.safetensors`) más `config.json` |

## Arquitectura y entrenamiento

El encoder parte de `braindecode/cbramod-pretrained` y se adapta con un objetivo LeJEPA sobre 447 sujetos de EEG sin etiquetar procedentes de OpenNeuro (CC0) y CinC 2018. El encoder se mantiene congelado durante el uso: el método no reentrena el codificador por sujeto, sino que ajusta una cabecera lineal (M0) sobre la cohorte de referencia y, para un sujeto nuevo, un parche anclado hacia la matriz de segundo momento encogida de la cohorte (`c_anchor`, de forma `[D, D]`).

El bundle de sleep staging se construyó sobre 75 sujetos de Sleep-EDF con 192.620 ventanas de 30 s y cinco clases (`Wake`, `N1`, `N2`, `N3`, `REM`), marcando `N1` como clase crítica. La normalización previa aplica `(h - ref_mean) / ref_std` porque las salidas crudas del encoder contienen dimensiones constantes de gran magnitud que dominarían la normalización. La calibración usa puntuaciones de no conformidad fuera de pliegue (`mondrian_warm_scores_<class>`, 250 valores por clase) obtenidas con validación cruzada de cinco grupos por sujeto, lo que permite arrancar el controlador conformal condicional por clase sin abstenerse por defecto en clases raras. La carga es de fallo cerrado.

## Capacidades

- Clasificación de fases del sueño en cinco clases (`Wake`, `N1`, `N2`, `N3`, `REM`) a partir de embeddings de EEG en ventanas de 30 s.
- Adaptación personalizada por sujeto en CPU en menos de un segundo, con compuerta que rechaza el parche si degrada cualquier clase.
- Control conformal online condicional por clase (Mondrian) para detectar deriva en el flujo de datos.
- Extracción de embeddings EEG mediante `steadystate.encoders.embed_eeg` con `encoder='cbramod' | 'cbramod-lejepa' | 'labram'`.
- Carga segura de parches con `steadystate.read_patch()`, que rechaza parches que no superaron su compuerta.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo de señales biomédicas.

## Casos de uso

- Investigación en clasificación de sueño: usar el bundle `sleep-edf-staging` como línea base reproducible sobre Sleep-EDF y comparar métodos de adaptación por sujeto con la misma partición y métricas.
- Personalización rápida en entornos sin GPU: adaptar el codificador congelado a un sujeto nuevo en CPU en menos de un segundo, útil en laboratorios con estaciones de trabajo modestas.
- Monitorización con detección de deriva: el controlador conformal online permite marcar ventanas o sujetos donde la distribución de embeddings se aleja de la cohorte de referencia.
- Validación de pipelines de EEG: comprobar que la extracción de embeddings (muestreo, ventaneo, pooling) coincide con la configuración fijada en `config.json` antes de integrar un modelo en un estudio.
- Estudio de clases raras: el esquema de calibración condicional por clase con cuantiles fuera de pliegue sirve de plantilla para tareas con desbalance severo, como N1 en sueño o crisis en CHB-MIT.
- Docencia y reproducción metodológica: el repositorio de código (Apache-2.0) y el Space interactivo permiten reproducir el flujo completo de ajuste, certificación y compuerta sobre flujos grabados.
- Integración en investigación clínica retrospectiva: análisis offline de cohortes públicas con trazabilidad de licencias (BSD-3-Clause para pesos, Apache-2.0 para código).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona resultados piloto del método medidos leave-one-subject-out con intervalos de bootstrap pareado al 95 % sobre sujetos, pero los valores numéricos no aparecen en la información proporcionada y remiten al `README.md` del repositorio de código.

## Requisitos de hardware

- Inferencia en CPU: el ajuste por sujeto se completa en menos de un segundo en CPU según la model card; el encoder pesa 19,72 MB y el bundle 0,17 MB.
- VRAM estimada: no disponible; el flujo documentado es de CPU y no requiere GPU.
- GPU recomendadas: no disponibles; cualquier GPU con soporte de PyTorch podría acelerar la extracción de embeddings, pero no se documenta.
- Cabe en GPU de consumo: sí, por tamaño de pesos (decenas de MB), aunque no hay cifras de latencia en GPU.
- Opciones de despliegue: paquete `listeningpost-steadystate` (`pip install listeningpost-steadystate`, con extra `[biosignal]` para extracción de embeddings), script `scripts/01_extract_embeddings.py` y Space interactivo `sethington/steadystate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: adaptación por sujeto en menos de un segundo en CPU; no se publican cifras de throughput de extracción de embeddings.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SteadyState EEG CBraMod-LeJEPA (sleep) | No disponible (encoder 19,72 MB) | Ventanas de 30 s, D = 200 | Sleep staging con adaptación por sujeto | BSD-3-Clause | Hugging Face, código Apache-2.0 |
| SteadyState EEG CBraMod | No disponible | No disponible | Paquete de referencia CBraMod | BSD-3-Clause | Hugging Face |
| SteadyState EEG LaBraM | No disponible | No disponible | Paquete de referencia LaBraM | BSD-3-Clause | Hugging Face |
| SteadyState EEG universal-brain | No disponible (D = 768) | No disponible | Paquete de referencia universal-brain | CC-BY-NC-4.0 | Hugging Face |
| `braindecode/cbramod-pretrained` | No disponible | No disponible | Codificador EEG base | BSD-3-Clause | Hugging Face / braindecode |

La comparativa se limita a la familia SteadyState y al codificador base, porque la información disponible no incluye cifras de rendimiento de alternativas externas.

## Limitaciones y advertencias

- Artefacto de investigación, no dispositivo médico: no está aprobado para uso clínico y los resultados son retrospectivos sobre datos públicos.
- La cabecera poblacional M0 está ajustada sobre toda la cohorte de referencia, incluidos los sujetos de CHB-MIT y Sleep-EDF; evaluarla sobre esos sujetos es in-sample y sobreestima el rendimiento. Los números válidos son los medidos leave-one-subject-out con reajuste.
- No es un clasificador autónomo: su valor está en el parche por sujeto y en la compuerta que decide si aplicarlo; algunos sujetos nunca superan la compuerta y conservan la cabecera poblacional.
- Dependencia estricta del encoder: el bundle exige embeddings del codificador exacto indicado en `config.json`, con el mismo pooling, ventaneo y frecuencia de muestreo; el config fija el id del encoder y un digest de sus pesos.
- Riesgo de deriva y de calibración: el control conformal mitiga la deriva, pero no garantiza cobertura si el sujeto o el montaje difieren sustancialmente de la cohorte de referencia.
- Sesgos: la cohorte de referencia (447 sujetos sin etiquetar; 75 sujetos de Sleep-EDF) no se describe por edad, sexo, patología ni dispositivo de registro, por lo que no se puede evaluar su representatividad.
- Licencia BSD-3-Clause en pesos y Apache-2.0 en código: permisivas para uso comercial, pero el aviso de no dispositivo médico limita su uso en productos sanitarios.
- No hay información sobre cuantizaciones, idiomas ni pipeline de Hugging Face; el repositorio aparece con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/steadystate-eeg-cbramod-lejepa
- CBraMod SteadyState: https://huggingface.co/listeningpost/steadystate-eeg-cbramod
- LaBraM SteadyState: https://huggingface.co/listeningpost/steadystate-eeg-labram
- universal-brain SteadyState: https://huggingface.co/listeningpost/steadystate-eeg-universal-brain
- Colección SteadyState: https://huggingface.co/collections/listeningpost/steadystate-6b21790fd4a8efac09ec80f8
- Space interactivo: https://huggingface.co/spaces/sethington/steadystate
- Código (Apache-2.0): https://github.com/ListeningPost/steadystate
- Modelo base: https://huggingface.co/braindecode/cbramod-pretrained
