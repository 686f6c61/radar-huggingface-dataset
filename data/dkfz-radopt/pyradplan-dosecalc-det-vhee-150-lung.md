# DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-150-lung

## Resumen

pyRadPlan-dosecalc-Det-VHEE-150-lung es un modelo neuronal determinista para el calculo de dosis en radioterapia con electrones de muy alta energia (VHEE, Very High Energy Electrons) a una energia fija de 150 MeV. Lo desarrolla el grupo DKFZ-RadOpt y se publica como parte del ecosistema pyRadPlan, una libreria de codigo abierto para planificacion de radioterapia. El modelo resuelve un problema concreto: sustituir el calculo de dosis basado en simulaciones Monte Carlo o en algoritmos analiticos por una prediccion neuronal de una sola pasada hacia delante, reduciendo el coste computacional de la planificacion.

La entrada es un cuboide de tomografia computarizada (CT) junto con un beamlet (un haz elemental), y la salida es un cuboide local de dosis fisica. La red empleada es `ConvBayes_new`, una arquitectura convolucional que se integra en pyRadPlan como motor de calculo de dosis `AIBeamletEngine`. El modelo esta especializado por energia y por anatomia: esta version cubre 150 MeV y casos de pulmon, y existen modelos hermanos para 100 MeV y 200 MeV.

Es relevante porque demuestra un flujo de trabajo reproducible de IA aplicada a fisica medica dentro de una herramienta de planificacion real, con un contrato de modelo declarativo (`model.py`, `preprocessor.py`, `weights.safetensors`, `model_config.json`) y una licencia permisiva BSD-3-Clause. El repositorio figura con 0 GB y sin descargas en el momento de la consulta, lo que sugiere una publicacion reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ConvBayes_new` (red convolucional, inferencia determinista en una sola pasada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada volumetrica: cuboide CT + beamlet; ventana de profundidad [−350, 350] mm) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32/FP16) |
| Idiomas soportados | no aplica (modelo de imagen medica, sin interfaz de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`weights.safetensors`) |

Parametros adicionales de operacion:

| Parametro | Valor |
|---|---|
| Modalidad de radiacion | VHEE (electrones de muy alta energia) |
| Energia de haz | 150 MeV (fija, modelo monoenergetico) |
| Anatomia | pulmon |
| Maquina de entrenamiento | generica |
| Rejilla de muestreo | 2 mm de espaciado |
| Anchura lateral del campo | 72 mm (±36 mm) |
| Salida | `physical_dose` (dosis fisica) |
| Integracion | `AIBeamletEngine` de pyRadPlan |

## Arquitectura y entrenamiento

La arquitectura es `ConvBayes_new`, una red convolucional que opera sobre representaciones volumetricas. El preprocesador asociado, `ConvDoseSinglePreprocessor`, se encarga del ensamblado de la entrada (cuboide CT y beamlet), de la pasada hacia delante y del escalado de la salida. El diseno es determinista: una unica pasada hacia delante produce la prediccion de dosis, sin muestreo estocastico ni ensembles en tiempo de inferencia, lo que es coherente con el uso previsto como motor de calculo dentro de un planificador.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens (no aplica) ni sobre si se emplearon tecnicas de ajuste fino como RLHF o DPO (no aplica a este dominio). La model card solo declara las asunciones de entrenamiento: modalidad VHEE, energia fija de 150 MeV, anatomia pulmonar, maquina generica y una rejilla de muestreo de 2 mm con anchura lateral de campo de 72 mm y ventana de profundidad de ±350 mm respecto al origen del beamlet. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, que no tienen sentido en este contexto.

## Capacidades

- Prediccion de dosis fisica local a partir de un cuboide CT y un beamlet, para electrones de 150 MeV.
- Calculo determinista en una sola pasada hacia delante, apto para integrarse en bucles de optimizacion de planes.
- Funcionamiento como motor de calculo de dosis `AIBeamletEngine` dentro de pyRadPlan mediante configuracion declarativa.
- Salida de dosis fisica (`physical_dose`) sobre una rejilla de 2 mm.
- Cobertura de una anchura lateral de campo de 72 mm (±36 mm) y una ventana de profundidad de [−350, 350] mm.
- Especializacion por anatomia (pulmon) y por energia (150 MeV), con modelos complementarios para 100 MeV y 200 MeV.
- No incluye generacion de texto, razonamiento linguistico, codigo, matematicas, vision general, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Planificacion de radioterapia VHEE en pulmon: el modelo se configura como motor de dosis en pyRadPlan (`pln.prop_dose_calc = {"engine": "AIBeamlet", "model": "DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-150-lung"}`) y sustituye el calculo de dosis por beamlet en cada iteracion de la optimizacion del plan.
- Optimizacion de planes con muchas evaluaciones: al ser una unica pasada convolucional determinista, permite evaluar repetidamente distribuciones de dosis durante la busqueda de pesos de beamlets sin el coste de Monte Carlo.
- Investigacion en haces VHEE: facilita estudios de sensibilidad de la distribucion de dosis frente a geometrias de campo y contornos anatomicos pulmonares dentro del rango declarado.
- Validacion cruzada de motores de dosis: puede compararse contra motores analiticos o Monte Carlo en la misma plataforma pyRadPlan para cuantificar discrepancias en la region de interes.
- Prototipado de pipelines de planificacion basados en IA: sirve como referencia de integracion del contrato `pyRadPlan.ai.modelhub` (pesos safetensors, configuracion JSON, preprocesador declarativo) para desarrolladores que quieran publicar sus propios motores.
- Docencia y formacion en fisica medica computacional: permite ilustrar el efecto de la energia, la anchura de campo y la profundidad sobre la dosis en pulmon con tiempos de calculo reducidos.
- Evaluacion de cohortes retrospectivas: al ser determinista y ligero en interfaz, se puede aplicar de forma sistematica sobre conjuntos de CT pulmonares para analisis poblacionales de dosis, siempre dentro de los limites de la rejilla y la energia declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio figura como 0.0 GB, por lo que los pesos son de escala reducida y probablemente quepan en GPU de consumo; no se confirma con datos del autor.
- GPU recomendadas: no disponibles. Por el tipo de carga (convoluciones 3D sobre volumenes con rejilla de 2 mm) se beneficia de GPU con memoria suficiente para el cuboide de entrada, pero no hay cifras publicadas.
- Cabe en GPU de consumo: no confirmado; la ausencia de datos de parametros impide una estimacion fiable.
- Opciones de despliegue: pyRadPlan con `AIBeamletEngine`; ejecucion nativa en PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota de seguridad: la carga del modelo ejecuta `model.py` y `preprocessor.py` del repositorio; `pyRadPlan.ai.modelhub.load_model` exige opt-in explicito (`trust_remote_code=True` o la variable `PYRADPLAN_AI_MODELHUB_TRUST_REMOTE_CODE=1`), mientras que `AIBeamletEngine` ejecuta directamente la copia descargada.

## Comparativa con modelos similares

| Modelo | Energia | Anatomia | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyRadPlan-dosecalc-Det-VHEE-150-lung | 150 MeV fija | pulmon | `ConvBayes_new` | BSD-3-Clause | Hugging Face (DKFZ-RadOpt) |
| pyRadPlan-dosecalc-Det-VHEE-100-lung | 100 MeV fija | pulmon | `ConvBayes_new` | no disponible en la informacion | Hugging Face (DKFZ-RadOpt) |
| pyRadPlan-dosecalc-Det-VHEE-200-lung | 200 MeV fija | pulmon | `ConvBayes_new` | no disponible en la informacion | Hugging Face (DKFZ-RadOpt) |

No se dispone de datos de benchmarks ni de especificaciones de parametros que permitan una comparacion cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Modelo monoenergetico: solo es valido para 150 MeV. Debe cargarse el modelo correspondiente a `pln.prop_stf["energy"]`; usar otra energia produce predicciones no garantizadas.
- Especifico de anatomia pulmonar: no se garantiza su validez en otras regiones anatomicas.
- Rango geometrico limitado: rejilla de 2 mm, anchura lateral de campo de 72 mm (±36 mm) y profundidad de [−350, 350] mm respecto al origen del beamlet. Fuera de ese rango la precision no esta garantizada y `AIBeamletEngine` emite una advertencia.
- Entrenado con una maquina generica: puede no representar las caracteristicas de un acelerador concreto.
- Riesgo de error sistematico en dosis: al ser un sustituto aproximado de Monte Carlo, requiere validacion independiente antes de cualquier uso clinico. No se documentan metricas de error (gamma pass rate, diferencias de dosis) en la informacion disponible.
- Ejecucion de codigo remoto: la carga implica ejecutar `model.py` y `preprocessor.py` del repositorio; debe revisarse el codigo y controlarse el opt-in de confianza.
- Licencia BSD-3-Clause: permisiva para uso comercial, con obligacion de conservar el aviso de copyright y la clausula de exencion de responsabilidad; no se declaran restricciones adicionales.
- Ausencia de datos de sesgo, alucinacion o multilingue: no aplican en el sentido habitual, pero tampoco se publican analisis de robustez frente a artefactos de CT, ruido o variaciones de protocolo de adquisicion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitada por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-150-lung
- Repositorio pyRadPlan: https://github.com/e0404/pyRadPlan
- Modelo complementario 100 MeV: https://huggingface.co/DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-100-lung
- Modelo complementario 200 MeV: https://huggingface.co/DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-200-lung
- Organizacion en Hugging Face: https://huggingface.co/DKFZ-RadOpt
