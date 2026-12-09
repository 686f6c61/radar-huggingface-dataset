# fusion-world-model/gru-dw_10m_c-shots

## Resumen

`gru-dw_10m_c-shots` es un modelo del mundo (world model) para plasmas de tokamak, publicado por el usuario fusion-world-model en Hugging Face. Se trata de una red neuronal recurrente de tipo GRU con un presupuesto de 10 millones de parametros, entrenada para predecir la evolucion temporal de plasmas en reactores de fusion. El modelo forma parte de un estudio mas amplio sobre modelado de dinamica de plasmas y esta disenado como piloto de una arquitectura recurrente ganadora dentro de una busqueda de configuraciones.

El checkpoint publicado corresponde a la configuracion de indice 21 de las 25 que entreno la busqueda del autor, seleccionada por la regla de seleccion interna del estudio (los scores estan en `selection.json`). La receta de entrenamiento es la denominada "(c) shots only", es decir, entrenamiento exclusivamente con datos de disparos (shots) del tokamak, sin otras fuentes auxiliares.

El modelo es relevante para la comunidad de fusion por energia porque demuestra un enfoque ligero (10M de parametros) para modelar series temporales de plasmas, un problema donde los modelos de mundo pueden acelerar la experimentacion y el control en reactores como MAST, JET, Alcator C-Mod o TCV. La licencia CC BY-SA 4.0 es heredada de los datos FAIR-MAST sobre los que se entreno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4.000 pasos) |
| Parametros totales | 10M (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de dos capas con dropout de 0.1 y un warmup de 4.000 pasos durante el entrenamiento. El modelo opera sobre series temporales de senales de plasma de tokamak, no sobre texto, y se enmarca en la categoria de world models: aprende la dinamica del sistema fisico para predecir su evolucion. El presupuesto de parametros es de 10 millones, lo que lo situa en la gama muy ligera.

El entrenamiento utilizo la receta "(c) shots only", es decir, exclusivamente datos de disparos de tokamak. Las fuentes de datos citadas por el autor incluyen FAIR-MAST (UKAEA), la base de datos internacional HDB5 (DB5.2.3), PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod y la base de datos de transicion L-H de TCV. No se especifica en la informacion disponible el numero total de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (lo cual es esperable que no, al no ser un modelo de lenguaje). El checkpoint `final.pt` corresponde a la configuracion de indice 21, seleccionada por la regla interna de la busqueda entre 25 configuraciones; los checkpoints `seed_1.pt` y `seed_2.pt` son la misma configuracion reentrenada con otras semillas.

## Capacidades

- Prediccion de la evolucion temporal de plasmas de tokamak a partir de datos de disparos.
- Modelado de dinamica de series temporales fisicas en el dominio de la fusion por confinamiento magnetico.
- Aprendizaje de la dinamica subyacente del sistema (world model) para simular o anticipar estados del plasma.
- Entrenamiento reproducible: se publican semillas alternativas (`seed_1.pt`, `seed_2.pt`) para evaluar varianza.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de la evolucion de un disparo de tokamak: dado un historial de senales de plasma, el modelo predice los estados siguientes, util para anticipar transiciones o disruptions en reactores experimentales.
- Control predictivo en tiempo real: al ser un modelo de 10M de parametros, puede ejecutarse con baja latencia en bucles de control de plasma donde modelos mayores no caben en el presupuesto computacional.
- Aumento de datos para experimentacion: las predicciones del world model pueden generar trayectorias sinteticas de plasma para preentrenar o validar otros modelos de control.
- Estudio de transiciones L-H: entrenado con la base de datos de TCV, puede emplearse para analizar la transicion entre modos de confinamiento bajo distintas condiciones de operacion.
- Analisis de limites de densidad: con datos de Alcator C-Mod, el modelo puede explorar regimenes cercanos al limite de densidad y su comportamiento dinamico.
- Benchmark de arquitecturas recurrentes en fusion: sirve como linea base ligera (10M) para comparar con transformers u otras arquitecturas en tareas de prediccion de series temporales de plasma.
- Reproducibilidad de estudios: los checkpoints con semillas alternativas permiten replicar experimentos y medir la robustez del modelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 10M de parametros en precision completa ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar inferencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales e incluso en CPU.
- Opciones de despliegue: al ser un checkpoint PyTorch (`.pt`) guardado por el codigo de entrenamiento, requiere cargarse con PyTorch; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world models de plasmas de tokamak con presupuesto de 10M de parametros).

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo aplicable a series temporales de plasmas de tokamak; no es un modelo de lenguaje ni de proposito general.
- Sesgos potenciales derivados de los datos de entrenamiento: las bases de datos citadas (FAIR-MAST, HDB5, PR08, Alcator C-Mod, TCV) cubren un conjunto limitado de tokamaks y regimenes operativos, lo que puede limitar la generalizacion a otras maquinas o condiciones.
- Riesgo de extrapolacion incorrecta fuera del regimen de entrenamiento (p. ej., predicciones en regimenes de plasma no representados en los datos).
- La licencia CC BY-SA 4.0 impone obligaciones de atribucion y compartir-igual: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- El nombre del repositorio reutiliza un identificador que hasta el 17 de noviembre de 2026 pertenecia a otro checkpoint (el GRU de diseno inicial, ya retirado); conviene verificar la revision concreta (tag `paper`, commit `39f99a26630f666d1dfb66672354025a00588e17`) para reproducir el paper.
- No se documentan en la informacion disponible el contexto maximo, la composicion exacta del dataset ni metricas de evaluacion, lo que dificulta una validacion independiente.
- El checkpoint esta guardado como archivo PyTorch serializado; debe cargarse con precaucion por los riesgos habituales de deserializacion de archivos `.pt` de origen no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_10m_c-shots
- Revision del paper (tag `paper`, commit `39f99a26630f666d1dfb66672354025a00588e17`): https://huggingface.co/fusion-world-model/gru-dw_10m_c-shots/tree/paper
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: doi:10.1109/TPS.2025.3583419
- FAIR-MAST (UKAEA), Jackson et al. 2024, SoftwareX 27, 101869: doi:10.1016/j.softx.2024.101869
- HDB5, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: doi:10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025), Zenodo: doi:10.5281/zenodo.14996664
- TCV, Labit et al., Plasma Phys. Control. Fusion (2025): doi:10.1088/1361-6587/adc8ce
