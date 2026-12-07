# freakyskittle/Dark-Frost-35B-GGUF

## Resumen

Dark-Frost-35B-GGUF es la versión cuantizada en formato GGUF de Dark-Frost-35B, un modelo experimental desarrollado por Blackfrost-AI y convertido a llama.cpp por el usuario freakyskittle. Se trata de un derivado de Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, que incorpora innovaciones arquitectónicas como hiper-conexiones, atención dispersa QSA, una tabla PLE de n-gramas, cabeza MTP y capacidades de visión. La modificación respecto al modelo base se limita a la capa de puerta PLE de nivel 1, orientada a reducir la tasa de rechazo de respuestas.

El modelo está etiquetado como 100% experimental por sus autores y se enmarca en el ámbito de la ciberseguridad. La relevancia de esta ficha radica en que ofrece cuantizaciones GGUF listas para desplegar en llama.cpp, con distintos niveles de compresión que van desde Q8_0 (60 GB) hasta IQ2_M (24 GB), lo que permite ejecutar un modelo de 35B parámetros en hardware de consumo con las estrategias de offloading adecuadas.

La información disponible es limitada: no se han publicado resultados de benchmarks para estas cuantizaciones, las pruebas de humo solo se han completado para Q8_0 y el resto de archivos están pendientes de subida. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hiper-conexiones, atención dispersa QSA, tabla PLE de n-gramas, cabeza MTP y visión (arquitectura GGUF: qwen4exp) |
| Parametros totales | 35B (modelo base); 446.571.248 en safetensors del repo (dato no coherente con la nomenclatura, ver limitaciones) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 32.768 tokens (según ejemplo de uso en llama-server; no se especifica máximo oficial) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M; tabla PLE en Q8_0, Q5_1 o IQ4_NL según cuantización |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split en Q8_0 y Q6_K); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Incorpora varias innovaciones técnicas: hiper-conexiones (hyper-connections) para mejorar el flujo de información entre capas, atención dispersa QSA (sparse attention), una tabla PLE (per-layer embedding) de n-gramas de aproximadamente 20.5B parámetros con filas de 128 dimensiones, una cabeza MTP (multi-token prediction) para decodificación especulativa y capacidades de visión mediante un proyector multimodal (mmproj en F16 de 0.9 GB).

El finetune Dark-Frost-35B modifica únicamente la capa de puerta PLE de nivel 1 (Layer-1 PLE gating bridge) para reducir la tasa de rechazo de respuestas. Según la model card del autor, los expertos, la cabeza MTP, la visión y la tabla PLE de n-gramas son byte-idénticos al modelo upstream. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Las cuantizaciones IQ utilizan la imatrix de unsloth calculada sobre el modelo base Qwen4-35B-A3B, no sobre este finetune, lo que el autor justifica argumentando que solo difiere el puente PLE.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable mediante `chat_template_kwargs` (valores: off, low, medium, high, xhigh).
- Generación de código: la prueba de humo consistió en solicitar un script Python `is_prime`, que se ejecutó correctamente.
- Capacidades de visión mediante el proyector multimodal `mmproj-Dark-Frost-35B-F16.gguf` (pipeline image-text-to-text).
- Decodificación especulativa mediante cabeza MTP incluida en el archivo principal (`blk.40.nextn.*`); las builds de llama.cpp sin soporte MTP para qwen4exp la ignoran.
- Especialización en ciberseguridad y reducción de rechazos (lower-refusal), orientada a tareas de seguridad ofensiva y defensiva.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el tokenizador usa el vocabulario BPE `qwen35`, el mismo que Qwen3.5.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.

## Casos de uso

- Análisis de vulnerabilidades y auditoría de seguridad: el modelo está especializado en ciberseguridad y entrenado para reducir rechazos, lo que permite analizar código sospechoso, identificar patrones de explotación y redactar informes técnicos de hallazgos sin las trabas de un modelo alineado de forma conservadora.
- Generación de scripts de automatización ofensiva en entornos controlados: la prueba de humo confirma que genera código Python funcional; puede emplearse para producir herramientas de pentesting, parsers de logs o scripts de reconocimiento en laboratorios autorizados.
- Asistente de respuesta a incidentes: con 32.768 tokens de contexto puede procesar volcados de logs, trazas de red y alertas SIEM en una sola ventana para correlacionar eventos y proponer contramedidas.
- Análisis de imágenes en contextos de seguridad: gracias al proyector de visión puede interpretar capturas de pantalla de paneles de administración, diagramas de red o interfaces de herramientas para documentar configuraciones.
- Despliegue en hardware de consumo para investigación: las cuantizaciones IQ2_M (24 GB) e IQ4_XS (31 GB) permiten ejecutar el modelo con offloading parcial de la tabla PLE y los expertos a CPU, adecuado para investigadores sin acceso a clústeres.
- Generación de documentación técnica de seguridad: puede redactar guías de hardening, políticas de contraseñas o procedimientos de respuesta a incidentes a partir de especificaciones proporcionadas en el prompt.
- Experimentación con decodificación especulativa: la cabeza MTP integrada permite probar técnicas de aceleración de inferencia en builds de llama.cpp con soporte qwen4exp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los números de benchmark de la tarjeta del modelo fuente corresponden a los pesos BF16 ejecutados en vLLM y no son transferibles a estas cuantizaciones. La única validación realizada es una prueba de humo (generación de un script `is_prime` correcto) sobre Q8_0 en llama-server con Vulkan en una Radeon 680M.

## Requisitos de hardware

- VRAM estimada según cuantización: Q8_0 60 GB, Q6_K ~51 GB, Q5_K_M ~41 GB, Q4_K_M ~33.5 GB, IQ4_XS ~31 GB, Q3_K_M ~29 GB, IQ2_M ~24 GB. Añadir 0.9 GB si se usa el proyector de visión.
- Estrategia de offloading recomendada: mantener `per_layer_token_embd` en CPU (`-ot "per_layer_token_embd=CPU,exps=CPU"`), ya que la tabla PLE es grande y solo se leen unas pocas filas por token.
- GPU recomendadas: no disponible de forma oficial. Por tamaño, Q8_0 requiere GPU de 80 GB (A100, H100) o múltiples GPU; Q4_K_M e inferiores pueden ejecutarse en configuraciones con 24 GB de VRAM más offloading a RAM del sistema.
- Cabe en GPU de consumo: IQ2_M (24 GB) e IQ4_XS (31 GB) con offloading parcial; Q4_K_M (33.5 GB) requiere offloading o GPU de 48 GB.
- Opciones de despliegue: llama.cpp (llama-server), con soporte para la arquitectura `qwen4exp`; cualquier build que ejecute `unsloth/Qwen4-35B-A3B-GGUF` o `freakyskittle/Cyber-Frost-35B-GGUF` sirve. No se mencionan vLLM, Ollama ni TGI para estas cuantizaciones.
- Latencia y throughput: no disponible. La prueba de humo se realizó en una Radeon 680M (GPU integrada) con Vulkan y `GGML_VK_DISABLE_ASYNC=1`, sin métricas de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Dark-Frost-35B-GGUF | 35B | 3B | 32.768 (ejemplo) | Apache-2.0 | GGUF | Experimental, lower-refusal, ciberseguridad |
| Cyber-Frost-35B-GGUF | 35B | 3B | no disponible | Apache-2.0 | GGUF | Mismo tronco, drafts DFlash2 compatibles |
| Qwen4-35B-A3B (unsloth GGUF) | 35B | 3B | no disponible | no disponible | GGUF | Modelo base upstream, sin finetune de seguridad |
| Dark-Frost-35B (BF16) | 35B | 3B | no disponible | Apache-2.0 | safetensors | Modelo fuente sin cuantizar, benchmarks en vLLM |

## Limitaciones y advertencias

- Modelo etiquetado como 100% experimental por sus autores; no apto para producción sin validación exhaustiva.
- Solo el archivo Q8_0 ha superado la prueba de humo; Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M e IQ2_M están pendientes de subida y no han sido probados. El proyector de visión no ha sido testeado.
- Discrepancia en el dato de parámetros: el campo de safetensors indica 446.571.248 parámetros, incoherente con la nomenclatura de 35B; conviene verificar antes de dimensionar el despliegue.
- Las cuantizaciones IQ usan la imatrix del modelo base, no de este finetune; la calidad en IQ4_XS, Q3_K_M e IQ2_M puede desviarse de lo esperado.
- En IQ2_M, los bloques `output_hc_down/up` y MTP (`blk.40.*`) se cuantizan a Q4_K porque la imatrix no tiene datos para ellos.
- La tabla PLE no admite K-quants; su cuantización varía entre Q8_0, Q5_1 e IQ4_NL según el archivo, lo que afecta a la calidad de forma no uniforme.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; la reducción de rechazos puede aumentar la probabilidad de respuestas inseguras o incorrectas en dominios sensibles.
- Idiomas soportados no documentados; el tokenizador es el de Qwen3.5, pero no se confirma cobertura multilingüe.
- Uso comercial permitido por licencia Apache-2.0, pero la naturaleza experimental y la especialización en ciberseguridad aconsejan revisión legal y de seguridad antes de cualquier despliegue.
- El modo de razonamiento se controla mediante `chat_template_kwargs`; builds sin soporte para qwen4exp ignorarán la cabeza MTP y las etiquetas think del template de compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/freakyskittle/Dark-Frost-35B-GGUF
- Modelo base (fuente): https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- GGUF de referencia del modelo upstream: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUF del modelo hermano: https://huggingface.co/freakyskittle/Cyber-Frost-35B-GGUF
- Tokenizador de compatibilidad: https://huggingface.co/Qwen4-35B-A3B/tokenizer-compat
