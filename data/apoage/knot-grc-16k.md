# apoage/Knot-GRC-16K

## Resumen

Knot-GRC-16K es un controlador recurrente de pequeno tamano desarrollado por el usuario apoage, disenado para toma de decisiones secuenciales en entornos simulados. No es un modelo de lenguaje: emite puntuaciones de accion y estado recurrente a partir de observaciones numericas de 78 valores, sin decodificador de texto ni renderizador visual. Su interes reside en que ilustra un paradigma de control con memoria externa opcional: el mismo checkpoint decide entre responder, abstenerse o consultar un almacen de evidencias segun la disponibilidad de informacion.

El modelo almacena 15.727 valores FP32 (8.623 aprendidos y 7.104 entradas fijas de comparacion), lo que ocupa 62.908 bytes en crudo y 63.748 bytes en Safetensors. Se entreno sobre 3.968 trayectorias sinteticas con Adam y se selecciono tras evaluacion entre varios checkpoints. Su relevancia es fundamentalmente metodologica: demuestra que un controlador de menos de 64 KiB puede gestionar rutas incompletas, solicitar evidencia y abstenerse de forma calibrada en tareas acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (RNN) con capa oculta de 88 unidades ReLU y estado recurrente de 32 valores |
| Parametros totales | 15.727 valores FP32 (8.623 aprendidos, 7.104 entradas fijas de comparacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado recurrente de 32 valores; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Safetensors (63.748 bytes) y NPZ (65.542 bytes); 11 tensores en ambos |

## Arquitectura y entrenamiento

El controlador es una red recurrente que recibe observaciones de 78 valores y mantiene un estado recurrente de 32 valores (128 bytes). Una capa oculta de 88 unidades ReLU proyecta hacia un conjunto de 7 acciones discretas: Save, inspect 0, inspect 1, return, answer, abstain y read. El estado del grafo, los puntos de referencia, el feedback de inspecciones previas, el marcador, la busqueda exacta y el limite de acciones los proporciona el codigo Python del entorno, no el modelo.

El entrenamiento se realizo con 3.968 trayectorias sinteticas mediante el optimizador Adam, en el marco del proyecto JEPA-play. El checkpoint publicado corresponde al controlador supervisado J464-467, semilla Terminus 2902, seleccionado tras evaluacion entre seis entrenamientos repartidos en dos maquinas. No se mencionan RLHF, DPO ni tecnicas de alineacion. La evaluacion aplica una penalizacion fija de distancia a la puntuacion de respuesta usando 64 activaciones de comparacion existentes, sin parametros adicionales.

## Capacidades

- Navegacion en grafos simulados con objetivos fijos y rutas potencialmente incompletas.
- Backtracking y retorno a posiciones previas mediante la accion return.
- Solicitud de evidencia externa mediante la accion read cuando el almacen esta conectado.
- Abstencion calibrada ante ausencia de enlace, clave inexistente o evidencia contradictoria.
- Inspeccion selectiva de continuaciones (inspect 0, inspect 1) tras recibir una respuesta valida.
- Gestion de memoria opcional: el mismo checkpoint opera con el almacen conectado o desconectado.
- Toma de decisiones multi-paso con limite de acciones impuesto por el entorno.
- No dispone de generacion de texto, vision, audio, tool calling en sentido convencional ni capacidades multilingues.

## Casos de uso

- Investigacion en control con abstención calibrada: el modelo sirve como referencia para estudiar como un controlador pequeno decide entre actuar y declinar cuando falta informacion, con un coste de almacenamiento inferior a 64 KiB.
- Evaluacion de mecanismos de memoria externa: permite comparar el comportamiento del mismo checkpoint en modos offline y online, aislando el efecto de la disponibilidad de evidencia.
- Prototipado de agentes con consulta a almacen: su accion read y su politica de inspeccion posterior son un patron replicable en sistemas que deben validar informacion antes de responder.
- Benchmark de controladores sinteticos: las tareas de evaluacion (objetivo inmediato, una y dos inspecciones extra, tareas de memoria familiares) proporcionan un banco de pruebas reproducible para comparar arquitecturas recurrentes.
- Docencia en aprendizaje por refuerzo y control secuencial: el reducido tamano del checkpoint y el codigo JAX asociado permiten ejecutar experimentos completos en CPU sin infraestructura GPU.
- Validacion de pipelines de decision con evidencia conflictiva: el caso de respuesta contradictoria, en el que el modelo lee una vez y se abstiene, ejemplifica un mecanismo de rechazo aplicable a sistemas de verificacion.

## Benchmarks y rendimiento

| Tarea sintetica held-out | Checkpoint seleccionado |
|---|---:|
| Objetivo inmediato | 192 / 192 episodios |
| Una inspeccion extra | 192 / 192 pares |
| Dos inspecciones extra | 192 / 192 pares |
| Tareas de memoria familiares | 1.344 / 1.344 episodios |
| Respuestas no soportadas | 0 en ambas evaluaciones |

La evaluacion de inspeccion comprende 960 episodios. Un par exige encontrar un objetivo alcanzable y rechazar cuando la ruta correspondiente termina. El autor senala que un script escrito a mano tambien resolvio la tarea perfectamente y que estos resultados solo establecen rendimiento acotado en la tarea, no razonamiento general ni comprension del lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; los tensores en crudo ocupan 62.908 bytes (61,43 KiB) y el archivo Safetensors 63.748 bytes.
- GPU recomendadas: no se requiere GPU; la ejecucion de referencia se realiza en CPU con `JAX_PLATFORMS=cpu`.
- Cabe en cualquier GPU de consumo y en CPU sin dificultad.
- Opciones de despliegue: JAX con `jax.jit` sobre el codigo del repositorio jepa-play; carga de pesos mediante `safetensors.numpy` o `numpy.load` para el NPZ. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Knot-GRC-16K | 15.727 valores FP32 | Estado recurrente de 32 valores | 192/192 en objetivo inmediato; 0 respuestas no soportadas | MIT | Hugging Face y GitHub |
| Controlador escrito a mano | No aplica | No aplica | Resuelve la tarea perfectamente segun el autor | No disponible | Codigo en el repositorio del proyecto |
| Modelos de lenguaje de proposito general | Ordenes de magnitud superiores | Miles de tokens | No comparable en esta tarea | Variable | Multiples |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria (controladores recurrentes de menos de 64 KiB para toma de decisiones secuenciales).

## Limitaciones y advertencias

- Actua sobre observaciones numericas de 78 valores en mundos simulados pequenos; no procesa lenguaje natural ni imagenes.
- No incluye decodificador de lenguaje, renderizador visual, perdida de prediccion latente ni codificador de objetivos.
- Los resultados no establecen razonamiento general, comprension del lenguaje ni uso de un algoritmo de planificacion interno.
- El criterio de fiabilidad global del experimento fallo: de seis entrenamientos, solo dos semillas pasaron en ambas maquinas y la semilla 2901 fallo dos casos limpios de memoria.
- El tamano declarado excluye memoria de ejecucion, simulador y evidencia externa.
- El entorno Python impone el grafo, los puntos de referencia, el marcador, la busqueda exacta y el limite de acciones, de modo que gran parte de la logica no reside en el modelo.
- La penalizacion fija de distancia aplicada por el codigo de evaluacion afecta a la puntuacion de respuesta y debe replicarse para reproducir resultados.
- Licencia MIT, sin restricciones comerciales declaradas, pero el modelo no tiene aplicacion directa fuera de entornos simulados.
- Sesgos conocidos y riesgo de alucinacion: no disponibles; el modelo no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/apoage/Knot-GRC-16K
- Safetensors: https://huggingface.co/apoage/Knot-GRC-16K/resolve/main/model.safetensors
- NPZ original: https://huggingface.co/apoage/Knot-GRC-16K/resolve/main/combination_mixed_s2902.npz
- Checksums: https://huggingface.co/apoage/Knot-GRC-16K/blob/main/SHA256SUMS
- Familia Knot: https://huggingface.co/apoage/Knot-GRC-16K/blob/main/FAMILY.md
- Proyecto JEPA-play: https://github.com/apoage/jepa-play
- Codigo en revision 36700d3: https://github.com/apoage/jepa-play/tree/36700d3103eef3e9d64de0a9534bd91b3b4c6121
