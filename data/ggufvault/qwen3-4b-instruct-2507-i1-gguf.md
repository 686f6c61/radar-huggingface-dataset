# ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF

## Resumen

`ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo Qwen3-4B-Instruct-2507, publicado por el usuario ggufvault. No es un modelo original: se trata de una reedición cuantizada del checkpoint oficial Qwen/Qwen3-4B-Instruct-2507, orientada a despliegue local con llama.cpp, Ollama, LM Studio y compatibles. El modelo base tiene 4.022.468.096 parámetros (4,02B) y una ventana de contexto máxima declarada de 262.144 tokens.

La particularidad de esta edición "i1-GGUF" es el uso de cuantizaciones no lineales IQ (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) calibradas con una matriz de importancia (imatrix) generada sobre un corpus híbrido de chat, tool calling, código y razonamiento matemático. El objetivo es reducir el tamaño en disco y el consumo de memoria manteniendo la fidelidad de los tensores más sensibles, con protección `Q8_0` en los tensores de salida y embeddings.

Es relevante ahora porque Qwen3-4B-Instruct-2507 es un modelo pequeño con contexto muy largo (256K), pensado para ejecutarse en hardware consumer, y estas cuantizaciones permiten llevarlo a equipos con 4-8 GB de VRAM o RAM. El repositorio acumula 2.262 descargas y el tamaño total del repo es de 6,9 GB, lo que refleja que agrupa varias variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edición i1-GGUF con imatrix); las K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en otro repo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Datos adicionales del repo: plantilla de chat ChatML heredada del modelo base (2.630 caracteres, compatible con `--jinja`), tokens de parada/EOS `<|im_end|>` y `<|im_start|>`, y configuración de muestreo por defecto en `generation_config.json` con `temperature=0.7`, `top_p=0.8`, `top_k=20`.

## Arquitectura y entrenamiento

La arquitectura es `Qwen3ForCausalLM`, un transformer decoder-only denso de 4,02B parámetros. Esta ficha no describe el entrenamiento del modelo base, ya que la información proporcionada solo cubre el proceso de cuantización. El modelo base Qwen/Qwen3-4B-Instruct-2507 es un instruct model de la familia Qwen3, con contexto de 262.144 tokens y soporte de tool calling mediante etiquetas XML `<tool_call>`.

El proceso de cuantización sí está documentado: se empleó llama.cpp con cuantizaciones IQ no lineales y una matriz de importancia (imatrix) calibrada sobre el corpus `bartowski_v6`, descrito como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)". La composición del dataset de calibración combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens. Se aplicó protección de tensores (`sota_protect`) con tensores de salida y embeddings en `Q8_0`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y matemáticas, reforzado en la calibración con ejemplos de GSM8K (chain-of-thought).
- Generación de código, con ejemplos de Python en el corpus de calibración.
- Tool calling / function calling mediante etiquetas `<tool_call>` y `<tool_response>`, con soporte en la plantilla Jinja embebida.
- Capacidad de agentes y razonamiento multi-paso, al soportar encadenamiento de llamadas a herramientas.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones largas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada (no se menciona en la model card).

## Casos de uso

- Asistente local en portátil o sobremesa: con cuantización IQ4_XS o IQ3_M el modelo cabe en 4-8 GB de VRAM/RAM y se ejecuta con Ollama o LM Studio, ofreciendo un chatbot privado sin conexión a internet.
- Atención al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno muy largas con historial completo y documentos de soporte adjuntos sin truncar.
- Generación de código en editor local: integrado vía llama.cpp u Ollama como backend de extensiones tipo Continue o similares, aprovechando el soporte de ChatML y la calibración con código Python.
- Agentes con tool calling: la plantilla Jinja embebida y el formato `<tool_call>` permiten construir agentes que invocan funciones (APIs, búsqueda, cálculo) en entornos locales con Open WebUI o frameworks compatibles con OpenAI endpoints.
- Análisis de documentos largos: resumen y extracción de información sobre contratos, informes o artículos que superen decenas de miles de tokens, gracias al contexto de 256K.
- Razonamiento matemático asistido: resolución de problemas paso a paso con chain-of-thought, útil en herramientas educativas o de cálculo offline.
- Prototipado de pipelines de IA en CI: al ser un GGUF ligero y con licencia Apache 2.0, se puede versionar y ejecutar en runners con CPU para tests de integración de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `eval-results` y describe el corpus de calibración, pero no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B parámetros):
  - IQ3_M: aproximadamente 2,0-2,5 GB de pesos; ~3 GB con overhead de contexto moderado.
  - IQ4_XS: aproximadamente 2,5-3,0 GB de pesos; ~3,5-4 GB con overhead.
  - IQ4_NL: aproximadamente 2,8-3,2 GB de pesos; ~4 GB con overhead.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 son suficientes con holgura; también funciona en GPUs de 6-8 GB (RTX 3060 6 GB, RTX 4060 8 GB) con cuantizaciones IQ3_M o IQ4_XS y contexto reducido.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 6 GB o más; en 4 GB solo con IQ3_M y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es compatible con endpoints OpenAI-style según la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El contexto de 262.144 tokens implica que a longitudes muy altas el consumo de KV cache crece de forma significativa y puede exceder la VRAM disponible en GPUs consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF (este) | 4,02B | 262.144 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | 262.144 | apache-2.0 | safetensors en Hugging Face |
| ggufvault/Qwen3-4B-Instruct-2507-GGUF | 4,02B | 262.144 | apache-2.0 | GGUF K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Llama 3.2 3B Instruct | ~3,2B | 128.000 | Llama 3.2 Community License | safetensors y GGUF comunitarios |

La comparativa con Llama 3.2 3B se ofrece como referencia de categoría (modelo denso de ~3-4B para despliegue local); los datos de rendimiento comparativo no están disponibles en la información proporcionada. Frente al repo de K-quants del mismo autor, esta edición i1-GGUF prioriza menor tamaño en disco a cambio de cuantizaciones IQ más agresivas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos de Qwen3-4B-Instruct-2507.
- Riesgo de alucinación: inherente a modelos de 4B parámetros; la cuantización IQ3_M puede degradar la fidelidad en tareas sensibles.
- Limitaciones de contexto o idioma: el contexto máximo es 262.144 tokens, pero en hardware consumer la KV cache limitará la longitud efectiva. Los idiomas soportados no están documentados en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-4B-Instruct-2507 antes de producción.
- Caveats para producción: las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de precisión; para tareas críticas se recomienda IQ4_NL o las K-quants estándar del repo hermano. La calibración con ~20.480 tokens es reducida y puede no representar dominios muy específicos.
- El repositorio es una cuantización de terceros (ggufvault), no oficial de Qwen; la plantilla Jinja y los tokens EOS deben validarse en el runtime elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repo de K-quants estándar del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
