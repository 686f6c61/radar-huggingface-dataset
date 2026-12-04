# kowanietz/Qwen3-4B-RepeatedSFT-LoRA-2e-4

## Resumen

Qwen3-4B-RepeatedSFT-LoRA-2e-4 es un adaptador LoRA publicado por el usuario kowanietz sobre el modelo base Qwen/Qwen3-4B-Base. No se trata de un modelo completo, sino de un conjunto de checkpoints de pesos de bajo rango (rank 32) entrenados mediante ajuste fino supervisado (SFT) sobre un subconjunto fijo de 3.198 trazas de razonamiento extraidas del dataset Dolci-Think-SFT-7B. El objetivo declarado por el autor es servir como material de un estudio en curso sobre el efecto del SFT repetido (multiples epocas sobre el mismo subconjunto de datos) en las capacidades de razonamiento del modelo base.

El adaptador es relevante para investigadores que estudian el sobreajuste controlado y la degradacion o mejora de capacidades de razonamiento tras ciclos repetidos de SFT. Al mantener fijo el dataset y variar unicamente el numero de epocas (1, 2, 4 y 8), el autor ofrece un conjunto de checkpoints comparables que permiten aislar el efecto de la repeticion de datos. El modelo base Qwen3-4B-Base es un transformer denso de 4.000 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN, segun la documentacion oficial de Qwen3, aunque no se confirma en la model card de este adaptador).

La licencia del adaptador es Apache 2.0, heredada del modelo base. El repositorio ocupa 1,1 GB y contiene los pesos LoRA en formato safetensors junto con las filas de embedding de tokens estructurales que el autor entrena adicionalmente. No se han publicado resultados de benchmarks ni la model card documenta el rendimiento del adaptador en tareas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Base |
| Parametros totales | 4.000 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen3-4B soporta 32.768 tokens nativos |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en FP32 segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere cargar el modelo base Qwen/Qwen3-4B-Base |
| Rango LoRA | 32 |
| Alpha LoRA | 32 |
| Learning rate | 2e-4 |
| Batch size efectivo | 4 |
| Semilla de entrenamiento | 42 |
| Checkpoints | epoch-01, epoch-02, epoch-04, epoch-08 (por defecto) |
| Dataset de entrenamiento | 3.198 trazas de razonamiento de allenai/Dolci-Think-SFT-7B (subconjunto dakopi/dolci_think__train_3200) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only denso de 4.000 millones de parametros. El entrenamiento consiste en SFT con LoRA de rango 32 y alpha 32, learning rate 2e-4, batch size efectivo de 4 y semilla fija 42. El autor indica que, ademas de los parametros LoRA, se entrenan cuatro filas de embedding de tokens estructurales, presumiblemente los tokens especiales que delimitan las etiquetas think empleadas en el formato de razonamiento de Dolci-Think-SFT-7B. Los adaptadores conservan su precision original en FP32.

El dataset de entrenamiento es un subconjunto fijo de 3.198 trazas de razonamiento (el autor menciona 3.198, mientras que el nombre del dataset secundario sugiere 3.200; la discrepancia no se explica en la model card). Se publican checkpoints tras 1, 2, 4 y 8 epocas sobre exactamente los mismos datos, lo que convierte al repositorio en un experimento controlado sobre repeticion de SFT. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El informe tecnico y el codigo de reproduccion se anuncian para el momento de la publicacion, pero no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada por el adaptador LoRA sobre el modelo base Qwen3-4B-Base.
- Razonamiento en formato de trazas (etiquetas think), heredado del dataset Dolci-Think-SFT-7B.
- Capacidades del modelo base Qwen3-4B: generacion de texto, codigo, matematicas y comprension multilingue (no verificadas especificamente para este adaptador).
- Soporte de tool calling y function calling: no documentado en la model card; depende de las capacidades del modelo base y del formato de entrenamiento.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas para el adaptador; los idiomas del modelo base Qwen3 incluyen chino e ingles principalmente.
- Capacidades especiales (modo thinking, vision, audio): solo razonamiento textual con etiquetas think; sin vision ni audio.

## Casos de uso

- Estudio academico del sobreajuste por repeticion de datos: comparar los checkpoints epoch-01, epoch-02, epoch-04 y epoch-08 sobre el mismo conjunto de evaluacion permite medir como evoluciona la capacidad de razonamiento y la perplejidad al repetir SFT sobre un subconjunto fijo de 3.198 trazas.
- Reproduccion de experimentos de SFT con LoRA: el autor fija semilla 42, learning rate 2e-4 y rango 32, lo que facilita replicar el entrenamiento en entornos con una sola GPU consumer.
- Analisis de olvido catastrofico: al disponer de checkpoints intermedios, se puede evaluar en que epoca el adaptador pierde capacidades del modelo base en tareas fuera del dominio de razonamiento.
- Prototipado de asistentes de razonamiento en local: el adaptador se carga sobre Qwen3-4B-Base, un modelo que cabe en GPUs consumer con cuantizacion, para experimentar con trazas de razonamiento en entornos sin infraestructura cloud.
- Investigacion sobre tokens estructurales: el entrenamiento de cuatro filas de embedding adicionales permite estudiar el impacto de adaptar los tokens delimitadores de razonamiento en el proceso de SFT.
- Base para experimentos de curricula de datos: el checkpoint epoch-08 puede servir como punto de partida para estudiar si el SFT repetido mejora o degrada la calidad de las trazas generadas en tareas de matematicas y logica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluaciones de razonamiento para ninguno de los checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en FP16 requiere aproximadamente 8 GB de VRAM; en cuantizacion de 4 bits (GGUF Q4_K_M) se reduce a unos 2,5-3 GB. El adaptador LoRA en FP32 anade un consumo marginal, no cuantificado en la model card.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite cargar el modelo base en FP16 con margen; una RTX 4060 Ti (16 GB) o RTX 4070 (12 GB) es suficiente para cuantizaciones de 4 u 8 bits.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: el adaptador es compatible con PEFT y, por tanto, con vLLM (soporte de adaptadores LoRA), TGI, llama.cpp (previa conversion del adaptador a GGUF) y Ollama (previa fusion del adaptador con el modelo base y conversion). No se documenta compatibilidad especifica en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-LoRA-2e-4 (este) | 4.000 M (base) + LoRA r=32 | no disponible (base: 32.768) | Adaptador LoRA sobre Qwen3-4B-Base | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4.000 M | 32.768 (extensible a 131.072 con YaRN) | Transformer denso | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4.000 M | 32.768 (extensible) | Transformer denso con post-entrenamiento | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3.210 M | 131.072 | Transformer denso | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para el adaptador. Frente a Qwen3-4B-Base, este adaptador anade SFT sobre trazas de razonamiento; frente a Qwen3-4B (instruct), carece del post-entrenamiento completo de alineacion. Frente a Llama 3.2 3B, el modelo base Qwen3-4B ofrece mayor contexto nativo y licencia Apache 2.0 mas permisiva.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen3-4B-Base y aplicar el adaptador LoRA; no puede usarse de forma aislada.
- Entrenado sobre un subconjunto pequeno (3.198 trazas) de un unico dataset de razonamiento; el riesgo de sobreajuste es alto, especialmente en el checkpoint epoch-08.
- El SFT repetido puede degradar capacidades generales del modelo base (olvido catastrofico); no se han publicado evaluaciones que cuantifiquen este efecto.
- No se documentan los idiomas soportados ni el comportamiento multilingue del adaptador.
- Riesgo de alucinacion inherente al modelo base y potencialmente acentuado por el entrenamiento en un dominio estrecho de trazas de razonamiento.
- No hay benchmarks publicados, por lo que no se puede verificar la calidad de las respuestas frente al modelo base o a Qwen3-4B instruct.
- La model card menciona 3.198 trazas mientras que el nombre del dataset secundario sugiere 3.200; la discrepancia no esta aclarada.
- El informe tecnico y el codigo de reproduccion estan pendientes de publicacion; sin ellos, la reproducibilidad del experimento no esta garantizada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-LoRA-2e-4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto de entrenamiento: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- Libreria PEFT: https://github.com/huggingface/peft
