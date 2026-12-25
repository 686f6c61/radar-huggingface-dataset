# ggufvault/granite-4.2-3b-GGUF

## Resumen

`ggufvault/granite-4.2-3b-GGUF` es una cuantización en formato GGUF del modelo base `ibm-granite/granite-4.2-3b`, desarrollado por IBM. El paquete, publicado por el usuario ggufvault, se distribuye en cuantizaciones estáticas de tipo K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con `llama.cpp`, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un transformer causal denso de 3.659.737.600 parámetros (3,66B) con arquitectura `GraniteForCausalLM`, una ventana de contexto de 131.072 tokens y licencia Apache 2.0. Incorpora modo de razonamiento (etiquetas think), soporte de tool calling y una plantilla de chat ChatML compatible con el ecosistema Qwen, con `--jinja` listo para usar.

Es relevante ahora porque combina un tamaño pequeño (apto para GPU de consumo) con contexto largo, capacidades de razonamiento y tool calling, y multilingüismo declarado en ocho idiomas (inglés, alemán, español, francés, japonés, portugués, árabe y checo), lo que facilita su integración en entornos locales y pipelines de agentes sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal denso) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant vía llama.cpp) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio derivado; el base está en safetensors y transformado a GGUF) |

Otros datos destacados: el repositorio ocupa 12,3 GB en total, la plantilla de chat es ChatML (Qwen / Thinking-Ready) de 9.012 caracteres con soporte `--jinja`, y los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo del `generation_config.json` del modelo fuente son `temperature=1.0` y `top_p=0.95`. Existe también un repositorio de cuantizaciones iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.) en `ggufvault/granite-4.2-3b-i1-GGUF`.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 3,66B parámetros bajo la arquitectura `GraniteForCausalLM`, con ventana de contexto de 128K tokens. La plantilla de chat es de tipo ChatML con soporte explícito para modo pensamiento (etiquetas think; variables `enable_thinking`, `reasoning_effort` y `truncate_history_thinking`) y para tool calling mediante bloques `<tool_call>` dentro del turno del asistente. La plantilla está embebida en el GGUF en `tokenizer.chat_template`.

No se han publicado en la información disponible datos sobre tokens de entrenamiento, composición exacta del dataset ni si se aplicó RLHF o DPO. Sí se documenta el corpus de calibración utilizado para las cuantizaciones: `bartowski_v6` (GGUFVault v6 Hybrid, combinando chat, tool, código y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de equilibrar conversación multiturno, llamadas a funciones, razonamiento matemático y fragmentos de código. La conversión se realiza con `llama.cpp` mediante cuantización estática K-Quant.

## Capacidades

- Generación de texto en conversación multi-turno con ventana de 128K tokens.
- Modo de razonamiento (thinking) configurable mediante las etiquetas think y los parámetros de "esfuerzo de razonamiento" de la plantilla.
- Soporte de tool calling / function calling con formato de salida `<tool_call>` documentado en la model card.
- Capacidades conversacionales y de agentes en varios pasos, implícitas en el soporte de herramientas y modo pensamiento del modelo base.
- Multilingüismo declarado en 8 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe y checo).
- Compatibilidad con los runtimes más habituales de GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Integración con transformers (`library_name: transformers`) y con la infraestructura de endpoints compatible.

## Casos de uso

- Asistente local de atención al cliente: puede gestionar conversaciones multi-turno con contexto amplio (128K tokens) en GTX/RTX de consumo usando Q4_K_M, sin enviar datos a la nube, útil en entornos regulados o con requisitos de privacidad.
- Agente de automatización de tareas con tool calling: el formato `<tool_call>` documentado permite orquestar llamadas a funciones (APIs internas, consultas a bases de datos, envío de correos) desde un despliegue en Ollama o LM Studio.
- Asistente de programación offline en el IDE: se puede integrar mediante llama.cpp o LM Studio con Q6_K/Q8_0 para autocompletado y explicación de código en un portátil con GPU, aunque con 3,66B el rendimiento en tareas complejas es más limitado que modelos mayores.
- Razonamiento matemático asistido: el modo pensamiento y la calibración del corpus con GSM8K permiten resolver problemas aritméticos y de razonamiento paso a paso, registrando la cadena de pensamiento para depuración.
- Chatbot multilingüe de uso interno: cubre los ocho idiomas declarados (incluyendo español y checo), adecuado para equipos distribuidos donde se requiere una respuesta local y sin coste por inferencia.
- Procesamiento de documentos largos: con 128K tokens de contexto se pueden resumir contratos, actas o informes extensos en una sola pasada, usando cuantizaciones Q5_K_M o Q6_K en un servidor con GPU de 24 GB.
- Prototipado rápido de pipelines con herramientas: es un punto de partida ligero para pruebas de agentes multi-paso antes de escalar a modelos mayores, gracias a la compatibilidad con Open WebUI y el formato ChatML estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 3,66B parámetros más caché KV para 128K tokens en FP16; la caché escala con la longitud de contexto):
  - Q8_0: aproximadamente 4,0-4,5 GB de pesos + caché KV.
  - Q6_K: aproximadamente 3,0-3,3 GB de pesos + caché KV.
  - Q5_K_M: aproximadamente 2,6-2,9 GB de pesos + caché KV.
  - Q4_K_M: aproximadamente 2,3-2,5 GB de pesos + caché KV.
- Cabe con holgura en GPU de consumo (RTX 4060 8 GB, RTX 4070 12 GB, RTX 4090 24 GB) para contextos moderados; las cuantizaciones Q4_K_M y Q5_K_M son las más razonables para 8 GB.
- GPU recomendadas para contextos muy largos (cerca de 128K): A100 40 GB / 80 GB, H100, L40S o RTX 4090 24 GB con KV cache en FP16 y optimizaciones de memoria (flash-attention, cuantización del KV cache).
- Opciones de despliegue: llama.cpp (directo con los archivos GGUF), Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la API de endpoints; también es posible cargar la versión base con transformers/vLLM/TGI, aunque este repositorio concreto es GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Comentarios |
|---|---|---|---|---|---|
| granite-4.2-3b-GGUF (este) | 3,66B | 128K | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Multilingüe 8 idiomas, thinking + tool calling, 4 cuantizaciones estáticas + repo iMatrix aparte |
| granite-4.1-3b-base | no disponible | no disponible | no disponible | safetensors | Antecedente del base actual, mencionado como lineage upstream; carece de datos de cuantización en esta ficha |
| Llama 3.2 3B Instruct | ~3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Mismo orden de tamaño y contexto; licencia más restrictiva y menos idiomas declarados |
| Qwen2.5 3B Instruct | ~3,1B | 32K (128K en variantes) | Apache 2.0 | safetensors, GGUF | Contexto menor por defecto; sin modo thinking nativo en la versión base |

La comparativa se limita a características generales conocidas; no se dispone en la información proporcionada de resultados de benchmarks que permitan comparar rendimiento numérico entre estos modelos.

## Limitaciones y advertencias

- Es una cuantización de terceros (ggufvault), no una publicación oficial de IBM: conviene validar la calidad en tareas críticas frente al modelo base en safetensors.
- Las cuantizaciones K-Quant de baja precisión (especialmente Q4_K_M) introducen pérdida de calidad que puede notarse en razonamiento y generación de código.
- Con 3,66B parámetros, el riesgo de alucinación es mayor que en modelos de mayor tamaño; no es adecuado para tareas de conocimiento factual crítico sin verificación.
- El contexto máximo es de 128K, pero el uso intensivo a esa longitud exige gran cantidad de VRAM por la caché KV y puede degradar el rendimiento; se recomienda truncar historial (`truncate_history_thinking`) o limitar el contexto efectivo.
- Aunque se declaran ocho idiomas, la calidad puede variar entre ellos; no se dispone de datos de evaluación por idioma.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente al modelo base de IBM.
- La información no incluye benchmarks, tasas de latencia ni evaluación de sesgos, por lo que la decisión de producción debería apoyarse en pruebas propias.
- El repositorio iMatrix aparte (`i1-GGUF`) ofrece cuantizaciones IQ más agresivas; no confundir ambos conjuntos de archivos al descargar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.2-3b-GGUF
- Repositorio iMatrix: https://huggingface.co/ggufvault/granite-4.2-3b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Lineage upstream: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración mencionados: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`
