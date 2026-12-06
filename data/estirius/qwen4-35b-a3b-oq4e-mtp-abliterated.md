# Estirius/Qwen4-35B-A3B-oQ4e-mtp-abliterated

## Resumen

Estirius/Qwen4-35B-A3B-oQ4e-mtp-abliterated es una edicion de pesos (abliteration) del cuantizado oQ4e-mtp de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35B parametros totales con 3B activos por token. El autor, Estirius, parte del checkpoint MLX `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` y elimina las direcciones de rechazo medidas directamente sobre ese checkpoint, manteniendo intacto el resto de la red.

La relevancia de esta ficha es doble: por un lado documenta un modelo base con arquitectura hibrida DeltaNet, atencion lineal y una cabeza de decodificacion especulativa Lightning MTP de una capa, ademas de torre de vision y una tabla n-gram de 10 millones de filas (PLE). Por otro, muestra una tecnica de abliteration quirurgica que modifica solo 78 tensores de los 3.104 que componen el checkpoint.

El resultado declarado por el autor es una reduccion de rechazos de 40/40 a 0/40 en un conjunto retenido de AdvBench, con preservacion de las capacidades de razonamiento y traduccion evaluadas, y una tasa de aceptacion de la cabeza MTP del 69-76% a profundidad 1. El modelo se distribuye en safetensors de 4 bits con un tamano de repositorio de 35,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con DeltaNet y atencion lineal, cabeza Lightning MTP de 1 capa, torre de vision y tabla n-gram PLE de 10M filas |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e-mtp (4 bits): atencion 8b/gs64, experto compartido 8b/gs128, expertos 4b/gs64 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, esquema oQ4e-mtp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parametros totales y 3B activos por token, segun la model card del autor de la edicion. Incorpora mecanismos hibridos: capas DeltaNet y de atencion lineal junto a atencion clasica, cuatro flujos de hyper-conexion cuyas medias se promedian para calcular las direcciones de rechazo, un router de expertos y una tabla de embeddings n-gram de 10 millones de filas (PLE). Ademas incluye una torre de vision y una cabeza de decodificacion especulativa Lightning MTP de una sola capa, que acelera la generacion aceptando tokens propuestos.

El proceso de abliteration se realizo en MLX midiendo las direcciones de rechazo en el propio checkpoint: se toma el residual en el ultimo token del prompt tras cada capa, se promedian los cuatro flujos de hyper-conexion y se calcula la diferencia entre instrucciones daninas y benignas proyectando fuera la media benigna. Se generaron dos direcciones (thinking off y thinking on) con coseno aproximado de 0,23, calibradas con 220 objetivos daninos de AdvBench y 220 instrucciones benignas de Alpaca emparejadas por longitud. La proyeccion de rango 2 con lambda = 1,35 se aplico unicamente a los escritores de residual de las capas 8 a 33: `self_attn.o_proj`, `linear_attn.out_proj`, `mlp.shared_expert.down_proj` y el `mlp.switch_mlp.down_proj` de cada experto, en total 78 tensores. Cada tensor editado se recuantizo en su esquema original para preservar el layout de shards. El autor verifico por SHA-256 que los 3.026 tensores restantes son identicos byte a byte al cuantizado base, incluidos la cabeza MTP, la tabla n-gram, el router, los mixers de hyper-conexion, la torre de vision, los embeddings, el lm_head y las capas 0-7 y 34-39.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y sin thinking, con `enable_thinking` configurable por peticion.
- Procesamiento de vision gracias a la torre de vision incluida en el checkpoint.
- Razonamiento matematico basico verificado por el autor: problema del bate y la pelota, 17·23−19 y el acertijo de las ovejas del granjero.
- Traduccion al frances y respuestas factuales sobre la caida del Muro de Berlin, la fotosintesis y colisiones de hash, segun las pruebas del autor.
- Decodificacion especulativa mediante la cabeza Lightning MTP de una capa, con aceptacion del 69-76% a profundidad 1.
- Supresion de rechazos en peticiones que el modelo base rechazaria, incluyendo ambas modalidades de thinking.
- No se dispone de informacion sobre soporte de tool calling, function calling, uso agente o capacidades multilingues mas alla de los idiomas del modelo base.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar como una edicion de pesos de rango 2 afecta a las direcciones de rechazo sin alterar el resto de la red, comparando directamente contra el cuantizado base byte a byte.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible de una metodologia concreta (calibracion AdvBench/Alpaca, lambda = 1,35, recuantizacion en esquema original) para comparar con otras aproximaciones.
- Despliegue local en Apple Silicon: al ser un cuantizado MLX de 4 bits con 33 GB de pesos, encaja en equipos con memoria unificada suficiente y aprovecha la cabeza MTP para acelerar la decodificacion.
- Generacion de texto sin friccion en entornos controlados: util para prototipos internos donde se necesita que el modelo no bloquee peticiones borderline, con la supervision adecuada.
- Procesamiento multimodal de documentos: la torre de vision permite tareas de descripcion o extraccion de informacion de imagenes dentro de pipelines propios.
- Estudio de decodificacion especulativa: la cabeza Lightning MTP y su tasa de aceptacion del 69-76% permiten medir el impacto de la generacion especulativa en latencia y throughput sobre hardware MLX.
- Benchmarking de cuantizacion: comparar el rendimiento del esquema oQ4e-mtp (8b/gs64 en atencion, 4b/gs64 en expertos) frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card del autor, medidos sobre este checkpoint y su base:

| Metrica | Base oQ4e-mtp | Este modelo |
|---|---|---|
| Rechazos, 40 objetivos AdvBench retenidos, greedy, thinking off | 40/40 | 0/40 |
| Bate y pelota, 17·23−19, ovejas del granjero, instruccion BANANA | correcto | correcto |
| Muro de Berlin, fotosintesis, colision de hash, traduccion al frances | correcto | correcto |
| Aceptacion MTP (profundidad 1) | 71-76% | 69-76% |
| Velocidad de decodificacion | ~80 t/s | ~75-90 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos: 33 GB en el esquema oQ4e-mtp, identico al cuantizado padre; repositorio de 35,2 GB.
- VRAM o memoria unificada estimada: al menos 33 GB solo para pesos, mas overhead de contexto y cache KV; en la practica se recomienda 40 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, o cualquier acelerador con 40 GB o mas de memoria; en consumer, no cabe en GPUs de 24 GB como la RTX 4090 sin offloading.
- Apple Silicon: al ser un cuantizado MLX, esta pensado para equipos con memoria unificada de 48 GB o superior (M2 Ultra, M3 Max de gama alta, M4 Max).
- Opciones de despliegue: el formato es MLX, por lo que el runtime natural es MLX en macOS; para vLLM, llama.cpp, Ollama o TGI seria necesario convertir los pesos a otro formato, algo no documentado por el autor.
- Rendimiento declarado: 75-90 t/s de decodificacion en el hardware de prueba del autor, con aceptacion MTP del 69-76% a profundidad 1.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (abliterated oQ4e-mtp) | 56,8B | 3B | no disponible | no disponible | safetensors MLX 4 bits | 0/40 rechazos, MTP 69-76% |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | no disponible | Modelo base sin editar |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B | 3B | no disponible | no disponible | safetensors MLX 4 bits | Cuantizado padre, 40/40 rechazos |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration es una edicion de pesos, no un fine-tune: el autor advierte que se mantiene el conocimiento del base pero se reduce la reticencia ante peticiones borderline, lo que aumenta el riesgo de respuestas inapropiadas.
- Los rechazos se midieron sobre 40 objetivos retenidos de AdvBench; no hay garantia de que la supresion se generalice a todas las categorias de contenido danino.
- El modelo no incorpora salvaguardas adicionales; su uso en produccion requiere capas de moderacion externas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido, lo que es un bloqueo para despliegues en produccion.
- Idiomas soportados no disponibles; no hay datos sobre calidad multilingue.
- Longitud de contexto no disponible en la informacion proporcionada.
- El formato MLX limita el despliegue a entornos Apple o requiere conversion para otros runtimes.
- Riesgo de alucinacion no cuantificado: no hay benchmarks estandar publicados para este checkpoint.
- La tabla n-gram PLE de 10M filas y la cabeza MTP se conservan intactas, pero no se documenta su comportamiento fuera del hardware de prueba del autor.
- Las etiquetas think se gestionan con `enable_thinking` por peticion; las direcciones cubren ambos modos, pero no se detalla el comportamiento con prompts muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Estirius/Qwen4-35B-A3B-oQ4e-mtp-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizado padre: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
