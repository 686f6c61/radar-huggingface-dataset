# kowanietz/Qwen3-4B-RepeatedSFT-LoRA-1e-4

## Resumen

Qwen3-4B-RepeatedSFT-LoRA-1e-4 es un adaptador LoRA publicado por el usuario kowanietz (sin organizacion asociada en la informacion disponible) sobre el modelo base Qwen/Qwen3-4B-Base. No se trata de un modelo completo, sino de un conjunto de checkpoints de ajuste supervisado (SFT) resultantes de un estudio en curso sobre el efecto del entrenamiento repetido con multiples epocas sobre un subconjunto fijo de 3.198 trazas de razonamiento extraidas de Dolci-Think-SFT-7B. El repositorio ocupa 1,3 GB y contiene los pesos del adaptador en formato safetensors con precision FP32.

El interes del artefacto es metodologico mas que de producto: permite reproducir y analizar como evoluciona el comportamiento del modelo (especialmente en tareas de razonamiento) a lo largo de 1, 2, 4, 8 y 16 epocas de SFT con una tasa de aprendizaje fija de 1e-4, rango LoRA 32 y semilla 42. El checkpoint por defecto es `epoch-08`. Los adaptadores se entrenaron ademas con cuatro filas de embeddings de tokens estructurales, un detalle relevante para quien quiera replicar el experimento.

Al estar construido sobre Qwen3-4B-Base, hereda la arquitectura y el contexto del modelo base, pero el adaptador no incorpora por si mismo una model card con especificaciones de inferencia, idiomas o benchmarks. La licencia declarada es Apache 2.0. El autor anuncia que el informe tecnico y el codigo de reproduccion se publicaran en el momento de la publicacion del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Base |
| Parametros totales | Adaptador LoRA: no disponible; modelo base: 4B (aproximado, segun nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; los adaptadores se publican en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT), libreria peft |
| Rango LoRA / alpha | 32 / 32 |
| Learning rate | 1e-4 |
| Batch efectivo | 4 |
| Semilla | 42 |
| Epocas publicadas | 1, 2, 4, 8 (por defecto), 16 |
| Dataset de entrenamiento | allenai/Dolci-Think-SFT-7B (subconjunto de 3.198 trazas); dakopi/dolci_think__train_3200 |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El entrenamiento consiste en SFT con LoRA de rango 32 y alpha 32, tasa de aprendizaje 1e-4, batch efectivo 4 y semilla 42, sobre un subconjunto fijo de 3.198 trazas de razonamiento procedentes de Dolci-Think-SFT-7B (y su variante dakopi/dolci_think__train_3200). El estudio repite el mismo ajuste durante 1, 2, 4, 8 y 16 epocas y publica un checkpoint por cada hito, lo que permite analizar el sobreajuste y la degradacion o mejora del razonamiento con el entrenamiento repetido.

Una innovacion destacable del montaje es que, ademas de los parametros LoRA, se entrenan cuatro filas de embeddings correspondientes a tokens estructurales. Los adaptadores conservan su precision original en FP32. No se especifica en la informacion disponible el numero total de tokens vistos, la composicion exacta del dataset mas alla de su origen, ni si hubo fases de RLHF o DPO posteriores. El autor indica que el informe tecnico y el codigo de reproduccion se publicaran junto con la publicacion del estudio, y agradece el tiempo de computo del John von Neumann Institute for Computing (NIC) en el supercomputador JURECA del Jülich Supercomputing Centre (JSC).

## Capacidades

- Generacion de texto y razonamiento: el ajuste se realiza sobre trazas de tipo "think" de Dolci-Think-SFT-7B, por lo que el adaptador esta orientado a producir cadenas de razonamiento antes de la respuesta (etiquetas think).
- Razonamiento multi-paso: el dataset de entrenamiento esta compuesto por trazas de razonamiento, lo que favorece respuestas con pasos intermedios explicitos.
- Generacion de codigo y matematicas: no se documenta de forma especifica en la model card; la cobertura dependera de la composicion del subconjunto de Dolci-Think-SFT-7B, que no se detalla.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el adaptador no declara idiomas.
- Capacidades especiales (vision, audio, thinking mode): solo el modo de razonamiento implicito del dataset; no se declaran vision ni audio.
- Variantes por epoca: cinco checkpoints (1, 2, 4, 8 y 16 epocas) que permiten seleccionar el punto de ajuste segun el equilibrio deseado entre adaptacion y sobreajuste.

## Casos de uso

- Estudio de sobreajuste en SFT: comparar las salidas de los checkpoints de 1, 2, 4, 8 y 16 epocas sobre el mismo conjunto de prompts para medir como evoluciona la calidad del razonamiento y donde aparece la degradacion. Es el uso principal para el que se publica el artefacto.
- Reproduccion de experimentos de razonamiento: cargar el adaptador con PEFT sobre Qwen3-4B-Base y replicar el protocolo (rango 32, lr 1e-4, batch 4, semilla 42) para validar resultados de estudios sobre entrenamiento repetido.
- Analisis de trazas de razonamiento: usar el checkpoint `epoch-08` para generar cadenas de razonamiento sobre problemas de tipo logico o matematico y estudiar su estructura, longitud y coherencia.
- Base para ajustes posteriores: partir del adaptador ya ajustado en razonamiento y aplicar un segundo SFT o DPO especifico de dominio, aprovechando que los pesos estan en FP32 y son compatibles con el ecosistema PEFT.
- Investigacion sobre embeddings estructurales: el entrenamiento de cuatro filas de embeddings de tokens estructurales permite estudiar el efecto de ajustar embeddings especificos junto con LoRA en modelos pequeños.
- Docencia y formacion: servir como ejemplo reproducible y de bajo coste (adaptador de 1,3 GB sobre un modelo de 4B) para explicar SFT con LoRA, seleccion de checkpoints y evaluacion de razonamiento en un entorno academico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B-Base en FP16 requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 4 bits, alrededor de 3-4 GB. El adaptador LoRA anade una cantidad marginal (repo de 1,3 GB en FP32, menos al cargarse en precision de inferencia).
- GPU recomendadas: A100, H100 o L40S para despliegues concurrentes; RTX 4090, RTX 3090 o RTX 4080 para uso individual en FP16.
- GPU de consumo: si, cabe en GPUs consumer con al menos 8-10 GB de VRAM en FP16 (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de 6-8 GB si se cuantiza el modelo base a 4 bits.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM con soporte de adaptadores LoRA; llama.cpp u Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; TGI con adaptadores si la version lo soporta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-LoRA-1e-4 | ~4B (base) + LoRA r32 | No disponible | Adaptador LoRA SFT | Apache 2.0 | Hugging Face (42 descargas) |
| Qwen/Qwen3-4B-Base | ~4B | No disponible en esta ficha | Modelo base preentrenado | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (instruct) | ~4B | No disponible en esta ficha | Modelo instruct ajustado | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de razonamiento sobre Qwen3-4B (genericos) | ~4B (base) + LoRA | Depende del autor | LoRA SFT | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparacion se limita a parametros, tipo de artefacto y licencia.

## Limitaciones y advertencias

- No es un modelo completo: requiere cargar Qwen3-4B-Base y aplicar el adaptador con PEFT; no puede usarse de forma autonoma sin el modelo base.
- Sesgos conocidos: no documentados; al derivar de Qwen3-4B-Base y de Dolci-Think-SFT-7B, puede heredar los sesgos de ambos, pero no se cuantifican en la informacion disponible.
- Riesgo de alucinacion: no evaluado; el ajuste sobre trazas de razonamiento no garantiza veracidad de las cadenas generadas.
- Limitaciones de contexto e idioma: no declaradas para el adaptador; dependen del modelo base y no se especifican en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de un despliegue en produccion.
- Estado del artefacto: estudio en curso; el informe tecnico y el codigo de reproduccion aun no se han publicado, por lo que la evaluacion independiente es limitada.
- Checkpoint por defecto: `epoch-08`; usar otras revisiones (`epoch-01`, `epoch-02`, `epoch-04`, `epoch-16`) cambia el comportamiento y puede aumentar el sobreajuste.
- Baja adopcion: 42 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- Precision de los adaptadores: FP32, lo que aumenta el uso de memoria frente a adaptadores en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-LoRA-1e-4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Dataset secundario: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing (NIC): https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre (JSC): https://www.fz-juelich.de/en/jsc
