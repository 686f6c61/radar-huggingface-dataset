# ggufvault/Qwen3-1.7B-GGUF

## Resumen

Qwen3-1.7B-GGUF es un repositorio de archivos cuantizados en formato GGUF del modelo Qwen3-1.7B, generado por el usuario `ggufvault` a partir del modelo original de Qwen (grupo Alibaba). El modelo base emplea la arquitectura `Qwen3ForCausalLM` con 2.031.739.904 parámetros y una ventana de contexto máxima de 40.960 tokens. Esta reedición incluye cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) construidas con llama.cpp, lo que permite ejecutar el modelo en hardware de consumo.

La relevancia práctica del repositorio reside en que empaqueta el chat template ChatML de Qwen con soporte para etiquetas think y tool calling en los propios archivos GGUF, de modo que el modelo puede cargarse directamente en runtimes compatibles con llama.cpp, como Ollama, LM Studio, Jan u Open WebUI, sin necesidad de conversión adicional.

La licencia del modelo es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución propias de la licencia. El repositorio no aporta datos sobre idiomas soportados ni resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, según los metadatos del Hub) |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (quantizaciones K estáticas); las variantes IQ4_NL, IQ4_XS, IQ3_M y similares se publican en un repositorio aparte |
| Idiomas soportados | no disponible (la model card no declara listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el repositorio se etiqueta con librería `transformers` pero los pesos distribuidos son GGUF |
| Tamano del repositorio | 5,0 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), copiada de Qwen/Qwen3-1.7B, lista para `--jinja` |
| Tokens EOS / stop | `<\|im_end\|>`, `<\|im_start\|>` |
| Muestreo recomendado | temperature=0,6, top_p=0,95, top_k=20 |
| Modelo base | Qwen/Qwen3-1.7B (linaje: Qwen/Qwen3-1.7B-Base) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: realiza una conversión de cuantización estática K-Quant mediante llama.cpp sobre los pesos de Qwen/Qwen3-1.7B, un transformer causal de 2,03B parámetros con ventana de 40.960 tokens. Los cuantizado­res publican la plantilla Jinja2 embebida en el tokenizer del GGUF (`tokenizer.chat_template`), que implementa el formateo ChatML de Qwen con gestión de razonamiento (`reasoning_content`), tool calling en XML (`<tools>`, `<tool_call>`, `<tool_response>`) y detección de conversaciones multi-paso con herramientas.

Como corpus de calibración para las cuantizaciones se empleó `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado de esa composición es cubrir chat multi-turno, function calling, razonamiento matemático de tipo cadena de pensamiento y fragmentos de código. No se documentan detalles sobre el preentrenamiento, la composición del dataset original de Qwen, ni la existencia de RLHF o DPO en el modelo base, más allá de la cadena de modelos Qwen3 publicada por el autor original.

## Capacidades

- Generación de texto conversacional y multirrol en formato ChatML.
- Modo de razonamiento con etiquetas think, tal como contempla la plantilla Jinja del GGUF.
- Tool calling y function calling mediante etiquetas XML `<tool_call>` y `<tool_response>` con argumentos en JSON.
- Razonamiento multi-paso con múltiples invocaciones de herramientas, gestionado por la lógica de `multi_step_tool` de la plantilla.
- Ejecución local en runtimes compatibles con GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Carga en el endpoint de Hugging Face con `endpoints_compatible`, según las etiquetas del repositorio.
- Capacidades multilingües y de matemáticas o código: el modelo base las sugiere por su corpus de calibración (gsm8k, python code instructions), pero la ficha del repositorio no las documenta de forma explícita.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede atender diálogos multi-turno con su ventana de 40.960 tokens y su plantilla ChatML, sin salir del dispositivo, en entornos de privacidad estricta.
- Agentes con herramientas en un portátil: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un agente que llame a APIs internas mediante tool calling en CPU o en GPU integrada.
- Generación asistida de código en editor: al soportar el formato de tool calling de Qwen, el modelo puede integrarse en extensiones tipo Continue, Cline o Open WebUI para completar y explicar fragmentos.
- Clasificación y extracción de información en lotes: dada la ventana larga (40.960 tokens) y su tamaño reducido, puede procesar documentos extensos de forma local con un coste de memoria mínimo.
- Enrutador o modelo "small" en pipelines RAG: por su tamaño de 2,03B parámetros y su baja latencia en cuantizaciones K, es adecuado para reescribir consultas, resumir contextos o clasificar intenciones antes de llamar a un modelo mayor.
- Automatización de razonamiento matemático: con el modo think habilitado, el modelo puede utilizarse en problemas tipo GSM8K para resolución con traza intermedia antes de devolver la respuesta final.
- Servidores de chat auto-hospedados: con Ollama o llama.cpp, el repositorio se puede levantar como servicio HTTP local y exponerlo a través de Open WebUI o Jan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en cuantización Q4_K_M: aproximadamente 1,2-1,5 GB; en Q5_K_M, alrededor de 1,5-1,9 GB; en Q6_K, entre 1,8 y 2,3 GB; en Q8_0, cerca de 2,4-2,8 GB (estimaciones por tamaño de pesos, sin margen para la KV cache).
- La KV cache debe dimensionarse según la ventana usada: con los 40.960 tokens completos, la memoria adicional puede ser considerable en comparación con los pesos del modelo.
- GPU recomendadas: cualquier GPU consumer reciente con 4 GB o más de VRAM, como RTX 3050 8 GB, RTX 3060, RTX 4060, RTX 4090; cabe igualmente en Apple Silicon de 8 GB o más.
- Cabe en GPU consumer: sí, incluso en cuantización Q6_K o Q8_0 en tarjetas con 4-8 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, además de cualquier servidor que consuma GGUF con soporte `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles; dependen de la cuantización, la CPU o GPU utilizada y la longitud de contexto. En hardware consumer, un modelo de 2B en Q4_K_M suele generar decenas de tokens por segundo, pero esta cifra no está documentada en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-GGUF (ggufvault) | 2,03B | 40.960 tokens | Apache 2.0 | GGUF en este repo; IQ en `ggufvault/Qwen3-1.7B-i1-GGUF` | Cuantizaciones K estáticas con kit de chat Qwen3 |
| Qwen/Qwen3-1.7B (oficial) | 2,03B | 40.960 tokens | Apache 2.0 | Safetensors y pesos originales | Es el modelo base del que derivan las cuantizaciones |
| Qwen/Qwen3-1.7B-Base | 2,03B | no disponible | Apache 2.0 | Safetensors en Hub | Checkpoint de preentrenamiento, sin ajuste conversacional |
| Otros GGUF de 1-2B de la familia Qwen3 | 1,7B-2B | 40.960 tokens (según la familia) | Apache 2.0 | Repositorios de terceros como bartowski | Mismo modelo base, calibración y set de cuantizaciones diferentes |

La comparativa detallada de benchmarks frente a modelos similares (Llama 3.2 1B/3B, Gemma 3 1B, Phi-4-mini, etc.) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos del modelo base; estos deben heredarse de Qwen3-1.7B y no están analizados en el repositorio.
- Riesgo de alucinación: presente, como en cualquier modelo de 2B parámetros; no se publican evaluaciones específicas.
- Limitaciones de contexto o idioma: la ventana es de 40.960 tokens, pero el repositorio no declara idiomas soportados ni evalúa robustez multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligaciones de atribución; no obstante, conviene revisar las condiciones de la licencia del modelo base original para cumplir todas las cláusulas.
- Caveats de producción: las cuantizaciones K-Quant de baja precisión pueden degradar la coherencia del razonamiento con etiquetas think y el formato de tool calling; conviene validar el comportamiento en Q4_K_M frente a Q6_K o Q8_0 antes de desplegar en producción.
- El repositorio no publica pruebas de calidad de las cuantizaciones (perplejidad, comparación contra el modelo original) ni resultados reproducibles.
- El listado de idiomas figura como "no disponibles"; si el caso de uso requiere una lengua concreta, debe verificarse manualmente.
- Las etiquetas de razonamiento (`think`) deben gestionarse en el cliente con la plantilla Jinja del GGUF embebida; algunos frontends pueden no interpretar correctamente el campo `reasoning_content` sin soporte explícito.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-1.7B-GGUF
- Variante IQ: https://huggingface.co/ggufvault/Qwen3-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración citados: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (disponibles en Hugging Face)
- Paper, blog y demos del modelo base: no incluidos en la información proporcionada
