# manugloeck/prism-symbolic-pretrained

## Resumen

PRISM symbolic checkpoints es una coleccion de pesos entrenados para regresion simbolica dentro del marco de inferencia basada en simulacion (simulation-based inference, SBI) descrito en el articulo PRISM (arXiv:2603.15292). El modelo lo publica el autor manugloeck, vinculado al Macke Lab, y esta implementado en JAX y Flax NNX, con pesos almacenados en formato safetensors. No es un modelo de lenguaje: es un componente especializado que aprende a recuperar expresiones simbolicas a partir de observaciones generadas por simuladores, un problema central en ciencia computacional cuando la verosimilitud es intratable.

El repositorio contiene 37 checkpoints organizados en presets (por ejemplo `symbolic15`, `symbolic50`, `symbolic100`, `symbolic_sbmi_10k`) y variantes de red (`_small`, `_tiny`). Los tamanos van desde aproximadamente 1,2 millones hasta 5,8 millones de parametros en float32, lo que lo situa en la categoria de modelos ligeros para investigacion. Cada preset define un tamano de espacio de modelos K (15, 30, 50, 80 o 100 expresiones candidatas), y las variantes `_sbmi_*` corresponden a los experimentos de la figura 4b con distintos presupuestos de simulacion (de 10k a 1000k).

Su relevancia es metodologica: ofrece checkpoints reproducibles con seleccion `best`, `latest` y `figure` para replicar exactamente las figuras del articulo, con manifiesto de hashes SHA-256. Es material para investigadores que trabajan en inferencia bayesiana basada en simulacion, regresion simbolica y descubrimiento de ecuaciones, no una herramienta de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales en JAX/Flax NNX para regresion simbolica (detalle de capas no disponible) |
| Parametros totales | Entre 1.221.949 y 5.843.104 segun preset (float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos publicados en float32 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors (`params_ema.safetensors`), con `config.yaml` y `manifest.json` por preset |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de que se trata de redes implementadas en Flax NNX, con pesos EMA (media movil exponencial) como version final publicada. Los presets `symbolic15`, `symbolic30`, `symbolic50`, `symbolic80` y `symbolic100` corresponden a tamanos de espacio de modelos K, es decir, el numero de expresiones simbolicas candidatas que el modelo debe discriminar; las variantes `_small` y `_tiny` son redes mas estrechas con aproximadamente 1,3 a 2,2 millones de parametros frente a los 5,7 a 5,8 millones de la version completa.

El entrenamiento se enmarca en simulation-based inference: el modelo se entrena con datos generados por un simulador configurable (la configuracion resuelta se guarda en `config.yaml`) y aprende a inferir la expresion simbolica subyacente. Los presets `symbolic_sbmi_10k` a `symbolic_sbmi_1000k` corresponden a experimentos con distintos presupuestos de simulacion, con pasos de entrenamiento que van de 18.000 a 340.000. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO (no aplicable en este dominio).

## Capacidades

- Regresion simbolica: recuperar expresiones matematicas a partir de observaciones generadas por un simulador.
- Inferencia basada en simulacion (SBI) para modelos sin verosimilitud analitica.
- Seleccion entre espacios de modelos de tamano K configurable (15, 30, 50, 80, 100).
- Variantes con distinto presupuesto de simulacion para analisis de escalado (10k a 1000k simulaciones).
- Carga programatica via `load_pretrained_symbolic` con seleccion `best`, `latest` o `figure`.
- Reproducibilidad de figuras del articulo (figuras 2, 4a, 4b, 4c y A.1) mediante presets concretos.
- No soporta tool calling, agentes, capacidades multilingues ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Descubrimiento de ecuaciones en fisica computacional: dado un simulador de dinamica de fluidos o mecanica, el modelo infiere la forma funcional de las leyes subyacentes a partir de observaciones, usando el preset `symbolic100` para espacios de busqueda amplios.
- Calibracion de modelos biologicos: en neurociencia computacional (contexto del Macke Lab), recuperar parametros y estructura de modelos de neuronas o redes a partir de respuestas simuladas, con presets `symbolic_sbmi_*` ajustados al presupuesto de simulacion disponible.
- Analisis de escalado en SBI: comparar el rendimiento de `symbolic_sbmi_10k` frente a `symbolic_sbmi_1000k` para estudiar cuanto mejora la inferencia al aumentar el numero de simulaciones, replicando la figura 4b.
- Validacion metodologica de nuevos metodos: usar los checkpoints como linea base reproducible (con hashes SHA-256 en `manifest.json`) contra la que comparar propuestas de regresion simbolica.
- Docencia e investigacion: las variantes `_tiny` (1,3 millones de parametros) permiten experimentar en hardware modesto y estudiar el efecto de la anchura de red en la calidad de la inferencia.
- Reproduccion de resultados publicados: cargar el preset `symbolic50_illustrative` con seleccion `figure` para regenerar exactamente las figuras 2, 4a y A.1 del articulo sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo arXiv:2603.15292 para los resultados cuantitativos (figuras 2, 4a, 4b, 4c y A.1), pero no incluye tablas de metricas en el repositorio.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para cualquier preset (maximo 5,8 millones de parametros en float32, unos 23 MB de pesos, mas overhead de runtime JAX).
- GPU recomendadas: cualquier GPU con soporte CUDA o ROCm compatible con JAX; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (RTX 3060 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: JAX con Flax NNX mediante la libreria `prism` del repositorio github.com/mackelab/prism; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISM symbolic checkpoints | 1,2M - 5,8M | no aplica | Regresion simbolica / SBI | MIT | Hugging Face |
| Alternativas de regresion simbolica (por ejemplo, metodos de descubrimiento de ecuaciones simbolicas) | no disponible | no disponible | Regresion simbolica | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Los pesos estan acoplados a los simuladores y configuraciones definidos en `conf/experiment/train/` del repositorio de codigo; su uso fuera de ese marco requiere adaptacion.
- Los presets `symbolic_sbmi_*` estan vinculados a presupuestos de simulacion concretos; extrapolar a otros regimenes no esta validado en la informacion disponible.
- Riesgo de sobreajuste al simulador de entrenamiento: la validez de las expresiones inferidas depende de que el simulador de despliegue coincida con el de entrenamiento.
- No hay datos publicados sobre sesgos, idiomas ni robustez fuera del dominio de entrenamiento.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre la validez cientifica de las expresiones recuperadas recae en el usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni soporte externo.

## Enlaces

- Hugging Face: https://huggingface.co/manugloeck/prism-symbolic-pretrained
- Articulo: https://arxiv.org/abs/2603.15292
- Codigo: https://github.com/mackelab/prism
