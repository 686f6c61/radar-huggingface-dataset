# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF de tipo i1 (generadas con imatrix) del modelo `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`, publicado por el usuario ggufvault. El modelo subyacente, de 4,54 mil millones de parametros y arquitectura `Qwen3_5ForConditionalGeneration`, es un derivado destilado de DeepSeek-V4-Pro y afinado sobre Qwen3.5, con version "heretic" sin censura de la capa de alineamiento. Su linaje pasa por `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic` y `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B`.

La propuesta practica es ofrecer versiones compactas no lineales (IQ4_NL, IQ4_XS, IQ3_M) aptas para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con proteccion de tensores de salida y embeddings en Q8_0. El interes inmediato es que un modelo de 4,5B con soporte de razonamiento y tool calling cabe en GPU de consumo, algo relevante para desarrolladores que quieren inferencia local sin depender de la nube.

La ficha se centra en la informacion disponible en la model card y los metadatos del Hub; los datos no documentados se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only) |
| Parametros totales | 4,54B segun la model card (metadatos del Hub: 4.326.350.848 pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1/imatrix), con tensores de salida y embeddings en Q8_0; Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo hermano |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado como transformers) |
| Librerias de ejecucion | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Plantilla de chat | ChatML estilo Qwen (thinking-ready), 9.058 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repo | 8,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3.5 (`Qwen3_5ForConditionalGeneration`), un transformer decoder-only de 4,54B de parametros. La model card indica que se trata de un derivado de DeepSeek-V4-Pro destilado sobre Qwen3.5, afinado mediante SFT (etiquetas `distillation`, `sft` y `mtp` en los tags). No se documentan el numero de tokens de entrenamiento, la composicion del dataset de SFT ni si se aplicaron tecnicas de RLHF o DPO.

La modificacion "heretic" corresponde a una desactivacion o relajacion del alineamiento por defecto del modelo base; la model card no detalla que capas ni metodos se emplearon. La variante GGUF no se entrena, solo se cuantiza: se usa imatrix (`--chunks 40`, `--chunk 512`, unos 20.480 tokens de calibracion) sobre el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, CoT matematico y codigo), con perfil de proteccion de tensores `sota_protect` que deja en Q8_0 las capas de salida y embeddings. Los cuantizados IQ4_NL, IQ4_XS e IQ3_M reducen el peso en disco a costa de la precision en capas intermedias, con impacto esperado en tareas sensibles al detalle como matematicas o codigo.

## Capacidades

- Generacion de texto conversacional en seis idiomas: ingles, chino, coreano, japones, espanol y ruso.
- Razonamiento estructural mediante las etiquetas think de la plantilla ChatML (modo "thinking-ready").
- Tool calling / function calling con el formato `<tool_call>{...}</tool_call>` descrito en la model card.
- Soporte de contexto multi-turno con la plantilla ChatML.
- Capacidades matematicas y de codigo derivadas de una destilacion orientada a deepseek y qwen3_5, potenciadas por los tags `math`, `sft` y `distillation`.
- Compatibilidad con harnesses que aceptan plantillas Jinja (`--jinja`).
- No se documentan capacidades de vision ni audio en la model card.

## Casos de uso

- **Asistente de codigo local**: un IDE o plugin puede ejecutar el modelo GGUF en llama.cpp o Ollama para autocompletado y explicaciones de codigo, sin enviar el codigo a la nube; el coste de memoria es inferior a 3 GB en IQ4.
- **Tool calling en automatizacion**: agentes ligeros que deciden llamadas a funciones (consulta a bases de datos, APIs internas) usan el formato `<tool_call>` con ChatML. Adecuado porque el modelo es pequeno y cabe en una GPU de consumo junto con el entorno del agente.
- **Procesamiento de documentos multilingues**: los seis idiomas cubiertos (en, zh, ko, ja, es, ru) permiten clasificar, resumir o traducir documentos en esos idiomas en un despliegue on-premise.
- **Chatbot de atencion al cliente interno**: con las etiquetas think desactivadas y el system prompt adecuado, se usa para respuestas de primer nivel en una intranet; el modelo cabe en una RTX 4060 Ti o similar.
- **Evaluacion de razonamiento matematico**: los tags `reasoning` y `math` permiten usarlo en prototipos de tutores o generadores de explicaciones matematicas, aunque la cuantizacion IQ3_M penaliza precision.
- **Prototipado de agentes con LM Studio / Ollama**: el paquete de GGUF es directamente importable en LM Studio y Ollama; la model card incluida en el GGUF arranca sin ajustes adicionales.
- **Modelo de experimentacion sin alineamiento**: util para investigadores que quieren estudiar el comportamiento de un modelo "sin censura" en entornos controlados, no para produccion con usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus y los parametros de calibracion del proceso de cuantizacion (imatrix con `--chunks 40`, `--chunk 512`), sin tabla de evaluaciones en MMLU, HumanEval, GSM8K ni comparativas frente a otros modelos.

## Requisitos de hardware

- **VRAM estimada**: IQ4_NL o IQ4_XS en torno a 3,0-3,3 GB de pesos para 4,54B parametros (mas KV cache y overhead); IQ3_M aproximadamente 2,4-2,7 GB. Para IQ4_XS con contexto de 8K se recomienda reservar unos 4 GB de VRAM en total.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080; y en datacenter, A10G, L4, A100 40 GB o H100 para despliegues multiples en vLLM (aunque el repo es GGUF, no safetensors).
- **Consumer GPU**: si, cabe en la mayoria de GPU con 6 GB o mas en IQ3_M/IQ4_XS; para IQ4_NL conviene al menos 6-8 GB.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; vLLM y TGI no son el formato nativo de este repo (se necesitarian los safetensors del modelo base).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (i1-GGUF) | 4,54B | no disponible | Apache 2.0 | GGUF | Este repositorio, cuantizado con imatrix |
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | 4,54B | no disponible | Apache 2.0 | GGUF | Repo hermano de ggufvault con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | 4,54B | no disponible | no disponible | safetensors (inferido) | Modelo upstream sin la modificacion "heretic" |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4,54B | no disponible | no disponible | safetensors | Modelo base directo de esta cuantizacion |

No se dispone de datos de benchmarks ni de contexto para comparar objetivamente con modelos de la competencia del mismo tamano (Llama 3.2 3B, Qwen 2.5 3B, Gemma 2 2B, Phi-3.5 mini, etc.) en la informacion disponible.

## Limitaciones y advertencias

- **Sin alineamiento de seguridad**: la variante "heretic" elimina o relaja los filtros de rechazo; no es apta para productos expuestos a usuarios finales sin una capa adicional de moderacion.
- **Riesgo de alucinacion**: como todo modelo de 4,5B cuantizado en IQ4/IQ3, la tasa de alucinaciones es mayor que en el modelo original sin cuantizar; los hechos sin contexto en el prompt deben verificarse.
- **Idiomas**: la model card declara seis idiomas; el espanol esta soportado pero no hay evaluacion publicada de calidad en espanol.
- **Contexto**: no se documenta la longitud de contexto del modelo base; la cuantizacion no la reduce si la llama.cpp esta bien configurada, pero no se puede confirmar su valor exacto.
- **Licencia**: Apache 2.0 en el repo de cuantizacion; conviene verificar la licencia de los modelos upstream (`xtools-at/...`, `Jackrong/...`) antes de un uso comercial.
- **Inferencia por cuantizacion**: IQ3_M e IQ4 reducen precision; los cuantizados Q8_0/Q6_K del repo hermano son mejores para tareas de codigo o matematicas delicadas.
- **Produccion**: no hay benchmarks publicados; no es recomendable desplegar en produccion sin una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Modelo base directo: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Modelo upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Repo hermano (K-quants): https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
