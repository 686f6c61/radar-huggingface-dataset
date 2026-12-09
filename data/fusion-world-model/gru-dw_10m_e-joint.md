# fusion-world-model/gru-dw_10m_e-joint

## Resumen

`gru-dw_10m_e-joint` es un modelo de mundo (world model) para plasmas de tokamak desarrollado por el colectivo `fusion-world-model`. No es un modelo de lenguaje: es una red recurrente de tipo GRU entrenada sobre series temporales de datos experimentales de confinamiento y perfiles de plasma en tokamaks, con el objetivo de predecir la evolución dinámica del plasma bajo distintas condiciones operativas. El modelo forma parte de un estudio comparativo de recetas de entrenamiento y arquitecturas para modelado predictivo en fusión nuclear.

La arquitectura es una GRU de dos capas con dropout de 0,1 y un calentamiento (warmup) de 4.000 pasos, con un presupuesto de parámetros de 10 millones. La receta concreta de este checkpoint es la denominada "joint training" (entrenamiento conjunto, receta e), seleccionada entre 25 configuraciones evaluadas por una regla de selección interna. El checkpoint `final.pt` corresponde a la configuración de índice 21, la mejor puntuada por dicha regla.

El modelo es relevante para la comunidad de fusión por control porque demuestra que arquitecturas recurrentes compactas (10M de parámetros) pueden servir como aproximaciones rápidas de la dinámica del plasma, útiles para control en tiempo real, diseño de escenarios y aumentación de datos, a partir de bases de datos públicas multi-tokamak (FAIR-MAST, HDB5, PR08, entre otras). Su licencia CC BY-SA 4.0 permite reutilización con atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0,1, warmup 4.000 pasos) |
| Parametros totales | 10M (presupuesto declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de series temporales, sin ventana declarada) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`), más `config.json`, `selection.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo es una red neuronal recurrente de tipo GRU con dos capas y dropout de 0,1, entrenada con un calentamiento de 4.000 pasos. El presupuesto de parámetros es de 10 millones, lo que sitúa al modelo en el rango compacto y apto para inferencia de baja latencia. La receta de entrenamiento es la "joint training" (receta e), que combina las fuentes de datos listadas en la model card en un único objetivo de entrenamiento.

Los datos de entrenamiento provienen de bases de datos públicas de física de plasmas de tokamak: FAIR-MAST (UKAEA), la base de datos internacional de confinamiento H-mode HDB5 (DB5.2.3), PR08 (perfiles multi-tokamak del ITPA), la Open Density Limit Database de Alcator C-Mod, la base de datos de transición L-H de TCV, OpenSTEP (escenario SPP-001 de STEP), SPARCPublic (descarga de referencia de SPARC), las tablas de flujos QLKNN10D y QLKNN11D de QuaLiKiz, y descripciones de máquina de ITER, MAST Upgrade, SPARC y STEP. No se especifica en la información disponible el número total de tokens ni la composición exacta del dataset ni si hubo RLHF/DPO (no aplicable a este tipo de modelo).

El proceso de selección del checkpoint se documenta en `selection.json`: de 25 configuraciones entrenadas, la regla de selección del estudio clasificó en primer lugar la configuración de índice 21, guardada como `final.pt`. Los ficheros `seed_1.pt` y `seed_2.pt` son la misma configuración reentrenada con otras semillas, lo que permite evaluar la varianza del entrenamiento.

## Capacidades

- Predicción de la evolución temporal de variables de plasma en tokamaks (confinamiento, perfiles, límites de densidad) a partir de series temporales.
- Modelado de mundo: aproximación de la dinámica del plasma para simulación rápida y control predictivo.
- Entrenamiento conjunto multi-fuente: integra datos de varias máquinas (MAST, Alcator C-Mod, TCV, SPARC, STEP, ITER) en un único modelo.
- Reproducibilidad: checkpoints con semillas alternativas y manifiesto con hashes SHA-256 de todos los ficheros.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Control predictivo en tiempo real: el modelo puede actuar como aproximación rápida de la evolución del plasma (10M de parámetros, inferencia de baja latencia) para alimentar lazos de control en experimentos de tokamak, sustituyendo simulaciones costosas en cada paso de control.
- Diseño de escenarios operativos: permite explorar configuraciones de descarga (corriente, densidad, perfil de potencia) evaluando la respuesta predicha del plasma antes de ejecutar el experimento en máquina.
- Aumentación de datos experimentales: al ser un modelo de mundo entrenado con datos multi-tokamak, puede generar trayectorias sintéticas plausibles para complementar datasets escasos en regímenes poco muestreados.
- Análisis de transiciones L-H: el modelo incorpora la base de datos de transición de TCV y puede emplearse para estudiar la dinámica de transición y los umbrales de potencia asociados.
- Estudio de límites de densidad: con datos de la Open Density Limit Database de Alcator C-Mod, sirve para analizar aproximaciones al límite de densidad en distintos escenarios.
- Reproducción y comparación metodológica: los checkpoints con semillas alternativas y el registro de selección permiten reproducir el estudio y comparar recetas de entrenamiento (arquitectura, warmup, dropout) en igualdad de condiciones.
- Prototipado en investigación de fusión: como base para transferencia a nuevas máquinas (ITER, STEP) mediante ajuste fino sobre datos específicos de la máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 10M de parámetros, el checkpoint en FP32 ocupa del orden de 40 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Para lotes grandes o despliegue en tiempo real, una RTX 4090 o una GPU de datacenter aportan margen de sobra.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (y en CPU).
- Opciones de despliegue: PyTorch nativo (los checkpoints son ficheros `.pt` guardados por el código de entrenamiento); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos o inferior por paso en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gru-dw_10m_e-joint | 10M | no disponible | World model de plasma (series temporales) | CC BY-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos de mundo para plasmas de tokamak con los que establecer una comparación cuantitativa. Las arquitecturas alternativas del mismo estudio (otras recetas de entrenamiento y configuraciones de búsqueda) no se detallan en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso conversacional es inadecuado.
- Dominio restringido: solo modela dinámica de plasmas de tokamak dentro de las bases de datos de entrenamiento; extrapolar a máquinas o regímenes no representados (por ejemplo, escenarios de ITER o STEP más allá de las descripciones de máquina incluidas) puede producir predicciones no fiables.
- Riesgo de error de modelo: como aproximación de datos, puede desviarse de la física real en condiciones fuera de distribución; no debe usarse como sustituto de validación experimental o de simulación de alta fidelidad en decisiones de seguridad.
- Sesgos de datos: las bases de datos públicas están sesgadas hacia las máquinas y regímenes que las alimentan (MAST, Alcator C-Mod, TCV, SPARC, STEP), lo que puede infrarepresentar otras configuraciones.
- Restricciones de licencia: CC BY-SA 4.0 exige atribución y compartir igual; el uso comercial es posible pero las obras derivadas deben distribuirse bajo la misma licencia. Además, los datos de origen imponen atribuciones específicas (FAIR-MAST, HDB5, PR08, SPARC, entre otras) que deben respetarse.
- PR08 no tiene licencia formal: se proporciona "tal cual" con obligación de citar; conviene revisar las condiciones antes de redistribuir derivados.
- Sin garantías: los pesos se ofrecen sin garantía; no se documentan métricas de rendimiento ni validación externa en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_10m_e-joint
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419
- FAIR-MAST software: Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (International Global H-Mode Confinement Database): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA multi-tokamak profile database): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit y Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP (STEP SPP-001): doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
