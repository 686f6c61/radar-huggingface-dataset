# mark000071/transformer-ship-traj-pred

## Resumen

EnvShip-DR es un modelo de prediccion de trayectorias de buques a 10 minutos desarrollado por el autor independiente mark000071. Se distribuye como un conjunto de checkpoints de PyTorch para el codigo publicado en el repositorio de GitHub del autor, y resuelve un problema concreto de dominio maritimo: predecir el movimiento futuro de un buque a partir de su historial de posiciones AIS y del entorno fisico (mapa de tierra y agua codificado como campo de distancia con signo, SDF). No es un modelo de lenguaje generalista, sino un transformer especializado en series temporales geoespaciales.

La version principal, EnvShip-DR, emplea un transformer con codificacion espacial del entorno (variante `env_spatial`), entrenado durante 90 epocas sobre cuatro regiones maritimas distintas: DMA, Piraeus, Norway y NOAA. Sobre esta base se construye EnvShip-PhysFuse, una fusion fisica-datos que combina el transformer con un decodificador cinematico (modelo de bicicleta simplificado o unicycle con aceleracion y tasa de giro acotadas) mediante una compuerta de 1.6 mil parametros, mas una proyeccion SDF en tiempo de test. La extension EnvShip-PhysFuse-MM anade salidas multimodales (K modos ordenados) con cabezas ligeras de 158 mil parametros sobre los backbones congelados.

El interes actual del modelo radica en que demuestra que una fusion explicita de fisica e informacion del entorno mejora de forma medible y estadisticamente significativa (Wilcoxon p < 1e-230) a un ensemble de dos modelos con el mismo coste computacional, y que la prediccion multimodal se puede obtener sin reentrenar el backbone. El repositorio ocupa 15.1 GB e incluye pesos, estudios de ablacion, errores por muestra y el manuscrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificacion espacial del entorno (SDF) y decodificador cinematico (unicycle); fusion por compuerta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion de 10 minutos, 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`), incluidas cabezas `heads.pt` y compuertas `gate.pt` / `scorer.pt` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder aplicado a secuencias de estados de buques, con un decodificador que produce 30 pasos de error por muestra (horizonte de 10 minutos). La variante `env_spatial` incorpora el entorno como campo de distancia con signo, lo que permite al modelo razonar sobre la proximidad a tierra y a canales. Sobre esta base, EnvShip-PhysFuse anade un decodificador cinematico que integra controles acotados de aceleracion y tasa de giro mediante un modelo unicycle, y una compuerta de 1.6 mil parametros que pondera las senales fisicas frente a las puramente aprendidas. En tiempo de test se aplica una proyeccion SDF que corrige predicciones que caen sobre tierra.

El entrenamiento se realizo durante 90 epocas (con una variante de 30 epocas para ablaciones) y tres semillas (42, 1 y 2) por region. Los datos proceden del dataset `mark000071/envship_v2_datasets` (Track A). El estudio de ablacion en DMA compara seis variantes (vanilla, env_pool, env_spatial, social, social_env_pool, social_env_spatial), siendo `env_spatial` la mejor con 90.41 m de ADE a 30 epocas frente a 97.99 m de la variante vanilla. La extension multimodal congela los backbones y entrena solo cabezas ligeras (158 mil parametros) y un scorer de fusion de 5.4 mil parametros ajustado en validacion. No se documenta el numero de tokens ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Prediccion de trayectorias de buques a 10 minutos (30 pasos) a partir de historial AIS y mapas de entorno.
- Prediccion multimodal: K modos ordenados (K=6 y K=10) con puntuaciones de logit y mejor ADE por muestra.
- Fusion fisica-datos: integracion de un modelo cinematico unicycle con el transformer mediante compuerta aprendida.
- Proyeccion SDF en test para descartar predicciones sobre tierra.
- Evaluacion por region: el modelo se distribuye con checkpoints especificos para DMA, Piraeus, Norway y NOAA.
- No soporta tool calling, function calling, agentes ni capacidades linguisticas o multimodales de vision/audio.
- No se documentan capacidades multilingues (no aplica al dominio).

## Casos de uso

- Prediccion de trafico maritimo en tiempo real: el modelo estima la posicion de cada buque a 10 minutos con ADE de 78.74 m en DMA (3 semillas, con proyeccion), adecuado para sistemas de monitorizacion costera que necesitan anticipar colisiones o desviaciones de ruta.
- Planificacion de rutas y alertas de colision: la salida multimodal (K=6 modos) permite generar un abanico de trayectorias probables y calcular probabilidad de conflicto con otros buques, con minADE@6 de 48.5 m en DMA.
- Gestion portuaria: en Piraeus, el modelo alcanza ADE de 139.82 m (3 semillas, con proyeccion), util para predecir la llegada de buques a atraque y optimizar la asignacion de muelles.
- Analisis de cumplimiento y deteccion de comportamiento anomalo: comparar la trayectoria observada con la prediccion fisicamente plausible permite identificar maniobras inusuales o riesgosas en zonas como Norway (ADE 106.61 m).
- Investigacion en series temporales geoespaciales: el repositorio incluye errores por muestra (`errors.npz`), estudios de ablacion y scripts de reproduccion, lo que facilita la comparacion de metodos de prediccion de trayectorias con tests pareados.
- Monitorizacion ambiental y respuesta a vertidos: la prediccion a 10 minutos con contexto de entorno (SDF) ayuda a estimar la dispersion de un vertido a partir de las trayectorias de los buques implicados.
- Integracion en pipelines de investigacion reproducible: los scripts `reproduce_physfuse.sh` y `reproduce_mm.sh` permiten reevaluar las 12 fusiones y los 24 read-outs multimodales con las compuertas guardadas.

## Benchmarks y rendimiento

Resultados de ADE en test (metros, menores es mejor). Para EnvShip-DR se indican las tres semillas; para PhysFuse y PhysFuse-MM, la media de 3 semillas.

| Region | EnvShip-DR (s42 / s1 / s2) | PhysFuse (con proyeccion) | PhysFuse-MM minADE@6 | CV anchor fan minADE@6 |
|---|---:|---:|---:|---:|
| DMA | 84.38 / 85.05 / 85.65 | 78.74 | 48.5 | 55.7 |
| Piraeus | 155.94 / 157.31 / 151.19 | 139.82 | 89.2 | 122.8 |
| Norway | 123.57 / 119.28 / 112.20 | 106.61 | 71.7 | 81.8 |
| NOAA | 105.38 / 110.51 / 108.33 | 97.12 | 61.1 | 68.3 |

Otras referencias del estudio:

| Modelo / variante | DMA | Piraeus | Norway | NOAA |
|---|---:|---:|---:|---:|
| EnvShip-DR, 30 epocas (s42) | 94.34 | 218.52 | 174.07 | 167.07 |
| LSTM + env-pool (3 semillas) | no disponible | 146.43 / 151.86 / 149.99 | 123.64 / 126.76 / 137.61 | 105.65 / 107.20 / 103.43 |
| Decodificador cinematico unicycle (3 semillas) | 92.55 | 164.00 | 108.19 | 105.85 |
| Control equal-compute (2 x EnvShip-DR + compuerta) | 83.35 | 150.84 | 113.80 | 103.76 |

La fusion fisica reduce el ADE entre 6.2 y 15.0 m en las cuatro regiones (Wilcoxon p < 1e-230) y supera al ensemble de dos modelos con el mismo coste en 4.5-10.0 m. En Norway y NOAA, el read-out cinematico aislado es ligeramente mejor que la fusion a k=6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio completo ocupa 15.1 GB, pero incluye pesos, estudios y manuscrito; el tamano de un checkpoint individual no se detalla.
- GPU recomendadas: no disponible. Al tratarse de un transformer de series temporales con horizonte corto (30 pasos) y cabezas ligeras (158 mil parametros en la version multimodal), es probable que quepa en GPU de consumo, pero no se confirma en la documentacion.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: el codigo se distribuye como scripts de PyTorch (`download_weights.py`, `exp/reproduce_physfuse.sh`, `exp/reproduce_mm.sh`, `exp.mm_assemble`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos publicos de prediccion de trayectorias maritimas en la informacion proporcionada. Las unicas referencias internas del estudio son:

| Alternativa | Tipo | ADE DMA | ADE Piraeus | ADE Norway | ADE NOAA | Licencia |
|---|---|---:|---:|---:|---:|---|
| EnvShip-PhysFuse | Fusion fisica-datos | 78.74 | 139.82 | 106.61 | 97.12 | MIT |
| EnvShip-DR | Transformer + SDF | 84.38-85.65 | 151.19-157.31 | 112.20-123.57 | 105.38-110.51 | MIT |
| LSTM + env-pool | Baseline recurrente | no disponible | 146.43-151.86 | 123.64-137.61 | 103.43-107.20 | MIT |
| CV anchor fan | Baseline sin entrenamiento | 55.7 (minADE@6) | 122.8 (minADE@6) | 81.8 (minADE@6) | 68.3 (minADE@6) | MIT |

## Limitaciones y advertencias

- Modelo de dominio especifico: no es un modelo de lenguaje ni un modelo generalista; solo predice trayectorias de buques y no acepta instrucciones en lenguaje natural.
- Cobertura geografica limitada: los checkpoints estan entrenados para cuatro regiones (DMA, Piraeus, Norway, NOAA); su rendimiento fuera de estas areas no esta documentado.
- Dependencia de datos AIS y de mapas SDF: la calidad de la prediccion depende de la disponibilidad y precision del historial AIS y de las mascaras de tierra y agua.
- Riesgo de error en zonas costeras y canales estrechos: el ADE en Piraeus (139.82 m con PhysFuse) es notablemente superior al de DMA (78.74 m), lo que refleja la dificultad de entornos congestionados.
- Discrepancias documentadas: el autor reconoce discrepancias entre los resultados registrados y los obtenidos sobre los rasters publicos de DMA (84.38 vs 84.31), detalladas en el README de GitHub.
- Resultados multimodales con matices: en Norway y NOAA el read-out cinematico aislado supera a la fusion a k=6, por lo que la ganancia multimodal no es uniforme.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye como material de investigacion.
- Sin datos de sesgo, alucinacion o robustez fuera de las regiones evaluadas; no se han publicado analisis de robustez ante datos AIS ruidosos o incompletos.
- El repositorio no incluye informacion sobre cuantizacion ni sobre despliegue en produccion, lo que limita su uso directo en sistemas de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mark000071/transformer-ship-traj-pred
- Dataset: https://huggingface.co/datasets/mark000071/envship_v2_datasets
- Repositorio de codigo: https://github.com/mark000071/transfomer-ship-traj-pred
- Manuscrito v4 (PDF y LaTeX): `paper/v4/` en el repositorio de GitHub
- Estudio de tokenizacion fisica: `docs/PHYSICS_TOKENIZATION_STUDY.md` en el repositorio
- Estudio multimodal: `multimodal_study/MULTIMODAL_STUDY.md` y `multimodal_study/multimodal_tables.md` en el repositorio
