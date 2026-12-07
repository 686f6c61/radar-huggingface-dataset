# kowanietz/Qwen3-4B-RepeatedSFT-FullFT-2e-5

## Resumen

Qwen3-4B-RepeatedSFT-FullFT-2e-5 es un checkpoint de ajuste fino completo (full fine-tuning, no LoRA) realizado por el usuario kowanietz sobre el modelo base Qwen/Qwen3-4B-Base. Forma parte de un estudio en curso sobre ajuste fino supervisado repetido (repeated SFT) sobre un subconjunto fijo de 3.198 trazas de razonamiento extraidas del dataset allenai/Dolci-Think-SFT-7B. No se trata de un modelo nuevo con arquitectura propia, sino de una variante afinada del transformer denso de 4.022 millones de parametros de Qwen3.

El interes del modelo es metodologico: el autor publica checkpoints intermedios de las epocas 1, 2, 4 y 8 (siendo la 8 la revision por defecto), lo que permite estudiar el efecto del sobreentrenamiento repetido sobre los mismos datos y observar fenomenos como la degradacion o el sobreajuste en tareas de razonamiento. El entrenamiento se realizo con FSDP2 sobre 4 GPU en precision mixta BF16, con un learning rate de 2e-5 y un tamano de lote efectivo de 4.

Al estar construido sobre Qwen3-4B-Base, hereda la ventana de contexto nativa de la familia Qwen3 (32.768 tokens en el modelo base, ampliable mediante YaRN) y la licencia Apache 2.0. Es relevante para investigadores que quieran reproducir estudios de SFT repetido o disponer de un checkpoint de razonamiento de 4B parametros con licencia permisiva. El informe tecnico y el codigo de reproduccion se publicaran segun el autor, pero a fecha de la informacion disponible no estan liberados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), decoder-only, con atencion por cabezas QK-Norm y RoPE |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-4B-Base; ampliable a 131.072 con YaRN (segun la familia Qwen3) |
| Tipos de cuantizacion | no especificados en la model card; al ser safetensors FP16 es convertible a GGUF/AWQ/GPTQ mediante herramientas estandar |
| Idiomas soportados | no disponibles en la model card (heredados de Qwen3-Base, multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exportados como FP16 standalone) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only denso de 4.022 millones de parametros con las innovaciones propias de la familia Qwen3: QK-Norm en las cabezas de atencion, embeddings RoPE y un tokenizer multilingue. El ajuste realizado es un full fine-tuning (todos los pesos actualizados) sobre un subconjunto fijo de 3.198 trazas de razonamiento de Dolci-Think-SFT-7B, un dataset de SFT con trazas de pensamiento de AllenAI.

La configuracion de entrenamiento documentada incluye learning rate 2e-5, FSDP2 sobre 4 GPU, precision mixta BF16, batch efectivo de 4 y semilla 42. El autor publica checkpoints tras las epocas 1, 2, 4 y 8, siendo la 8 la revision por defecto. No se documenta el uso de RLHF, DPO ni decodificacion especulativa; el objetivo declarado es estudiar el efecto del SFT repetido sobre los mismos datos, un fenomeno relevante para entender el sobreajuste en tareas de razonamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredado del ajuste sobre trazas de tipo think de Dolci-Think-SFT-7B.
- Razonamiento matematico y logico basico, condicionado a la calidad de las 3.198 trazas de entrenamiento.
- Generacion de codigo, aunque el dataset de SFT esta centrado en razonamiento y no en codigo especifico.
- Capacidades multilingues heredadas del modelo base Qwen3 (no verificadas en esta variante).
- Soporte de conversacion multi-turno mediante plantilla de chat de Qwen3.
- No se documenta soporte explicito de tool calling, function calling ni modo agente en la model card.
- No se documenta vision ni audio (modelo solo texto).

## Casos de uso

- Investigacion sobre SFT repetido: el modelo permite comparar los checkpoints de las epocas 1, 2, 4 y 8 para medir degradacion o sobreajuste sobre las mismas trazas, gracias a que el autor publica cada revision por separado.
- Reproduccion de estudios de razonamiento: al estar construido sobre un dataset publico (Dolci-Think-SFT-7B) y con semilla fija, sirve como linea base reproducible para experimentos de ajuste fino.
- Generacion de cadenas de razonamiento en castellano o ingles: el ajuste sobre trazas de pensamiento permite obtener respuestas con pasos intermedios explicitos, util para prototipos de tutoria o explicabilidad.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo de 4B en FP16, se puede cuantizar a GGUF Q4 o AWQ y medir la perdida de calidad en tareas de razonamiento frente al checkpoint original.
- Fine-tuning posterior (continued pretraining o nuevas rondas de SFT): el checkpoint sirve como punto de partida para experimentos que comparen partir del base frente a partir de un modelo ya ajustado.
- Despliegue en entornos con recursos limitados: con 4B parametros cabe en GPU de consumo (por ejemplo, RTX 4090) en cuantizacion de 8 o 4 bits, lo que permite servir un modelo de razonamiento con licencia Apache 2.0 en infraestructura propia.
- Analisis de alucinacion y sobreajuste: comparar las salidas de las distintas epocas permite estudiar como el SFT repetido afecta a la fidelidad factual y a la diversidad de respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos; el autor indica que el informe tecnico se publicara tras la publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB solo para pesos, mas overhead de KV cache y activaciones (en torno a 10-12 GB en total con contexto moderado).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y serving a gran escala; L40S o RTX 6000 Ada para serving en FP16; RTX 4090 o RTX 3090 para inferencia en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8/4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (etiqueta endpoints_compatible), vLLM, llama.cpp/Ollama tras conversion a GGUF, y TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-FullFT-2e-5 | 4,02B | 32.768 (ampliable) | Apache 2.0 | SFT repetido sobre 3.198 trazas de razonamiento |
| Qwen/Qwen3-4B-Base | 4,02B | 32.768 | Apache 2.0 | Modelo base sin ajuste instructivo |
| Qwen/Qwen3-4B (instruct) | 4,02B | 32.768 | Apache 2.0 | Ajuste instructivo oficial con RLHF |
| allenai/Olmo-3-7B-Instruct (referencia de Dolci) | 7B | 32.768 | Apache 2.0 | Modelo instructivo con dataset Dolci |

La comparativa directa con benchmarks no es posible porque el autor no ha publicado metricas. Frente al Qwen3-4B instruct oficial, esta variante se diferencia por el dataset de SFT (trazas de razonamiento de Dolci) y por el estudio de repeticion de epocas, no por una mejora declarada de capacidades.

## Limitaciones y advertencias

- Modelo de investigacion: es un checkpoint de un estudio en curso, no un modelo instructivo pulido; puede presentar respuestas menos alineadas que el Qwen3-4B instruct oficial.
- Riesgo de sobreajuste: el entrenamiento repite las mismas 3.198 trazas hasta 8 epocas, lo que puede provocar memorizacion y degradacion de la diversidad de respuestas; conviene evaluar cada checkpoint.
- Sesgos: hereda los sesgos del dataset Dolci-Think-SFT-7B y del modelo base Qwen3, no documentados en la model card.
- Alucinacion: no se han publicado evaluaciones de fidelidad factual; el ajuste sobre trazas de razonamiento no garantiza correccion.
- Idiomas: la model card no especifica idiomas soportados; el dataset de SFT esta mayoritariamente en ingles, por lo que el rendimiento en castellano no esta verificado.
- Tool calling y agentes: no documentados; no se recomienda asumir soporte de function calling.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B-Base conviene revisar las condiciones del modelo base y del dataset Dolci-Think-SFT-7B.
- Reproducibilidad: el codigo y el informe tecnico no estan publicados a fecha de la informacion disponible, lo que limita la verificacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-FullFT-2e-5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto de entrenamiento: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing (NIC): https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre (JSC): https://www.fz-juelich.de/en/jsc
