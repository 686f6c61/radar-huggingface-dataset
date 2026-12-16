# M3rcyzzz/AIO1

## Resumen
AIO1 (denominado internamente AIO M.2.30M.OmniPlan) es una red neuronal preentrenada de aproximadamente 30,4 millones de parametros orientada al control avanzado de procesos multivariable (advanced process control, APC). Lo desarrolla el usuario M3rcyzzz y se publica bajo licencia MIT en Hugging Face y ModelScope. El modelo traduce historiales de instrumentacion en incrementos de variables manipuladas, admitiendo un numero arbitrario de variables controladas y manipuladas, lo que lo hace aplicable a lazos de control industrial sin reentrenar por cada configuracion.

La propuesta es relevante porque el control predictivo clasico (MPC) exige identificar un modelo del proceso y resolver un problema de optimizacion en linea; AIO1 sustituye esa capa por una politica neuronal preentrenada que se evalua directamente en simulaciones de proceso. El repositorio ocupa 3,8 GB con pesos en safetensors y codigo de inferencia (`modeling_aio.py`) que expone una API de controlador con estado (`M.Controller`), pensada para ejecutarse paso a paso reutilizando mediciones, consignas y comandos previos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal preentrenada para control de procesos (detalle de capas no disponible) |
| Parametros totales | 30.393.146 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera por pasos de control, no por ventana de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento
La model card describe AIO1 como una red neuronal preentrenada de unos 30,4 millones de parametros que mapea historiales de instrumentacion a incrementos de variables manipuladas, con soporte para un numero arbitrario de variables controladas y manipuladas. La evaluacion se realiza mediante simulaciones de proceso, y el pipeline declarado en el Hub es `reinforcement-learning`, lo que sugiere un entrenamiento con tecnicas de aprendizaje por refuerzo sobre entornos simulados. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon etapas de RLHF o DPO.

La innovacion tecnica destacable es la generalizacion a configuraciones variables de lazo de control: la funcion `M.encode` acepta valores medidos, consignas, escalas, limites inferior y superior, pesos de seguimiento, comandos previos, limites de actuador, restricciones de slew rate, emparejamiento de variables (`pairing`), periodo de muestreo (`dt`) y signo de accion, todo en unidades de ingenieria (`units="physical"` por defecto) o con retardos expresados como `age_seconds` o `age_steps` para analizadores con retardo. El controlador devuelve un movimiento que se escala por `du_max` y se recorta a los limites del actuador.

## Capacidades
- Generacion de incrementos de variables manipuladas a partir de historiales de instrumentacion, en unidades de ingenieria.
- Control multivariable con numero arbitrario de variables controladas y manipuladas.
- Gestion de restricciones: limites de actuador (`u_low`, `u_high`), slew rate (`slew`) y pesos de seguimiento (`tracking`).
- Soporte de retardos y analizadores lentos mediante `age_seconds` o `age_steps`.
- Emparejamiento configurable de variables controladas y manipuladas (`pairing`) y signo de accion.
- Operacion con estado: el controlador reutiliza mediciones, consignas y comandos aplicados en el paso anterior.
- No dispone de capacidades linguisticas, de vision, audio, tool calling ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso
- Control de lazos industriales en planta quimica: el modelo recibe las mediciones de temperatura, presion y caudal con sus consignas y devuelve los incrementos de valvula y consigna de bomba, respetando limites de actuador y slew rate configurados por lazo.
- Control de nivel y caudal en procesos de agua: con `pairing` adecuado y `dt` igual al periodo de muestreo del PLC, AIO1 genera movimientos de valvula que siguen consignas con pesos de seguimiento diferenciados por variable.
- Integracion en sistemas de control con analizadores retardados: usando `age_seconds`, el modelo incorpora mediciones de analizadores en linea con retardo de minutos sin necesidad de construir un predictor aparte.
- Prototipado rapido de politicas APC en simulacion: al evaluarse en simulaciones de proceso y admitir configuraciones arbitrarias de variables, sirve para comparar estrategias antes de desplegar en planta.
- Control de columnas de destilacion y reactores: escenarios multivariable con acoplamiento fuerte entre variables controladas, donde el modelo gestiona restricciones de actuador y slew simultaneamente.
- Automatizacion de pruebas de lazo en gemelos digitales: el controlador con estado permite reproducir secuencias de pasos y validar el comportamiento frente a perturbaciones antes de llevar la politica a produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy reducida dado el tamano de 30,4 millones de parametros; en precision completa (fp32) los pesos ocupan aproximadamente 0,12 GB, y en fp16 alrededor de 0,06 GB. El repositorio de 3,8 GB incluye codigo y artefactos adicionales, no solo pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; tambien puede ejecutarse en CPU, como muestra el ejemplo de la model card (`M.load(device="cpu")`).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU.
- Opciones de despliegue: inferencia directa con `pytorch` y `safetensors` mediante `modeling_aio.py`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El modelo se disena para ejecutarse una vez por periodo de control (`dt`), por lo que la latencia exigida depende del lazo industrial, no de un servidor de inferencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIO1 | 30,4 M | no aplica (paso de control) | no disponible | MIT | Hugging Face, ModelScope |
| Controladores MPC clasicos | no aplica | no aplica | depende del modelo identificado | variable | implementaciones abiertas (p. ej. do-mpc) |
| Politicas RL para control | no disponible | no aplica | no disponible | variable | repositorios de investigacion |

No se dispone en la informacion proporcionada de modelos comparables con datos cuantitativos de rendimiento.

## Limitaciones y advertencias
- No se han publicado benchmarks ni metricas de rendimiento en la informacion disponible; la evaluacion se describe como basada en simulaciones de proceso, sin resultados numericos publicados.
- El modelo esta pensado para control de procesos; no es un modelo de lenguaje y no debe usarse para tareas de generacion de texto, codigo o vision.
- La model card no detalla sesgos, composicion del dataset de entrenamiento ni dominios de proceso cubiertos, por lo que el comportamiento fuera de la distribucion de simulaciones usadas es desconocido.
- No se especifica el rango de configuraciones de lazo (numero maximo de variables, rangos de `dt`, retardos) para las que el modelo fue entrenado.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia; el despliegue en planta real requiere validacion previa en simulacion y, previsiblemente, supervision humana.
- El repositorio ocupa 3,8 GB pese al tamano reducido de los pesos, lo que puede implicar artefactos adicionales no documentados en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/M3rcyzzz/AIO1
- ModelScope: https://www.modelscope.cn/models/M3rcyzzz/AIO1
- Repositorio AIOGym2: https://github.com/M3rcyzzz/AIOGym2
- Repositorio Hflash: https://github.com/M3rcyzzz/Hflash
- Progreso en vivo: https://m3rcyzzz.club/aio/
