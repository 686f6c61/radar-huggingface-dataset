# namuguru/namu-400m

## Resumen

Namu-400m es un modelo de lenguaje de tipo transformer con arquitectura Llama, desarrollado por el usuario namuguru y publicado en Hugging Face bajo acceso restringido. Con 402.168.832 parametros, se trata de un modelo pequeno orientado a la investigacion de dinamica de entrenamiento (training dynamics) mas que a produccion. Su proposito declarado, segun las etiquetas del repositorio, es servir como artefacto de estudio del proceso de preentrenamiento, con checkpoints intermedios y registros de TensorBoard asociados.

El modelo se ha entrenado sobre el dataset namuguru/canopy y esta etiquetado unicamente para ingles. No dispone de pipeline declarado en el Hub, lo que sugiere que no ha sido empaquetado para tareas de inferencia estandar (text-generation, etc.). El repositorio ocupa 1610 GB, un tamano desproporcionado para 400 millones de parametros, lo que indica que contiene multiples checkpoints del entrenamiento ademas de los pesos finales en safetensors.

Su relevancia actual es limitada fuera del ambito de la investigacion: se trata de un experimento de preentrenamiento documentado, no de un modelo competitivo. Resulta util para quienes estudian la evolucion de las metricas de entrenamiento, la estabilidad de la loss o el comportamiento de checkpoints intermedios en modelos de escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama |
| Parametros totales | 402.168.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con la configuracion tipica de la familia Llama (atencion causal, normalizacion RMSNorm, activaciones SwiGLU), segun la etiqueta `llama` del repositorio. Con 402 millones de parametros, se situa en la gama de modelos pequenos, adecuada para experimentacion en hardware de consumo. No se han publicado detalles sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni longitud de contexto en la informacion disponible.

El entrenamiento se realizo sobre el dataset namuguru/canopy y el repositorio incluye registros de TensorBoard y multiples checkpoints, lo que confirma que el objetivo es el estudio de la dinamica de entrenamiento. No hay informacion publica sobre el volumen de tokens, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado como `text-generation` implicito por su naturaleza de LM causal, aunque no declara pipeline en el Hub.
- Estudio de dinamica de entrenamiento: los checkpoints intermedios permiten analizar la evolucion de la loss y de las representaciones a lo largo del preentrenamiento.
- Reproducibilidad de experimentos: al publicar checkpoints y logs de TensorBoard, facilita la replicacion de curvas de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles declarado.
- No se documentan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Investigacion de dinamica de entrenamiento: cargar checkpoints intermedios para medir como evolucionan la perplejidad y las representaciones capa a capa, comparando puntos de control del mismo run.
- Reproduccion de curvas de loss: usar los logs de TensorBoard incluidos para validar tecnicas de registro y monitorizacion en runs de preentrenamiento propios.
- Baseline de modelos pequenos: servir como referencia de 400M parametros en estudios comparativos de eficiencia de entrenamiento frente a otros modelos de escala similar.
- Experimentos de tokenizacion y dataset: al estar entrenado sobre un dataset concreto (canopy), permite estudiar el efecto de la composicion de datos en las capacidades emergentes de un modelo pequeno.
- Docencia y formacion: util como ejemplo practico de un run de preentrenamiento completo con artefactos publicados, para cursos de entrenamiento de LLM.
- Pruebas de infraestructura de inferencia: validar pipelines de carga de safetensors y despliegue en llama.cpp o vLLM con un modelo de 400M antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB solo para pesos (402M parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4 GB; en 4 bits, aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, GTX 1660 Super en adelante); tambien cabe en CPU.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: llama.cpp, Ollama y vLLM son viables por el formato safetensors y la arquitectura Llama; TGI tambien es compatible.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 400M, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namu-400m | 402M | no disponible | other (gated) | Hugging Face, acceso restringido |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Hugging Face, abierto |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Hugging Face, abierto |
| Qwen2.5-0.5B | 494M | 32768 | Apache 2.0 | Hugging Face, abierto |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para namu-400m. Frente a alternativas abiertas como SmolLM-360M o Qwen2.5-0.5B, namu-400m carece de contexto documentado y de licencia permisiva clara, ademas de exigir acceso restringido.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial no esta garantizado y debe revisarse el acuerdo de acceso.
- Solo ingles: no se declara soporte multilingue, lo que limita su uso fuera de ese idioma.
- Orientado a investigacion: es un artefacto de estudio de dinamica de entrenamiento, no un modelo ajustado para tareas de produccion; se espera un rendimiento bajo en instrucciones y dialogo.
- Riesgo de alucinacion: como cualquier LM causal preentrenado sin ajuste, puede generar contenido facticamente incorrecto con fluidez.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el dataset canopy no esta descrito en la informacion disponible.
- Contexto desconocido: al no publicarse la longitud de contexto, no se puede garantizar el manejo de entradas largas.
- Repositorio de 1610 GB: la descarga completa incluye multiples checkpoints, lo que exige planificar el espacio en disco y descargar selectivamente los ficheros necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-400m
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy
