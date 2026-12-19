# Firworks/Muse-Glimmer-1.5-30B-mxfp4

## Resumen

Muse-Glimmer-1.5-30B-mxfp4 es una cuantización de precisión mixta del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario Firworks. El modelo original es un image-text-to-text de 30.000 millones de parámetros con una torre de visión ViT-G/14 de 50 capas y un vocabulario de 202.048 tokens; esta variante reduce el peso total de 59,55 GB (BF16) a 22,59 GB aplicando cuantización MXFP4A16 sobre las capas lineales del decodificador de texto.

La relevancia de esta ficha radica en que demuestra una reducción de huella del 62,1 % (2,64×) manteniendo una fidelidad medida frente al modelo BF16: perplejidad de 8,8962 en WikiText-2 frente a 8,5855 del original, con un 90,04 % de acuerdo top-1 y una similitud coseno de logits de 0,9969. Está pensada para despliegues en GPU con memoria limitada o para aprovechar el soporte nativo de formatos OCP MX en Blackwell y CDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto con torre de visión ViT-G/14 de 50 capas) |
| Parametros totales | 30B (modelo base); recuento sin verificar en la ficha |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (valor de `--max-model-len` recomendado en la configuración de vLLM) |
| Tipos de cuantizacion | MXFP4A16 (W4A16): pesos lineales del decodificador en FP4 con escalas E8M0 por bloque de 32; activaciones en BF16/FP16; visión, embeddings, `lm_head` y RMSNorms en BF16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 22,59 GB), formato `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con decodificador de texto de 52 capas y una torre de visión ViT-G/14 de 50 capas más adaptador y proyección de visión. La cuantización se aplicó únicamente a las 832 matrices lineales del decodificador (`q/k/v/o_proj`, `self_attn.gate_proj` y `mlp.{gate,up,down}_proj`), empaquetadas en FP4 con escalas compartidas E8M0 de 8 bits y `group_size=32`. Los 1.020 tensores restantes (torre de visión, `embed_tokens`, `lm_head` de 202.048 tokens y RMSNorms) se mantienen en BF16 completo para preservar la fidelidad multimodal y de logits.

El proceso de cuantización fue one-shot con LLM Compressor 0.16.0 y compressed-tensors 0.21.0, usando el observador de pesos `imatrix_mse` (rejilla exponencial, `norm=2.8`, `magnitude_normalization=True`) sobre 262.144 tokens de calibración (256 × 1.024) de un mix disjunto: 35 % código (Magicoder-OSS-Instruct-75K), 25 % matemáticas/razonamiento (NuminaMath-CoT), 25 % chat multiturno (ultrachat_200k) y 15 % prosa (fineweb-edu). El modelo base incluye modo de razonamiento configurable mediante `reasoning_effort` con niveles `low`, `medium`, `high` y `xhigh`, y parsers específicos `muse_glimmer` para tool calling y razonamiento en vLLM.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`: low, medium, high, xhigh).
- Matemáticas de varios pasos (verificado con `347 × 28 = 9716` con derivación paso a paso).
- Generación de código Python (verificado con una implementación de `is_balanced` basada en pila).
- Comprensión de imágenes: descripción de contenido visual, relaciones espaciales y colores (verificado con una imagen sintética dividida en rojo/azul con círculo amarillo centrado).
- Tool calling / function calling con parser `muse_glimmer` en vLLM y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento y el modo de esfuerzo.
- Capacidades multilingües: limitadas al inglés según la model card.
- Contexto largo de hasta 131.072 tokens con chunked prefill y prefix caching en vLLM.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) gracias a su torre de visión ViT-G/14 y a una ventana de 131.072 tokens, manteniendo el historial completo sin truncado.
- Asistente de código en producción: soporta tool calling con parser `muse_glimmer` y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección de errores, con la ventaja de ocupar 22,59 GB en lugar de 59,55 GB.
- Resolución de problemas matemáticos con traza: el modo `reasoning_effort` permite ajustar el coste de cómputo entre respuestas rápidas (`low`) y derivaciones extensas (`xhigh`), útil en tutores automáticos o evaluación de razonamiento.
- Análisis de documentos con imágenes: informes, facturas o diagramas pueden procesarse junto con texto largo gracias al contexto de 131.072 tokens y a la codificación visual en BF16.
- Despliegue en GPU de gama alta con memoria limitada: la reducción del 62,1 % permite servir el modelo en una sola GPU de 24-32 GB con cuantización MXFP4A16, o en Blackwell/CDNA4 aprovechando el soporte nativo de formatos OCP MX.
- Agentes autónomos multi-paso: la combinación de tool calling, parser de razonamiento y contexto largo lo hace adecuado para agentes que encadenan llamadas a herramientas y mantienen estado durante muchas iteraciones.
- Evaluación comparativa de cuantizaciones: al publicarse junto a la variante FP8 del mismo autor, sirve como referencia para medir el impacto de MXFP4A16 frente a FP8_BLOCK en tareas de texto, código y matemáticas.

## Benchmarks y rendimiento

Evaluación exacta con recarga desde disco mediante `AutoModelForImageTextToText.from_pretrained` sobre splits disjuntos de held-out (WikiText-2 test: 15.345 tokens; Code+Math de gsm8k test + mbpp sanitized test: 8.184 tokens):

| Modelo / Variante | Tamano de pesos | WikiText-2 PPL | WikiText-2 KL ↓ | WikiText-2 Top-1 ↑ | Code+Math PPL | Code+Math KL ↓ | Code+Math Top-1 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | 59,55 GB | 8,5855 | 0,00000 | 100,00 % | 6,8474 | 0,00000 | 100,00 % |
| `Firworks/Muse-Glimmer-1.5-30B-fp8` (FP8_BLOCK W8A8) | 34,39 GB | 8,6161 | 0,00625 | 96,61 % | 6,6979 | 0,09607 | 95,34 % |
| `Firworks/Muse-Glimmer-1.5-30B-mxfp4` (MXFP4A16) | 22,59 GB | 8,8962 | 0,06060 | 90,04 % | 7,1020 | 0,32226 | 88,03 % |
| `MXFP4XFP8` (mismos pesos, activaciones FP8 group-128 dinámicas) | 22,59 GB | 8,9016 | 0,06235 | 89,87 % | 6,9711 | 0,32317 | 87,84 % |

Verificación cualitativa en vivo (greedy, `do_sample=False`, `reasoning_effort="low"`): QA factual exacto (`Tokyo`), matemáticas multi-paso exactas (`347 × 28 = 9716`), código Python correcto (`is_balanced`) y descripción visual precisa de una imagen sintética dividida en rojo/azul con círculo amarillo centrado.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,59 GB de pesos en MXFP4A16; con overhead de KV cache y activaciones en BF16/FP16, se recomienda al menos 24-32 GB de VRAM para contexto moderado y 40-80 GB para contexto largo (hasta 131.072 tokens).
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada para la calibración), H100, y GPUs Blackwell (GB10, B100, B200, RTX 50xx) que soportan OCP MX de forma nativa; AMD CDNA4 también con soporte nativo.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB o más (RTX 3090, RTX 4090, RTX 5090) con contexto reducido; en arquitecturas anteriores a Blackwell el formato se dequantiza a BF16/FP16 mediante W4A16 Marlin, manteniendo la ventaja de huella y ancho de banda.
- Opciones de despliegue: vLLM (requiere build con el PR #75696 para soporte nativo de Muse Glimmer 1.5), SGLang (PR #59492), y `transformers >= 5.15` con `compressed-tensors >= 0.20` para carga directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | 30B | 131.072 tokens | 59,55 GB | Apache 2.0 | Hugging Face |
| `Firworks/Muse-Glimmer-1.5-30B-fp8` (FP8_BLOCK W8A8) | 30B | 131.072 tokens | 34,39 GB | Apache 2.0 | Hugging Face |
| `Firworks/Muse-Glimmer-1.5-30B-mxfp4` (MXFP4A16) | 30B | 131.072 tokens | 22,59 GB | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; se remite a la model card del modelo base para detalles de seguridad y sesgos.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización introduce una degradación medible (KL de 0,06060 en WikiText-2 y 0,32226 en Code+Math frente a BF16), por lo que en tareas sensibles conviene validar contra el modelo BF16.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés (`en`); el contexto máximo verificado en la configuración de vLLM es de 131.072 tokens, pero el rendimiento en contextos muy largos no está medido en la información disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft; se recomienda revisar la model card del modelo base para condiciones adicionales.
- Caveats para producción: el soporte nativo en vLLM depende del PR #75696 (y en SGLang del PR #59492), por lo que es necesario usar un build que los incluya; en GPUs anteriores a Blackwell el rendimiento depende de la dequantización W4A16 Marlin; los pesos de visión, embeddings y `lm_head` permanecen en BF16, de modo que el ahorro de memoria es menor en cargas multimodales intensivas.
- El recuento de parámetros de la ficha está marcado como no verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-mxfp4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante FP8 del mismo autor: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-fp8
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM PR #75696 (soporte Muse Glimmer 1.5): https://github.com/vllm-project/vllm/pull/75696
- SGLang PR #59492: https://github.com/sgl-project/sglang/pull/59492
