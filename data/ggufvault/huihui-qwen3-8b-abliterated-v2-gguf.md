# ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF

## Resumen

Huihui-Qwen3-8B-abliterated-v2-GGUF es un repositorio de cuantizaciones GGUF publicadas por ggufvault a partir del modelo huihui-ai/Huihui-Qwen3-8B-abliterated-v2, que a su vez deriva del Qwen3-8B de Alibaba Qwen. Se trata de una variante "abliterated" y sin censura (uncensored) del modelo base, orientada a generación de texto conversacional y despliegue local.

El paquete ofrece conversiones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo cuenta con 8,19 mil millones de parámetros, una ventana de contexto de hasta 40.960 tokens y plantilla de chat ChatML compatible con tool calling y modo de razonamiento.

Su relevancia radica en que permite ejecutar un modelo de 8B con contexto largo en hardware de consumo mediante cuantización estándar, sin las restricciones de un tema del modelo original, lo que lo hace útil para proyectos de investigación en seguridad, red teaming y aplicaciones donde se requiere reducir rechazos de contenido. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parámetros totales | 8,19 mil millones (8.190.735.360) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | GGUF K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M (iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión vía llama.cpp) y safetensors en el modelo base |
| Modelo base | huihui-ai/Huihui-Qwen3-8B-abliterated-v2 |
| Linaje upstream | Qwen/Qwen3-8B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 4.200 caracteres, compatible con `--jinja` |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |
| Sampling por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Corpus de calibración | bartowski_v6 (Bartowski calibration_datav5 + OpenHermes-2.5 + GSM8K + python_code_instructions_18k_alpaca) |
| Tamaño del repositorio | 27,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3ForCausalLM, un transformer decoder-only denso de 8,19 mil millones de parámetros con soporte de contexto hasta 40.960 tokens. El modelo procede de Qwen/Qwen3-8B y ha pasado por un proceso de "abliteration" en huihui-ai, que modifica los pesos para eliminar direcciones de rechazo de contenido, seguido de una revisión v2 del modelo abliterated. La información disponible no detalla los datos de entrenamiento originales de Qwen3-8B ni si hubo etapas de RLHF o DPO específicas.

Las cuantizaciones han sido generadas con llama.cpp aplicando conversión estática K-Quant, calibrada con el corpus bartowski_v6, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático (GSM8K) y código Python, con 40 fragmentos de 512 tokens (aproximadamente 20.480 tokens de calibración). La plantilla Jinja incrustada en el GGUF gestiona el formato ChatML, el modo de razonamiento con etiquetas think y las llamadas a herramientas en bloques `<tool_call>`. El repositorio de cuantizaciones iMatrix ponderadas (IQ4_NL, IQ4_XS, IQ3_M, etc.) se publica por separado.

## Capacidades

- Generación de texto conversacional multi-turno en formato ChatML.
- Modo de razonamiento (thinking mode) con etiquetas think, gestionado por la plantilla de chat.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` en JSON.
- Razonamiento multi-paso y uso de agentes, con gestión de múltiples llamadas a herramientas en la plantilla Jinja.
- Generación de código, entrenado y calibrado con instrucciones Python.
- Razonamiento matemático (calibración con GSM8K).
- Variante abliterated orientada a reducir rechazos de contenido (uncensored).
- Contexto largo de hasta 40.960 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad y red teaming: el modelo abliterated permite estudiar cómo un modelo sin salvaguardas responde a prompts sensibles, útil para evaluar riesgos y diseñar contramedidas en laboratorios.
- Despliegue local en Ollama o LM Studio: gracias a las cuantizaciones Q4_K_M y Q5_K_M, puede ejecutarse en un equipo de sobremesa con GPU de consumo, sin depender de la nube.
- Asistente conversacional privado: con 40.960 tokens de contexto y plantilla ChatML, admite conversaciones largas en entornos sin conexión.
- Agentes con herramientas: el soporte de tool calling y la plantilla multi-paso permiten construir pipelines de razonamiento que invocan APIs, bases de datos o funciones externas.
- Generación de código asistida en local: la calibración con instrucciones Python y su tamaño de 8B lo hacen adecuado para autocompletado y explicación de código en IDE con integración vía llama.cpp.
- Generación de contenido sin filtros editoriales: para escritura creativa o redacción técnica donde se desea evitar rechazos de modelo.
- Evaluación comparativa de cuantizaciones: el paquete incluye varias K-Quants y remite a un repositorio de iQuants, útil para medir la degradación de calidad por cuantización en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, en un modelo de 8,19B):
  - Q8_0: en torno a 8,5-9 GB.
  - Q6_K: en torno a 6,5-7 GB.
  - Q5_K_M: en torno a 5,5-6 GB.
  - Q4_K_M: en torno a 4,7-5,5 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: RTX 4090 o RTX 3090 para contexto completo o Q8_0; RTX 4070/4060 Ti y gamas similares para Q4_K_M o Q5_K_M con contexto reducido.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más usando Q4_K_M o Q5_K_M; con Q8_0 se recomienda 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; formato GGUF compatible con conversores de llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.
- Atención al contexto largo: con 40.960 tokens la KV cache consume VRAM adicional; para contexto completo con Q4_K_M se recomienda 12 GB o más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF | 8,19B | 40.960 | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Variante abliterated del Qwen3-8B |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | 40.960 | Apache 2.0 | safetensors/transformers | Modelo base de esta cuantización |
| Qwen/Qwen3-8B | 8,19B | 40.960 | Apache 2.0 | safetensors/transformers | Modelo original con salvaguardas |
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF | 8,19B | 40.960 | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M...) | Cuantizaciones iMatrix del mismo modelo base |

## Limitaciones y advertencias

- Al ser un modelo abliterated/uncensored, se espera que produzca contenido que el Qwen3-8B original rechazaría; no debe desplegarse en producción de cara al usuario sin una capa de moderación adicional.
- Riesgo de alucinación estándar en modelos de 8B; no se han publicado evaluaciones en esta información.
- Los idiomas soportados no están documentados en la model card; no se puede confirmar cobertura multilingüe más allá de la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el proceso de abliteration puede afectar la calidad y la seguridad del modelo, lo que debe considerarse en entornos regulados.
- La cuantización introduce pérdida de precisión; Q4_K_M reduce tamaño a costa de calidad frente a Q8_0.
- El contexto de 40.960 tokens requiere memoria considerable y puede degradar la coherencia si se usa al límite.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad específicas; se recomienda realizar auditoría propia.
- Para tool calling se debe respetar la plantilla Jinja incrustada; usar plantillas distintas puede romper el formato de las llamadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Activos de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
