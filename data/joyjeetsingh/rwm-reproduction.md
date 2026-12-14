# Joyjeetsingh/rwm-reproduction

## Resumen

RWM reproduction checkpoints es un conjunto de trece checkpoints publicados por Joyjeetsingh que reproducen de forma independiente el modelo de dinamica propioceptiva del *Robotic World Model* (Li, Krause & Hutter, arXiv:2501.10100) y su continuacion *Uncertainty-Aware RWM* (arXiv:2504.16680). No es un modelo de lenguaje: es un simulador aprendido para robots con patas, entrenado para predecir la evolucion del estado proprioceptivo (45 dimensiones) de un cuadrupedo a partir de acciones, y para emitir una desviacion tipica por dimension como supuesta estimacion de incertidumbre.

El repositorio (2,2 GB, pesos PyTorch, licencia Apache 2.0) contiene tres familias de checkpoints: variantes autorregresivas con objetivo de error cuadratico medio, una variante con objetivo gaussiano de verosimilitud negativa (`corrected-objective-2500`), una variante con teacher forcing, y tres checkpoints con ensemble de tamano 5 (`autoregressive-ens5-*`) que son los unicos que permiten calcular el termino epistemico por desacuerdo entre miembros. Diez de los trece corren con ensemble de tamano 1, donde ese termino es identicamente cero por construccion.

La relevancia del artefacto es sobre todo metodologica y negativa: el autor documenta con intervalos de confianza que la sigma predicha por estos modelos no es una estimacion de incertidumbre utilizable, y que la causa es estructural (la perdida de estado es error cuadratico sobre una muestra reparametrizada sin termino log-sigma, cuyo optimo es sigma = 0). El trabajo se prolonga en tres papers posteriores sobre auditoria y compresion del simulador en ANYmal D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de dinamica recurrente (GRU) para prediccion de estado proprioceptivo; ensemble de hasta 5 miembros independientes en las variantes `ens5` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; los rollouts de imaginacion del metodo original llegan a h = 100 pasos y el diagnostico en lazo abierto a 368 pasos |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robotica, sin entrada ni salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch`, `library_name: pytorch`); tamano del repo 2,2 GB |

## Arquitectura y entrenamiento

El modelo es un simulador aprendido de dinamica propioceptiva para robots con patas, no un transformer. La variante base es autorregresiva y recurrente (GRU en el checkpoint de referencia del metodo original), y predice el siguiente estado de 45 dimensiones a partir del estado y la accion actuales. La salida incluye una media y una desviacion tipica por dimension. Las variantes `autoregressive-ens5-*` agrupan cinco modelos inicializados y entrenados por separado, sin parametros ni estado recurrente compartidos, lo que permite calcular el desacuerdo entre miembros como termino epistemico. En contraste, el checkpoint de referencia publicado por los autores originales tiene cinco miembros que comparten un unico GRU, de modo que no puede aportar ese contraste.

El hallazgo central documentado en la model card es que el objetivo de estado es error cuadratico medio sobre una muestra reparametrizada sin termino log-sigma, de forma que su optimo es sigma = 0 y el termino de cota que deberia oponerse se cancela algebraicamente. El checkpoint `corrected-objective-2500` usa la rama `gaussian_nll` no utilizada por la referencia, lo que invierte el mecanismo pero sigue sin producir una estimacion calibrada (10,9x de sobreconfianza). No se dispone de informacion sobre volumen de tokens, composicion del dataset ni uso de RLHF/DPO, que no aplican a este tipo de modelo; los datos de entrenamiento son episodios de trayectorias de robot cuadrupedo, con un numero de episodios no especificado en la informacion disponible.

## Capacidades

- Prediccion de dinamica propioceptiva: dado un estado de 45 dimensiones y una accion, predice el siguiente estado del robot.
- Rollouts multi-paso: soporta prediccion autorregresiva hasta al menos 368 pasos en lazo abierto para diagnostico.
- Cuantificacion de incertidumbre aleatoria: emite sigma por dimension y por paso, con la advertencia explicita de que no es calibrada.
- Cuantificacion de incertidumbre epistemica: solo en los tres checkpoints `autoregressive-ens5-*`, mediante desacuerdo entre los cinco miembros.
- Ranking de error: el desacuerdo de ensemble correlaciona con el error realizado en 12 de 12 celdas semilla-horizonte, mas fuerte que el indice de paso de pronostico.
- Soporte para model-based RL: los checkpoints estan pensados para rollouts de imaginacion en el bucle de planificacion del metodo original.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion y auditoria de resultados publicados: cargar los checkpoints y recalcular las metricas de calibracion (ratio error medio / sigma medio, cobertura a +-1 sigma) para verificar de forma independiente las cifras del paper, con la ventaja de que el codigo y el registro de afirmaciones estan publicados.
- Investigacion sobre calibracion de incertidumbre en modelos de dinamica: usar la familia de checkpoints (mse, nll, teacher-forced, ens5) como banco de pruebas controlado donde el fallo de calibracion esta caracterizado y acotado con intervalos de confianza.
- Desarrollo de simuladores aprendidos para control de cuadrupedos: emplear los checkpoints `autoregressive-ens5-*` como modelo de dinamica dentro de un bucle de model-based RL, usando el desacuerdo de ensemble como senal de ranking de calidad de prediccion, no como intervalo.
- Diagnostico de deriva en lazo abierto: ejecutar rollouts de 368 pasos para medir la acumulacion de error y decidir la frecuencia de replanificacion en un controlador.
- Base para compresion y despliegue en CPU: los checkpoints se usan en el trabajo posterior sobre compresion del simulador de cuadrupedo y coste en CPU, como punto de partida para destilar o reducir el modelo.
- Estudio de tecnicas de recalibracion post-hoc: aplicar multiplicadores por horizonte ajustados sobre un episodio y evaluados en otro, y comprobar la cobertura resultante; la model card reporta 17 de 36 celdas epistemicas recuperadas en los checkpoints ens5.
- Docencia y formacion en evaluacion de modelos: ilustrar con datos reales por que una salida de desviacion tipica no constituye un intervalo de confianza y como un test de permutacion sobre trayectorias completas corrige el exceso de evidencia de los conteos por dimension.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de calibracion, no benchmarks de tareas estandar. Se reproducen a continuacion.

| Checkpoint | Ratio error medio / sigma medio [IC 95%] | Cobertura a +-1 sigma [IC 95%] | Referencia calibrada |
|---|---|---|---|
| Autorregresivo (mse) | 52x [40, 70] | 11,67% [7,96, 15,19] | 68,27% |
| Objetivo corregido (nll) | 11x [8, 15] | 42,78% [24,44, 62,04] | 68,27% |
| Teacher-forced | 315x [177, 509] | 12,96% [7,04, 20,93] | 68,27% |
| Checkpoint de referencia publicado | 7.878x [5.410, 9.934] | 0,56% [0,00, 1,67] | 68,27% |

Mediciones del termino epistemico en el checkpoint de referencia de 5 miembros: 33,4x [28,7, 39,0] a h = 100, con cobertura del 4,61% a +-1 sigma. Los brazos ensemble-5 del autor alcanzan 10,5x [9,0, 11,5] en la misma medicion, con 8,19% de cobertura a +-1 sigma a h = 100 y 13,0x con 6,30% en el horizonte de 368 pasos. El coeficiente de variacion del termino epistemico es 0,379-0,395 en un batch, lo que confirma que es dependiente de la entrada. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni equivalentes, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 2,2 GB, por lo que un unico checkpoint cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con suficiente memoria para el checkpoint individual; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, dado el tamano del repositorio; la variante ensemble-5 requiere cargar cinco miembros en paralelo, lo que multiplica el requisito por cinco.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de robotica.
- Latencia y throughput: no disponibles. El trabajo posterior sobre compresion aborda explicitamente el coste en CPU, lo que sugiere que el despliegue en CPU es un escenario considerado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Incertidumbre calibrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWM reproduction (este) | no disponible | rollouts hasta 368 pasos | No (10,5x-52x de sobreconfianza segun variante) | Apache 2.0 | Hugging Face, 0 descargas |
| Robotic World Model original (Li, Krause & Hutter) | no disponible | h = 100 en imaginacion | No (7.878x de sobreconfianza en el termino aleatorio) | no disponible | checkpoint de referencia publicado |
| Uncertainty-Aware RWM (Li et al., follow-up) | no disponible | h = 100 | No (33,4x en el termino epistemico) | no disponible | checkpoint de 5 miembros con GRU compartido |
| Simuladores fisicos clasicos (MuJoCo, Isaac) | no aplica | no aplica | no aplica (deterministas) | no disponible | ampliamente disponibles |

## Limitaciones y advertencias

- La sigma predicha no es una estimacion de incertidumbre utilizable: el ratio error/sigma va de 11x a 7.878x segun checkpoint, frente a un valor de 1x esperado en un modelo calibrado.
- La causa del fallo es estructural y no un accidente de entrenamiento: el optimo del objetivo de estado es sigma = 0 y el termino de cota se cancela algebraicamente.
- El checkpoint `corrected-objective-2500` se publica como artefacto de objetivo corregido, no como modelo calibrado; sigue siendo 10,9x sobreconfiado.
- No usar la sigma para risk-gating, margenes de seguridad ni ninguna decision que trate la desviacion tipica como una escala.
- El desacuerdo de ensemble sirve como senal direccional de ranking, pero no como intervalo; la regla preregistrada de la replicacion devolvio DOES NOT GENERALISE en su segunda condicion (1 de 4 horizontes con diferencia pareada significativa).
- Convertir conteos de signo por dimension en P-values contra un nulo de ensayos independientes sobreestima la evidencia: las 45 dimensiones de estado estan fisicamente acopladas y comparten tendencia con la profundidad del pronostico; bajo test de permutacion sobre trayectorias completas, ningun conteo sobrevive a la correccion por comparaciones multiples.
- Diez de los trece checkpoints corren con ensemble de tamano 1, donde el termino epistemico es identicamente cero; no se puede reproducir nada del desacuerdo de ensemble con uno solo de ellos.
- Los multiplicadores de recalibracion por horizonte deben reajustarse sobre datos propios y verificarse; no copiar las constantes del autor.
- La cobertura reportada se mide sobre dos episodios, de modo que ninguna celda individual es resoluble estadisticamente.
- El modelo no ha sido revisado ni respaldado por los autores originales; es una reproduccion independiente.
- Ambito limitado a robotica con patas y estado propioceptivo de 45 dimensiones; no procesa texto, imagen ni audio.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de calibracion desaconseja su uso en produccion para cualquier decision que dependa de la incertidumbre.

## Enlaces

- Hugging Face: https://huggingface.co/Joyjeetsingh/rwm-reproduction
- Codigo, evidencia y registro de afirmaciones: https://github.com/joyjeet-singh/rwm
- Paper de reproduccion: https://arxiv.org/abs/2611.02699
- Paper original *Robotic World Model*: https://arxiv.org/abs/2501.10100
- Paper *Uncertainty-Aware RWM*: https://arxiv.org/abs/2504.16680
- Paper de auditoria en ANYmal D: https://arxiv.org/abs/2611.23118
- Paper de compresion del simulador: https://arxiv.org/abs/2612.04208
