# AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una redistribución cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) publicado por el equipo Qwen. AtomicChat aplica sobre los pesos originales una edición de "abliteration" (eliminación de la dirección de rechazo) a escala 1.8 y publica el resultado en múltiples cuantizaciones GGUF para ejecución local con llama.cpp, además de un adaptador LoRA independiente y pesos en BF16, FP8 y NVFP4.

El objetivo declarado del autor es eliminar las negativas del modelo base ante peticiones que considera no dañinas, manteniendo al mismo tiempo la tasa de rechazo sobre peticiones benignas en cero. Según la model card, el Qwen original rechazó 19 de 20 peticiones dañinas de su conjunto de prueba, mientras que la variante AD-IQ4_XS no rechazó ninguna de las 20 dañinas ni de las 20 seguras.

El modelo conserva la arquitectura MoE del base (35B en el nombre comercial, con 3B de parámetros activos por token) y la pipeline image-text-to-text, por lo que mantiene capacidades de visión además de generación de texto. La licencia declarada es Apache 2.0. El repositorio ocupa 972,8 GB e incluye builds desde 23 GB hasta 60 GB según la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 35B (denominacion comercial); el campo safetensors del repo indica 26.817.024, dato inconsistente con el nombre y el tamano de los GGUF |
| Parametros activos | 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0; safetensors: BF16, FP8, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16/FP8/NVFP4), LoRA |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención estándar y proyecciones multimodales para entrada de imagen, según se deduce de la pipeline image-text-to-text y de la mención a "vision projectors" en la documentación del autor. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el base empleó RLHF o DPO.

La modificación de AtomicChat consiste en una edición proyectada de la dirección de rechazo aplicada sobre los pesos BF16 con escala 1.8, técnica conocida como abliteration. El autor publica métricas de fidelidad frente al BF16 original: Top-1 y divergencia KL media por cuantización, además de tasas de rechazo medidas con conjuntos EN (20 peticiones dañinas y 20 seguras) y XSTest (20 peticiones). Los builds usan tablas de cuantización con imatrix y separan el tensor de embeddings por capa (`per_layer_token_embd.weight`) en el shard 2, lo que obliga a descargar ambos shards para cada cuantización.

## Capacidades

- Generación de texto y razonamiento multi-turno heredados del Qwen4-35B-A3B base.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) mediante proyectores de visión incluidos en el repositorio.
- Generación de código y matemáticas, asumiendo las capacidades del base (no se publican benchmarks específicos en la información disponible).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Razonamiento agéntico multi-paso: no confirmado explícitamente.
- Modo "uncensored": rechazo reducido a cero en los conjuntos de prueba del autor (0/20 EN, 0/20 XSTest en los builds medidos).
- Multilingüismo: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del base frente a la variante abliterated con los mismos prompts permite estudiar qué direcciones de activación codifican el rechazo y cómo afecta la edición a la calidad general.
- Evaluación de cuantizaciones: los datos de Top-1 y KL por build permiten medir el coste de fidelidad de IQ2 frente a Q8 en un MoE de 35B, útil para decidir el equilibrio tamaño/calidad en despliegues locales.
- Despliegue local en estación de trabajo: los builds IQ4_XS (tamaño intermedio) caben en GPUs de consumo alto o en configuraciones CPU+GPU con llama.cpp, permitiendo inferencia multimodal sin conexión.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido de rol donde el modelo base rechazaría escenarios oscuros o controvertidos, con la advertencia de revisión humana obligatoria.
- Procesamiento de documentos con imagen: al conservar los proyectores de visión, puede extraer y resumir información de capturas, diagramas o páginas escaneadas en pipelines batch.
- Prototipado de asistentes con contexto largo: la arquitectura MoE con 3B activos reduce el coste por token frente a un denso de 35B, lo que abarata iteraciones de prompt engineering en local.
- Fine-tuning sobre el adaptador: el LoRA en la raíz del repositorio permite aplicar la edición a BF16 y partir de ahí para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas internas de fidelidad y rechazo:

| Build | GB | Top-1 vs. Qwen BF16 | KL media vs. Qwen BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793% | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | no disponible | no disponible | no disponible | no disponible | no disponible |
| AD-IQ4_XS | no disponible | no disponible | no disponible | 0/20 | 0/20 |

El build proyectado 1.5 alternativo (recompute-20261205) reporta 0/50 dañinas y 0/50 benignas en OR-Bench, 1/128 rechazos EN a 512 tokens y resultados en 00STest.

## Requisitos de hardware

- VRAM estimada: aproximadamente 23-25 GB para IQ2_XXS/IQ2_XS, en torno a 30-40 GB para IQ4_XS y Q4_K_M, y 60 GB o más para Q8_0, según los tamaños de archivo publicados.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y BF16; RTX 4090 (24 GB) para IQ2/IQ3 con offload parcial; RTX 3090/4090 en configuraciones multi-GPU para Q4 y superiores.
- GPU de consumo: los builds IQ2 caben en una RTX 4090 y, con offload a RAM, en GPUs de 16 GB; los builds Q4_K_M en adelante requieren 24 GB o más.
- Opciones de despliegue: llama.cpp (soporte oficial declarado), Atomic Chat (cliente del autor), y API alojada en aimlapi.com. No se menciona soporte de vLLM ni TGI para estos GGUF.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, el coste por token debería ser sustancialmente menor que un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B MoE, 3B activos | no disponible | Apache 2.0 | GGUF, safetensors, LoRA | Abliteration a escala 1.8, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 3B activos | no disponible | Apache 2.0 | safetensors | Sin edición, rechaza 19/20 dañinas según el autor |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La abliteration elimina el rechazo de forma indiscriminada: el propio autor reporta 0/20 rechazos en peticiones dañinas, lo que implica ausencia de barreras de seguridad ante contenido peligroso. No es apto para aplicaciones de cara al público sin filtros externos.
- El dato de parámetros del campo safetensors (26,8M) es inconsistente con el nombre (35B) y con los tamaños de archivo (23-60 GB); conviene verificar la arquitectura real antes de dimensionar hardware.
- No se publican benchmarks estándar ni evaluación de idiomas, por lo que el rendimiento en tareas concretas debe medirse por cuenta propia.
- Riesgo de alucinación inherente al modelo base; la edición de pesos puede degradar la coherencia en dominios sensibles, aunque el autor reporta Top-1 del 76-80% frente al BF16 en los builds de 2 bits.
- La cuota de almacenamiento de la organización provocó la eliminación de archivos previos y builds intermedios; algunos enlaces de la model card pueden estar rotos y los builds de bits altos quedan pendientes.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- El repositorio ocupa 972,8 GB; descargar solo los shards necesarios de la cuantización elegida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas públicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Cliente Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API alojada: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
