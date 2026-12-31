# ggufvault/qwen-1.5b-abliterated-i1-GGUF

## Resumen

`ggufvault/qwen-1.5b-abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF de tipo `IQ*` (con protección de tensores de salida y embeddings en `Q8_0`) generadas con llama.cpp a partir del modelo `ai-anytime/qwen-1.5b-abliterated`, que a su vez deriva de `Qwen/Qwen2.5-1.5B-Instruct`. El modelo base tiene 1.543.714.304 parámetros (1,54 mil millones), arquitectura `Qwen2ForCausalLM` y una ventana de contexto máxima de 32.768 tokens. Su rasgo diferencial es que ha sido sometido a *abliteration* (ablación direccional de las direcciones de rechazo en el espacio de activaciones), lo que reduce la tasa de rechazo a 0,0 frente a una línea base de 1,0, según las cifras publicadas por el autor del modelo base.

El repositorio está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, e incluye plantilla de chat ChatML con soporte de *tool calling* mediante etiquetas XML. La cuantización emplea un perfil de calibración híbrido (`bartowski_v6`) que mezcla conversación multi-turno, llamadas a funciones, razonamiento matemático de tipo cadena de pensamiento y código, lo que busca preservar capacidades en esos dominios tras la compresión. Es relevante ahora porque permite ejecutar un modelo conversacional de 1,5B con contexto de 32K en hardware de consumo, y porque su naturaleza "uncensored" lo convierte en una referencia para investigación en seguridad y mecanismos de interpretabilidad.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 2,8 GB en total, con 2.814 descargas registradas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parámetros totales | 1.543.714.304 (1,54B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (edición i1-GGUF con calibración iMatrix); los K-quants estáticos Q8_0, Q6_K, Q5_K_M y Q4_K_M están en un repositorio separado |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también etiquetado como `transformers` en la librería del Hub) |
| Modelo base | ai-anytime/qwen-1.5b-abliterated |
| Linaje ascendente | Qwen/Qwen2.5-1.5B-Instruct |
| Plantilla de chat | ChatML (copiada del modelo base, 2.506 caracteres, compatible con `--jinja`) |
| Tokens de parada / EOS | `<\|im_end\|>`, `<\|im_start\|>` |
| Valores por defecto de muestreo | temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.1 |
| Perfil de cuantización | Protección de tensores `sota_protect`, corpus de referencia `bartowski_v6` |
| Tamaño del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2 (`Qwen2ForCausalLM`), con 1,54B de parámetros en configuración densa. No se dispone de información sobre el número de capas, dimensión de ocultos, número de cabezas de atención ni si emplea atención con ventana deslizante o atención completa en alguna de sus capas; la model card no detalla la configuración interna. La ventana de contexto declarada es de 32.768 tokens.

El modelo base `ai-anytime/qwen-1.5b-abliterated` es un derivado de Qwen2.5-1.5B-Instruct al que se ha aplicado *abliteration* mediante ablación direccional: se identifican direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y se proyectan fuera de los pesos, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaría. Las cifras publicadas por el autor del modelo base son `refusal_rate = 0.0` frente a `baseline_refusal = 1.0`, y `asr = 0.487`. No se especifica en la información disponible qué método exacto de ablación se usó (por ejemplo, si fue ortogonalización de direcciones de rechazo o proyección de un vector medio), ni cuántas capas se intervinieron, ni si hubo ajuste posterior.

La cuantización se realizó con llama.cpp usando calibración iMatrix sobre el corpus `bartowski_v6`, descrito como una mezcla híbrida de chat, herramientas, código y cadena de pensamiento. La composición declarada del dataset de calibración es `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se protegen los tensores de salida y de embeddings en `Q8_0` para limitar la degradación de calidad en cuantizaciones agresivas (`IQ3_M`, `IQ4_XS`). No se indica el número de tokens de entrenamiento del modelo original ni si hubo RLHF o DPO en su construcción, más allá de lo que hereda de Qwen2.5-1.5B-Instruct, cuyo detalle no aparece en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y matemáticas de tipo cadena de pensamiento, reforzado en la calibración por la inclusión de `openai/gsm8k`.
- Generación de código, con presencia de `python_code_instructions_18k_alpaca` en el corpus de calibración.
- Soporte de *tool calling* / *function calling* mediante etiquetas `<tool_call>` y `<tools>` en XML, con plantilla Jinja2 embebida en el GGUF y compatible con `--jinja`.
- Capacidad de agentes y razonamiento multi-paso: la plantilla admite múltiples llamadas a herramientas por turno del asistente.
- Comportamiento "uncensored": la ablación direccional elimina la tasa de rechazo según las métricas del modelo base.
- Multilingüe: no se declara lista de idiomas; el linaje Qwen2.5 sugiere cobertura multilingüe, pero no está confirmado en la información disponible.
- Sin capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) declaradas.

## Casos de uso

- **Asistente conversacional local en hardware de consumo**: con 1,54B de parámetros y cuantizaciones IQ4/IQ3, el modelo cabe en GPUs de 4-8 GB de VRAM y puede servir como asistente de chat en Ollama o LM Studio con la plantilla ChatML incluida, sin depender de API externa.
- **Investigación en seguridad y mecanismos de interpretabilidad**: el modelo es un caso de estudio de ablación direccional; los investigadores pueden comparar su tasa de rechazo (0,0) con la del Qwen2.5-1.5B-Instruct original y analizar qué capacidades se degradan tras la ablación, usando las métricas `asr` y `refusal_rate` publicadas como línea base.
- **Agentes con *tool calling* en pipelines ligeros**: la plantilla Jinja2 soporta `<tools>` y `<tool_call>` en XML, de modo que el modelo puede integrarse en un bucle de agente que invoque funciones (consultas a bases de datos, APIs HTTP) en entornos con recursos limitados.
- **Generación de código asistida en el editor**: gracias a la calibración con instrucciones de Python y a la ventana de 32K tokens, puede usarse para autocompletado y explicación de fragmentos en un IDE local mediante llama.cpp u Ollama, sin enviar código a servicios externos.
- **Atención al cliente automatizada con contexto largo**: los 32.768 tokens de contexto permiten mantener conversaciones multi-turno con historial extenso y documentos de referencia insertados en el prompt de sistema.
- **Prototipado de aplicaciones de chat sin restricciones de contenido**: para casos donde el filtrado del modelo base resulta demasiado restrictivo (por ejemplo, generación de ficción con temas sensibles o investigación sobre contenido dañino en entornos controlados), el modelo responde sin rechazos, siempre que el despliegue cumpla con las políticas aplicables.
- **Evaluación de cuantizaciones**: el repositorio ofrece tres niveles (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) con el mismo corpus de calibración, lo que permite medir empíricamente la pérdida de calidad frente al modelo en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros en la información disponible. Las únicas métricas presentes son las del modelo base previas a la cuantización:

| Métrica | Valor |
|---|---|
| asr | 0,487 |
| refusal_rate | 0,0 |
| baseline_refusal | 1,0 |

No se proporcionan métricas de perplejidad ni comparativas de calidad entre las distintas cuantizaciones (`IQ4_NL`, `IQ4_XS`, `IQ3_M`).

## Requisitos de hardware

- **VRAM estimada para inferencia**: para 1,54B de parámetros, en `IQ4_NL` o `IQ4_XS` se estiman aproximadamente 1,0-1,2 GB de pesos más la caché KV; en `IQ3_M`, alrededor de 0,8-0,9 GB. La caché KV para 32K de contexto añade entre 0,5 y 1,5 GB según la cuantización de la caché y el batch.
- **GPU recomendadas**: cualquier GPU con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 pueden ejecutarlo con holgura, aunque el modelo está claramente orientado a hardware de consumo.
- **Cabe en GPU de consumo**: sí, en GPUs de 4 GB en adelante (GTX 1650 4GB, RTX 3050, RTX 4060, etc.), y también en CPU mediante llama.cpp.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card; también es compatible con el formato GGUF en servidores de inferencia basados en llama.cpp.
- **Latencia y throughput**: no disponible; no se publican cifras de tokens por segundo ni latencia para ninguna de las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/qwen-1.5b-abliterated-i1-GGUF | 1,54B | 32.768 | Apache 2.0 | Cuantizaciones IQ4_NL, IQ4_XS, IQ3_M con calibración iMatrix; versión "uncensored" |
| ai-anytime/qwen-1.5b-abliterated | 1,54B | 32.768 | Apache 2.0 | Modelo base en precisión completa del que deriva este repositorio |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Modelo original con alineación de seguridad estándar; tasa de rechazo de referencia 1,0 |
| ggufvault/qwen-1.5b-abliterated-GGUF | 1,54B | 32.768 | Apache 2.0 | Mismo modelo base con K-quants estáticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

La comparativa de rendimiento frente a alternativas de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y contenido dañino**: la ablación direccional elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido que el Qwen2.5-1.5B-Instruct original bloquearía. La métrica `asr = 0,487` indica que aproximadamente la mitad de los ataques de jailbreak evaluados tuvieron éxito; no es un modelo seguro para despliegues públicos sin filtrado adicional.
- **Riesgo de alucinación**: al ser un modelo de 1,54B, la capacidad de razonamiento y la fidelidad factual son limitadas; es esperable una tasa de alucinación superior a la de modelos de mayor tamaño, especialmente en tareas de conocimiento factual y matemáticas complejas.
- **Degradación por cuantización**: las variantes `IQ3_M` e `IQ4_XS` son cuantizaciones agresivas; aunque se protegen tensores de salida y embeddings, no se publican métricas que cuantifiquen la pérdida de calidad frente al modelo en precisión completa.
- **Idiomas**: no se declara lista de idiomas soportados; el rendimiento fuera de inglés y chino (idiomas principales de la familia Qwen2.5) no está verificado en la información disponible.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base es un derivado "uncensored" de Qwen2.5-1.5B-Instruct; el usuario debe evaluar si el uso previsto cumple con las políticas de su organización y con la normativa aplicable (por ejemplo, el Reglamento de IA de la UE).
- **Contexto**: aunque se declaran 32.768 tokens, el rendimiento efectivo en contextos muy largos con un modelo de 1,54B no está validado en la información disponible.
- **Sin métricas de producción**: no hay datos publicados de throughput, latencia ni estabilidad en despliegues concurrentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Linaje ascendente: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de K-quants estáticos: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
