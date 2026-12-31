# mrwhoisthis/Ouro-1.4B-MLX-8bit

## Resumen

Ouro-1.4B-MLX-8bit es una cuantizacion en 8 bits del modelo Ouro-1.4B de ByteDance, publicada por el usuario mrwhoisthis. Se trata de un modelo de lenguaje de 1.400 millones de parametros con arquitectura de tipo "looped language model", es decir, una red que aplica repetidamente el mismo bloque de transformador (cuatro pasadas segun la model card) en lugar de apilar capas distintas. El modelo esta pensado para generacion de texto y conversacion.

La cuantizacion reduce el peso de los pesos de 2,9 GB a 1,5 GB aplicando el formato affine de 8 bits de MLX (grupos de 64 pesos con una escala y un sesgo por grupo), incluidas las matrices de embeddings. No se ha reentrenado ningun parametro: las normas se mantienen sin cambios y solo se elimino el campo `auto_map` de `config.json` porque el codigo referenciado no esta incluido en el repositorio.

Es relevante para desarrolladores que quieran ejecutar o inspeccionar modelos pequenos en hardware de Apple Silicon o en el navegador. El autor indica que se creo para Microtome, una herramienta de inspeccion de redes pequenas en el navegador, y que la fidelidad respecto al modelo original es alta: sobre 2.112 palabras de texto en ingles, con las cuatro pasadas, coincide en el siguiente token mas probable en 2.073 casos (98 %). En el momento de la ficha el repositorio registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped language model (transformer con bucle de 4 pasadas) |
| Parametros totales | 1,4 mil millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits affine de MLX, grupos de 64 pesos con escala y sesgo por grupo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Ouro-1.4B es un modelo de lenguaje de tipo looped: en lugar de una pila de capas independientes, reutiliza el mismo bloque de transformador a lo largo de varias pasadas (cuatro, segun la model card). Este diseno permite aumentar la profundidad efectiva del calculo sin incrementar el numero de parametros, y suele asociarse a mejoras de razonamiento por iteracion, aunque la model card no detalla el mecanismo interno exacto.

La model card no proporciona detalles sobre los datos de entrenamiento del modelo base: no indica numero de tokens, composicion del corpus ni si hubo fases de RLHF o DPO. Para esos datos hay que remitirse al paper de referencia (arxiv:2510.25741) y a la ficha original de ByteDance. La variante aqui descrita no anade entrenamiento: la cuantizacion aplica el formato affine de 8 bits de MLX a todas las matrices, embeddings incluidos, manteniendo las normas intactas. El autor reporta una coincidencia del 98 % en el siguiente token mas probable respecto al original (2.073 de 2.112 palabras en ingles, y 759 de 759 cuando el original asigna mas de 0,5 de probabilidad) y una desviacion media inferior a un punto porcentual en la probabilidad de ese token.

## Capacidades

- Generacion de texto y conversacion multirrespondo (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento iterativo mediante las cuatro pasadas del bucle del modelo.
- Codigo y matematicas: capacidad inferida por el tipo de modelo, no documentada explicitamente en la model card.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible; la unica evaluacion mencionada se hizo sobre texto en ingles.
- Capacidad especial: arquitectura de bucle, que permite inspeccionar el efecto de cada pasada.

## Casos de uso

- Inspeccion de redes pequenas en el navegador: el modelo fue cuantizado especificamente para Microtome, una herramienta que permite explorar pesos y activaciones de modelos pequenos desde el navegador; al ocupar 1,5 GB, carga con menos presion de memoria.
- Investigacion sobre arquitecturas de bucle: permite estudiar como varian las prediciones entre pasadas sin el coste de memoria del modelo en fp16/bf16 (2,9 GB), en un entorno MLX.
- Prototipado rapido de generacion de texto en Apple Silicon: al estar en formato MLX y pesar menos de 2 GB, se puede integrar en pruebas locales de escritorio en equipos con 8 GB de RAM unificada.
- Experimentos de fidelidad de cuantizacion: el autor ofrece una metodologia de evaluacion (2.112 palabras, coincidencia del siguiente token del 98 %) que sirve de base para replicar comparativas entre cuantizaciones.
- Educacion y demostraciones de arquitecturas looped: su tamano permite explicar el mecanismo de bucle en un portatil sin necesidad de GPU de datacenter.
- Validacion de flujos de MLX: usable como pieza de prueba en pipelines que verifiquen carga de safetensors, cuantizacion affine y ejecucion con el motor de MLX antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada por el autor es la fidelidad de la cuantizacion: coincidencia del siguiente token mas probable en 2.073 de 2.112 palabras (98 %) y en 759 de 759 casos con probabilidad superior a 0,5 en el original, con una desviacion media inferior a un punto porcentual en la probabilidad de ese token.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 1,5 GB en 8 bits; con overhead de activaciones y KV cache se requiere previsiblemente entre 2 y 3 GB de memoria unificada o de GPU, aunque el autor no publica cifras de inferencia.
- GPU recomendadas: Apple Silicon (formato MLX); no se documenta soporte para GPU NVIDIA, AMD ni TPU.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; no hay datos para GPUs de consumo NVIDIA, ya que el formato MLX no es compatible con CUDA.
- Opciones de despliegue: el autor indica que solo se ha ejecutado con el motor de Microtome y no con `mlx-lm` ni `transformers`. Se desaconseja asumir compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Ouro-1.4B-MLX-8bit | 1,4 B | no disponible | Apache 2.0 | safetensors MLX 8 bits, repo de 1,5 GB |
| ByteDance/Ouro-1.4B (original) | 1,4 B | no disponible | Apache 2.0 | safetensors en precision completa (2,9 GB) |
| Alternativas de 1-2 B en MLX | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el modelo base ByteDance/Ouro-1.4B: misma arquitectura y licencia, pero mayor peso (2,9 GB frente a 1,5 GB) y ejecucion sin cuantizar. No se dispone de datos para comparar contra otros modelos pequenos con arquitectura de bucle o contra alternativas cuantizadas en MLX.

## Limitaciones y advertencias

- La cuantizacion es lossy: aunque la coincidencia del siguiente token es del 98 %, existe un 2 % de discrepancias y una desviacion media de hasta un punto en las probabilidades.
- Compatibilidad restringida: el modelo solo se ha probado con el motor de Microtome, no con `mlx-lm` ni `transformers`; el campo `auto_map` se elimino de `config.json`, por lo que no funcionara con cargadores que lo esperen.
- Plataforma: el formato affine de 8 bits de MLX solo se ejecuta en el ecosistema MLX (Apple Silicon); no hay versiones GGUF ni CUDA.
- Riesgo de alucinacion: no evaluado en la informacion disponible; todo modelo generativo de 1,4 B presenta riesgo de alucinacion en tareas abiertas.
- Sesgos: no documentados; el modelo base procede de ByteDance y no se publican analisis de sesgo.
- Idioma: la evaluacion de fidelidad se hizo solo en ingles; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales, pero el modelo se distribuye sin garantias y el autor de esta cuantizacion no es el autor original.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en produccion.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni el consumo de VRAM.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/mrwhoisthis/Ouro-1.4B-MLX-8bit
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Paper de referencia: https://huggingface.co/papers/2510.25741
