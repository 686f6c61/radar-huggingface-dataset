# DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-100-lung

## Resumen

pyRadPlan-dosecalc-Det-VHEE-100-lung es un modelo de predicción de dosis física para radioterapia con electrones de muy alta energía (VHEE, Very High Energy Electrons), desarrollado por el grupo DKFZ-RadOpt del Centro Alemán de Investigación del Cáncer (DKFZ). No es un modelo de lenguaje: es una red neuronal convolucional determinista que sustituye al motor analítico de cálculo de dosis dentro del ecosistema de planificación de tratamiento pyRadPlan. Dada una tomografía computarizada (CT) en forma de cuboide y un beamlet (subhaz elemental), predice el cuboide de dosis física local correspondiente.

El modelo está especializado en anatomía pulmonar y en una energía de haz fija de 100 MeV, con arquitectura `ConvBayes_new` y una única pasada forward (sin muestreo estocástico). Se integra directamente como motor `AIBeamletEngine` de pyRadPlan mediante una entrada de configuración, lo que permite acelerar el cálculo de dosis en flujos de investigación sobre planificación VHEE sin renunciar a la interfaz estándar de la librería.

Su relevancia actual es acotada pero específica: cubre un nicho de investigación (dosimetría VHEE en pulmón) donde los motores Monte Carlo son computacionalmente caros y los modelos analíticos tienen dificultades con heterogeneidades de baja densidad. Existen modelos compañeros para 150 MeV y 200 MeV que cubren las otras energías soportadas por pyRadPlan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional `ConvBayes_new` (predicción voxel a voxel, pasada única) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: cuboide de CT + beamlet; ventana de profundidad [−350, 350] mm) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente FP32/FP16) |
| Idiomas soportados | no aplica (modelo no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `weights.safetensors` + `model.py`, `preprocessor.py`, `model_config.json` |
| Energía de haz | 100 MeV (fija, modelo monoenergía) |
| Modalidad | VHEE (electrones de muy alta energía) |
| Anatomía de entrenamiento | pulmón |
| Rejilla de muestreo | 2 mm de espaciado |
| Campo lateral | 72 mm de anchura (±36 mm) |
| Máquina de entrenamiento | Generic |
| Salida | `physical_dose` (dosis física) |

## Arquitectura y entrenamiento

La arquitectura `ConvBayes_new` es una red convolucional que opera sobre un cuboide de CT junto con la información del beamlet para producir un cuboide de dosis física local. El preprocesador `ConvDoseSinglePreprocessor` se encarga del ensamblado de la entrada, la ejecución de la pasada forward y el escalado de la salida. El modelo es determinista: una sola pasada produce la predicción, sin inferencia bayesiana por muestreo, pese al nombre de la arquitectura.

El entrenamiento está restringido a un dominio muy concreto: electrones de 100 MeV, anatomía pulmonar, máquina genérica y una rejilla de 2 mm con campo lateral de 72 mm y ventana de profundidad de ±350 mm respecto al origen del beamlet. El autor no documenta en la model card el volumen de datos de entrenamiento, la composición del dataset, ni si hubo ajuste fino posterior. Tampoco se detallan innovaciones técnicas más allá del propio esquema de predicción local por beamlet, que permite componer la dosis total de un plan sumando contribuciones.

## Capacidades

- Predicción de dosis física local a partir de un cuboide de CT y un beamlet, para VHEE de 100 MeV en pulmón.
- Integración como motor de cálculo de dosis en pyRadPlan mediante `AIBeamletEngine`.
- Composición de planes completos: al predecir por beamlet, la dosis total se obtiene agregando las contribuciones individuales.
- Cumplimiento del contrato de modelos de pyRadPlan (`pyRadPlan.ai.modelhub`), con configuración declarativa en `model_config.json`.
- Advertencia automática cuando el plan cae fuera del rango declarado de energía, campo o profundidad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Investigación en planificación VHEE de pulmón: sustituir el cálculo de dosis por beamlet en estudios de optimización de planes, reduciendo el coste computacional frente a Monte Carlo con la interfaz estándar de pyRadPlan.
- Prototipado rápido de planes: configurar `pln.prop_dose_calc = {"engine": "AIBeamlet", "model": "DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-100-lung"}` para obtener una estimación de dosis en segundos durante iteraciones de diseño de tratamiento.
- Comparación de motores dosimétricos: usar el modelo como referencia rápida frente a motores analíticos o Monte Carlo en estudios de sensibilidad en tejido pulmonar.
- Docencia y formación en dosimetría: generar distribuciones de dosis de forma reproducible y determinista para ilustrar el efecto de heterogeneidades de baja densidad.
- Validación de pipelines de IA en radioterapia: servir como componente de prueba en el desarrollo de flujos que integren modelos de dosis en pyRadPlan, verificando contratos de entrada y salida.
- Estudios de incertidumbre de rango: aunque el modelo es determinista, puede emplearse para explorar cómo varía la dosis predicha al modificar parámetros geométricos del beamlet dentro del rango declarado.
- Aceleración de barridos paramétricos: al ser una pasada forward única, permite evaluar muchas configuraciones de haces en paralelo sobre GPU en experimentos de optimización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere pesos de pocos megabytes, compatibles con GPU de gama baja.
- GPU recomendadas: no especificadas por el autor; por el tipo de carga (convoluciones 3D sobre cuboides de 2 mm) se beneficia de cualquier GPU con soporte CUDA.
- GPU de consumo: probablemente cabe en tarjetas consumer (RTX 3060 o superiores), aunque no hay confirmación oficial.
- Opciones de despliegue: inferencia directa con PyTorch a través de pyRadPlan (`AIBeamletEngine`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Energía | Anatomía | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyRadPlan-dosecalc-Det-VHEE-100-lung | 100 MeV | pulmón | ConvBayes_new determinista | BSD-3-Clause | Hugging Face (DKFZ-RadOpt) |
| pyRadPlan-dosecalc-Det-VHEE-150-lung | 150 MeV | pulmón | ConvBayes_new determinista | no disponible en la información | Hugging Face (DKFZ-RadOpt) |
| pyRadPlan-dosecalc-Det-VHEE-200-lung | 200 MeV | pulmón | ConvBayes_new determinista | no disponible en la información | Hugging Face (DKFZ-RadOpt) |

No se dispone de datos de benchmarks ni de comparación cuantitativa con motores Monte Carlo o analíticos en la información proporcionada.

## Limitaciones y advertencias

- Modelo monoenergía: solo es válido para 100 MeV; debe cargarse el modelo compañero correspondiente si el plan usa 150 o 200 MeV.
- Dominio anatómico restringido a pulmón; no se garantiza su precisión en otras localizaciones.
- Rango geométrico limitado: rejilla de 2 mm, campo lateral de 72 mm (±36 mm) y profundidad de [−350, 350] mm respecto al origen del beamlet. Fuera de ese rango las predicciones no están garantizadas y `AIBeamletEngine` emite una advertencia.
- Riesgo de error en heterogeneidades: al tratarse de una red entrenada sobre datos concretos, puede desviarse de Monte Carlo en configuraciones no representadas en el entrenamiento; no se documentan métricas de error (gamma analysis, diferencias de dosis).
- Ejecución de código remoto: cargar el modelo ejecuta `model.py` y `preprocessor.py` del repositorio. `pyRadPlan.ai.modelhub.load_model` exige opt-in explícito (`trust_remote_code=True` o `PYRADPLAN_AI_MODELHUB_TRUST_REMOTE_CODE=1`), y `AIBeamletEngine` ejecuta directamente la copia descargada. Esto implica un riesgo de seguridad en entornos no confiables.
- Uso clínico: no hay evidencia en la información disponible de validación regulatoria ni clínica; debe tratarse como herramienta de investigación, no como dispositivo médico.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endorsement, pero la idoneidad clínica queda fuera del alcance de la licencia.
- Sin datos publicados de sesgos, alucinación (no aplica) ni rendimiento comparativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-100-lung
- Repositorio de pyRadPlan: https://github.com/e0404/pyRadPlan
- Modelo compañero 150 MeV: https://huggingface.co/DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-150-lung
- Modelo compañero 200 MeV: https://huggingface.co/DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-200-lung
