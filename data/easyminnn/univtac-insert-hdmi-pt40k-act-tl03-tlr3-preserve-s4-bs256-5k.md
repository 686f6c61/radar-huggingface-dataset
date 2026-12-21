# easyminnn/univtac-insert-hdmi-pt40k-act-tl03-tlr3-preserve-s4-bs256-5k

## Resumen

`easyminnn/univtac-insert-hdmi-pt40k-act-tl03-tlr3-preserve-s4-bs256-5k` es un checkpoint de pesos de politica (policy weights) para una tarea de manipulacion robotica: insertar un conector HDMI. Lo publica el usuario `easyminnn` en Hugging Face, aparentemente como volcado de un entrenamiento interno del framework `cosmos-framework` (repositorio `github.com/jiminlx/cosmos-framework`, rama `alin-dev`), con el directorio de ejecucion original alojado en NAVER DDN.

El artefacto corresponde a la iteracion 5000 (`iter_000005000`) de un run de entrenamiento, y contiene exclusivamente los pesos finales de la politica en formato EMA (exponential moving average), en bf16 y con serializacion `torch DCP` (distributed checkpoint). No incluye estado del optimizador ni, segun la model card, codigo de inferencia o configuracion de despliegue.

Se trata de un modelo de investigacion en fase temprana: cero descargas, cero likes, sin licencia declarada, sin idiomas declarados y sin pipeline asignado. Su relevancia es acotada y de nicho: sirve como referencia reproducible de un experimento de aprendizaje por refuerzo/imitacion con senal tactil (`tactile-wam`) para una tarea concreta de insercion, no como modelo de proposito general. El nombre del repositorio codifica hiperparametros del run (`pt40k`, `act`, `tl03`, `tlr3`, `preserve`, `s4`, `bs256`, `5k`), lo que sugiere un entrenamiento de 5000 iteraciones con batch size 256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de politica dentro de `cosmos-framework`, modulo `cosmos3-tactile-wam`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; politica de control robotico) |
| Tipos de cuantizacion | No disponible; los pesos se publican en bf16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `torch DCP` (distributed checkpoint), bf16, solo pesos EMA de la politica |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID | `easyminnn/univtac-insert-hdmi-pt40k-act-tl03-tlr3-preserve-s4-bs256-5k` |
| Iteracion | `iter_000005000` (5k) |
| Tamano del repo | 32.0 GB |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | No disponible |
| Fecha de creacion | 2026-12-21 |
| Fecha de actualizacion | 2026-12-21 |
| Codigo asociado | `github.com/jiminlx/cosmos-framework` @ `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Los unicos indicios son el nombre del modulo (`cosmos3-tactile-wam`, es decir, un world-action model con senal tactil) y el prefijo `univtac`, que apunta a una variante unificada de politica tactil. El checkpoint contiene unicamente los pesos finales de la politica promediados por EMA, generados por el componente `FinalEMAWeights`; no se publica estado del optimizador, ni configuracion de datos, ni numero de tokens o episodios de entrenamiento.

El run se lanzo con un `config.yaml` y un `launch_info.yaml` que no se incluyen en la informacion disponible. El nombre del experimento sugiere un esquema de entrenamiento por refuerzo con clipping tipo PPO (`tl03`, `tlr3`, `preserve`, `s4`) y batch size 256, sobre una tarea `insert_HDMI` con prefijo `pt40k` (posiblemente 40k pasos o episodios previos). No hay informacion sobre composicion del dataset, simulador o plataforma robotica, ni sobre si hubo entrenamiento en simulacion y transferencia a real.

## Capacidades

- Politica de control para una tarea especifica: insercion de conector HDMI.
- Entrada multimodal probable (observacion visual y tactil), inferida del nombre `tactile-wam`; no confirmada en la informacion disponible.
- No es un modelo de lenguaje: no hay generacion de texto, codigo, matematicas ni razonamiento simbolico documentados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplicables / no disponibles.
- Modo "thinking" (etiquetas think): no disponible.
- Vision, audio: no confirmado; el nombre del modulo sugiere vision y tacto, pero no hay documentacion.

## Casos de uso

- Reproduccion de experimentos de investigacion en robotica: el checkpoint permite recuperar el estado exacto de la iteracion 5000 de un run concreto, util para comparar curvas de aprendizaje o validar la reproducibilidad de `cosmos-framework` en la tarea `insert_HDMI`.
- Evaluacion de politicas tactiles en insercion de precision: la tarea de insertar un conector HDMI es un banco de pruebas clasico de control fino con tolerancias de milimetros, donde la senal tactil aporta informacion que la vision sola no captura.
- Punto de partida para fine-tuning posterior: al ser pesos de politica en bf16 sin optimizador, se puede cargar como inicializacion y continuar entrenamiento en el mismo framework con una configuracion distinta (`tl`, `tlr`, `preserve`, `s`).
- Analisis de estrategias de EMA: al publicarse explicitamente como "final EMA weights", sirve para estudiar el efecto del promediado exponencial de pesos en la estabilidad de politicas de control.
- Referencia para pipelines de evaluacion en simulacion: si el codigo de `cosmos-framework` expone el entorno `insert_HDMI`, el checkpoint puede servir como baseline fijo en comparativas internas.
- Auditoria de artefactos de entrenamiento: el repositorio documenta rutas de origen (NAVER DDN) y commit exacto, lo que facilita trazar procedencia en entornos de investigacion con requisitos de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, recompensas, curvas de entrenamiento ni comparaciones con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32.0 GB en disco, pero ese tamano incluye los pesos en bf16 y posibles artefactos adicionales; no se desglosa.
- GPU recomendadas: no disponible. Por el tamano del checkpoint (32 GB), es probable que requiera GPU de datacenter (A100 40/80 GB, H100) o varias GPU consumer, pero no hay confirmacion.
- Cabe en GPU consumer: no confirmado; con 32 GB de artefacto, un unico dispositivo de 24 GB no seria suficiente para cargar el checkpoint completo en bf16.
- Opciones de despliegue: no disponible. El formato `torch DCP` no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI; requeriria el cargador de `cosmos-framework`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (politicas tactiles para insercion de conectores HDMI) ni datos de rendimiento que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univtac-insert-hdmi-...-5k` | No disponible | No aplicable | No disponible | No disponible | Publico en HF, 0 descargas |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Tarea extremadamente especifica: el checkpoint esta entrenado para `insert_HDMI`; no se documenta generalizacion a otras tareas, objetos o morfologias de robot.
- Sin licencia declarada: no hay permiso explicito de uso comercial ni de redistribucion; en ausencia de licencia, el uso en produccion es juridicamente arriesgado.
- Sin documentacion de arquitectura ni de datos: no se puede evaluar sesgos, cobertura del dataset ni riesgo de sobreajuste al entorno de entrenamiento.
- Riesgo de sobreajuste al simulador o a la configuracion de camaras y sensores del run original; no hay evidencia de transferencia a robot real.
- Formato de pesos no estandar (`torch DCP`): requiere el codigo exacto del commit `b903e790b5e76ecc11e06003b60994137860e930` en la rama `alin-dev`; cambios posteriores en el framework pueden romper la carga.
- Repositorio de 32.0 GB: coste de almacenamiento y descarga elevado para un artefacto sin benchmarks ni garantias.
- Cero descargas y cero likes: no hay validacion comunitaria ni informes de terceros sobre su funcionamiento.
- Posible presencia de rutas internas y metadatos de infraestructura en la model card (rutas de NAVER DDN); revisar antes de reutilizar el artefacto en entornos ajenos al autor.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-insert-hdmi-pt40k-act-tl03-tlr3-preserve-s4-bs256-5k
- Codigo asociado: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- Paper, blog, demo: no disponibles en la informacion proporcionada.
