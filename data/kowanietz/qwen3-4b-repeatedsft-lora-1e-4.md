# kowanietz/Qwen3-4B-RepeatedSFT-LoRA-1e-4

## Resumen

Qwen3-4B-RepeatedSFT-LoRA-1e-4 es un adaptador LoRA de investigación publicado por el usuario kowanietz sobre el modelo base Qwen3-4B-Base de Alibaba Qwen. No se trata de un modelo completo, sino de un conjunto de checkpoints de ajuste supervisado (SFT) que documentan un estudio sobre el efecto del entrenamiento repetido (multiples epocas) sobre un subconjunto fijo de trazas de razonamiento. El objetivo es analizar como evoluciona el comportamiento del modelo al someterlo a ciclos sucesivos de SFT sobre los mismos datos.

El adaptador se entrena con rango LoRA 32, alpha 32, learning rate 1e-4, batch efectivo 4 y semilla 42, sobre 3.198 trazas de razonamiento extraidas de Dolci-Think-SFT-7B. Se publican cinco revisiones correspondientes a las epocas 1, 2, 4, 8 (por defecto) y 16, lo que permite comparar el deterioro o la mejora del razonamiento a medida que se repiten las pasadas sobre el mismo dataset.

Su relevancia es metodologica: sirve como referencia para estudiar sobreajuste, olvido catastrofico y estabilidad del razonamiento en modelos pequenos (4B parametros) sometidos a SFT repetido. El repositorio ocupa 1,3 GB y acumula 27 descargas en el momento de la consulta. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en FP32; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento utiliza LoRA con rango 32 y alpha 32, learning rate 1e-4, batch efectivo 4 y semilla 42. Ademas de los parametros LoRA, se entrenan cuatro filas de embeddings de tokens estructurales, un detalle poco habitual que sugiere un ajuste fino de tokens especiales (probablemente relacionados con las etiquetas think del formato de razonamiento). Los adaptadores conservan su precision original en FP32.

El dataset de entrenamiento es un subconjunto fijo de 3.198 trazas de razonamiento derivadas de allenai/Dolci-Think-SFT-7B (y su version dakopi/dolci_think__train_3200). El diseno experimental consiste en repetir el SFT sobre exactamente los mismos datos durante 1, 2, 4, 8 y 16 epocas, publicando un checkpoint por cada hito. No se documenta el uso de RLHF ni DPO; es SFT puro. El informe tecnico y el codigo de reproduccion se anuncian para su publicacion futura, por lo que los detalles sobre composicion exacta del dataset, tokens totales vistos y criterios de evaluacion no estan disponibles.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base y reforzados por las trazas de razonamiento del SFT.
- Razonamiento explicito con etiquetas think, segun el formato de Dolci-Think-SFT-7B.
- Generacion de codigo y matematicas, en la medida en que el modelo base Qwen3-4B-Base las soporte.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: parcial, limitado al razonamiento textual; no se documentan capacidades de agente.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode nativo): no disponible; el adaptador no anade modalidades.

## Casos de uso

- Estudio de sobreajuste en SFT repetido: comparar los checkpoints de las epocas 1, 2, 4, 8 y 16 sobre el mismo conjunto de evaluacion para medir degradacion de razonamiento y olvido catastrofico.
- Reproduccion de experimentos academicos: el adaptador y la configuracion (rango, alpha, lr, semilla) permiten replicar el estudio en otras GPU y verificar la estabilidad de los resultados.
- Analisis de adaptadores de bajo rango: evaluar como afecta el rango 32 y alpha 32 al rendimiento en tareas de razonamiento frente a configuraciones alternativas.
- Investigacion sobre tokens estructurales: las cuatro filas de embeddings entrenadas permiten estudiar el efecto del ajuste de tokens especiales en el formato de razonamiento.
- Base para experimentos de destilacion o mezcla de adaptadores: los checkpoints intermedios sirven como punto de partida para tecnicas de model merging o interpolacion de pesos.
- Docencia y formacion: ejemplo reproducible de pipeline PEFT con LoRA sobre un modelo de 4B, util para ensenar ajuste eficiente de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base Qwen3-4B-Base. En FP16, aproximadamente 8 GB; en cuantizacion 8 bits, unos 4-5 GB; en 4 bits, unos 3 GB. El adaptador en si ocupa una fraccion minima de la VRAM.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en FP16 sin problemas.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores, especialmente con cuantizacion 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para el modelo base fusionado con el adaptador; llama.cpp y Ollama si se convierte el modelo fusionado a GGUF; transformers + peft para cargar el adaptador directamente.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-LoRA-1e-4 | 4B + LoRA | no disponible | Apache 2.0 | safetensors (PEFT) | Adaptador de investigacion sobre SFT repetido |
| Qwen/Qwen3-4B-Base | 4B | no disponible | Apache 2.0 | safetensors | Modelo base sin ajuste |
| Qwen/Qwen3-4B | 4B | no disponible | Apache 2.0 | safetensors | Version instruct/chat de referencia |
| Adaptadores LoRA SFT sobre Qwen3-4B (genericos) | 4B + LoRA | no disponible | variable | safetensors (PEFT) | Alternativas de la comunidad con objetivos similares |

La comparativa se limita a la familia Qwen3-4B porque no se dispone de datos de rendimiento del adaptador frente a otras alternativas. No se conocen modelos comparables directos con el mismo diseno experimental (SFT repetido con checkpoints por epoca).

## Limitaciones y advertencias

- Es un adaptador de investigacion, no un modelo listo para produccion; no se documentan evaluaciones de calidad ni de seguridad.
- Riesgo de sobreajuste severo en las epocas 8 y 16 al repetir el mismo subconjunto de 3.198 trazas; el checkpoint por defecto (epoca 8) puede no ser el mejor para uso general.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen3-4B-Base y del dataset Dolci-Think-SFT-7B.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el informe tecnico aun no se ha publicado.
- El adaptador entrena cuatro filas de embeddings estructurales; su efecto sobre el comportamiento del modelo no esta cuantificado.
- No se dispone de codigo de reproduccion ni de informe tecnico en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-LoRA-1e-4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Dataset secundario: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- Libreria PEFT: https://github.com/huggingface/peft
