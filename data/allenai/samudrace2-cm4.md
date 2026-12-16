# allenai/SamudrACE2-CM4

## Resumen

SamudrACE2-CM4 es un emulador climático acoplado (atmósfera, océano y hielo marino) desarrollado por Allen Institute for AI (Ai2) dentro de la familia ACE (Ai2 Climate Emulator). Emula el comportamiento del modelo climático acoplado CM4.0 del GFDL sobre una rejilla de 1°, combinando un emulador atmosférico y terrestre estocástico ACE2.5 con un emulador oceánico y de hielo marino basado en Samudra. El modelo se distribuye como checkpoint con condiciones iniciales, forzamientos y configuraciones de inferencia para tres escenarios (piControl, 1pctCO2 y abrupt4xCO2).

Su relevancia radica en que permite simular variabilidad atmosférica desde escalas diarias hasta centenarias sin ejecutar un modelo climático acoplado completo, reduciendo el coste computacional de experimentos tipo CMIP. Está entrenado con simulaciones piControl y 1pctCO2 de CM4.0, además de simulaciones solo-atmosféricas AM4.0 con CO₂ aleatorio. El repositorio ocupa 2,1 GB e incluye todo lo necesario para ejecutar inferencia en una sola GPU sin depender de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Emulador climático acoplado: atmósfera/land estocástico ACE2.5 + océano/hielo marino basado en Samudra |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (emulador de series temporales climáticas, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico climático, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint propietario (`samudrACE2_CM4_ckpt.tar`) para la librería `fme` |

## Arquitectura y entrenamiento

SamudrACE2-CM4 es un emulador acoplado que combina un componente atmosférico y terrestre estocástico (ACE2.5) con un componente oceánico y de hielo marino derivado de Samudra. Opera sobre una rejilla global de 1° y está diseñado para simular variabilidad atmosférica desde días hasta siglos. El acoplamiento entre atmósfera y océano permite reproducir interacciones relevantes para experimentos de cambio climático.

El entrenamiento se realizó sobre simulaciones del modelo CM4.0 del GFDL: control preindustrial (piControl) y escenario de incremento de CO₂ del 1 % anual (1pctCO2), complementadas con simulaciones solo-atmosféricas AM4.0 con CO₂ aleatorio. El repositorio incluye condiciones iniciales, forzamientos (insolación en techo de atmósfera, CO₂ y campos estáticos) y una configuración de inferencia por escenario. Los datos de entrenamiento en formato zarr están en un bucket separado de Hugging Face. No se dispone de detalles sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO, por tratarse de un modelo numérico y no de un modelo de lenguaje.

## Capacidades

- Emulación de variabilidad atmosférica desde escala diaria hasta centenaria sobre rejilla de 1°.
- Simulación acoplada de atmósfera, océano y hielo marino.
- Ejecución de escenarios climáticos predefinidos: piControl, 1pctCO2 (hasta 139 años) y abrupt4xCO2.
- Inferencia en una sola GPU mediante la librería `fme` (versión >= 2026.12.0).
- Reproducción de condiciones iniciales y forzamientos específicos por escenario.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación climática comparativa: ejecutar piControl y 1pctCO2 con el mismo checkpoint para estudiar la respuesta del sistema acoplado al forzamiento de CO₂ sin lanzar un modelo acoplado completo.
- Experimentos tipo CMIP a bajo coste: generar trayectorias centenarias de variabilidad climática en una sola GPU, útiles para explorar sensibilidad climática antes de comprometer recursos en simulaciones CM4.0 completas.
- Análisis de respuesta abrupta a 4×CO₂: usar la configuración `abrupt4xCO2` para estudiar transitorios climáticos desde un estado piControl.
- Generación de datos sintéticos para entrenamiento de modelos descendentes: producir series climáticas emuladas para preentrenar o validar modelos de downscaling o de predicción estadística.
- Validación de metodologías de emulación: comparar la salida del emulador frente a CM4.0 para evaluar sesgos y fidelidad de la emulación acoplada.
- Docencia y formación: reproducir experimentos climáticos básicos con requisitos de hardware reducidos (una GPU) y código abierto.
- Estudios de incertidumbre estocástica: aprovechar la naturaleza estocástica del componente atmosférico para generar ensembles de variabilidad interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,1 GB y la inferencia está diseñada para ejecutarse en una sola GPU.
- GPU recomendadas: no disponible; el modelo card indica únicamente que la inferencia corre en una GPU.
- Cabe en GPU consumer: no confirmado; el tamaño del checkpoint (2,1 GB) sugiere que podría ejecutarse en GPUs consumer con VRAM suficiente, pero no se especifica.
- Opciones de despliegue: librería `fme` (>= 2026.12.0) mediante `python -m fme.coupled.inference` con las configuraciones YAML incluidas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rejilla | Acoplamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamudrACE2-CM4 | Emulador climático acoplado | 1° | Atmósfera + océano + hielo marino | Apache 2.0 | Hugging Face (allenai) |
| ACE2.5 (atmósfera) | Emulador atmosférico estocástico | 1° | Solo atmósfera | Apache 2.0 | Colección ACE en Hugging Face |
| CM4.0 (GFDL) | Modelo climático acoplado completo | ~1° | Atmósfera + océano + hielo | No disponible | Modelo de referencia del GFDL |
| Modelos de la familia ACE | Emuladores climáticos | Variable | Variable | Apache 2.0 | Colección ACE en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Herramienta de investigación: el autor advierte explícitamente que los modelos ACE no deben usarse para predicciones climáticas operativas.
- Sesgos: al estar entrenado sobre CM4.0 y AM4.0, hereda los sesgos del modelo fuente; no se detallan sesgos específicos.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la emulación puede divergir del modelo de referencia en regímenes no cubiertos por el entrenamiento.
- Limitaciones de escenario: el escenario 1pctCO2 está limitado a un máximo de 139 años por la longitud de su serie de CO₂. El escenario abrupt4xCO2 no forma parte del entrenamiento.
- Restricciones de licencia: Apache 2.0, con uso previsto para investigación y educación según las Responsible Use Guidelines de Ai2.
- Dependencia de versión: requiere `fme >= 2026.12.0`; versiones anteriores no son compatibles.
- Bucket de datos de referencia no versionado: las correcciones reemplazan el almacén anterior in situ.
- No es un modelo de lenguaje: no soporta tareas de texto, código, visión ni diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/SamudrACE2-CM4
- Datos de referencia (training zarr stores): https://huggingface.co/buckets/allenai/SamudrACE2-CM4-reference-data
- Colección ACE: https://huggingface.co/collections/allenai/ace-67327d822f0f0d8e0e5e6ca4
- Código: https://github.com/ai2cm/ace
- Documentación: https://ai2-climate-emulator.readthedocs.io/en/stable/
- Modelo de referencia GFDL CM4.0: https://www.gfdl.noaa.gov/coupled-physical-model-cm4/
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Paper: no disponible (enlace marcado como #TODO en la model card)
