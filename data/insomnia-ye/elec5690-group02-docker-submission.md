# insomnia-ye/ELEC5690-Group02-Docker-Submission

## Resumen

ELEC5690-Group02-Docker-Submission es un artefacto publicado en Hugging Face por el usuario insomnia-ye que contiene una solucion Docker offline para la Task 1 del reto TriALS (segmentacion de lesiones en TC venoso). No es un modelo de lenguaje: el repositorio empaqueta un ensamble de tres modelos de segmentacion 3D entrenados desde cero sobre 80 exploraciones CT publicas, junto con el codigo de inferencia y las reglas de postprocesado.

El pipeline combina un ensamble especialista de 15 pliegues (pesos 0.35 / 0.45 / 0.20), una puerta fisica de tejido blando basada en unidades Hounsfield (rango [-150, 350] HU con atenuacion 0.05x de valores atipicos) y un postprocesado 3D de histeresis con umbrales tau_seed=0.70, tau_grow=0.15, volumen minimo 60 mm^3, cierre morfologico de 1 iteracion y densidad de 0.003. Todo el entrenamiento es "from scratch", sin pesos preentrenados ni datos externos.

Su relevancia radica en que documenta metricas oficiales de validacion cruzada anidada de 5 pliegues sobre 80 casos (Mean6 = 0.6571, Dice por caso = 0.6255, LesionDice = 0.8180), lo que permite reproducir y comparar el resultado frente a una linea base (B1 raw, Mean6 = 0.4919). El repositorio ocupa 28.1 GB y se distribuye como imagen Docker `finalproj-group02:latest` para linux/amd64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de 3 modelos de segmentacion 3D (M5L_mw_500, M5L_raw_500, M3_mw_250); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor Docker `finalproj-group02:latest` (linux/amd64); formato interno de pesos no disponible |

## Arquitectura y entrenamiento

El sistema es un ensamble de tres modelos especialistas ponderados: `M5L_mw_500` con peso 0.35, `M5L_raw_500` con peso 0.45 y `M3_mw_250` con peso 0.20. Cada componente se entrena con un esquema de 15 pliegues (15-fold), lo que da lugar a un ensamble de 15-fold specialist ensemble. La nomenclatura sugiere variantes con y sin normalizacion de intensidad ("mw" frente a "raw") y distintos tamanos o resoluciones (500 frente a 250), aunque los detalles arquitectonicos concretos no estan disponibles en la informacion proporcionada.

El entrenamiento es 100% from-scratch sobre las 80 exploraciones CT de fase venosa publicas del reto TriALS, sin datos externos ni pesos preentrenados. Sobre la salida del ensamble se aplica una puerta fisica de tejido blando en unidades Hounsfield ([-150, 350] HU) con atenuacion 0.05x para valores atipicos, seguida de un postprocesado 3D de histeresis con umbrales tau_seed=0.70 y tau_grow=0.15, volumen minimo de 60 mm^3, una iteracion de cierre morfologico y densidad rho=0.003. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo de lenguaje.

## Capacidades

- Segmentacion 3D de lesiones en exploraciones CT de fase venosa (Task 1 del reto TriALS).
- Inferencia completamente offline mediante contenedor Docker (linux/amd64), sin dependencias de red.
- Entrenamiento from-scratch sin pesos preentrenados ni datos externos.
- Postprocesado fisico integrado: filtrado por rango HU de tejido blando y atenuacion de valores atipicos.
- Postprocesado morfologico 3D con histeresis y filtrado por volumen minimo.
- Evaluacion reproducible con `evaluate.py` y validacion cruzada anidada de 5 pliegues.
- No dispone de capacidades de generacion de texto, codigo, vision 2D general, tool calling ni agentes.

## Casos de uso

- Segmentacion automatica de lesiones en TC venoso en entornos clinicos aislados: el contenedor Docker permite ejecutar la inferencia sin conexion a internet, algo necesario en hospitales con politicas de red restrictivas.
- Reproduccion de resultados de investigacion: el repositorio incluye la imagen, la suma SHA-256 y las metricas oficiales, lo que facilita verificar el Mean6 = 0.6571 frente a la linea base B1 raw (0.4919).
- Evaluacion comparativa de metodos de segmentacion: los umbrales de histeresis, la puerta HU y los pesos del ensamble son parametros explicitos que permiten estudiar su contribucion individual.
- Prototipado de pipelines de analisis de imagen medica 3D: el artefacto sirve como punto de partida para equipos que necesiten un baseline entrenado desde cero sobre datos publicos.
- Docencia y formacion en vision medica: el enfoque 100% from-scratch y la validacion cruzada anidada de 5 pliegues son un ejemplo reproducible de metodologia rigurosa.
- Integracion en sistemas de apoyo al diagnostico: la salida de segmentacion con filtrado por volumen minimo (60 mm^3) reduce falsos positivos de pequeno tamano antes de pasar a revision clinica.

## Benchmarks y rendimiento

Metricas oficiales de validacion cruzada anidada de 5 pliegues sobre 80 casos (`evaluate.py`):

| Metrica | Valor |
|---|---|
| Mean6 | 0.6571 |
| Delta vs Champ3 (0.6546) | +0.25% |
| Delta vs B1 raw (0.4919) | +16.52% |
| Dice por caso | 0.6255 |
| LesionDice | 0.8180 |
| Precision @ 0.5 | 0.6250 |
| Precision > 0 | 0.8088 |
| Recall @ 0.5 | 0.4645 |
| Recall > 0 | 0.6011 |
| Empty | 5/6 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 28.1 GB, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: contenedor Docker `finalproj-group02:latest` para linux/amd64; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentacion 3D).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Mean6 | Licencia | Disponibilidad |
|---|---|---|---|---|
| ELEC5690-Group02-Docker-Submission | Ensamble 3D from-scratch | 0.6571 | MIT | Hugging Face (Docker) |
| Champ3 | Referencia del reto TriALS | 0.6546 | no disponible | no disponible |
| B1 raw | Linea base del reto TriALS | 0.4919 | no disponible | no disponible |

Los dos unicos terminos de comparacion disponibles son las referencias citadas en la propia model card (Champ3 y B1 raw). No se dispone de informacion sobre otros modelos comparables de segmentacion de lesiones en TC venoso.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre 80 exploraciones CT publicas; su generalizacion a otros escenarios, equipos o protocolos de adquisicion no esta validada.
- El Recall @ 0.5 es de 0.4645, lo que indica que aproximadamente la mitad de las lesiones no se recuperan con ese umbral; el Recall > 0 sube a 0.6011.
- El valor Empty = 5/6 sugiere que en 5 de 6 casos vacios el modelo produce una prediccion vacia correcta, pero no se detalla el comportamiento en el caso restante.
- El artefacto se distribuye como imagen Docker para linux/amd64, lo que limita su ejecucion en arquitecturas ARM sin emulacion.
- El tamano del repositorio (28.1 GB) exige espacio de almacenamiento y ancho de banda considerables.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje; las limitaciones relevantes son de dominio clinico y de generalizacion.
- La licencia MIT permite uso comercial, pero el uso clinico real requeriria validacion regulatoria adicional que no se menciona en la model card.
- No se proporcionan detalles sobre la arquitectura interna de los tres modelos del ensamble ni sobre el consumo de recursos en inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/insomnia-ye/ELEC5690-Group02-Docker-Submission
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
