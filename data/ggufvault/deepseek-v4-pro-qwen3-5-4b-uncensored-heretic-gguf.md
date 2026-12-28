# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (GGUF) es la version cuantizada en formato GGUF de un modelo de generacion de texto de 4,54 mil millones de parametros, publicada por el usuario ggufvault el 15 de diciembre de 2026. El modelo base es xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, cuya ascendencia se remonta a Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B. Los metadatos del Hub registran 4.326.350.848 parametros de pesos completos.

La arquitectura es Qwen3_5ForConditionalGeneration, una familia transformer con plantilla de chat ChatML (Qwen / Thinking-Ready), lo que sugiere soporte de modo de razonamiento mediante etiquetas think. El modelo esta etiquetado como "reasoning", "distillation", "sft", "mtp" y "math", lo que indica un entrenamiento orientado a razonamiento matematico y destilacion, aunque la model card no detalla los detalles del pipeline de entrenamiento.

La relevancia practica es su disponibilidad en GGUF con cuantizacion estatica K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M), lo que permite ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Con licencia Apache 2.0 y soporte declarado para seis idiomas (ingles, chino, coreano, japones, espanol y ruso), es candidato para despliegues en consumer GPU y entornos con restricciones de privacidad. La etiqueta "UNCENSORED" implica una relajacion de las restricciones de contenido respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parametros totales | 4.326.350.848 segun metadatos del Hub; 4,54B segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (tambien IQ4_NL, IQ4_XS, IQ3_M en el repositorio -i1-GGUF) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien "transformers" segun la libreria declarada) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, correspondiente a la familia Qwen 3.5. La model card no detalla el numero de capas, dimensiones internas ni mecanismos de atencion. El nombre y las etiquetas sugieren una linea de entrenamiento que parte de un modelo Qwen 3.5 de ~4B, sometido a un proceso de destilacion (tag "distillation") y SFT (tag "sft") sobre capacidades de razonamiento matematico ("math", "reasoning"). El tag "mtp" indica Multi-Token Prediction, un mecanismo de prediccion de varios tokens por paso que puede acelerar la decodificacion.

La variante "UNCENSORED-heretic" presuntamente corresponde a un fine-tuning que reduce el rechazo ante peticiones. La cuantizacion GGUF se realizo mediante conversion estatica K-Quant en llama.cpp, con una muestra de calibracion "bartowski_v6" de aproximadamente 20.480 tokens compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca (chunks 40, chunk 512). No se ha publicado informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset original ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y modo de pensamiento (etiquetas think) segun la etiqueta "Thinking-Ready" de la plantilla.
- Razonamiento matematico, inferido de las etiquetas "math" y del dataset de calibracion gsm8k.
- Generacion de codigo, inferida de la etiqueta "python_code_instructions" en el corpus de calibracion.
- Tool calling / function calling, con formato de prompt dedicado y etiqueta tool_call.
- Capacidades multilingues declaradas para en, zh, ko, ja, es y ru.
- Compatibilidad con endpoints, segun el tag "endpoints_compatible".

## Casos de uso

- Asistente conversacional local: desplegable con Ollama o LM Studio en un equipo de sobremesa con GPU consumer, manteniendo los datos en el dispositivo gracias a la cuantizacion Q4_K_M o Q5_K_M.
- Generacion de codigo en editor local: el modelo admite ChatML y tool calling, por lo que puede integrarse en plugins que ejecutan funciones o consultas de herramientas en flujos de desarrollo.
- Resolucion de problemas matematicos asistida: el entrenamiento orientado a "math" y el corpus de calibracion con gsm8k lo hacen util para prototipos de tutoria o evaluacion de razonamiento paso a paso con etiquetas think.
- Automatizacion de agentes: la plantilla con soporte de tool_call permite construir flujos de agentes que invocan funciones externas en un pipeline de multi-step reasoning.
- Atencion al cliente multilingue: al cubrir en, es, zh, ko, ja y ru, puede servir de nucleo de un bot de soporte con respuesta en idioma del usuario en despliegues de bajo coste.
- Procesamiento de documentos y resumenes: con cuantizacion Q8_0 para mayor fidelidad o Q4_K_M para menor huella, sirve para resumir y extraer informacion de texto local.
- Investigacion sobre alineacion y censura: la variante "UNCENSORED" permite estudiar el comportamiento del modelo ante peticiones sensibles en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la configuracion de calibracion (chunks 40, chunk 512, ~20.480 tokens) sin cifras de MMLU, HumanEval, GSM8K ni comparativas.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 4,9 GB en Q8_0, 3,7 GB en Q6_K, 3,2 GB en Q5_K_M y 2,7 GB en Q4_K_M, considerando 4,54B de parametros (estimacion aproximada sin overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores pueden ejecutar Q8_0 con contexto amplio; A100, H100 o L40S para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, incluso en GPUs con 6-8 GB en cuantizaciones Q4_K_M o Q5_K_M; Q8_0 se ajusta en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con endpoints segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (GGUF) | 4,54B | no disponible | no disponible | apache-2.0 | GGUF en HF; base en xtools-at |
| Base (formato transformers) | 4,54B | no disponible | no disponible | apache-2.0 | HF |
| Variante IQ (i1-GGUF) | 4,54B | no disponible | no disponible | apache-2.0 | HF |

No se dispone de informacion sobre modelos comparables de la misma categoria y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta "UNCENSORED" y "heretic" sugiere una reduccion deliberada de los filtros de contenido; puede generar respuestas inapropiadas o inseguras en produccion.
- Riesgo de alucinacion inherente a modelos de ~4B; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto no esta documentada; debe verificarse antes de usarlo en tareas con ventanas largas.
- Los metadatos del Hub (4.326.350.848 parametros) y la model card (4,54B) no coinciden exactamente; conviene revisar ambos antes de dimensionar infraestructura.
- La licencia Apache 2.0 permite uso comercial, pero los terminos del modelo base y del linaje Qwen 3.5 deberian verificarse por separado.
- El proceso de entrenamiento (dataset, RLHF/DPO, volumen de tokens) no esta documentado, lo que limita la evaluacion de sesgos y calidad.
- La cuantizacion Q4_K_M puede degradar tareas de razonamiento matematico y tool calling frente a Q8_0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Variante iQuants: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
