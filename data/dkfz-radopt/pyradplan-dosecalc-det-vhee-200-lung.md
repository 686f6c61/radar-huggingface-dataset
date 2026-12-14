# DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-200-lung

## Resumen

pyRadPlan-dosecalc-Det-VHEE-200-lung es un modelo neuronal de predicción de dosis física para radioterapia con electrones de muy alta energía (VHEE, Very High Energy Electrons) a una energía fija de 200 MeV, desarrollado por el grupo DKFZ-RadOpt del Centro Alemán de Investigación Oncológica. El modelo resuelve un problema muy concreto: sustituir el cálculo de dosis analítico o Monte Carlo de un beamlet individual por una inferencia neuronal de una sola pasada, lo que permite acelerar la planificación de tratamientos en pyRadPlan.

El modelo se integra como motor de cálculo de dosis (`AIBeamletEngine`) dentro del ecosistema pyRadPlan y sigue su contrato de modelos (`pyRadPlan.ai.modelhub`): recibe un cuboide de TC y un beamlet, y devuelve un cuboide local de dosis física. La arquitectura es `ConvBayes_new`, una red convolucional con un preprocesador dedicado (`ConvDoseSinglePreprocessor`) que ensambla la entrada, ejecuta la pasada forward y escala la salida.

Es relevante por su carácter especializado y determinista: está entrenado exclusivamente para anatomía pulmonar, energía de 200 MeV y una rejilla de muestreo de 2 mm, con ventana de profundidad de [−350, 350] mm y anchura lateral de campo de 72 mm (±36 mm). Existen modelos hermanos para 100 y 150 MeV, y el motor emite advertencias cuando el plan cae fuera del dominio declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ConvBayes_new` (red convolucional, pasada forward única) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada volumétrica: cuboide de TC + beamlet) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen médica, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`weights.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es `ConvBayes_new`, una red convolucional determinista que opera sobre volúmenes de TC y parámetros de beamlet. El repositorio incluye cuatro artefactos que implementan el contrato de pyRadPlan: `model.py` con la definición de la red, `preprocessor.py` con `ConvDoseSinglePreprocessor` (ensamblado de entrada, pasada forward y escalado de salida), `weights.safetensors` con los pesos entrenados y `model_config.json` con la configuración declarativa de modelo, preprocesado y cálculo de dosis.

Las suposiciones de entrenamiento están explícitamente acotadas: modalidad VHEE, energía fija de 200 MeV (modelo monoenergético), anatomía pulmonar, máquina genérica y rejilla de muestreo de 2 mm con anchura lateral de campo de 72 mm (±36 mm) y ventana de profundidad de [−350, 350] mm relativa al origen del beamlet. No se especifican en la información disponible el número de tokens, el volumen del dataset de entrenamiento, la composición de los datos ni si se emplearon técnicas de ajuste fino tipo RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal, que no aplican a este dominio.

## Capacidades

- Predicción de dosis física local a partir de un cuboide de TC y un beamlet, en una sola pasada forward.
- Salida etiquetada como `physical_dose`, consumible directamente por el motor `AIBeamletEngine`.
- Integración nativa con pyRadPlan mediante configuración declarativa (`pln.prop_dose_calc`).
- Cobertura monoenergética a 200 MeV, con modelos hermanos para 100 y 150 MeV.
- Especialización en anatomía pulmonar y máquina genérica.
- Validación de dominio: el motor advierte cuando el plan excede el rango declarado (rejilla de 2 mm, campo de 72 mm, ventana de profundidad de ±350 mm).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Planificación de radioterapia VHEE en pulmón: el modelo se carga como motor de cálculo de dosis en pyRadPlan y sustituye el cálculo por beamlet en la optimización de planes, reduciendo el coste computacional frente a Monte Carlo.
- Investigación en técnicas VHEE: permite explorar configuraciones de haces de 200 MeV sobre geometrías torácicas sin ejecutar un motor de transporte completo en cada iteración.
- Prototipado de pipelines de optimización inversa: al devolver dosis por beamlet en una pasada forward, encaja en bucles de optimización que requieren muchas evaluaciones de dosis.
- Comparación de motores de cálculo: sirve como referencia neuronal frente a motores analíticos o Monte Carlo dentro del mismo framework pyRadPlan.
- Docencia y experimentación metodológica: el contrato de modelo es explícito (`model.py`, `preprocessor.py`, `model_config.json`), lo que facilita estudiar cómo se ensamblan entradas volumétricas y se escalan salidas de dosis.
- Evaluación de sensibilidad al dominio: útil para medir la degradación de la predicción al salir de la rejilla de 2 mm o de la ventana de profundidad declarada, gracias a las advertencias del motor.
- Despliegue en entornos de investigación con GPU: al ser una red convolucional de inferencia única, puede ejecutarse en estaciones de trabajo con PyTorch, sin infraestructura de servido de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere pesos de tamaño reducido, pero no se especifica el número de parámetros ni el consumo real.
- GPU recomendadas: no disponible. El modelo se distribuye con pesos en safetensors y código PyTorch, por lo que requiere una GPU compatible con PyTorch; no se documentan modelos concretos.
- Cabe en GPU de consumo: no disponible con certeza; el tamaño del repo (0.0 GB) es compatible con GPUs de consumo, pero no hay confirmación oficial.
- Opciones de despliegue: PyTorch nativo a través de pyRadPlan (`AIBeamletEngine`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / dominio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyRadPlan-dosecalc-Det-VHEE-200-lung | no disponible | VHEE 200 MeV, pulmón, rejilla 2 mm | no disponible | BSD-3-Clause | Hugging Face (DKFZ-RadOpt) |
| pyRadPlan-dosecalc-Det-VHEE-100-lung | no disponible | VHEE 100 MeV, pulmón | no disponible | BSD-3-Clause (según modelo hermano) | Hugging Face (DKFZ-RadOpt) |
| pyRadPlan-dosecalc-Det-VHEE-150-lung | no disponible | VHEE 150 MeV, pulmón | no disponible | BSD-3-Clause (según modelo hermano) | Hugging Face (DKFZ-RadOpt) |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas fuera de la familia VHEE de DKFZ-RadOpt.

## Limitaciones y advertencias

- Modelo monoenergético: solo es válido para 200 MeV; debe cargarse el modelo hermano correspondiente si el plan usa 100 o 150 MeV.
- Dominio anatómico restringido a pulmón; no se garantiza precisión en otras localizaciones.
- Rejilla de muestreo fija de 2 mm, campo lateral de 72 mm (±36 mm) y ventana de profundidad de [−350, 350] mm; fuera de estos rangos las predicciones no están garantizadas y el motor emite advertencias.
- Entrenado sobre una máquina genérica; la transferencia a geometrías de acelerador específicas no está documentada.
- No se documentan sesgos, tasas de alucinación ni evaluación de incertidumbre; al ser un modelo determinista de regresión de dosis, el riesgo principal es el error sistemático fuera de distribución, no la alucinación en sentido lingüístico.
- Advertencia de seguridad relevante: cargar el modelo ejecuta `model.py` y `preprocessor.py` del repositorio. `pyRadPlan.ai.modelhub.load_model` exige opt-in explícito (`trust_remote_code=True` o `PYRADPLAN_AI_MODELHUB_TRUST_REMOTE_CODE=1`), y `AIBeamletEngine` ejecuta directamente la copia descargada. Conviene auditar el código antes de usarlo en producción.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; no se especifican restricciones adicionales de uso clínico.
- Uso clínico: no se documenta validación regulatoria ni certificación para uso en pacientes; debe tratarse como herramienta de investigación hasta que exista evidencia publicada.

## Enlaces

- Hugging Face: https://huggingface.co/DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-200-lung
- Repositorio pyRadPlan: https://github.com/e0404/pyRadPlan
- Modelo hermano 100 MeV: https://huggingface.co/DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-100-lung
- Modelo hermano 150 MeV: https://huggingface.co/DKFZ-RadOpt/pyRadPlan-dosecalc-Det-VHEE-150-lung
