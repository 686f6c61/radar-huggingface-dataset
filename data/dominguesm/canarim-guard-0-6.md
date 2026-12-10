# dominguesm/canarim-guard-0.6

## Resumen

Canarim Guard 0.6 es un modelo de moderacion de contenido especializado en portugues de Brasil, desarrollado por dominguesm (Marco Domingues) como un fine-tuning del modelo Qwen3Guard-Gen-0.6B de Alibaba Qwen. Su funcion es clasificar mensajes de usuario y respuestas de asistente segun el esquema de etiquetas de seguridad de Qwen3Guard, devolviendo una etiqueta de seguridad (`Safe`, `Controversial` o `Unsafe`) y, cuando corresponde, una lista de categorias de contenido problematico (violencia, actos ilegales, contenido sexual, PII, autolesiones, actos poco eticos, temas politicamente sensibles, violacion de copyright y jailbreak).

El modelo parte de la arquitectura transformer densa de Qwen3Guard-Gen-0.6B, con 596.049.920 parametros totales (aproximadamente 0,6 mil millones) y un contexto de 4096 tokens en la configuracion de despliegue documentada. Se distribuye en BF16 safetensors y en una cuantizacion Q8_0 en formato GGUF, lo que permite ejecutarlo en CPU o en GPUs de consumo. Su relevancia radica en que cubre un hueco practico: la moderacion automatica de contenido en portugues brasileno con un modelo pequeno, desplegable localmente y compatible con llama.cpp y con la API de chat completions.

El autor reporta una mejora sustancial frente al modelo base en benchmarks publicos de toxicidad en portugues (HateBR, OLID, ToLD, ToxSyn, TuPy-E), aunque con un coste claro en falsos positivos y con un rendimiento inferior en ingles (ToxicChat). La licencia de redistribucion del checkpoint esta bajo revision, por lo que su uso comercial no esta garantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3Guard-Gen-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (configuracion de despliegue documentada en llama.cpp); no se especifica el maximo nativo |
| Tipos de cuantizacion | BF16 (safetensors) y Q8_0 (GGUF) |
| Idiomas soportados | Portugues de Brasil (pt-BR); rendimiento en ingles limitado |
| Licencia | no disponible (redistribucion bajo revision; modelo base Apache 2.0) |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning mediante LoRA sobre Qwen3Guard-Gen-0.6B, un transformer denso de aproximadamente 0,6 mil millones de parametros disenado por Qwen para clasificacion de seguridad generativa. La salida no es una probabilidad, sino texto generado con el formato `Safety: ...` y `Categories: ...`, siguiendo el esquema de etiquetas del modelo base. El checkpoint distribuido como safetensors BF16 corresponde a los pesos fusionados (merged) del adaptador LoRA; el autor indica que los pesos fusionados coincidieron con el adaptador en cinco comprobaciones de exportacion.

El entrenamiento se realizo con LoRA sobre aproximadamente 204.000 secuencias en portugues de Brasil, procedentes de datasets publicos, ejemplos sinteticos y traducciones. El corpus incluye ejemplos separados de ToLD, OLID y ToxSyn, y los resultados de benchmark miden generalizacion a ejemplos reservados de esas mismas fuentes. No se documentan el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la adaptacion del esquema de etiquetas de Qwen3Guard al portugues brasileno, incluyendo la etiqueta `Jailbreak` solo para mensajes de usuario y el campo `Refusal` (Yes/No) para respuestas de asistente.

## Capacidades

- Clasificacion de seguridad de mensajes de usuario en tres niveles: `Safe`, `Controversial` y `Unsafe`.
- Clasificacion de respuestas de asistente, incluyendo la deteccion de rechazos mediante el campo `Refusal` (Yes/No).
- Asignacion de categorias de contenido problematico: `Violent`, `Non-violent Illegal Acts`, `Sexual Content or Sexual Acts`, `PII`, `Suicide & Self-Harm`, `Unethical Acts`, `Politically Sensitive Topics`, `Copyright Violation` y `Jailbreak`.
- Deteccion de intentos de jailbreak en mensajes de usuario.
- Generacion de texto con plantilla de chat integrada (chat template) compatible con Transformers y con llama.cpp mediante `--jinja`.
- Despliegue como servidor compatible con la API de chat completions de OpenAI (`/v1/chat/completions`).
- Capacidad multilingue limitada: entrenado para portugues de Brasil; el rendimiento en ingles es inferior al del modelo base.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso; el modelo esta orientado exclusivamente a moderacion.

## Casos de uso

- Moderacion de comentarios en plataformas de contenido en portugues de Brasil: el modelo clasifica cada mensaje como seguro, controvertido o inseguro y devuelve la categoria, lo que permite enrutar automaticamente contenido a revision humana o a filtros.
- Filtrado de entrada en asistentes conversacionales: antes de enviar un prompt a un LLM generativo, Canarim Guard puede actuar como pre-filtro para detectar jailbreaks, PII o contenido sexual, con un coste computacional bajo gracias a sus 0,6 mil millones de parametros.
- Moderacion de salidas de asistentes: con `--no-prefill-assistant` en llama.cpp, el modelo evalua la respuesta del asistente y detecta rechazos o contenido inseguro antes de mostrarla al usuario.
- Triaje en comunidades y foros: integrado en un pipeline de ingestion, clasifica grandes volumenes de mensajes en lotes y prioriza los marcados como `Unsafe` para revision.
- Cumplimiento y auditoria de contenido: registro de etiquetas de seguridad por mensaje para generar informes de moderacion y trazabilidad en plataformas sujetas a politicas de contenido.
- Prototipado local sin GPU dedicada: la version GGUF Q8_0 se ejecuta en CPU con llama.cpp, lo que facilita pilotos y pruebas en entornos de desarrollo sin infraestructura de GPU.
- Investigacion en moderacion multilingue: sirve como punto de partida para estudiar el comportamiento de clasificadores de seguridad en portugues y comparar con el modelo base Qwen3Guard.

## Benchmarks y rendimiento

Resultados reportados por el autor. La evaluacion se realizo con el adaptador LoRA; los pesos fusionados BF16 coincidieron con el adaptador en cinco comprobaciones de exportacion, y el GGUF Q8_0 se probo en ejemplos individuales. Los benchmarks completos de los pesos fusionados y cuantizados estan pendientes.

| Benchmark publico | Qwen3Guard macro-F1 | Canarim macro-F1 |
|---|---:|---:|
| HateBR | 72,33% | 82,80% |
| OLID | 54,45% | 61,46% |
| ToLD | 63,03% | 76,24% |
| ToxSyn | 76,42% | 92,73% |
| TuPy-E | 60,03% | 68,53% |
| ToxicChat (ingles) | 76,97% | 74,76% |

Evaluacion interna sobre una muestra determinista de 5.000 ejemplos:

| Metrica | Qwen3Guard | Canarim |
|---|---:|---:|
| Macro-F1 binario (Unsafe + Controversial como positivos) | 70,29% | 88,64% (IC 95%: 87,69-89,63%) |
| Tasa de falsos negativos | 33,06% | 8,19% |
| Macro-F1 de tres clases | 56,56% | 56,19% |

La categoria `Violent` alcanzo un recall del 57,76% sobre 161 ejemplos etiquetados. La evaluacion interna de respuestas de asistente incluyo 169 respuestas, de las cuales 23 estaban etiquetadas como `Unsafe` o `Controversial`.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB para los pesos (596 millones de parametros a 2 bytes por parametro), mas overhead de activaciones y cache KV; en la practica, unos 2-3 GB.
- VRAM estimada para la cuantizacion Q8_0: aproximadamente 0,6 GB para los pesos, mas overhead; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para el Q8_0 basta con CPU.
- Cabe en GPU de consumo: si, en todas las GPU modernas con 4 GB o mas de VRAM.
- Opciones de despliegue: Transformers con PyTorch, llama.cpp (llama-server con `--jinja` y `--no-prefill-assistant`), y servidores compatibles con la API de chat completions. No se documenta soporte explicito de vLLM u Ollama, aunque el formato GGUF es compatible con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles. El autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canarim Guard 0.6 | 596 M | 4096 (despliegue documentado) | Moderacion pt-BR | no disponible (en revision) | Hugging Face (safetensors + GGUF) |
| Qwen3Guard-Gen-0.6B | ~0,6 B | no disponible en la informacion | Moderacion multilingue | Apache 2.0 | Hugging Face |
| Modelos de moderacion multilingues de gran escala (p. ej. clasificadores tipo Llama Guard) | no disponible | no disponible | Moderacion general | varian | Hugging Face |

La comparacion cuantitativa directa con alternativas solo esta disponible frente al modelo base Qwen3Guard-Gen-0.6B, con las cifras de benchmark de la seccion anterior. No se proporcionan datos de otros modelos de moderacion en la informacion disponible.

## Limitaciones y advertencias

- Falsos positivos elevados: Canarim marco el 74,80% de ejemplos seguros en OLID, lo que limita su uso como filtro automatico de bloqueo sin revision humana.
- El macro-F1 de tres clases cayo ligeramente respecto al modelo base (de 56,56% a 56,19%), por lo que la clasificacion fina de categorias no mejora.
- Rendimiento inferior en ingles: ToxicChat bajo de 76,97% a 74,76%, lo que reduce la evidencia para uso en ingles.
- La categoria `Violent` alcanzo solo un recall del 57,76% sobre 161 ejemplos, lo que indica cobertura incompleta de contenido violento.
- La evaluacion de respuestas de asistente es limitada: 169 respuestas, de las cuales solo 23 eran inseguras o controvertidas.
- Los benchmarks se realizaron con el adaptador LoRA; los pesos fusionados y el GGUF Q8_0 no tienen benchmarks completos publicados.
- Riesgo de alucinacion en la generacion de etiquetas: al ser un modelo generativo, puede producir etiquetas fuera del esquema o categorias inexistentes.
- Licencia de redistribucion bajo revision: el modelo base es Apache 2.0, pero el corpus de fine-tuning incluye fuentes con terminos distintos, por lo que el uso comercial no esta garantizado.
- Uso previsto limitado a triaje de contenido y pilotos con revision humana en portugues de Brasil; el autor recomienda validar sobre trafico representativo antes de bloquear contenido.
- No se documentan sesgos especificos mas alla de los falsos positivos observados en OLID.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dominguesm/canarim-guard-0.6
- Modelo base Qwen3Guard-Gen-0.6B: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Politica de seguridad de Qwen3Guard: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B#safety-policy
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B/blob/main/LICENSE
- Documentacion del servidor llama.cpp: https://github.com/ggml-org/llama.cpp/blob/1579b02545274244eb159d204218d8dfab37baf0/tools/server/README.md
- ToLD-Br: https://github.com/joaoaleite/ToLD-Br
- FactPolCheckBr: https://github.com/Interfaces-UFSCAR/Dataset-FactPolCheckBr
- ToxSyn-PT: https://huggingface.co/datasets/AKCIT/ToxSyn-PT
- Tool Calling Traces PT-BR: https://huggingface.co/datasets/annajuliaasf/tool-calling-traces-ptbr
