# Mark455/Copper-Policy

## Resumen

Copper-Policy es un modelo de politica (policy) para manipulacion robotica que combina una representacion compacta del mundo con caracteristicas visuales espaciales. Lo desarrollan investigadores de la Universidad de Hong Kong, la Universidad de Sydney, la Universidad de Tsinghua y DenseAI, y se publica bajo licencia Apache 2.0. El modelo se enmarca en la categoria de world-action models: no genera texto, sino acciones de control a partir de observaciones visuales y propiocepcion.

La release incluye dos checkpoints de aproximadamente 2.000 millones de parametros cada uno (unos 4,02 GB por checkpoint en BF16, 8,04 GB en total): uno compartido por los benchmarks LIBERO y LIBERO-Plus, y otro compartido por RoboTwin en evaluacion limpia y aleatorizada. Ambos predicen un horizonte de accion de 32 pasos. Es relevante ahora porque propone una alternativa ligera (2B parametros) a los modelos de accion tipo VLA de mayor tamano, con resultados reportados de 97,25 % en LIBERO, 80,85 % en LIBERO-Plus, 70,84 % en RoboTwin clean y 12,98 % en RoboTwin randomized.

El modelo se distribuye como checkpoints PyTorch personalizados (`.pt`) que requieren el repositorio de codigo oficial para su carga, junto con `config.json`, `policy.json`, `SHA256SUMS` y un manifiesto de release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con representacion compacta del mundo y caracteristicas visuales espaciales (detalles internos no disponibles) |
| Parametros totales | Aproximadamente 2.000 millones por checkpoint (2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (horizonte de accion de 32 pasos) |
| Tipos de cuantizacion | No disponible (checkpoints en BF16) |
| Idiomas soportados | Ingles (prompts de instruccion en LIBERO) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` personalizado (aproximadamente 4,02 GB por checkpoint) |

## Arquitectura y entrenamiento

Copper-Policy es un modelo de politica para manipulacion robotica que, segun la model card, combina una representacion compacta del mundo con caracteristicas visuales espaciales. No se detallan en la informacion disponible el tipo exacto de backbone (transformer, hibrido u otro), el numero de tokens de entrenamiento ni la composicion del dataset; la arquitectura concreta figura en el paper arXiv:2609.32779 y en el repositorio de codigo.

El checkpoint de LIBERO consume 2 vistas RGB, acciones de 7 dimensiones y propiocepcion de 8 dimensiones; el de RoboTwin consume 3 vistas RGB, acciones de 14 dimensiones y propiocepcion. Ambos predicen un horizonte de accion de 32. Tras corregir un problema de precision en el entrenamiento en BF16, ambos modelos se reentrenaron con PyTorch 2.9.1+cu130 y cuDNN 9.15.1: LIBERO durante 32.550 pasos y RoboTwin durante 42.960 pasos. Los checkpoints originales siguen disponibles en el historial del repositorio. La implementacion se apoya en FastWAM y LingBot-VA, y la conversion de datasets usa lerobot-tools.

## Capacidades

- Generacion de acciones de control para manipulacion robotica a partir de observaciones RGB y propiocepcion.
- Prediccion de trayectorias con horizonte de accion de 32 pasos.
- Soporte de multiples vistas de camara (2 en LIBERO, 3 en RoboTwin).
- Condicionamiento por instrucciones en lenguaje natural (prompts de tarea de LIBERO), con mapeo de prompts de benchmark a instrucciones de entrenamiento.
- Evaluacion en entornos simulados: LIBERO, LIBERO-Plus (perturbaciones) y RoboTwin (limpio y aleatorizado).
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling, razonamiento multi-paso en lenguaje ni capacidades multilingues.

## Casos de uso

- Evaluacion de referencia en manipulacion de laboratorio: usar el checkpoint `libero/policy.pt` con el script `eval.sh` para reproducir las suites LIBERO y LIBERO-Plus (por ejemplo `--suite libero_10`) y comparar con otros metodos bajo condiciones controladas.
- Investigacion en robustez ante perturbaciones: el checkpoint de LIBERO-Plus permite medir el impacto de variaciones de lenguaje y escena, ya que las perturbaciones de LIBERO-Plus no se mapean a instrucciones de entrenamiento.
- Manipulacion bimanual en simulacion: el checkpoint `robotwin/policy.pt` con 3 vistas RGB y acciones de 14 dimensiones sirve para tareas de RoboTwin como `adjust_bottle`, tanto en modo limpio como con `--task-config demo_randomized`.
- Base para fine-tuning en tareas propias: al ser checkpoints de 2B parametros con configuracion y estadisticas de normalizacion incluidas en `policy.pt`, se pueden adaptar a nuevos datasets convertidos con lerobot-tools.
- Prototipado de politicas de bajo coste computacional: el tamano de 2B y los 4,02 GB por checkpoint permiten iterar en una sola GPU, a diferencia de VLA de mayor escala.
- Analisis de representaciones visuales-espaciales: el enfasis del modelo en la representacion del mundo lo hace adecuado para estudiar que informacion visual retiene una politica y como afecta a la generalizacion.
- Integracion en pipelines de evaluacion automatizada: los scripts de evaluacion por episodios y el manifiesto `release_manifest.json` con checksums SHA-256 facilitan la verificacion de pesos y la ejecucion repetible en entornos de CI de investigacion.

## Benchmarks y rendimiento

Resultados reportados en el paper y en la pagina del proyecto:

| Benchmark | Resultado |
|---|---|
| LIBERO | 97,25 % |
| LIBERO-Plus | 80,85 % |
| RoboTwin clean | 70,84 % |
| RoboTwin randomized | 12,98 % |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni desgloses por suite o tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint ocupa 4,02 GB en BF16, por lo que se requiere al menos esa cantidad mas el overhead de activaciones y del simulador.
- GPU recomendadas: no disponible; la evaluacion se lanza con `--gpu-id 0`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible, aunque el tamano de 2B parametros y 4,02 GB por checkpoint es compatible con GPUs de consumo de gama alta con suficiente VRAM.
- Opciones de despliegue: carga mediante el repositorio de codigo Copper-Policy en PyTorch (2.9.1+cu130, cuDNN 9.15.1) junto con los simuladores LIBERO y RoboTwin. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, los dos checkpoints de Copper-Policy comparten aproximadamente 2B parametros y horizonte de accion de 32, diferenciandose en el numero de vistas RGB (2 frente a 3), la dimensionalidad de acciones (7 frente a 14) y el benchmark objetivo (LIBERO frente a RoboTwin).

## Limitaciones y advertencias

- El rendimiento cae drasticamente en RoboTwin randomized (12,98 %) frente a RoboTwin clean (70,84 %), lo que indica una generalizacion limitada ante aleatorizacion de escena.
- Los prompts de LIBERO se mapean de forma exacta a instrucciones de entrenamiento; prompts no reconocidos (incluidas las perturbaciones de LIBERO-Plus) usan el texto del benchmark, lo que puede afectar a la comparabilidad.
- Solo se soporta ingles en las instrucciones; no hay capacidades multilingues.
- Los checkpoints son PyTorch personalizados y no se cargan con herramientas estandar como transformers; requieren el repositorio Copper-Policy.
- Los resultados reportados proceden del paper y de la pagina del proyecto; las ejecuciones individuales registran sus propias puntuaciones y pueden diferir.
- La licencia Apache 2.0 cubre el modelo, pero los encoders externos y los assets de los simuladores conservan sus licencias propias, que deben revisarse antes de uso comercial.
- No se dispone de informacion sobre sesgos, tasas de fallo en hardware real ni evaluacion fuera de simulacion.

## Enlaces

- Hugging Face: https://huggingface.co/Mark455/Copper-Policy
- Paper: https://arxiv.org/abs/2609.32779
- Pagina del proyecto: https://zexinfeng-cn.github.io/works/copper-policy/
- Codigo: https://github.com/Mark4551124015/Copper-Policy
- Checkpoints originales (historial): https://huggingface.co/Mark455/Copper-Policy/tree/495d72442f4d210c5a01176df81dd81c54930dc8
- lerobot-tools: https://github.com/Mark4551124015/lerobot-tools
- FastWAM: https://github.com/yuantianyuan01/FastWAM
- LingBot-VA: https://github.com/robbyant/lingbot-va
