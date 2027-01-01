# jungtervtb/ucnrl-u44

## Resumen

UCNRL u44 es un checkpoint de politica de aprendizaje por refuerzo e imitacion desarrollado por el usuario de Hugging Face jungtervtb, disenado para jugar a *Ultimate Custom Night* (UCN) con los 50 personajes activos y a cualquier nivel de IA entre 1 y 77 (por encima de 20 en el mod *UCN Unlocked*). Forma parte del proyecto UCNRL, disponible en GitHub, y se publico el 1 de enero de 2027 como el checkpoint mas reciente del proyecto.

El modelo no es un LLM ni un modelo de lenguaje: es una red neuronal pequena (3,2 millones de parametros en la politica, mas 3,3 millones en el critico) con arquitectura MLP y GRU de 512 unidades que toma 256 caracteristicas numericas del estado observable del juego y emite decisiones a 60 Hz. Se entreno por imitacion de un jugador scriptado dentro de un simulador masivo (4.096 partidas simultaneas) que modela retardos visuales, auditivos y de entrada similares a los del juego real.

Su relevancia es acotada pero concreta: demuestra que una red compacta de 3,2 M de parametros puede alcanzar tasas de victoria del 54 % al 96 % en un entorno de juego con 50 agentes simultaneos y niveles de dificultad variables, y que transfiere parcialmente al juego real (9 de 15 partidas ganadas). Es un caso de estudio util para quienes trabajan en imitation learning, entornos de simulacion a gran escala y agentes con observaciones parciales y ruidosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP con GRU de 512 unidades y salidas separadas por accion (puertas, conductos, ventilador, herramientas, mascara, linterna, oficina y monitor) |
| Parametros totales | 3,2 millones en la politica (critico adicional de 3,3 millones, no necesario para jugar) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; memoria recurrente via GRU de 512 unidades) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | PyTorch (`u44.pt`, cargable con `torch.load(..., weights_only=True)`); incluye `policy`, `cfg` y `optimizer` |

## Arquitectura y entrenamiento

La politica es una red MLP con una capa recurrente GRU de 512 unidades y 3,2 millones de pesos, con cabezas de salida independientes para cada grupo de acciones del juego y un pequeno ajuste por nivel de IA. Recibe 256 numeros de entrada: 148 corresponden a lo que un jugador puede ver, oir o conocer sobre sus propios interruptores, y 108 se calculan a partir de ellos (modulo `ucnrl/sim/public_memory.py`, version 14). El modelo no procesa imagenes directamente: para jugar al juego real depende de redes de vision externas, entrenables a partir del dataset `jungtervtb/ucnrl-vision`, que no estan incluidas en este repositorio.

El entrenamiento combina imitacion de un jugador scriptado (`ucnrl/agents/windows.py`) dentro de un simulador que ejecuta 4.096 partidas en paralelo, modelando vision tardia o perdida, sonidos con retraso y latencia de entrada equivalentes a las del juego real. El checkpoint se publica con pesos promediados (`policy`), opciones de entrenamiento (`cfg`) y estado del optimizador. Toma decisiones a 60 Hz.

## Capacidades

- Jugar a *Ultimate Custom Night* con los 50 personajes activos simultaneamente.
- Operar a niveles de IA entre 1 y 77 (por encima de 20 en el mod *UCN Unlocked*), con un ajuste por nivel integrado en la politica.
- Control de puertas, conductos, ventilador, herramientas, mascara, linterna, oficina y monitor mediante salidas separadas.
- Memoria temporal de corto plazo mediante la GRU de 512 unidades para gestionar secuencias de decisiones.
- Toma de decisiones a 60 Hz bajo observaciones parciales y con retardos simulados de vision, sonido e input.
- No dispone de capacidades de lenguaje, vision directa, tool calling, agentes multi-paso ni multilingues.

## Casos de uso

- Investigacion en imitation learning: el checkpoint sirve como referencia reproducible de una politica entrenada por imitacion de un script en un entorno con 50 agentes y ruido de observacion, util para comparar tecnicas de aprendizaje por imitacion.
- Simulacion a escala masiva: el simulador asociado (4.096 partidas simultaneas) y la politica permiten evaluar tecnicas de entrenamiento paralelo en entornos de videojuego con estado parcialmente observable.
- Benchmark de generalizacion al juego real: la transferencia medida (9 de 15 partidas en el juego real, 5 de 7 a nivel 50/20) proporciona un caso documentado de la brecha entre simulador y entorno real.
- Evaluacion de robustez ante latencia: al entrenarse con vision, sonido e input retardados, la politica es adecuada para estudiar agentes que operan bajo retardos de actuacion.
- Control con cabezas de accion disjuntas: el diseno de salidas separadas por grupo de acciones (puertas, ventilador, monitor, etc.) es un ejemplo reutilizable para entornos con espacios de accion estructurados.
- Base para agentes de vision: combinando esta politica con las redes de vision de `ucnrl-vision` se puede montar un agente completo que juega al juego real, util como referencia para pipelines de percepcion y control end-to-end.
- Docencia y proyectos de fan research: proyecto de fans con fines de investigacion, apto para practicas de RL e imitation learning sobre entornos de juego.

## Benchmarks y rendimiento

Noches ganadas en el simulador con todos los personajes al mismo nivel de IA, usando en cada paso la accion mas probable:

| IA | 5 | 10 | 20 | 32 | 40 | 45 | 50 | 60 | 68 | 70 | 77 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Victorias | 95 % | 96 % | 70 % | 90 % | 78 % | 85 % | 66 % | 65 % | 63 % | 61 % | 54 % |

Tamano de muestra: 2.048 noches en los niveles 20 y 45, y 372 noches en el resto. En el juego real gano 9 de 15 noches considerando todos los niveles, y 5 de 7 a nivel 50/20, sin leer el estado desde la memoria del proceso: la muestra es demasiado pequena para calcular una tasa exacta. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 0,1 GB en el repositorio (politica y critico incluidos); inferencia en CPU es viable para 3,2 M de parametros a 60 Hz.
- GPU recomendadas: no se especifican; el tamano del modelo permite ejecutarlo en practicamente cualquier GPU moderna (incluidas RTX 30/40 de gama media y alta, A100, H100) sin limitacion apreciable.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo por el reducido tamano del modelo (3,2 M de parametros en inferencia).
- Opciones de despliegue: inferencia con PyTorch (`torch.load(..., weights_only=True)`); evaluacion mediante el script del repositorio `tools/probes/copy_eval.py checkpoints/live/u44.pt --levels 20 45 77 --nights 1024`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput estimados: la politica esta disenada para operar a 60 decisiones por segundo, por lo que la latencia por paso debe ser inferior a 16,7 ms para tiempo real. No se publican mediciones de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables de la misma categoria (agentes de RL para UCN u otros videojuegos) en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UCNRL u44 | 3,2 M (politica) + 3,3 M (critico) | no aplica (GRU de 512 unidades) | 54 %-96 % de victorias en simulador; 9/15 en juego real | other | Hugging Face (jungtervtb/ucnrl-u44) y GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica como tal, pero el modelo actua sobre un estado parcialmente observable y con ruido; los errores son de politica, no de generacion de texto.
- Idiomas: no soporta lenguas; no es un modelo de lenguaje.
- Dependencia de modulos externos: para jugar al juego real exige redes de vision externas (dataset `jungtervtb/ucnrl-vision`), que no estan incluidas en este repositorio.
- Licencia restrictiva: la licencia figura como "other" y no se concede ningun derecho sobre las imagenes o sonidos del juego. *Ultimate Custom Night* pertenece a Scott Cawthon y demas autores; *UCN Unlocked* pertenece a sus modders. Es un proyecto de fans con fines de investigacion, no afiliado.
- Uso comercial: no se documentan permisos explicitos para uso comercial; cualquier uso en produccion requiere revisar los terminos de la licencia "other" y los derechos del juego original.
- Muestra reducida en el juego real: 9 de 15 y 5 de 7 partidas son muestras pequenas; las tasas exactas en el juego real no estan establecidas.
- Rendimiento desigual por nivel: la tasa de victorias cae del 96 % (IA 10) al 54 % (IA 77), con un minimo intermedio del 61 %-70 % en niveles altos; en niveles intermedios el rendimiento no es monotono.
- Sin vision integrada: el modelo no procesa imagenes por si mismo, lo que limita su autonomia fuera del simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungtervtb/ucnrl-u44
- Repositorio en GitHub: https://github.com/Ungter/UCNRL
- Dataset de vision: https://huggingface.co/datasets/jungtervtb/ucnrl-vision
- Dataset de grabaciones: https://huggingface.co/datasets/jungtervtb/ucnrl-recordings
