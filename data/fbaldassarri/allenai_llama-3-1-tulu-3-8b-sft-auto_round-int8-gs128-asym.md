# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs128-asym

## Resumen

Este repositorio contiene una versión cuantizada a INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-SFT, un modelo de lenguaje conversacional derivado de Llama 3.1 8B y afinado por el Allen Institute for AI (AI2) como parte de la familia Tulu 3. La cuantización la ha realizado el usuario fbaldassarri mediante Intel AutoRound v0.16.1, aplicando cuantización de solo pesos (WoQ) con el algoritmo SignRound, 8 bits, tamaño de grupo 128 y esquema asimétrico.

El objetivo de esta variante es reducir el peso del modelo (el repo ocupa 11,4 GB frente a los aproximadamente 16 GB en bf16 del original) y permitir su inferencia en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost en la serie Core Ultra) mediante OpenVINO. Se trata, por tanto, de un artefacto de despliegue orientado a eficiencia en plataformas Intel, no de un modelo nuevo con capacidades adicionales.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de cuantización WoQ con AutoRound sobre un modelo instruct de 8B; por otro, advierte de que el artefacto tiene cero descargas y cero likes, no publica benchmarks de calidad tras la cuantización y su model card incluye telemetría de pérdida con valores a cero que no permiten validar la degradación real. El modelo base Tulu 3 SFT, en cambio, es un instruct conocido con licencia Apache 2.0 y contexto de 128 000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado a INT8 con AutoRound (WoQ, SignRound) |
| Parametros totales | 2.863.992.832 según safetensors del repo cuantizado (el modelo base Llama 3.1 8B tiene ~8 000 millones; el recuento del repo refleja los pesos empaquetados en INT8, no el número de parámetros lógicos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada para esta variante; el modelo base Llama 3.1 8B soporta 128 000 tokens |
| Tipos de cuantizacion | INT8, group size 128, asimetrica (sym=false), weights-only quantization |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato auto_round), compatible con transformers |
| Tamano del repositorio | 11,4 GB |
| Version de AutoRound | 0.16.1 |
| Calibracion | 128 muestras, seqlen 512, batch 4, 200 iteraciones, dispositivo CPU, dtype bfloat16 |
| Duracion de la cuantizacion | 24 039 s (400,7 min) |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atención por grupos (GQA), RoPE y tokenizador de 128 256 entradas, entrenado originalmente por Meta sobre del orden de 15 billones de tokens. Sobre esa base, AI2 aplicó el pipeline de Tulu 3, que combina ajuste supervisado (SFT) sobre datasets de instrucciones curados con etapas posteriores de preferencia en las variantes completas de la familia. Esta variante concreta es la SFT, es decir, el checkpoint tras el ajuste supervisado, sin las etapas de DPO/RLVR que sí incorporan otros miembros de Tulu 3.

La innovación de este repositorio no está en el entrenamiento sino en la compresión: AutoRound realiza una cuantización post-entrenamiento de solo pesos que aprende los parámetros de redondeo (escalas y offsets) mediante descenso de gradiente con SignSGD sobre un conjunto de calibración, en lugar de usar redondeo al más cercano. El proceso se ejecuta bloque a bloque (32 bloques en este modelo), con 200 iteraciones por bloque y 128 muestras de calibración de 512 tokens. No hay datos publicados sobre la composición exacta del dataset de calibración ni sobre la pérdida de calidad resultante.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat de Llama 3.1; la model card insiste en usar `apply_chat_template` y no prompts en crudo.
- Razonamiento e instrucciones generales heredadas del ajuste SFT de Tulu 3.
- Generación de código y matemáticas a nivel de un modelo instruct de 8B (sin benchmarks publicados en esta variante).
- Soporte de tool calling y function calling: el modelo base Tulu 3 está entrenado para ello, aunque esta model card no lo verifica explícitamente tras la cuantización.
- Capacidades de agente y razonamiento multi-paso: disponibles en el modelo base, no validadas en esta variante.
- Multilingüe limitado: la model card declara únicamente inglés (`en`), aunque Llama 3.1 tiene cobertura multilingüe parcial.
- No incluye visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Despliegue en CPU Intel para asistentes conversacionales internos: el formato INT8 con AutoRound está pensado para inferencia en CPU con intel-extension-for-pytorch, lo que permite servir el modelo en servidores sin GPU.
- Inferencia en portátiles con iGPU Arc: la model card indica compatibilidad con iGPU Intel Arc (por ejemplo Core Ultra 185H), útil para prototipos locales de chat sin depender de la nube.
- Ejecución en NPU de Core Ultra: mediante OpenVINO se puede ejecutar en la NPU AI Boost, adecuado para aplicaciones de escritorio con bajo consumo energético.
- Evaluación de cuantización WoQ: sirve como artefacto de referencia para comparar la calidad de AutoRound INT8 gs128 frente al modelo en bf16 en tareas de instrucciones.
- Generación de código en entornos con hardware Intel: un modelo instruct de 8B cuantizado puede integrarse en editores o pipelines de CI/CD en máquinas sin GPU dedicada, siempre que se valide la calidad tras la cuantización.
- Fine-tuning ligero o destilación sobre una base ya comprimida: el checkpoint INT8 puede servir como punto de partida para experimentos de eficiencia, aunque el reentrenamiento sobre pesos cuantizados requiere técnicas específicas (QAT o LoRA sobre capas dequantizadas).
- Reproducibilidad de pipelines de cuantización: la model card incluye una receta completa con auto-round-pipeline y el script de AutoRound, útil para equipos que quieran replicar el proceso con sus propios modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetría interna de AutoRound (pérdida de reconstrucción por bloque), con valores registrados a 0.00000 en la tabla mostrada, lo que impide extraer conclusiones sobre la degradación de calidad. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con el modelo en bf16.

## Requisitos de hardware

- VRAM estimada: el repo pesa 11,4 GB, por lo que en GPU se necesita al menos ese espacio más overhead de activaciones y KV cache; con contexto largo la demanda crece.
- GPU recomendadas: para INT8 en GPU se puede usar cualquier GPU con soporte de kernels INT8 (A100, H100, RTX 4090, L40S); sin embargo, el artefacto está optimizado para hardware Intel (CPU, iGPU Arc, NPU), no para CUDA.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) si se usa un runtime que soporte el formato auto_round; en la práctica, el soporte nativo de este formato es más maduro en el ecosistema Intel.
- Opciones de despliegue: transformers (con `device_map="auto"`), intel-extension-for-pytorch para CPU/iGPU Arc, OpenVINO para NPU. No se documenta soporte de vLLM, llama.cpp u Ollama para este formato.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Tulu 3 8B SFT INT8 AutoRound) | ~8B (repo INT8 de 11,4 GB) | no disponible (base 128k) | INT8 gs128 asim. | Apache 2.0 | Hugging Face, 0 descargas |
| allenai/Llama-3.1-Tulu-3-8B-SFT | ~8B | 128 000 tokens | bf16/fp16 | Apache 2.0 | Hugging Face, modelo base oficial |
| Meta Llama 3.1 8B Instruct | ~8B | 128 000 tokens | múltiples (GGUF, AWQ, GPTQ) | Llama 3.1 Community License | Amplia disponibilidad |
| Mistral 7B Instruct | ~7B | 32 000 tokens | múltiples | Apache 2.0 | Amplia disponibilidad |

La comparación relevante es frente al modelo base sin cuantizar: esta variante reduce el tamaño a costa de una posible degradación no medida. Frente a Llama 3.1 8B Instruct oficial, Tulu 3 SFT suele obtener mejores resultados en instrucciones y tareas de razonamiento según la documentación de AI2, pero esta ficha no dispone de números para confirmarlo en la variante cuantizada.

## Limitaciones y advertencias

- No hay benchmarks de calidad tras la cuantización: la telemetría de pérdida publicada muestra valores a cero, lo que no permite verificar que la degradación sea aceptable.
- Artefacto sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación por terceros.
- Idioma limitado: la model card declara solo inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos de 8B, y potencialmente agravado por la cuantización INT8 si no se valida.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar también los términos del modelo base Llama 3.1 de Meta, que impone condiciones adicionales (política de uso aceptable, atribución).
- Compatibilidad de runtime limitada: el formato auto_round no es universal; fuera del ecosistema Intel (ipex, OpenVINO) el soporte puede ser incompleto.
- La model card marca `inference: false` en los metadatos, lo que puede indicar que el autor no garantiza la inferencia directa con transformers estándar sin pasos adicionales.
- El recuento de parámetros en safetensors (2 863 992 832) no coincide con los ~8B del modelo lógico; es un efecto del empaquetado INT8 y no debe interpretarse como un modelo más pequeño.
- La receta de replicación apunta a un repositorio de terceros (git.epicdynamic.com) no verificado; úsese con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs128-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Receta de replicación (auto-round-pipeline): https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
