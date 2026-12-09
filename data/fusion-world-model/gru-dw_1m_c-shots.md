# fusion-world-model/gru-dw_1m_c-shots

## Resumen

`gru-dw_1m_c-shots` es un checkpoint de un modelo del mundo (*world model*) para plasmas de tokamak, publicado por el usuario `fusion-world-model` en Hugging Face. No se trata de un modelo de lenguaje: es una red recurrente GRU de aproximadamente 1 millón de parámetros entrenada para predecir la evolución temporal de variables de plasma en dispositivos de fusión por confinamiento magnético. El modelo forma parte de un estudio mayor sobre modelos del mundo aplicados a tokamak y se distribuye junto con su configuración de entrenamiento y los registros de selección de hiperparámetros.

La arquitectura concreta es una GRU de 2 capas con dropout de 0,1 y un calentamiento (*warmup*) de 4.000 pasos, seleccionada como la mejor de 30 configuraciones exploradas mediante una regla de selección interna. La receta de entrenamiento se denomina "(c) shots only", lo que indica que se entrenó únicamente con datos de disparos (*shots*) experimentales. El checkpoint principal es `final.pt`, correspondiente a la configuración de índice 20, y se acompañan dos réplicas con semillas de entrenamiento distintas (`seed_1.pt`, `seed_2.pt`).

Su relevancia es acotada y específica del dominio: sirve como referencia reproducible para investigadores en control y predicción de plasmas que quieran comparar modelos del mundo ligeros sobre datos de FAIR-MAST y otras bases de datos de tokamak. No es un modelo de propósito general, no procesa lenguaje natural y su pipeline en Hugging Face no está declarado. El tamaño del repositorio es de 0,0 GB, coherente con un presupuesto de parámetros de 1 millón en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0,1, warmup de 4.000 pasos) |
| Parametros totales | ~1 millón (presupuesto declarado: 1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal recurrente de tipo GRU con dos capas apiladas y una tasa de dropout de 0,1 entre ellas. El diseño se eligió como "diseño piloto ganador" dentro de una búsqueda que entrenó 30 configuraciones; la configuración seleccionada corresponde al índice 20 y su regla de selección se documenta en `selection.json`. El esquema de entrenamiento incluye un calentamiento de 4.000 pasos, presumiblemente para estabilizar la tasa de aprendizaje al inicio. El presupuesto de parámetros se fijó en 1 millón, lo que sitúa al modelo en la categoría de modelos ultra-ligeros para series temporales.

Los datos de entrenamiento proceden de la receta "(c) shots only", es decir, únicamente de disparos experimentales de tokamak. Las fuentes citadas por el autor incluyen FAIR-MAST (UKAEA) bajo CC BY-SA 4.0, la base de datos HDB5 (International Global H-Mode Confinement Database, DB5.2.3) bajo CC BY 4.0, PR08 (release pública de 2008 de la base de perfiles multi-tokamak del ITPA), la Open Density Limit Database de Alcator C-Mod y la base de datos de transición L-H de TCV. No se documenta en la información disponible el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en este dominio). Tampoco se describe ninguna innovación técnica destacable más allá del propio diseño de la búsqueda de hiperparámetros.

## Capacidades

- Predicción de series temporales de variables de plasma en tokamak (evolución de perfiles, confinamiento, límites de densidad, transiciones L-H, según las bases de datos citadas).
- Modelado del mundo (*world model*) para simulación y anticipación de la dinámica del plasma a partir de observaciones de disparos.
- Entrenamiento reproducible: se incluyen semillas alternativas (`seed_1.pt`, `seed_2.pt`) para evaluar la varianza entre ejecuciones.
- Selección de hiperparámetros documentada mediante `selection.json` y configuración de entrenamiento en `config.json`.
- Verificación de integridad de ficheros mediante `manifest.json` (rutas, tamaños y SHA-256).
- No soporta *tool calling*, *function calling*, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni modo *thinking*.

## Casos de uso

- Predicción de la evolución temporal de perfiles de plasma: el modelo puede tomar una secuencia de observaciones de un disparo y predecir los siguientes estados, útil para anticipar el comportamiento del plasma en experimentos de tokamak.
- Control predictivo en tiempo real (prototipado): al tener solo ~1M de parámetros, puede ejecutarse en CPU o GPU modesta y servir como predictor ligero dentro de un bucle de control, aunque su latencia real no está documentada.
- Comparación de modelos del mundo en investigación: sirve como *baseline* reproducible (con semillas y configuración incluidas) para evaluar arquitecturas recurrentes frente a alternativas en tareas de predicción de plasma.
- Estudio de transiciones L-H y límites de densidad: las bases de datos citadas (TCV L-H, Open Density Limit Database) sugieren que el modelo puede emplearse para analizar regímenes de transición y proximidad a límites operativos.
- Análisis de confinamiento H-mode: a partir de HDB5, el modelo podría apoyar la estimación de tiempos de confinamiento y su evolución, aunque no se especifica la tarea exacta de salida.
- Reproducibilidad y auditoría de experimentos: el repositorio incluye manifiesto con hashes, lo que facilita la verificación de resultados en publicaciones y la replicación por terceros.
- Docencia y divulgación: por su tamaño reducido y su licencia abierta, es adecuado para demostrar el flujo completo de un modelo del mundo en fusión (datos, entrenamiento, selección y evaluación).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (MSE, MAE, R² ni comparaciones con otros modelos) y `selection.json` solo contiene las puntuaciones de la regla de selección interna, no resultados de evaluación pública.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para ~1M de parámetros (4 bytes/parámetro ≈ 4 MB de pesos, más estados y buffers); no disponible una cifra oficial.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; cabe en CPU. Una RTX 4090, A100 o H100 no aportan ventaja significativa frente a una GPU de gama baja.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU reciente; también en Raspberry Pi para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (los checkpoints son ficheros `.pt` guardados por el código de entrenamiento); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos del mundo para tokamak con los que comparar parámetros, contexto, rendimiento o licencia. Como referencia cualitativa, el propio repositorio menciona 30 configuraciones entrenadas en la búsqueda interna, pero no se ofrecen sus métricas ni sus arquitecturas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a instrucciones y no debe evaluarse con benchmarks de NLP.
- Dominio muy restringido: solo modela plasmas de tokamak y depende de las bases de datos citadas (FAIR-MAST, HDB5, PR08, Alcator C-Mod, TCV); su generalización a otros dispositivos o regímenes no está documentada.
- Riesgo de alucinación en sentido figurado: al ser un modelo predictivo, puede producir extrapolaciones no físicas fuera del régimen de entrenamiento; no se documentan métricas de error.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y *share-alike*, lo que obliga a distribuir obras derivadas bajo la misma licencia; hay que citar FAIR-MAST, HDB5, PR08, la Open Density Limit Database y TCV según se indica en la model card.
- PR08 no tiene licencia formal: se distribuye "tal cual" con la condición de citar el paper de Roach et al. 2008; conviene revisar los términos antes de un uso comercial.
- El nombre del repositorio cambió: hasta el 17 de noviembre de 2026 perteneció al GRU de diseño inicial, ya eliminado; el *release bundle* de la tarea conserva su checkpoint elegido. Verificar la revisión `paper` (commit `7ab2a08a11fce1457974c1c88fe6937ab36743e2`) para reproducir el resultado publicado.
- Sin datos de sesgo, contexto o idioma: no aplicables, pero tampoco hay información sobre robustez ante ruido, datos faltantes o cambios de distribución.
- Tamaño del repositorio declarado como 0,0 GB: puede indicar que los ficheros son muy pequeños o que la métrica se redondea; conviene verificar `manifest.json` antes de confiar en la integridad de las descargas.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_1m_c-shots
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: doi:10.1109/TPS.2025.3583419
- FAIR-MAST, Jackson et al. 2024, SoftwareX 27, 101869: doi:10.1016/j.softx.2024.101869
- HDB5 (DB5.2.3), Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: doi:10.1088/1741-4326/abdb91
- PR08 (ITPA profile database), Roach et al. 2008, Nucl. Fusion 48, 125001: doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025), Zenodo: doi:10.5281/zenodo.14996664
- TCV L-H, Labit et al., Plasma Phys. Control. Fusion (2025): doi:10.1088/1361-6587/adc8ce
