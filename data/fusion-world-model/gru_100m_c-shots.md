# fusion-world-model/gru_100m_c-shots

## Resumen

`gru_100m_c-shots` es una red neuronal recurrente de tipo GRU entrenada como modelo de mundo (world model) de plasmas de tokamak. Lo publica el usuario `fusion-world-model` en Hugging Face y forma parte de un trabajo de investigación sobre predicción de series temporales en el ámbito de la fusión nuclear por confinamiento magnético. El modelo aprende la dinámica temporal de las descargas de plasma a partir de bases de datos experimentales de tokamaks, un problema central para el control en tiempo real y la planificación de escenarios en reactores como ITER.

La arquitectura es una GRU de dos capas con dropout de 0,1 y un calentamiento (warmup) de 4000 pasos, con un presupuesto de 100 millones de parámetros. La receta de entrenamiento se denomina "(c) shots only", es decir, utiliza únicamente datos de disparos (descargas) experimentales. El checkpoint publicado es el ganador de una búsqueda de 25 configuraciones, seleccionado según la regla de selección documentada en `selection.json`.

Es relevante para investigadores en fusión y en modelado de series temporales físicas porque ofrece pesos entrenados sobre datos experimentales reales (FAIR-MAST, HDB5, PR08, entre otros) bajo licencia CC BY-SA 4.0, lo que permite reproducir y ampliar el trabajo. No es un modelo de lenguaje: no procesa texto ni código, sino trayectorias temporales de variables de plasma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0,1, warmup de 4000 pasos) |
| Parámetros totales | 100M (presupuesto declarado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no lingüístico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es una red recurrente con celdas GRU apiladas en dos capas, con una tasa de dropout de 0,1 y una fase de calentamiento de 4000 pasos durante el entrenamiento. El diseño corresponde al piloto ganador de una búsqueda de arquitectura: de las 25 configuraciones evaluadas, la de índice 6 fue la mejor según la regla de selección del propio estudio, y es la que se publica como `final.pt`. Los ficheros `seed_1.pt` y `seed_2.pt` contienen la misma configuración reentrenada con semillas distintas, lo que permite evaluar la varianza del entrenamiento.

Los datos de entrenamiento proceden de bases de datos experimentales de tokamaks: FAIR-MAST (UKAEA), la base de datos internacional HDB5 de confinamiento en modo H, la base de perfiles multi-tokamak PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod y la base de datos de transiciones L-H de TCV. La receta "(c) shots only" indica que el entrenamiento utiliza exclusivamente disparos experimentales. No se documenta en la información disponible el número total de tokens ni si hubo etapas de ajuste fino con refuerzo; el modelo no emplea RLHF ni DPO al no ser un modelo generativo de lenguaje.

## Capacidades

- Predicción de la evolución temporal de variables de plasma en tokamaks (modelo de mundo de dinámica física).
- Modelado de series temporales multivariantes procedentes de descargas experimentales.
- Generación de trayectorias sintéticas condicionadas al estado inicial del plasma, útil para simulación y planificación de escenarios.
- Reproducibilidad de resultados mediante múltiples semillas de entrenamiento (`seed_1.pt`, `seed_2.pt`).
- No dispone de soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües, de visión ni de audio.
- No dispone de modo de pensamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Predicción de la evolución de perfiles de plasma: el modelo puede tomar el estado actual de una descarga y predecir la trayectoria futura de variables como densidad o temperatura, lo que resulta útil para anticipar disrupciones y ajustar el control en tiempo real.
- Planificación de escenarios en tokamaks: integrado en un bucle de simulación, permite explorar configuraciones de descarga antes de ejecutarlas en la máquina, reduciendo el coste experimental.
- Validación cruzada entre máquinas: al haberse entrenado con datos de FAIR-MAST, HDB5, PR08, Alcator C-Mod y TCV, puede emplearse para estudiar la transferibilidad de dinámicas entre tokamaks de distinto tamaño y geometría.
- Investigación en control de plasma: sirve como componente de un controlador basado en modelo (model-based control) que predice la respuesta del plasma a actuadores y ajusta la señal de control.
- Estudio de la transición L-H: la inclusión de la base de datos de TCV permite analizar la dinámica de transición entre regímenes de confinamiento y evaluar la capacidad del modelo para capturarla.
- Reproducibilidad y comparación de arquitecturas: los checkpoints con distintas semillas y el registro de selección (`selection.json`) permiten reproducir el estudio y comparar la GRU con alternativas (LSTM, transformers temporales) en igualdad de condiciones.
- Análisis de límite de densidad: a partir de la Open Density Limit Database, el modelo puede emplearse para estudiar la aproximación al límite de densidad y su relación con la disrupción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 100M de parámetros en precisión FP32, el peso ronda los 400 MB; en FP16, unos 200 MB; en cuantización de 8 bits, unos 100 MB. La VRAM adicional depende de la longitud de la secuencia de entrada, no documentada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia; para entrenamiento o evaluación por lotes se recomienda A100 o H100.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño reducido del modelo.
- Opciones de despliegue: al ser un checkpoint PyTorch (`.pt`), requiere cargarlo con la librería PyTorch y el código de entrenamiento del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de modelado de mundo de plasmas de tokamak con los que contrastar parámetros, contexto, rendimiento y licencia. Los modelos de series temporales genéricos (por ejemplo, arquitecturas transformer temporales) no son directamente comparables sin datos de evaluación comunes.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gru_100m_c-shots | 100M | no disponible | CC BY-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en plasmas de tokamak; no es un modelo de propósito general ni un modelo de lenguaje, por lo que no debe emplearse fuera de su dominio.
- No se documentan sesgos específicos, pero al entrenarse con bases de datos experimentales concretas puede heredar los sesgos de cobertura de esas máquinas y regímenes operativos.
- Riesgo de alucinación en el sentido de predicciones físicamente inconsistentes fuera del régimen de entrenamiento; no se han publicado métricas de error en la información disponible.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial y la integración en productos propietarios.
- La licencia de los datos de entrenamiento impone obligaciones de cita de las fuentes (FAIR-MAST, HDB5, PR08, Alcator C-Mod, TCV), detalladas en la model card.
- No se documentan la longitud de contexto, los tipos de cuantización ni los idiomas, lo que limita la planificación de despliegues en producción.
- El nombre del repositorio cambió el 17 de noviembre de 2026: hasta esa fecha pertenecía a la GRU de diseño inicial, ya retirada; conviene verificar la revisión etiquetada `paper` (commit `f51b3fedb4f1a4ac49b5ed06df74091d5f78eec6`) para reproducir el artículo.
- El repositorio tiene un tamaño de 1,2 GB y solo 30 descargas, por lo que la comunidad de usuarios es muy reducida y el soporte es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fusion-world-model/gru_100m_c-shots
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: doi:10.1109/TPS.2025.3583419
- FAIR-MAST (UKAEA), Jackson et al. 2024, SoftwareX 27, 101869: doi:10.1016/j.softx.2024.101869
- HDB5, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: doi:10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025), Zenodo: doi:10.5281/zenodo.14996664
- TCV, Labit et al., Plasma Phys. Control. Fusion (2025): doi:10.1088/1361-6587/adc8ce
