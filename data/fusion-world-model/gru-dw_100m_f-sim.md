# fusion-world-model/gru-dw_100m_f-sim

## Resumen

`gru-dw_100m_f-sim` es un modelo de mundo (world model) para plasmas de tokamak desarrollado por el colectivo `fusion-world-model`. No es un modelo de lenguaje: es una red recurrente GRU entrenada para emular el comportamiento temporal de un simulador de plasmas de fusión, dentro de la categoría de "emuladores de simulador" (recipe f). El checkpoint publicado tiene un presupuesto de 100 millones de parámetros y se distribuye como pesos PyTorch (`.pt`), no como safetensors ni GGUF.

El modelo surge de una búsqueda de 35 configuraciones de arquitectura; `final.pt` corresponde a la configuración de índice 24, la mejor clasificada por la regla de selección del autor (`selection.json`). Se incluyen además dos réplicas de entrenamiento con semillas distintas (`seed_1.pt`, `seed_2.pt`), lo que permite evaluar la varianza entre semillas. La revisión etiquetada `paper` (commit `81975745c375e2eb21409473595dc55ce2d7ae36`) es la que aparece en la publicación asociada.

Su relevancia es de nicho: sirve como sustituto rápido de un simulador de transporte de plasma en flujos de trabajo de diseño y control de tokamaks (ITER, MAST-U, SPARC, STEP), donde ejecutar el simulador completo es costoso. El repositorio tiene 29 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU recurrente, 2 capas, dropout 0.1, warmup de 4.000 pasos |
| Parametros totales | 100M (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints guardados por el codigo de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente de tipo GRU con dos capas y dropout de 0.1, precedida de un warmup de 4.000 pasos durante el entrenamiento. La configuración concreta de `final.pt` se describe en `config.json`, y el proceso de selección entre las 35 configuraciones exploradas se documenta en `selection.json`. El modelo actúa como emulador de un simulador de plasmas (recipe f), es decir, aprende a reproducir la evolución temporal de variables del plasma a partir de datos generados por simulación y por bases de datos experimentales.

Los datos de entrenamiento se apoyan en un conjunto amplio de fuentes de la comunidad de fusión: FAIR-MAST (UKAEA), la base de datos HDB5 de confinamiento H-mode, PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de datos de transición L-H de TCV, OpenSTEP (escenario SPP-001 de STEP), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos QLKNN10D y QLKNN11D de QuaLiKiz, y descripciones de máquina de ITER, MAST Upgrade, SPARC y STEP. No se especifica en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo ajuste por RLHF o DPO (poco probable en un modelo de series temporales de este tipo).

## Capacidades

- Predicción y emulación de la evolución temporal de plasmas de tokamak (perfiles y variables de estado) sustituyendo a un simulador físico.
- Modelado de escenarios de confinamiento H-mode y de transiciones L-H.
- Emulación de flujos de transporte turbulento a partir de tablas QLKNN.
- Generalización entre máquinas: el entrenamiento cubre ITER, MAST-U, SPARC y STEP, lo que permite aplicar el modelo a distintas geometrías y regímenes.
- Evaluación de incertidumbre entre semillas mediante los checkpoints `seed_1.pt` y `seed_2.pt`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Emulación rápida de simuladores de transporte: sustituir llamadas costosas al simulador completo por inferencia GRU en bucles de barrido paramétrico, reduciendo el tiempo de evaluación de escenarios.
- Diseño de escenarios operativos: explorar combinaciones de parámetros de plasma (densidad, corriente, calentamiento) y predecir su evolución temporal antes de validarlas con el simulador de referencia.
- Control en tiempo real (prototipado): usar el modelo como predictor interno en un lazo de control de tokamak, aprovechando su bajo coste computacional frente a un simulador.
- Estudios de transición L-H: analizar la dinámica de la transición en TCV y extrapolar tendencias con los datos de la base de datos incluida en el entrenamiento.
- Evaluación de límites de densidad: emplear el modelo junto con la Open Density Limit Database para estimar márgenes operativos en Alcator C-Mod y máquinas similares.
- Análisis de sensibilidad e incertidumbre: comparar las predicciones de `final.pt` con las de `seed_1.pt` y `seed_2.pt` para cuantificar la variabilidad del emulador.
- Investigación reproducible: reutilizar el checkpoint `paper` para replicar los resultados de la publicación asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de error (RMSE, MAE), comparaciones con el simulador de referencia ni tablas de rendimiento frente a otros emuladores.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 100M parámetros en precisión de 32 bits ocupa aproximadamente 0,4 GB de pesos; en FP16, unos 0,2 GB. El consumo real depende de la longitud de las secuencias de entrada y del tamaño de lote, no documentados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en FP32; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: al ser pesos PyTorch sin pipeline declarado, el despliegue requiere cargar los `.pt` con PyTorch y ejecutar el código de inferencia del autor. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gru-dw_100m_f-sim | GRU emulador de simulador | 100M | no disponible | CC BY-SA 4.0 | Hugging Face (29 descargas) |
| QLKNN10D / QLKNN11D | Redes de emulación de flujos QuaLiKiz | no disponible | no aplica | CC BY 4.0 | Zenodo |
| Simulador de referencia (recipe f) | Simulador físico | no aplica | no aplica | según fuente | Uso interno / comunitario |

No se dispone de información sobre otros emuladores GRU de plasmas comparables publicados con métricas que permitan una comparación cuantitativa. La comparativa con QLKNN es cualitativa: ambos emulan cálculos físicos costosos, pero QLKNN se centra en flujos de transporte y este modelo en la evolución temporal completa del plasma.

## Limitaciones y advertencias

- Sesgos: el modelo hereda los sesgos de las bases de datos de entrenamiento (FAIR-MAST, HDB5, PR08, TCV, SPARC, STEP), que sobrerrepresentan ciertos regímenes y máquinas; su extrapolación a configuraciones no cubiertas es incierta.
- Riesgo de alucinación: en el sentido de predicciones físicamente inconsistentes fuera del dominio de entrenamiento; no hay validación publicada de los límites de extrapolación.
- Limitaciones de contexto e idioma: no aplica el concepto de ventana de contexto de lenguaje, pero la longitud máxima de secuencia temporal soportada no está documentada.
- Restricciones de licencia: CC BY-SA 4.0 obliga a atribución y a compartir bajo la misma licencia las obras derivadas; es compatible con uso comercial, pero exige cumplir las condiciones de share-alike.
- Atribución obligatoria: la model card exige citar múltiples fuentes (FAIR-MAST, HDB5, PR08, Alcator C-Mod, TCV, OpenSTEP, SPARC, QLKNN, descripciones de máquina de ITER, MAST-U, SPARC y STEP) y, en el caso de SPARC, incluir el reconocimiento textual exigido por Commonwealth Fusion Systems.
- Caveat de producción: el repositorio no declara pipeline, no incluye código de inferencia documentado más allá de los checkpoints y el `config.json`, y tiene un historial de uso mínimo (29 descargas), por lo que la fiabilidad en producción no está contrastada.
- El nombre del repositorio cambió el 17 de noviembre de 2026: antes correspondía a un GRU de diseño inicial ya retirado, lo que puede generar confusión en referencias antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_100m_f-sim
- Checkpoint de la publicación (tag `paper`): commit `81975745c375e2eb21409473595dc55ce2d7ae36` en el mismo repositorio
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419; Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (International Global H-Mode Confinement Database): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA profile database): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit y Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP (escenario SPP-001 de STEP): doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- Descripciones de máquina: ITER Physics Basis, Nucl. Fusion 39 (1999) 2137 y Nucl. Fusion 47 (2007) S1; MAST Upgrade, Nucl. Fusion 64 (2024), doi:10.1088/1741-4326/ad6011 y doi:10.1088/1741-4326/ad56a2; SPARC, Creely et al., J. Plasma Phys. 86 (2020) 865860502 y Phys. Plasmas 30 (2023) 090601; STEP, Meyer y STEP Team, Phil. Trans. R. Soc. A 382 (2024) 20230406, y OpenSTEP, doi:10.14468/07jt-s540
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
