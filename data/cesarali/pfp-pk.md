# cesarali/pfp-pk

## Resumen

PFP es un modelo generativo de curvas de concentración-tiempo de fármacos en poblaciones de estudios farmacocinéticos (PK). Lo desarrolla el autor cesarali y se publica bajo el identificador `cesarali/pfp-pk`. El modelo recibe como contexto un estudio tal y como fue observado (por individuo, una dosis y unas pocas muestras de concentración dispersas y ruidosas) junto con una consulta (dosis, vía y puntos temporales de los individuos a generar) y devuelve curvas muestreadas con forma `[S, B, It, Tt]` en las unidades del contexto.

La relevancia del modelo reside en su enfoque: se entrena sobre estudios simulados (almacén `meta-v1`) y se valida sobre estudios reales, lo que permite generar curvas individuales condicionadas al resto de la población. Emplea un proceso generativo de flow matching con predicción de velocidad y 16 pasos de muestreo, sobre una red de anchura 256 con 4 capas de encoder y 4 de denoiser.

Los pesos corresponden a la ejecución de entrenamiento `pfp-meta/meta-plain-300`, que promedia los pesos al final de 300 épocas de 300. El modelo no es un LLM ni un transformer de propósito general: es un modelo específico de dominio para farmacometría, empaquetado como archivo PyTorch plano (`model.pt`) que se carga mediante el paquete `pfp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red con 4 capas de encoder y 4 de denoiser, anchura 256; proceso generativo de flow matching |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el contexto es un estudio PK observado, no una secuencia de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, con `model_config` + `state_dict`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal con 4 capas de encoder y 4 capas de denoiser, anchura 256, que implementa un proceso generativo de flow matching con predicción de la velocidad (`velocity`) y 16 pasos de muestreo. La generación parte del contexto (las observaciones del estudio) como fuente (`source: context`), de modo que las curvas generadas se condicionan a la dosis y a las muestras dispersas de cada individuo.

El entrenamiento se realizó sobre el almacén de estudios simulados `meta-v1` durante 300 épocas de 300, en la ejecución `pfp-meta/meta-plain-300`, y los pesos publicados son el promedio de los pesos al final del entrenamiento. La validación se realizó sobre estudios reales con esquema de validación cruzada dejando fuera a cada individuo por turno. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si hubo RLHF o DPO (no aplica en este dominio).

## Capacidades

- Generación de curvas de concentración-tiempo de nuevos individuos de un estudio farmacocinético, condicionadas al contexto observado y a una consulta de dosis, vía y puntos temporales.
- Muestreo múltiple (`num_samples`) para obtener distribuciones predictivas por individuo.
- Modelado de incertidumbre mediante bandas de cobertura (coverage90) y métricas CRPS sobre concentración en escala logarítmica.
- Evaluación de curvas completas y de métricas derivadas: AUC y Cmax.
- Validación sobre estudios reales de múltiples fármacos (memantina, omeprazol, repaglinida, rosuvastatina, tolbutamida, dextrometorfano, digoxina, paracetamol, midazolam, cafeína, teofilina, warfarina, fentanilo, entre otros).
- Generación de poblaciones sintéticas comparables a las reales (distancias MMD² y AUC de clasificador).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo numérico específico de dominio.

## Casos de uso

- Predicción individualizada en ensayos clínicos: dado un estudio con dosis y pocas muestras por individuo, el modelo genera curvas completas para nuevos individuos, útil para imputar muestras faltantes en diseños sparse.
- Simulación de poblaciones virtuales: generar poblaciones sintéticas con distribuciones comparables a las reales (MMD² de 0,0035 frente a poblaciones empíricas) para planificar tamaños muestrales o explorar escenarios de dosis.
- Análisis de exposición (AUC y Cmax): las métricas derivadas permiten estimar exposición total y pico de concentración a partir de curvas generadas, con coberturas del 90 % cercanas al nominal en varios estudios.
- Evaluación de riesgo de toxicidad: la generación de bandas de cobertura permite identificar individuos con curvas atípicas o exposiciones extremas.
- Comparación de formulaciones o vías de administración: la consulta incluye dosis y vía, de modo que se pueden generar curvas bajo distintos escenarios para el mismo contexto.
- Docencia y validación de métodos farmacométricos: servir como referencia generativa para comparar modelos poblacionales clásicos (NLME) frente a enfoques generativos.
- Control de calidad de datos PK: detectar observaciones ruidosas o inconsistentes comparando las muestras reales con las curvas generadas condicionadas al resto del estudio.

## Benchmarks y rendimiento

Resultados sobre el split de test simulado (2200 estudios retenidos):

| Métrica | Valor |
|---|---|
| CRPS | 0,3737 |
| Source CRPS | 0,5299 |
| Error mediano | 0,5192 |
| Coverage90 | 0,8981 |
| AUC CRPS | 0,2880 |
| Source AUC CRPS | 0,3199 |
| AUC Coverage90 | 0,8928 |
| Cmax CRPS | 0,2498 |
| Rugosidad | 1,8066 |

Resultados sobre estudios reales (validación dejando fuera a cada individuo; se muestran los valores de CRPS y coverage90):

| Estudio | CRPS | Source CRPS | Coverage90 | AUC CRPS | Source AUC CRPS | AUC Coverage90 |
|---|---|---|---|---|---|---|
| memantine | 0,2614 | 0,3594 | 0,9367 | 0,1126 | 0,1174 | 1,0000 |
| omeprazole | 0,6417 | 0,5657 | 0,8608 | 0,4987 | 0,4239 | 0,8000 |
| 5-hydroxyomeprazole | 0,6847 | 0,6850 | 0,8321 | 0,5028 | 0,4727 | 0,8750 |
| omeprazole sulfone | 0,5539 | 0,5625 | 0,8657 | 0,3590 | 0,3424 | 0,9000 |
| repaglinide | 0,4182 | 0,4237 | 0,8479 | 0,3734 | 0,3663 | 0,8000 |
| hydroxy repaglinide | 0,2012 | 0,1600 | 0,9886 | 0,1518 | 0,1199 | 1,0000 |
| rosuvastatin | 0,3305 | 0,3418 | 0,9395 | 0,2679 | 0,2569 | 0,9750 |
| tolbutamide | 0,2936 | 0,3558 | 0,9663 | 0,1915 | 0,2057 | 1,0000 |
| 4-hydroxytolbutamide | 0,3093 | 0,2768 | 0,9326 | 0,2170 | 0,2085 | 1,0000 |
| dextromethorphan | 0,7937 | 0,7271 | 0,7991 | 0,8227 | 0,7106 | 0,7750 |
| digoxin | 0,2993 | 0,2674 | 0,9414 | 0,2557 | 0,1815 | 0,9750 |
| paracetamol | 0,2206 | 0,2428 | 0,9654 | 0,1881 | 0,1877 | 1,0000 |
| 1-hydroxymidazolam | 0,4138 | 0,4100 | 0,9399 | 0,2961 | 0,2681 | 0,8750 |
| paracetamol glucuronide | 0,1638 | 0,1995 | 0,9892 | 0,1367 | 0,1335 | 1,0000 |
| dextrorphan | 0,4897 | 0,4779 | 0,8634 | 0,4533 | 0,4244 | 0,9000 |
| caffeine (137X) | 0,2655 | 0,2737 | 0,9234 | 0,1840 | 0,1755 | 0,9000 |
| midazolam | 0,2700 | 0,2748 | 0,9347 | 0,2341 | 0,2327 | 1,0000 |
| paraxanthine (17X) | 0,2541 | 0,2986 | 0,9541 | 0,1654 | 0,1746 | 0,9000 |
| Indometacin | 0,2011 | 0,2121 | 0,9773 | 0,1554 | 0,1727 | 1,0000 |
| Theophylline | 0,1888 | 0,1981 | 0,9375 | 0,1382 | 0,1324 | 1,0000 |
| warfarin | 0,2709 | 0,2929 | 0,9585 | 0,1722 | 0,1632 | 0,9688 |
| cefamandole | 0,3203 | 0,3493 | 0,9970 | 0,2354 | 0,2567 | 1,0000 |
| phenacetin | 0,3977 | 0,3765 | 0,9766 | 0,3384 | 0,2939 | 1,0000 |
| fentanyl | 0,2841 | 0,2483 | 0,9457 | 0,1712 | 0,1759 | 1,0000 |
| chlorpyrifos | 1,0054 | 0,9521 | 0,9333 | 1,5474 | 1,4096 | 0,8000 |

Distancias poblacionales (MMD² con kernel de firma, 0 = misma distribución; AUC de clasificador con validación cruzada, 0,5 = indistinguible):

| Métrica | Valor |
|---|---|
| MMD sintética | 0,0303 |
| AUC sintética | 0,7331 |
| MMD sintética referencia | 0,0005 |
| AUC sintética referencia | 0,4984 |
| MMD empírica | 0,0035 |
| AUC empírica | 0,4476 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB y no se especifican parámetros totales, por lo que no se puede estimar con rigor.
- GPU recomendadas: no disponible en la información proporcionada. Por la anchura de 256 y 8 capas totales, el modelo es de tamaño reducido y probablemente quepa en GPUs de consumo, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; por la arquitectura descrita (anchura 256, 4+4 capas) es plausible, pero no se aporta dato.
- Opciones de despliegue: carga mediante el paquete `pfp` (instalación con `pip install -e .` desde su repositorio) y `load_model` sobre el archivo `model.pt` descargado con `huggingface_hub`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (generativos de curvas PK poblacionales). Como referencia metodológica, el propio modelo se compara contra su fuente sin red (`source_crps`), que actúa como línea base, pero no se dispone de comparativas con otros modelos generativos PK/PD.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PFP (`cesarali/pfp-pk`) | no disponible | estudio PK observado | CRPS 0,3737 en test simulado | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se entrena sobre estudios simulados (`meta-v1`) y se valida sobre reales; el rendimiento en estudios reales es heterogéneo: en varios fármacos el CRPS empeora respecto a la fuente sin red (omeprazol, dextrometorfano, digoxina, fentanilo, clorpirifós, entre otros).
- El estudio de clorpirifós muestra un CRPS de 1,0054 y un AUC CRPS de 1,5474, muy por encima del resto, lo que indica un caso problemático.
- La cobertura90 en estudios reales baja al 0,7750 en dextrometorfano y al 0,8000 en omeprazol, por debajo del nominal del 90 %.
- La distancia MMD² sintética (0,0303) está lejos de la referencia perfecta (0,0005), lo que sugiere que las poblaciones generadas no son indistinguibles de las reales.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No se especifican sesgos conocidos ni riesgos de alucinación en el sentido lingüístico; el riesgo principal es la generación de curvas poco realistas fuera del dominio de los datos de entrenamiento.
- El modelo no es un LLM: no soporta texto, tool calling, agentes ni multilingüismo.
- Depende del paquete `pfp` en un commit concreto (`186f83c62d5ea221bfc4daca17906b28c62c9e5f`); cambios en la API pueden romper la carga.
- No se han publicado datos de cuantización, latencia ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cesarali/pfp-pk
- Repositorio del paquete `pfp`: no disponible en la información proporcionada
- Paper: no disponible
- Blog o demo: no disponible
