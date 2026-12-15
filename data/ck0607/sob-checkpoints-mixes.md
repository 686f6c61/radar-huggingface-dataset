# CK0607/sob-checkpoints-mixes

## Resumen

`CK0607/sob-checkpoints-mixes` es un repositorio de checkpoints experimentales derivados de la familia Qwen3.5, publicado por el usuario CK0607 en Hugging Face. No se trata de un modelo unico, sino de una coleccion de exports independientes (mezclas, "soups" de pesos y variantes de ajuste) organizados en carpetas, cada una con su propio fichero `model.safetensors` o shard. El autor lo describe explicitamente como checkpoints de investigacion cuya idoneidad para produccion no ha sido evaluada.

El repositorio ocupa 87,2 GB en total y contiene diez ficheros de pesos en formato safetensors, incluyendo variantes etiquetadas como R1, R2, "soup4", "overfit", "apprentice" y "shuffled". La nomenclatura sugiere experimentos de mezcla de checkpoints (weight averaging/model soup) y posiblemente destilacion o aprendizaje por imitacion de un modelo de razonamiento, pero la model card no aporta detalles sobre el proceso.

Su relevancia es limitada fuera de un contexto de investigacion: no hay pipeline declarado, ni licencia, ni idiomas, ni resultados de evaluacion publicados. Es util unicamente como material de estudio para quien quiera inspeccionar mezclas de checkpoints Qwen3.5 y reproducir experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (algunos en un solo fichero, otros en 2 shards) |

## Arquitectura y entrenamiento

La model card indica que se trata de checkpoints experimentales de Qwen3.5, pero no especifica la arquitectura concreta (densa o MoE), el numero de parametros, la longitud de contexto ni la composicion del dataset de entrenamiento. Los nombres de carpeta sugieren distintas tecnicas: `M1-half-R1`, `M2-R1x35-R2x25` y `M3-R1x30` apuntan a mezclas ponderadas de checkpoints; `S4-SOB-9b-soup4` parece un model soup de cuatro miembros sobre una variante de 9B; `S4-q4b-overfit` y `S4-q9b-overfit` sugieren ajustes con sobreajuste sobre variantes de 4B y 9B; `T9-R1-apprentice` y `T9-R1-shuffled` sugieren experimentos de destilacion o reordenamiento de datos.

No se documenta si hubo RLHF, DPO, SFT ni que volumen de tokens se utilizo. Tampoco se describen innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.). El repositorio incluye un fichero `SHA256SUMS` con los digests de cada peso para verificar integridad.

## Capacidades

- Generacion de texto: heredada de la familia Qwen3.5, aunque no verificada en estos checkpoints.
- Razonamiento: los nombres con sufijo R1/R2 sugieren checkpoints orientados a razonamiento, sin evaluacion publicada.
- Codigo y matematicas: no disponible; no hay benchmarks ni ejemplos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion sobre mezcla de checkpoints (model soup): comparar `M1`, `M2`, `M3` y `S4-SOB-9b-soup4` para estudiar como el promedio ponderado de pesos afecta a la perdida y a la generacion, usando cada carpeta como ruta de modelo independiente.
- Estudio de sobreajuste: los checkpoints `S4-q4b-overfit` y `S4-q9b-overfit` permiten analizar curvas de sobreajuste en variantes de 4B y 9B frente a sus bases.
- Experimentos de destilacion o imitacion: `T9-R1-apprentice` y `T9-R1-shuffled` sirven para evaluar si el orden de los datos de entrenamiento afecta al aprendizaje de un modelo profesor R1.
- Reproducibilidad de pesos: el fichero `SHA256SUMS` permite verificar integridad en pipelines de evaluacion internos.
- Analisis de robustez: comparar `T9-R1-shuffled` frente a `T9-R1-apprentice` para medir sensibilidad al orden de datos.
- Base para fine-tuning posterior: cualquiera de los checkpoints puede servir como punto de partida en un pipeline de SFT propio, siempre que se respete la licencia heredada de Qwen3.5 (no declarada en este repo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repo pesa 87,2 GB repartidos en diez ficheros; los checkpoints de la serie S4 (4B y 9B) requeririan aproximadamente 8-18 GB en fp16/bf16, y los T9 (probablemente 9B) alrededor de 18 GB en bf16. Los M1/M2/M3 no tienen tamano declarado.
- GPU recomendadas: no disponible. Para variantes de 9B en bf16 se necesitaria al menos una GPU de 24 GB (RTX 4090, A10, L4); para las variantes mayores, A100 40/80 GB o H100.
- Cabe en GPU consumer: probablemente si para las variantes S4 de 4B y 9B en cuantizacion 4-bit, pero no confirmado.
- Opciones de despliegue: al estar en safetensors, seria compatible con vLLM, TGI y transformers; para llama.cpp/Ollama habria que convertir a GGUF, lo cual no esta documentado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CK0607/sob-checkpoints-mixes | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3.5 (base oficial) | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| Model soups de Qwen (comunidad) | variable | variable | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Checkpoints de investigacion: el propio autor advierte que no se ha evaluado su rendimiento ni su idoneidad para produccion.
- Sin licencia declarada: no se puede asumir uso comercial; la licencia heredada de Qwen3.5 deberia verificarse antes de cualquier despliegue.
- Sin idiomas declarados: no se puede garantizar soporte multilingue.
- Riesgo de alucinacion: no evaluado; al ser mezclas de pesos sin validacion, el comportamiento puede degradarse respecto al modelo base.
- Sobreajuste probable en los checkpoints etiquetados como `overfit`.
- Sin pipeline ni configuracion de tokenizer documentada: es necesario descargar cada carpeta como ruta de modelo independiente y aportar el tokenizer correspondiente.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Tamano total de 87,2 GB: requiere espacio en disco considerable y descarga selectiva por carpeta.

## Enlaces

- Hugging Face: https://huggingface.co/CK0607/sob-checkpoints-mixes
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
