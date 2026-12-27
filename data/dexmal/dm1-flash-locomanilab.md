# Dexmal/DM1-Flash-LocoManiLab

## Resumen

DM1-Flash-LocoManiLab es un modelo de vision-language-action (VLA) desarrollado por Dexmal, obtenido mediante fine-tuning de DM1-Flash sobre los conjuntos de entrenamiento del benchmark LocoManiLab. El modelo predice comandos de locomoción y manipulación de cuerpo completo para el robot humanoide Unitree G1 en entornos simulados, abordando el problema de controlar de forma conjunta desplazamiento y manipulación con un único modelo de extremo a extremo.

El repositorio incluye dos checkpoints diferenciados, `atomic/` y `compositional/`, entrenados por separado sobre sus respectivas particiones del dataset. Destaca por ser uno de los pocos modelos VLA públicos orientados explícitamente a loco-manipulación sobre Unitree G1, con métricas de éxito publicadas sobre 234 tareas y experimentos de aleatorización de dominio.

El repositorio ocupa 43,3 GB y se distribuye en formato safetensors bajo licencia Apache 2.0, con etiquetas que lo vinculan a la familia OpenDM. El modelo está orientado exclusivamente a inglés y su pipeline declarado es `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) para control robótico; arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

DM1-Flash-LocoManiLab es un fine-tuning del modelo base Dexmal/DM1-Flash, que pertenece a la categoría de modelos vision-language-action: recibe observaciones visuales y lingüísticas y emite comandos de control para el robot. La model card no detalla el backbone concreto, el número de parámetros ni la composición del dataset de preentrenamiento de DM1-Flash.

El entrenamiento se realizó en dos ramas separadas: un checkpoint atómico entrenado sobre las particiones de tareas atómicas de LocoManiLab y un checkpoint composicional entrenado sobre las particiones de tareas composicionales. LocoManiLab evalúa sobre 234 tareas, y la model card reporta resultados tanto de generalización de política (tarea vista, tarea no vista y escena no vista) como de aleatorización de dominio con 3.000 ensayos por tipo de tarea. No se indica si hubo RLHF, DPO ni otras fases de alineación.

## Capacidades

- Predicción de comandos de locomoción y manipulación de cuerpo completo para el robot Unitree G1 en simulación.
- Control guiado por lenguaje: las tareas se especifican mediante instrucciones en inglés.
- Dos variantes de política: atómica (tareas simples) y composicional (secuencias de habilidades).
- Generalización a tareas y escenas no vistas, con rendimiento medido y publicado.
- Robustez frente a aleatorización de dominio (condiciones de baja, media y alta).
- Soporte de tool calling, agentes, visión general, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de políticas de loco-manipulación en simulación: usar el checkpoint `atomic/` como referencia para medir el rendimiento de políticas propias sobre las 234 tareas de LocoManiLab, aprovechando sus tasas de éxito publicadas como línea base.
- Investigación en generalización de políticas: emplear el checkpoint `compositional/` para estudiar la transferencia a tareas y escenas no vistas, donde obtiene un 25,32% y un 32,00% respectivamente frente al 18,91% y 1,67% del atómico.
- Entrenamiento de políticas robustas: utilizar los resultados de aleatorización de dominio (80,57% combinado) para diseñar currículos de dominio y comparar la degradación entre niveles bajo, medio y alto.
- Desarrollo de controladores para humanoides Unitree G1: integrar el modelo como política de referencia en pipelines de simulación antes de transferir comportamientos a hardware real.
- Benchmarking de modelos VLA: comparar arquitecturas propias contra DM1-Flash-LocoManiLab en el leaderboard de LocoManiLab con las mismas particiones y métricas.
- Generación de datos sintéticos de demostración: ejecutar las políticas en el simulador para recopilar trayectorias etiquetadas por instrucción que sirvan de datos auxiliares para otros modelos de control.
- Estudio de compensaciones atómico frente a composicional: el atómico rinde mejor en tareas vistas (94,30% frente a 81,10%) mientras el composicional generaliza mejor a escenas nuevas (32,00% frente a 1,67%), lo que permite analizar qué estrategia de entrenamiento conviene según el objetivo.

## Benchmarks y rendimiento

Generalización de política (peso igual para 234 tareas):

| Checkpoint | Tarea vista | Tarea no vista | Escena no vista | Global |
|---|---:|---:|---:|---:|
| `atomic/` | 94,30% | 18,91% | 1,67% | 54,85% |
| `compositional/` | 81,10% | 25,32% | 32,00% | 46,70% |
| Combinado | 87,70% | 22,93% | 15,45% | 50,26% |

Aleatorización de dominio en tareas vistas (3.000 ensayos por tipo de tarea):

| Checkpoint | Bajo | Medio | Alto | Global |
|---|---:|---:|---:|---:|
| `atomic/` | 94,40% | 92,90% | 85,10% | 90,80% |
| `compositional/` | 79,50% | 74,10% | 57,40% | 70,33% |
| Combinado | 86,95% | 83,50% | 71,25% | 80,57% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 43,3 GB en safetensors, lo que da una cota inferior aproximada para cargar los pesos completos en fp16/bf16, pero no se especifica el tamaño de cada checkpoint ni el formato de despliegue previsto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el pipeline declarado es `robotics` y el modelo está pensado para integrarse en el simulador LocoManiLab.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexmal/DM1-Flash-LocoManiLab | No disponible | No disponible | 50,26% global en LocoManiLab (234 tareas) | Apache 2.0 | Hugging Face |
| Dexmal/DM1-Flash | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otros VLA para loco-manipulación | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado en simulación sobre Unitree G1; no hay evidencia de transferencia a hardware real.
- El rendimiento cae drásticamente en escenas no vistas (15,45% combinado) y en tareas no vistas (22,93% combinado).
- El checkpoint atómico prácticamente no generaliza a escenas nuevas (1,67%); el composicional pierde rendimiento en tareas vistas (81,10% frente a 94,30%).
- Bajo aleatorización de dominio alta, el rendimiento combinado baja al 71,25%, y el composicional al 57,40%.
- Solo admite instrucciones en inglés.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de contexto; en un modelo de control robótico, un fallo de política se traduce en comandos motores incorrectos.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales específicas del benchmark o del simulador.
- Repositorio de 43,3 GB; los requisitos de memoria y despliegue no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Dexmal/DM1-Flash-LocoManiLab
- Modelo base: https://huggingface.co/Dexmal/DM1-Flash
- Leaderboard LocoManiLab: https://locomanilab.github.io/leaderboard.html
- Repositorio LocoManiLab: https://github.com/Gamma-Robot/LocoManiLab
