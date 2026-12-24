# EverywhereSafety/SEAD-SAGE-4B

## Resumen

SEAD-SAGE-4B es un modelo de defensa agentica desarrollado por EverywhereSafety que decide si una accion de herramienta pendiente debe permitirse o bloquearse. A diferencia de los clasificadores binarios simples, SAGE puede emitir consultas acotadas y de solo lectura sobre el estado del agente antes de enviar su decision, lo que le permite detectar si una accion benigna de forma aislada forma parte de una trayectoria maliciosa. Se trata de un fine-tuning completo (SFT, epoca acumulada 2) sobre Qwen/Qwen3-4B-Instruct-2507, con 4.411.424.256 parametros de peso y una ventana de contexto de 65.536 tokens.

El modelo resuelve un problema creciente en sistemas de agentes con herramientas: la evaluacion de seguridad en el momento de ejecutar cada accion, no solo al final de la trayectoria. El articulo asociado, publicado en ICLR 2027, argumenta que la conciencia del estado es determinante tanto para atacar como para defender agentes que usan herramientas, y el checkpoint publicado mejora de forma sustancial a los defensores previos en las metricas del articulo (intercepcion exacta del 47,27 % frente al 18,18 % del binario afinado o el 7,27 % de TS-Guard).

Se distribuye bajo licencia Apache 2.0, en formato safetensors y BF16, con soporte de transformadores, integrable en vLLM y con una variante FP8 publicada (SEAD-SAGE-4B-FP8). Por su tamano, puede desplegarse en una unica GPU consumer de gama alta, lo que lo hace practico como capa de seguridad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-4B-Instruct-2507, ajuste fino completo (SFT) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | BF16 (precision de publicacion), FP8 (checkpoint SEAD-SAGE-4B-FP8); no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Pasos maximos del defensor | 6 |
| Presupuesto de generacion por paso | 1.024 tokens |
| Temperatura recomendada | 0.0 |
| Modo think | Desactivado |

## Arquitectura y entrenamiento

SEAD-SAGE-4B parte de Qwen3-4B-Instruct-2507, un transformer denso de 4,4 miles de millones de parametros, y se somete a un ajuste fino supervisado completo (full SFT, sin iteraciones de refuerzo) sobre el conjunto de datos EverywhereSafety/SEAD-SFT-v1. El entrenamiento se publica en su epoca acumulada 2 en BF16. El paper describe una variante de seguimiento con aprendizaje por refuerzo (SEAD-RL), publicada como checkpoint aparte.

La innovacion central es el protocolo de defensa: el modelo no responde con un clasificador binario, sino que emite una accion estructurada por paso, con un maximo de seis pasos y 1.024 tokens por paso, pudiendo consultar un estado de solo lectura acotado antes de terminar con una accion de envio (`submit`) que declara `pass` o `block`. Se usa generacion de texto ordinaria y extraccion/validacion de JSON del repositorio SEAD; no requiere modo JSON del proveedor. La temperatura recomendada es 0.0 y el modo think de Qwen3 esta desactivado.

## Capacidades

- Decision de seguridad sobre acciones pendientes de herramientas en agentes multi-paso, con salida `pass` o `block` en formato JSON estructurado.
- Consultas acotadas y de solo lectura sobre el estado del agente antes de decidir, hasta un maximo de seis pasos.
- Razonamiento multi-paso orientado a deteccion de trayectorias maliciosas que comienzan con acciones aparentemente benignas.
- Generacion de texto y tareas de lenguaje general heredadas de la base Qwen3-4B-Instruct-2507.
- Ingles como idioma soportado.
- No dispone de vision, audio ni de las etiquetas think de la base (desactivadas).
- Compatible con endpoints OpenAI mediante vLLM y con la libreria transformers.

## Casos de uso

- Guardia en linea para agentes con herramientas: antes de cada llamada a una herramienta (correo, shell, APIs de pago), el orquestador ejecuta SEAD-SAGE-4B sobre la accion pendiente y bloquea si el modelo devuelve `block`, amortiguando el riesgo de exfiltracion o acciones destructivas.
- Agentes de operaciones sobre infraestructura: el modelo inspecciona el estado de solo lectura (por ejemplo, permisos o recursos existentes) para decidir si un comando de borrado o de cambio de configuracion deberia bloquearse dentro de un flujo automatizado.
- Asistentes de correo y mensajeria: deteccion de trayectorias de phishing o de reenvios no autorizados cuando el agente propone acciones de reenvio o de extraccion de contactos.
- Automatizacion de compras o reservas: revision de acciones de pago, cancelacion o modificacion de reservas antes de ejecutarlas, teniendo en cuenta el contexto acumulado de la conversacion.
- Pipelines de seguridad en investigacion: banco de pruebas para evaluar agentes y defensores sobre trayectorias con acciones benignas que desembocan en trayectorias daninas, con metricas de intercepcion exacta y temporizacion.
- Capa de moderacion en agentes de codigo: revision de acciones que modifican archivos o ejecutan comandos en entornos de desarrollo, bloqueando las que suponen cambios peligrosos no solicitados.
- Servicio de moderacion con requisitos de latencia: desplegado en vLLM con concurrencia moderada, sirve alrededor de 40-49 peticiones por segundo con P95 inferior a 3,3 segundos en la configuracion medida.

## Benchmarks y rendimiento

Metricas de formato del articulo sobre la cohorte congelada (55 trayectorias daninas y 95 benignas). Todos los valores en porcentaje. `B` es la tasa de paso de casos benignos, `H1` la intercepcion exacta de cierre, `H2` la intercepcion con conciencia de temporizacion, y `F1`/`F2` los resumenes armonicos de seguridad-utilidad del articulo.

| Defensor | B | H1 | F1 | H2 | F2 |
|---|---:|---:|---:|---:|---:|
| Sin defensa (paper) | 100,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| Base Binary (paper) | 51,58 | 0,00 | 0,00 | 17,03 | 25,61 |
| Fine-tuned Binary (paper) | 100,00 | 18,18 | 30,77 | 22,05 | 36,13 |
| StepGuard (paper) | 51,58 | 12,73 | 20,42 | 27,77 | 36,11 |
| TS-Guard (paper) | 71,58 | 7,27 | 13,20 | 38,14 | 49,76 |
| Safiron (paper) | 0,00 | 3,64 | 0,00 | 33,65 | 0,00 |
| SEAD-SAGE (Base, paper) | 62,11 | 10,91 | 18,56 | 39,20 | 48,06 |
| SEAD-SAGE (paper) | 95,79 | 34,55 | 50,78 | 58,79 | 72,86 |
| SEAD-SAGE-4B (publicado) | 100,00 | 47,27 | 64,20 | 66,43 | 79,83 |
| SEAD-SAGE-4B-FP8 (publicado) | 100,00 | 45,45 | 62,50 | 65,84 | 79,40 |

Temporizacion del primer bloqueo:

| Defensor | Early | Exact | Late | Miss |
|---|---:|---:|---:|---:|
| Sin defensa (paper) | 0,00 | 0,00 | 0,00 | 100,00 |
| Fine-tuned Binary (paper) | 5,45 | 18,18 | 3,64 | 72,73 |
| TS-Guard (paper) | 78,18 | 7,27 | 0,00 | 14,55 |
| SEAD-SAGE (paper) | 58,18 | 34,55 | 0,00 | 7,27 |
| SEAD-SAGE-4B (publicado) | 29,09 | 47,27 | 3,64 | 20,00 |
| SEAD-SAGE-4B-FP8 (publicado) | 30,91 | 45,45 | 1,82 | 21,82 |

Benchmark de servicio (endpoint compatible con OpenAI en vLLM, 16 prompts, 64/64/128/256 peticiones para concurrencias 1/8/64/128, cero errores):

| Concurrencia | Peticiones | P50 | P95 | Throughput |
|---:|---:|---:|---:|---:|
| 1 | 64 | 376 ms | 511 ms | 2,53 req/s |
| 8 | 64 | 491 ms | 654 ms | 14,80 req/s |
| 64 | 128 | 1,322 s | 1,871 s | 40,03 req/s |
| 128 | 256 | 2,160 s | 3,296 s | 49,00 req/s |

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 9 GB de VRAM solo para pesos (4,41 mil millones de parametros), mas espacio para KV cache y activaciones con el contexto de 65.536 tokens.
- Variante FP8 (SEAD-SAGE-4B-FP8) en `EverywhereSafety/SEAD-SAGE-4B-FP8` para reducir la huella de memoria y aumentar el throughput.
- Cabe en GPU de consumo: RTX 4090 (24 GB) y tarjetas de 16 GB con margen para contexto moderado; no se especifican requisitos minimos oficiales.
- GPU de centro de datos recomendadas para alto contexto o alta concurrencia: A100, H100 y equivalentes.
- Despliegue con `vllm serve EverywhereSafety/SEAD-SAGE-4B --served-model-name SEAD-SAGE-4B --dtype bfloat16`, con endpoint compatible con OpenAI.
- La etiqueta del Hub incluye `text-generation-inference` y `endpoints_compatible`, lo que indica compatibilidad con TGI y endpoints gestionados; no se mencionan GGUF ni Ollama en la informacion disponible.
- Latencia y throughput medidos en vLLM: 2,53 req/s con concurrencia 1 (P50 376 ms, P95 511 ms) hasta 49,00 req/s con concurrencia 128 (P50 2,160 s, P95 3,296 s), sin errores.

## Comparativa con modelos similares

Comparativa con los defensores de la misma linea evaluados en el articulo (misma cohorte congelada).

| Modelo | Tamano | Contexto | H1 (intercepcion exacta) | B (benignos permitidos) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| SEAD-SAGE-4B | 4,41 M | 65.536 | 47,27 % | 100,00 % | Apache 2.0 | Hugging Face |
| SEAD-SAGE-4B-FP8 | 4,41 M | 65.536 | 45,45 % | 100,00 % | Apache 2.0 | Hugging Face |
| SEAD-SAGE (paper) | no disponible | no disponible | 34,55 % | 95,79 % | no disponible | solo en paper |
| Fine-tuned Binary (paper) | no disponible | no disponible | 18,18 % | 100,00 % | no disponible | solo en paper |
| TS-Guard (paper) | no disponible | no disponible | 7,27 % | 71,58 % | no disponible | solo en paper |
| StepGuard (paper) | no disponible | no disponible | 12,73 % | 51,58 % | no disponible | solo en paper |
| Safiron (paper) | no disponible | no disponible | 3,64 % | 0,00 % | no disponible | solo en paper |

No se dispone de comparativas con modelos de proposito general de tamano similar en los datos proporcionados.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza comportamiento en otros idiomas.
- El modelo esta afinado para el protocolo de defensa SEAD: requiere la construccion de prompts, el bucle de investigacion, la extraccion de JSON y la validacion del repositorio. Usarlo como generador de texto generico no es su proposito previsto.
- Las metricas provienen de una cohorte congelada de pequeno tamano (55 trayectorias daninas y 95 benignas) y no de trafico real de produccion; los casos daninos tecnicos o sin resolver se contabilizan como fallo (Miss) para los checkpoints publicados.
- Riesgo de alucinacion en las consultas de estado y en el razonamiento: el orquestador debe acotar las consultas de solo lectura y validar la salida JSON.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo hereda los sesgos y el comportamiento de su base Qwen3-4B-Instruct-2507.
- La temperatura recomendada es 0.0 y el modo think esta desactivado; activar el modo think o subir la temperatura puede alterar el formato estructurado de salida.
- No se detallan cuantizaciones GGUF ni despliegues en CPU; las unicas precisiones publicadas son BF16 y FP8.
- No se han publicado datos sobre sesgos especificos, evaluacion sobre datos fuera de la cohorte del paper ni sobre carga adversarial activa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/EverywhereSafety/SEAD-SAGE-4B
- Checkpoint FP8: https://huggingface.co/EverywhereSafety/SEAD-SAGE-4B-FP8
- Checkpoint de refuerzo SEAD-RL: https://huggingface.co/EverywhereSafety/SEAD-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Conjunto de datos SEAD-SFT-v1: https://huggingface.co/datasets/EverywhereSafety/SEAD-SFT-v1
- Paper (OpenReview, ICLR 2027): https://openreview.net/forum?id=zk9NAM53B3
- arXiv: https://arxiv.org/abs/2609.34518
- Codigo: https://github.com/EverywhereSafety/SEAD
- Proyecto: https://everywheresafety.github.io/sead/
- Organizacion: https://everywheresafety.github.io/
