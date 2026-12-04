# CrashOverrideX/Quillan-Ronin-Mini

## Resumen

Quillan-Ronin-Mini es un modelo de generación de texto publicado por CrashOverrideX (usuario de Hugging Face vinculado al repositorio GitHub `leeex1/Quillan-Ronin`) bajo licencia Apache 2.0. La model card lo presenta como el miembro compacto de una supuesta flota "Quillan", construido mediante una fusión de cuatro donantes (Qwen 0.6B, Llama ~1B, BitNet 2B-4T y Falcon3 ~1B) con pesos ternarios BitNet 1.58b. Sin embargo, el propio autor reconoce en la model card que el trabajo está "IN PROGRESS - smoke-test gates only, no completion claim", es decir, que la fusión de donantes no está completada.

El dato verificable más relevante es que el checkpoint en formato safetensors contiene 494.032.768 parámetros (aproximadamente 0,49B), mientras que la model card afirma 815.396.270 parámetros para una arquitectura propia denominada `QuillanRoninSovereign`. Esta discrepancia entre el artefacto publicado y las cifras declaradas es una señal de advertencia importante. El repositorio ocupa 3,0 GB e incluye pesos en GGUF para su uso con Ollama.

El modelo se presenta como compatible con endpoints y con Ollama, y está pensado para generación de texto en inglés. No obstante, la model card contiene afirmaciones no contrastadas (9.520.000.000 "micro-agentes virtuales", resultados "en los 99" en ARC-AGI-3, tablas de rendimiento del 95-100% que el propio autor aclara que corresponden a otro sistema, no a este modelo). Por todo ello, debe evaluarse como un experimento de investigación temprano y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-0.5B-Instruct con pesos ternarios BitNet 1.58b (según model card); 24 tensores int8 con 24 tensores de escala |
| Parametros totales | 494.032.768 (safetensors, dato real); la model card declara 815.396.270 para `QuillanRoninSovereign` |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluido en el repo); pesos ternarios BitNet 1.58b en el checkpoint safetensors |
| Idiomas soportados | inglés (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La información disponible describe una arquitectura transformer derivada de Qwen2.5-0.5B-Instruct, con una capa de pesos ternarios BitNet 1.58b (24 tensores int8 acompañados de 24 tensores de escala). El autor menciona un tokenizer "custom Qwen-based" de 151.648 tokens, aunque indica que las versiones desplegadas de 151.936 y 128.256 son "legacy until recompiled". El forward pass se verificó con logits de forma `[1, 8, 151936]` y una carga estricta de claves de 530/530 sin claves faltantes ni inesperadas.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones más allá de la herencia del modelo base Qwen2.5-0.5B-Instruct. La model card describe una "fusión de cuatro donantes" (Qwen 0.6B, Llama ~1B, BitNet 2B-4T, Falcon3 ~1B) que, según el propio autor, está en progreso y no se ha completado en el artefacto publicado. Las afirmaciones sobre "35 swarms x 272M = 9.520.000.000 micro-agentes virtuales" y sobre una "Quillan Cognitive Harness" no constituyen características arquitectónicas verificables del checkpoint.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones a escala de 0,5B parámetros (capacidad limitada por el tamaño).
- Compatibilidad con Ollama mediante el comando `ollama run crashoverridex/Quillan-Ronin-mini`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Pesos ternarios BitNet 1.58b, orientados a inferencia de bajo coste computacional.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües: solo inglés declarado; no se documentan otros idiomas.

## Casos de uso

- Experimentación con pesos ternarios BitNet: el modelo sirve como banco de pruebas para evaluar el rendimiento de la cuantización ternaria 1.58b sobre una base Qwen2.5-0.5B, comparando precisión y velocidad frente a los pesos originales en fp16.
- Prototipado local en hardware modesto: al tratarse de un modelo de ~0,5B parámetros en GGUF, puede ejecutarse en CPU o en GPUs de gama baja para pruebas de integración de pipelines de generación de texto antes de escalar a modelos mayores.
- Evaluación de fusión de modelos: investigadores interesados en técnicas de model merging pueden estudiar el checkpoint para analizar cómo se comporta la combinación de donantes declarada, aunque la fusión esté incompleta.
- Generación de texto de baja latencia en inglés: para tareas simples de completado o resumen de fragmentos cortos donde el coste por token es prioritario y la calidad no es crítica.
- Docencia y divulgación: como ejemplo práctico de publicación de modelos en Hugging Face con GGUF y Ollama, útil para talleres sobre despliegue de modelos pequeños.
- Pruebas de compatibilidad de endpoints: verificar la integración de un modelo pequeño con infraestructuras compatibles con la API de endpoints antes de desplegar modelos mayores.
- No se recomienda su uso en atención al cliente, generación de código en producción ni agentes autónomos, dada la falta de validación y las discrepancias documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks verificables en la información disponible. La model card menciona tablas con resultados "en los 99" en ARC-AGI-3 y cifras del 95-100%, pero el propio autor aclara que corresponden a "Track A: the Quillan Cognitive Harness driving a third-party frontier base, not this model". Las celdas de "hard-exam" están pendientes de re-test y la evaluación privada de ARC-AGI-3 está pendiente. Por tanto, no se presentan números de rendimiento para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~0,5B parámetros, en fp16 requiere aproximadamente 1 GB de VRAM; en cuantización de 4 bits, alrededor de 300-400 MB; los pesos ternarios BitNet reducen aún más el requisito, aunque no se dispone de cifras oficiales de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura; también es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Ollama (`ollama run crashoverridex/Quillan-Ronin-mini`), llama.cpp mediante el GGUF incluido, y presumiblemente vLLM o TGI con los pesos safetensors (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Quillan-Ronin-Mini | 494M (safetensors) / 815M declarados | no disponible | Apache 2.0 | Hugging Face, Ollama | Pesos ternarios BitNet; fusión de donantes incompleta según el autor |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 | Hugging Face | Modelo base del que deriva; validado y ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1.540M | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 | Hugging Face | Alternativa de mayor tamaño y calidad dentro de la misma familia |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (según documentación pública de Hugging Face) | Apache 2.0 | Hugging Face | Alternativa pequeña validada para despliegue en dispositivos |

La comparación directa con Qwen2.5-0.5B-Instruct es la más pertinente, dado que Quillan-Ronin-Mini deriva de él. El modelo base cuenta con validación comunitaria extensa, mientras que Quillan-Ronin-Mini no presenta benchmarks verificables ni un estado de finalización confirmado.

## Limitaciones y advertencias

- Estado de desarrollo incompleto: el autor declara explícitamente "IN PROGRESS - smoke-test gates only, no completion claim"; la fusión de cuatro donantes no está terminada.
- Discrepancia de parámetros: el checkpoint safetensors contiene 494.032.768 parámetros, frente a los 815.396.270 declarados en la model card. Esta inconsistencia debe considerarse una señal de alerta sobre la fiabilidad de la documentación.
- Afirmaciones no verificadas: la model card incluye referencias a "9.520.000.000 micro-agentes virtuales", resultados en ARC-AGI-3 "en los 99" y tablas de rendimiento que el propio autor atribuye a otro sistema. No deben tomarse como métricas del modelo.
- Tokenizer inconsistente: el autor indica que el tokenizer canónico tiene 151.648 tokens, pero las versiones desplegadas (151.936 y 128.256) son "legacy until recompiled", lo que puede provocar problemas de tokenización en producción.
- Riesgo de alucinación: elevado, tanto por el tamaño reducido del modelo (~0,5B) como por la falta de evaluación publicada.
- Idioma: solo se declara inglés; no hay soporte multilingüe documentado.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del modelo desaconseja su empleo en producción sin una evaluación propia exhaustiva.
- Sin benchmarks verificables: no hay resultados de MMLU, HumanEval, GSM8K ni otras pruebas estándar que permitan comparar su calidad de forma objetiva.
- Contexto no documentado: se desconoce la longitud máxima de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/CrashOverrideX/Quillan-Ronin-Mini
- Ollama: https://ollama.com/crashoverridex/Quillan-Ronin-mini
- Sitio oficial: https://leeex1.github.io/Quillan-Ronin/
- GitHub: https://github.com/leeex1/Quillan-Ronin
- X (Twitter): https://x.com/Crashoverride_X
- Discord: https://discord.gg/JcFqvWKkRv
- DeepWiki: https://deepwiki.com/leeex1/Quillan-Ronin
- Grokipedia: https://grokipedia.com/page/Quillan-Ronin
- GoFundMe: https://gofund.me/a0667596d
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
