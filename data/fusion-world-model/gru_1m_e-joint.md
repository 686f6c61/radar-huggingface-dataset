# fusion-world-model/gru_1m_e-joint

## Resumen

`gru_1m_e-joint` es un modelo neuronal de tipo world model entrenado para predecir la evolución temporal de plasmas de tokamak. Lo publica el autor `fusion-world-model` en Hugging Face y forma parte de un trabajo de investigacion sobre modelos de mundo aplicados a fusion nuclear. No es un modelo de lenguaje: es un modelo de series temporales con arquitectura GRU de dos capas, dropout 0,1 y un presupuesto de parametros de 1 millon, entrenado con la receta denominada "joint training" (receta e).

El checkpoint publicado como `final.pt` corresponde a la configuracion de indice 22 entre las 30 que entreno la busqueda del autor, seleccionada por la regla de seleccion interna (cuyas puntuaciones se guardan en `selection.json`). El repositorio incluye ademas dos replicas con semillas de entrenamiento distintas (`seed_1.pt`, `seed_2.pt`) y el checkpoint exacto usado en el paper, accesible mediante la etiqueta `paper` (commit `0c3d46bdbe0888d6c48ca3428e1cc52fb3e2ef60`).

Su relevancia es acotada y muy especifica: sirve como pieza reproducible de un estudio sobre world models de plasmas, con pesos en formato PyTorch y licencia CC BY-SA 4.0 heredada de los datos FAIR-MAST. No esta pensado para inferencia general ni para tareas de lenguaje, y su tamano de repositorio es practicamente nulo (0,0 GB reportados), coherente con un modelo de 1M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0,1, warmup de 4.000 pasos) |
| Parametros totales | 1M (presupuesto declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de dos capas con dropout de 0,1 y un calentamiento (warmup) de 4.000 pasos, disenada como piloto ganador de la fase de diseno del estudio. El presupuesto de parametros es de 1 millon, lo que la situa en la categoria de modelos ligeros para series temporales. El entrenamiento sigue la receta (e), denominada "joint training", cuyos detalles completos no se recogen en la model card mas alla de la configuracion guardada en `config.json`.

Los datos de entrenamiento provienen de bases de datos publicas de fisica de plasmas de tokamak, entre ellas FAIR-MAST (UKAEA), HDB5/DB5.2.3, PR08, la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (SPP-001), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos QLKNN10D y QLKNN11D, y descripciones de maquinas de ITER, MAST Upgrade, SPARC y STEP. No se indica el numero de tokens ni la composicion exacta del dataset. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Prediccion de la evolucion temporal de variables de plasma en tokamaks (modelo de mundo sobre series temporales).
- Entrenamiento conjunto sobre multiples fuentes de datos de confinamiento y perfiles (receta joint training).
- Reproducibilidad mediante multiples semillas (`seed_1.pt`, `seed_2.pt`) para evaluar varianza de entrenamiento.
- Checkpoint de referencia del paper accesible por etiqueta `paper`.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje natural).
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Investigacion en fusion por confinamiento magnetico: el modelo permite simular la trayectoria temporal de un plasma a partir de condiciones iniciales, util para estudiar escenarios sin lanzar simulaciones fisicas completas.
- Reproducibilidad de resultados academicos: cargar la revision `paper` permite replicar exactamente las cifras del articulo asociado.
- Analisis de sensibilidad a la semilla: comparar `final.pt` con `seed_1.pt` y `seed_2.pt` cuantifica la variabilidad del entrenamiento y la robustez del checkpoint elegido.
- Estudio de metodos de seleccion de hiperparametros: `selection.json` documenta las puntuaciones de las 30 configuraciones, lo que permite analizar la regla de seleccion aplicada.
- Prototipado de control predictivo de tokamaks: al ser un modelo de 1M de parametros, puede integrarse en bucles de simulacion donde la latencia de un solver fisico seria prohibitiva.
- Docencia y divulgacion: sirve como ejemplo minimo y reproducible de world model aplicado a un dominio cientifico concreto, con pesos publicos y licencia abierta.
- Benchmarking de modelos de series temporales en dominios cientificos: util como baseline ligero frente a arquitecturas mayores en tareas de prediccion de plasmas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia `selection.json` como registro de las puntuaciones de seleccion internas, sin cifras de MMLU, HumanEval, GSM8K ni metricas equivalentes, que ademas no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 1M de parametros; en la practica cualquier GPU consumer puede alojarlo.
- GPU recomendadas: no se requieren GPU dedicadas; una GTX 1650, RTX 3050 o incluso CPU son suficientes.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pt` guardados por el codigo de entrenamiento); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gru_1m_e-joint` | 1M | no disponible | World model de plasmas de tokamak | CC BY-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, codigo ni lenguaje natural.
- Dominio muy restringido a fisica de plasmas de tokamak; fuera de ese ambito su utilidad es nula.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de predicciones fisicamente implausibles fuera del regimen de entrenamiento.
- Sesgos potenciales derivados de la composicion de las bases de datos de entrenamiento (predominio de ciertas maquinas y regimenes).
- La licencia CC BY-SA 4.0 obliga a atribuir y a compartir bajo la misma licencia cualquier obra derivada, lo que puede limitar su uso en productos propietarios.
- Requiere cumplir las atribuciones especificas de cada fuente de datos (FAIR-MAST, HDB5, PR08, SPARC, entre otras), algunas con condiciones de citacion obligatoria.
- El nombre del repositorio cambio de significado el 17 de noviembre de 2026: hasta esa fecha correspondia a un GRU de diseno inicial ya eliminado, lo que puede causar confusion en referencias antiguas.
- No se documentan limites de contexto, regimenes de cuantizacion ni metricas de rendimiento, lo que dificulta su evaluacion objetiva.
- El repo reporta 0,0 GB y 29 descargas, senal de un artefacto de investigacion mas que de un modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_1m_e-joint
- Checkpoint del paper (tag `paper`, commit `0c3d46bdbe0888d6c48ca3428e1cc52fb3e2ef60`): https://huggingface.co/fusion-world-model/gru_1m_e-joint/tree/paper
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: doi:10.1109/TPS.2025.3583419
- FAIR-MAST, Jackson et al. 2024, SoftwareX 27, 101869: doi:10.1016/j.softx.2024.101869
- HDB5/DB5.2.3, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: doi:10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025): doi:10.5281/zenodo.14996664
- OpenSTEP (SPP-001): doi:10.14468/07jt-s540
- SPARC, Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: doi:10.5281/zenodo.3497066
- QLKNN11D: doi:10.5281/zenodo.8017522
