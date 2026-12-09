# cesarali/pfp-pkpd

## Resumen

PFP PK/PD es un modelo generativo de curvas de respuesta farmacológica (efecto) condicionado a la concentración de un fármaco en un individuo concreto. Lo desarrolla el autor independiente cesarali y se publica bajo el identificador `cesarali/pfp-pkpd`. El modelo aprende la distribución `p(respuesta | concentración, dosis, estudio)` y, de forma opcional, genera conjuntamente la propia curva de concentración mediante un segundo canal, de modo que ambas series temporales pueden muestrearse de forma coherente con el método `sample_joint`.

El problema que aborda es central en farmacometría: predecir la evolución del efecto de un fármaco en un paciente cuando solo se dispone de información parcial (unas pocas muestras de concentración, una curva completa o únicamente la dosis administrada). En lugar de ajustar un modelo paramétrico clásico por individuo, PFP PK/PD emplea un modelo generativo entrenado sobre estudios PK/PD simulados y validado sobre datos reales de warfarin y remifentanilo.

Técnicamente es una red neuronal de tipo encoder-denoising (4 capas de encoder y 4 de denoiser, anchura 256) que utiliza flow matching con predicción de velocidad y 16 pasos de muestreo. Los pesos publicados corresponden al checkpoint `best-094` del run `pfp-pkpd/series-400`, promediados tras 95 de 400 épocas. Es relevante ahora como ejemplo de aplicación de modelos generativos modernos (flow matching) a un dominio de nicho con requisitos de calibración probabilística estrictos, como es la farmacología cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red encoder-denoising (4 capas encoder + 4 capas denoiser, anchura 256) con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch de precisión nativa) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt` con `model_config` + `state_dict`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal que combina un encoder (4 capas, anchura 256) que procesa el contexto del individuo y del estudio, y un denoiser (4 capas, anchura 256) que implementa el proceso generativo mediante flow matching con predicción de velocidad. El muestreo se realiza en 16 pasos. Dispone de dos canales de salida: uno para la curva de respuesta (efecto) y otro para la curva de concentración, lo que permite el muestreo conjunto.

El entrenamiento se realizó sobre un almacén de datos simulados denominado `meta-v1` para la parte PK (farmacocinética) y `meta-v1-pd` para las respuestas (farmacodinamia). Los pesos publicados son el promedio de los pesos del checkpoint `best-094` (el de menor pérdida de validación) tras 95 épocas de un total de 400. No se especifica el número de tokens ni el volumen exacto del conjunto de datos simulados, ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). La innovación destacable es el uso de flow matching para modelar distribuciones condicionales de curvas farmacológicas con calibración probabilística (cobertura del 90 %), evaluada mediante visual predictive checks sobre estudios reales.

## Capacidades

- Generación de curvas de respuesta farmacológica (efecto) condicionadas a la concentración, la dosis y el estudio.
- Generación de curvas de concentración como canal independiente o conjunto con la respuesta (`sample_joint`).
- Muestreo condicionado a información parcial: muestras medidas de concentración, curva completa o solo la dosis.
- Generación de distribuciones probabilísticas (múltiples muestras por consulta, `num_samples`), no solo predicciones puntuales.
- Evaluación de incertidumbre mediante bandas de cobertura (coverage90).
- Capacidad de simulación individual dejando fuera al propio individuo (validación tipo leave-one-out).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico especializado en farmacometría.

## Casos de uso

- Predicción de respuesta individual en ensayos clínicos: dado un paciente con unas pocas muestras de concentración, el modelo genera la distribución de su curva de efecto, útil para ajustar dosis antes de la siguiente visita.
- Simulación de escenarios de dosificación: partiendo solo de la dosis administrada (`dose_only_crps` = 0,1077), el modelo permite explorar curvas de respuesta plausibles para comparar regímenes terapéuticos.
- Modelado conjunto PK/PD: con `sample_joint` se generan simultáneamente concentración y efecto, lo que permite estudiar la relación entre ambas series sin un modelo mecanístico intermedio.
- Validación de modelos farmacométricos clásicos: las curvas generadas sirven como referencia no paramétrica frente a las que produce un modelo poblacional tipo NONMEM, comparando calibración y error mediano.
- Análisis de incertidumbre en decisiones clínicas: las bandas de cobertura del 90 % permiten cuantificar el riesgo de infradosificación o sobredosificación en un paciente concreto.
- Investigación traslacional con fármacos de índice terapéutico estrecho: los resultados publicados sobre warfarin (CRPS 0,0756) y remifentanilo (CRPS 0,1274) indican utilidad en fármacos con alta variabilidad interindividual.
- Docencia y simulación farmacológica: generación de curvas realistas para entrenamiento de personal sanitario o para pruebas de pipelines de análisis sin necesidad de datos reales de pacientes.

## Benchmarks y rendimiento

Los scores se calculan sobre logaritmo de concentración (PK) o sobre la escala `log((r + 0.3) / 1.3)` de la respuesta relativa a su referencia (PK/PD). CRPS: menor es mejor; `source_*` es el score de la fuente desde la que arranca la generación, sin la red; coverage90 es la fracción de puntos reales dentro de la banda del 90 %.

### Split de test simulado (2428 estudios retenidos)

| Score | Valor |
|---|---|
| crps | 0,0960 |
| source_crps | 0,1174 |
| median_error | 0,1323 |
| coverage90 | 0,8998 |
| mean_crps | 0,0920 |
| source_mean_crps | 0,1101 |
| mean_coverage90 | 0,8984 |
| effect_crps | 0,1003 |
| roughness | 6,1009 |
| dose_only_crps | 0,1077 |
| joint_crps | 0,1070 |
| joint_coverage90 | 0,8918 |
| conc_crps | 0,3848 |
| conc_source_crps | 0,5209 |
| conc_coverage90 | 0,8886 |
| conc_roughness | 2,9027 |

### Estudios reales (validación leave-one-out por individuo)

| Estudio | crps | source_crps | coverage90 | mean_crps | source_mean_crps | mean_coverage90 |
|---|---|---|---|---|---|---|
| warfarin | 0,0756 | 0,0879 | 0,9127 | 0,0631 | 0,0731 | 0,8984 |
| remifentanil_pkpd | 0,1274 | 0,1553 | 0,9166 | 0,0816 | 0,0987 | 0,9959 |

En todos los casos el CRPS del modelo es inferior al de la fuente de partida, lo que indica que la red aporta valor sobre la inicialización. La cobertura del 90 % se sitúa en torno a 0,89-0,92 en la mayoría de métricas, salvo `mean_coverage90` en remifentanilo (0,9959), que sugiere bandas conservadoras en ese estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna (menos de 1 GB de VRAM en FP32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es más que suficiente. Para lotes grandes de muestras (`num_samples` elevado) conviene una RTX 4090 o A100 por throughput.
- Cabe en GPU consumer: sí, en cualquier GPU consumer de los últimos años (GTX 1650 en adelante).
- Opciones de despliegue: al ser un archivo PyTorch plano leído por el paquete `pfp` (instalación con `pip install -e .` desde su repositorio), no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI. El despliegue se realiza como script Python con PyTorch.
- Latencia y throughput estimados: no disponibles. Con 16 pasos de muestreo y una red de anchura 256, la latencia por muestra es del orden de milisegundos en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos farmacométricos clásicos (NONMEM, Monolix) no son redes generativas y no comparten métricas directamente; los modelos generativos aplicados a PK/PD son escasos y no se han identificado alternativas públicas con las que comparar parámetros, contexto o licencia. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor.
- Entrenado sobre datos simulados (`meta-v1` y `meta-v1-pd`): el rendimiento en poblaciones reales fuera de warfarin y remifentanilo no está validado.
- Validación real limitada a dos estudios (warfarin y remifentanilo); la generalización a otros fármacos, poblaciones pediátricas o pacientes con comorbilidades es desconocida.
- Riesgo de alucinación en el sentido de generar curvas plausibles pero no fieles a la farmacología real del individuo; no debe usarse como sustituto del juicio clínico.
- La cobertura del 90 % en remifentanilo (`mean_coverage90` = 0,9959) indica bandas excesivamente conservadoras en ese estudio, lo que puede infravalorar la incertidumbre real.
- El modelo requiere el paquete `pfp` en un commit concreto (`186f83c62d5ea221bfc4daca17906b28c62c9e5f`); cambios posteriores en la API pueden romper la carga.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling.
- No se han publicado curvas de entrenamiento ni pesos por época más allá de `metrics.csv` y `figures/`, lo que limita la reproducibilidad externa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cesarali/pfp-pkpd
- Repositorio del paquete `pfp` (referenciado en la model card, commit `186f83c62d5ea221bfc4daca17906b28c62c9e5f`): no disponible como URL directa en la información proporcionada
- Documentación interna del modelo (`pfp/models/pkpd_model/README.md`): no disponible como URL directa en la información proporcionada
- Figuras del run (`figures/`, `figures/vpc/`): disponibles dentro del repositorio de Hugging Face del modelo
- Configuración del experimento (`config.yaml`) y curvas de entrenamiento (`metrics.csv`): disponibles dentro del repositorio de Hugging Face del modelo
