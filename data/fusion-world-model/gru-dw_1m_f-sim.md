# fusion-world-model/gru-dw_1m_f-sim

## Resumen

`gru_1m_f-sim` es un modelo neuronal recurrente (GRU) que actúa como emulador de simulador de plasmas de tokamak, es decir, un "world model" entrenado para predecir la evolución temporal de variables físicas relevantes en un reactor de fusión. Lo publica el autor `fusion-world-model` bajo licencia CC BY-SA 4.0, y forma parte de un estudio reproducible sobre arquitecturas y recetas de entrenamiento para emulación de datos de fusión. El modelo es extremadamente compacto: 1M de parámetros, dos capas y dropout 0.1, lo que lo sitúa en la categoría de modelos ligeros para series temporales científicas.

La relevancia de este checkpoint es doble. Por un lado, es el modelo seleccionado (índice 8 de 35 configuraciones evaluadas) dentro de una búsqueda de hiperparámetros y recetas de entrenamiento, con semillas adicionales publicadas para evaluar estabilidad. Por otro, demuestra que un modelo de un millón de parámetros puede emular un simulador físico de plasmas cuando se entrena con datos de bases de datos experimentales y tablas de flujos turbulentos (FAIR-MAST, HDB5, PR08, QLKNN, SPARC, entre otras). No es un modelo de lenguaje: no genera texto ni código, y su uso está restringido a predicción de series temporales físicas.

El checkpoint `final.pt` corresponde a la revisión etiquetada `paper` (commit `07fd5499fc1fc6980d15579d2bfc883615249ae6`), y el repositorio incluye `seed_1.pt` y `seed_2.pt` como reentrenamientos con otra semilla, además de `config.json`, `selection.json` y `manifest.json` con hashes SHA-256. La fecha de creación (2026-11-15) y la actualización (2026-11-17) indican una publicación reciente, con 29 descargas y ningún like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4.000 pasos) |
| Parametros totales | 1M (presupuesto declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en FP32 por defecto) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.pt` (PyTorch, guardados por el código de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente con celdas GRU de dos capas y dropout 0.1, con un presupuesto de 1M de parámetros y un calentamiento (warmup) de 4.000 pasos. La receta de entrenamiento se identifica como "(f) simulator emulator", es decir, un emulador de simulador: el modelo aprende a reproducir la dinámica de un simulador de plasmas de tokamak a partir de datos de entrenamiento derivados de bases de datos experimentales y tablas de flujos. No se especifica en la información disponible el número total de tokens ni la composición exacta del dataset, aunque la model card enumera todas las fuentes de datos y atribuciones (FAIR-MAST, HDB5, PR08, Open Density Limit Database, TCV L-H, OpenSTEP, SPARCPublic, QLKNN10D/11D y descripciones de máquinas ITER, MAST-U, SPARC y STEP).

El proceso de selección es explícito: se entrenaron 35 configuraciones y `final.pt` es la configuración del índice 8, la que la regla de selección del estudio clasifica en primer lugar (`selection.json` contiene las puntuaciones). Los checkpoints `seed_1.pt` y `seed_2.pt` son la misma configuración reentrenada con otra semilla, lo que permite evaluar la varianza del entrenamiento. No se documentan en la información disponible innovaciones como decodificación especulativa, atención lineal o mecanismos híbridos; se trata de una GRU convencional orientada a series temporales.

## Capacidades

- Predicción de series temporales físicas de plasmas de tokamak (emulación de simulador).
- Modelado de dinámica temporal con memoria recurrente de dos capas.
- Reproducibilidad: checkpoints con semillas alternativas y manifiesto con SHA-256.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües (no procesa lenguaje natural).
- No dispone de modo thinking, visión ni audio.
- Entrenado sobre datos de múltiples máquinas (ITER, MAST-U, SPARC, STEP, TCV, Alcator C-Mod) y tablas de flujos cuasi-lineales (QLKNN).

## Casos de uso

- Emulación rápida de simuladores de plasma: sustituir llamadas costosas a un simulador físico por inferencia de la GRU para explorar escenarios de operación en tokamak con latencia muy baja, gracias a su tamaño de 1M de parámetros.
- Estudios de sensibilidad y barridos de parámetros: al ser un modelo compacto, permite ejecutar miles de trayectorias sintéticas en paralelo para analizar cómo varían las predicciones ante cambios en las condiciones iniciales.
- Validación de pipelines de datos de fusión: sirve como referencia reproducible (con `manifest.json` y hashes) para comprobar que un pipeline de preprocesado de FAIR-MAST, HDB5 o PR08 produce entradas coherentes.
- Investigación sobre recetas de entrenamiento: los checkpoints `seed_1.pt` y `seed_2.pt` permiten medir la varianza entre semillas y estudiar la estabilidad de la configuración seleccionada.
- Docencia y divulgación en física de plasmas: un modelo de 1M de parámetros es fácil de inspeccionar y ejecutar en un portátil, lo que facilita explicar la emulación de simuladores con datos reales de tokamak.
- Baseline para modelos mayores: al estar publicado con selección documentada y licencia CC BY-SA 4.0, puede usarse como punto de comparación frente a arquitecturas transformer o SSM en tareas de emulación de plasmas.
- Integración en bucles de control simulado: la inferencia recurrente permite generar trayectorias de estado del plasma para probar algoritmos de control antes de desplegarlos en experimentos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (1M de parámetros); no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo (carga de `.pt`); no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia de microsegundos a milisegundos por paso en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gru_1m_f-sim` (este) | 1M | no disponible | Emulación de plasmas de tokamak | CC BY-SA 4.0 | Hugging Face |
| Alternativas de emulación de plasmas | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de series temporales generales (p. ej. familias recurrentes o transformer ligeras) | variable | variable | Predicción de series temporales | variable | variable |

No se dispone de información sobre modelos comparables específicos de emulación de plasmas de tokamak en la documentación proporcionada; la comparativa cuantitativa queda pendiente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con bases de datos experimentales (FAIR-MAST, HDB5, PR08, SPARC, etc.), el modelo hereda los sesgos y coberturas de esas bases.
- Riesgo de alucinación: no aplica en el sentido de los LLM, pero sí existe riesgo de predicciones físicamente inconsistentes fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni mantiene conversaciones. La longitud de contexto temporal no está documentada.
- Restricciones de licencia: CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; además, las fuentes de datos imponen sus propias condiciones (por ejemplo, SPARCPublic requiere un reconocimiento específico de Commonwealth Fusion Systems, y PR08 no tiene licencia formal pero exige citación).
- Caveat para producción: no hay benchmarks publicados, ni métricas de error, ni validación frente a simulador de referencia en la información disponible; no debe desplegarse en un bucle de control real sin validación adicional.
- El repositorio tiene 0.0 GB de tamaño reportado y 29 descargas, lo que sugiere un artefacto pequeño pero también poca validación comunitaria.
- El nombre del modelo cambió: hasta el 17 de noviembre de 2026 pertenecía a un GRU de diseño inicial ya retirado; conviene verificar la revisión `paper` antes de usar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_1m_f-sim
- Repositorio (revisión `paper`): https://huggingface.co/fusion-world-model/gru-dw_1m_f-sim/tree/07fd5499fc1fc6980d15579d2bfc883615249ae6
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440 (doi:10.1109/TPS.2025.3583419) y Jackson et al. 2024, SoftwareX 27, 101869 (doi:10.1016/j.softx.2024.101869)
- HDB5: Verdoolaege et al. 2021, Nucl. Fusion 61, 076006 (doi:10.1088/1741-4326/abdb91)
- PR08: Roach et al. 2008, Nucl. Fusion 48, 125001 (doi:10.1088/0029-5515/48/12/125001)
- Open Density Limit Database: https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit and Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP: doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARCPublic: Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- ITER Physics Basis: Nucl. Fusion 39 (1999) 2137 y Nucl. Fusion 47 (2007) S1
- MAST Upgrade: Nucl. Fusion 64 (2024), doi:10.1088/1741-4326/ad6011 y doi:10.1088/1741-4326/ad56a2
- SPARC: Creely et al., J. Plasma Phys. 86 (2020) 865860502 y Phys. Plasmas 30 (2023) 090601
- STEP: Meyer and the STEP Team, Phil. Trans. R. Soc. A 382 (2024) 20230406
