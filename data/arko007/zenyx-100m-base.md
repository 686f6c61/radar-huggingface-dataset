# Arko007/Zenyx-100M-Base

## Resumen

Zenyx-Mini-Base (publicado en el Hub originalmente como `Arko007/Zenyx-100M-Base`) es un modelo de lenguaje decoder-only de 151 M de parametros entrenado desde cero por el autor Arko007 sobre 48.000 millones de tokens. El entrenamiento se realizo mayoritariamente en dos NVIDIA Tesla T4, con ejecuciones mas cortas en B200 y B300. Su diseno sigue el layout estandar de `Qwen3ForCausalLM`, por lo que se carga con `transformers` sin codigo personalizado.

Se trata de un modelo base: su funcion es continuar texto, no mantener conversaciones. Para uso conversacional el autor remite a Zenyx-Mini. La relevancia practica reside en que sirve como referencia reproducible de entrenamiento desde cero a escala pequena, con un conjunto de benchmarks propio (Pile bits per byte por dominio, Fact1000, ArithMark) y comparaciones contra modelos de tamano similar como BetterGPT-150M y Muse2-230M.

La arquitectura combina 18 capas de ancho 768 con atencion GQA (12 cabezas de query y 4 de key-value de 64 dimensiones), SwiGLU de 2048, RoPE con theta 500.000, RMSNorm y QK-norm, con embeddings atados. El contexto nominal es de 2.048 tokens, ampliable experimentalmente a 32.768 mediante una memoria de segmentos opcional de 1,2 M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (18 capas, ancho 768, GQA 12Q/4KV, SwiGLU 2048, RoPE theta 500.000, RMSNorm, QK-norm, embeddings atados) |
| Parametros totales | 151,0 M (+1,2 M de la memoria de segmentos opcional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens; 32.768 con memoria de segmentos experimental |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors; el autor recomienda pesos fp32 con autocast fp16 en GPU) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, layout `Qwen3ForCausalLM`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 18 capas y 768 de ancho, con atencion agrupada (12 cabezas de query y 4 de key-value de 64 dimensiones), FFN SwiGLU de 2048, RoPE con theta de 500.000, normalizacion RMSNorm con QK-norm y embeddings atados. El tokenizador es un BPE a nivel de byte propio con una segunda etapa de fusiones entre palabras, de 49.105 tokens, que rinde 4,56 bytes por token sobre el texto de entrenamiento. El contexto nativo es de 2.048 tokens; una memoria de segmentos opcional de 1,2 M de parametros permite alcanzar 32.768 tokens en modo experimental.

El entrenamiento cubre 48.000 millones de tokens, en su mayoria en dos Tesla T4 y con tramos mas cortos en B200 y B300. Los pesos finales corresponden al paso 89.818 de una ejecucion en la que los splits de test de ARC y SciQ entraron en la mezcla de entrenamiento, por lo que solo las filas de validacion de esos benchmarks son realmente held-out. El modelo ha visto texto plano, ChatML con etiquetas think opcionales y llamadas a herramientas con el formato `<tool_call>[{"name": ..., "arguments": {...}}]</tool_call>`. No se documentan fases de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y continuacion de documentos en ingles (modelo base, no ajustado para dialogo).
- Razonamiento de baja profundidad y conocimiento factual limitado, coherente con sus 151 M de parametros.
- Aritmetica basica: 50,4% de acierto exacto en 16.000 problemas fuera del conjunto de entrenamiento (medido en el paso 45.600, no repetido en los pesos finales).
- Soporte de tool calling mediante el formato `<tool_call>` con nombre y argumentos en JSON, presente en los datos de entrenamiento.
- Soporte de formato ChatML y de etiquetas think opcionales en los datos vistos.
- Procesamiento de documentos largos hasta 32.768 tokens mediante el script `long_context.py` y la memoria de segmentos.
- Capacidades multilingues: no disponibles (solo ingles).

## Casos de uso

- Prototipado de pipelines de generacion de texto en local: el modelo cabe en cualquier GPU consumer y se carga con `AutoModelForCausalLM`, lo que permite iterar sobre prompts y formatos de salida sin coste de API.
- Educacion e investigacion sobre entrenamiento desde cero: al documentar arquitectura, tokenizador y curvas de Pile bits per byte por dominio, sirve como caso de estudio reproducible para comparar tecnicas de preentrenamiento a escala 150 M.
- Autocompletado de documentos tecnicos en ingles: su contexto de 2.048 tokens y su BPE de 4,56 bytes por token encajan en tareas de continuacion de parrafos, notas y documentacion.
- Resumen y preguntas sobre documentos largos: el script `long_context.py` permite pasar un fichero y una pregunta con prefijo `Summary:` aprovechando la memoria de segmentos hasta 32.768 tokens.
- Generacion asistida de llamadas a herramientas en prototipos de agentes: el formato `<tool_call>` visto en entrenamiento permite experimentar con deteccion de intencion y emision de JSON estructurado en un modelo minimo.
- Evaluacion comparativa de modelos pequenos: sus resultados en Pile bits per byte por dominio frente a BetterGPT-150M y Muse2-230M lo convierten en una linea base para medir mejoras en modelos de 100-250 M.
- Generacion de ejercicios aritmeticos sencillos en entornos educativos: con un 50,4% de acierto exacto en problemas fuera de entrenamiento, es util como generador de borradores con verificacion posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los pesos finales (paso 89.818), zero-shot salvo indicacion. "acc / norm" es exactitud y exactitud normalizada por longitud.

| Benchmark | Resultado |
|---|---|
| Fact1000 (sin items aritmeticos) | 77,6% (75,3%) |
| SciQ, validacion (acc / norm) | 81,2 / 77,9 |
| SciQ, test (acc / norm) | 81,5 / 75,8 |
| ARC-Easy, validacion | 51,1 / 42,8 |
| ARC-Easy, test | 52,7 / 47,4 |
| ARC-Challenge, validacion | 21,7 / 27,1 |
| ARC-Challenge, test | 25,4 / 28,6 |
| LAMBADA (accuracy; perplexity) | 43,1; 6,95 |
| Pile bits per byte (22 dominios, media ponderada) | 1,022 |
| Pile bits per byte (media de dominios) | 1,169 |
| WikiText bits per byte | 1,030 |
| HellaSwag (acc / norm) | 29,5 / 32,4 |
| PIQA | 62,5 / 63,4 |
| WinoGrande | 52,8 |
| OpenBookQA | 17,4 / 26,0 |
| BoolQ | 59,9 / 61,6 |
| COPA (100 items) | 60 |
| MMLU, 5-shot (14.042 preguntas) | 25,5 ± 0,7 |
| RACE (acc / norm) | 29,8 / 33,5 |
| CommonsenseQA (acc / norm) | 28,3 / 31,1 |
| LogiQA (acc / norm) | 21,8 / 27,8 |
| WSC273 | 56,0 |
| TruthfulQA (mc1; mc2) | 21,4; 37,4 |
| ArithMark-3 (acc / norm) | 38,8 / 38,4 |
| ArithMark-2 (acc / norm) | 64,3 / 63,9 |

Comparativa de Pile bits per byte (media ponderada de 22 dominios; menor es mejor) frente a modelos de tamano similar, segun la propia model card:

| Modelo | Pile bpb (ponderado) | Pile bpb (media de dominios) |
|---|---|---|
| Zenyx-Mini-Base (paso 89.818) | 1,022 | 1,169 |
| BetterGPT-150M | 1,066 | 1,232 |
| Muse2-230M | 1,193 | 1,387 |
| Zenyx-V3 | 0,999 | 1,159 |

Advertencia del autor: los splits de test de ARC y SciQ entraron en la mezcla de entrenamiento, por lo que solo las filas de validacion son held-out. El error estandar es de aproximadamente 1,4 puntos sobre 1.000 items.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 151 M de parametros, de modo que en fp32 ocupa unos 0,6 GB de pesos y en fp16 unos 0,3 GB. Con cache KV para 2.048 tokens la huella total queda por debajo de 1 GB en cualquier configuracion habitual.
- GPU recomendadas: el autor entreno en Tesla T4, B200 y B300; para inferencia cualquier GPU con al menos 2 GB de VRAM es suficiente. RTX 4090, A100 y H100 lo ejecutan con enorme holgura.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta consumer moderna (GTX 1060 en adelante, RTX 20/30/40, incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soporte nativo, `text-generation-inference` y endpoints compatibles segun los tags del Hub). No se documenta soporte explicito en llama.cpp u Ollama en la informacion disponible, aunque al adoptar el layout `Qwen3ForCausalLM` la conversion a GGUF es viable por herramientas externas.
- Latencia y throughput estimados: no disponibles. El autor recomienda generar bajo `torch.autocast("cuda", dtype=torch.float16)` con pesos fp32, y fija un penalty de repeticion de aproximadamente 1,1 en `generation_config.json` porque la decodificacion greedy entra en bucles en textos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pile bpb (ponderado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenyx-Mini-Base | 151 M (+1,2 M opcionales) | 2.048 (32.768 con memoria de segmentos) | 1,022 | Apache-2.0 | Hugging Face |
| BetterGPT-150M | No disponible | No disponible | 1,066 | No disponible | No disponible en la informacion |
| Muse2-230M | 230 M (deducido del nombre) | No disponible | 1,193 | No disponible | No disponible en la informacion |
| Zenyx-V3 | No disponible | No disponible | 0,999 | No disponible | No disponible en la informacion |

Los tres modelos de comparacion provienen de la tabla de Pile bits per byte incluida en la model card. No se dispone de sus especificaciones completas ni de resultados en el resto de benchmarks.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: continuara texto y puede derivar en divagaciones; para conversacion el autor remite a Zenyx-Mini.
- Riesgo alto de alucinacion en conocimiento factual: MMLU 5-shot de 25,5%, HellaSwag 29,5% y WinoGrande 52,8% indican que la capacidad de almacenar conocimiento es muy limitada a 151 M de parametros.
- Solo entrenado en ingles; no hay evidencia de competencia en castellano ni en otros idiomas.
- La decodificacion greedy entra en bucles en textos largos; el autor recomienda penalty de repeticion de aproximadamente 1,1.
- La equivalencia entre el formato de chat, las etiquetas think y las llamadas a herramientas se midio en el paso 45.600 y no se volvio a verificar en los pesos finales.
- Contaminacion declarada: los splits de test de ARC y SciQ entraron en la mezcla de entrenamiento; solo las cifras de validacion son held-out. Fact1000 es un test escrito por el autor (linea base aleatoria del 25%).
- La memoria de segmentos para contexto largo (32.768 tokens) es experimental.
- El repositorio ocupa 1.581,9 GB segun los metadatos del Hub, cifra desproporcionada para un modelo de 151 M que sugiere artefactos de entrenamiento o checkpoints adicionales en el repo; conviene revisar los ficheros antes de descargar.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arko007/Zenyx-100M-Base
- Variante conversacional Zenyx-Mini: https://huggingface.co/Arko007/Zenyx-Mini
- Script de inferencia: `inference.py` en el repositorio del modelo
- Script de contexto largo: `long_context.py` en el repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
