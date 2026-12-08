# kim23123425/Qwen4-35B-A3B-FP8-Corpus-v2

## Resumen

Qwen4-35B-A3B-FP8-Corpus-v2 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen4-35B-A3B-FP8 publicado por el usuario kim23123425 en Hugging Face. Se trata de un checkpoint derivado que conserva la arquitectura MoE original de Qwen4 y su cuantización FP8, pero incorpora una capa de adaptación LoRA en formato BF16 fusionada sobre las proyecciones lineales del decodificador. El objetivo declarado es reforzar la comprensión lectora en coreano, la extracción exacta de fragmentos y la supresión de caracteres foráneos no intencionados (hanzi simplificado, kana, cirílico) sin degradar matemáticas, código ni tool calling.

El modelo se distribuye en safetensors FP8 nativos para servidores con GPU NVIDIA mediante vLLM o SGLang, y cuenta con una variante GGUF en un repositorio hermano para consumo en una sola GPU o en Mac. La licencia es Apache 2.0 y la pipeline declarada es image-text-to-text, lo que indica que el modelo base conserva capacidades multimodales (visión) heredadas de Qwen4.

Es relevante ahora porque ejemplifica el patrón de ajustes finos quirúrgicos sobre modelos MoE cuantizados en FP8: modificar una fracción mínima de parámetros (0,0404 % del total) para corregir comportamientos específicos, manteniendo intactos los tensores de expertos en FP8 y los embeddings por capa. Es un caso útil para quienes despliegan Qwen4 en producción multilingüe y necesitan controlar la contaminación de caracteres en salidas en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text, con atención completa y atención lineal combinadas |
| Parametros totales | 56.823.261.843 (55,99 B según el autor) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) con escalas float32 por bloques de 128×128; BF16 en módulos seleccionados; GGUF Q4_K_M en repositorio hermano |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), GGUF (variante separada) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de decodificador que combina atención completa (10 capas) y atención lineal (30 capas), además de un codificador visual y un predictor multi-token (MTP). Los expertos enrutados se mantienen en FP8 con escalas de bloque de 128×128, y existen 128 tablas de Per-Layer Embedding (PLE) también en float8_e4m3fn con una escala global bfloat16. El ajuste fino se aplicó exclusivamente sobre 190 tensores BF16 de proyecciones lineales: q_proj, k_proj, v_proj y o_proj de atención completa, out_proj de atención lineal y las proyecciones gate, up y down del experto compartido, en las 40 capas.

El entrenamiento consistió en un LoRA de dos etapas con rank=32 y alpha=64, que afectó a 22.609.920 parámetros (el 0,0404 % del total de 55,99 B). La fusión se realizó en float32 y se redondeó a bfloat16, con verificación de reproducibilidad bit a bit en NVIDIA GB10 usando `torch.set_float32_matmul_precision("high")`. El autor documenta que 28 de los 33 shards son idénticos byte a byte al modelo original (SHA-256), y que dentro de los 5 shards modificados solo cambiaron los 190 tensores BF16, permaneciendo intactos los 10.263 tensores de expertos enrutados, el codificador visual, el MTP, embed_tokens y lm_head. No se especifican el número de tokens de entrenamiento ni la composición del dataset más allá de la mención a un "corpus" en coreano e inglés.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, con modos de razonamiento configurables (off, low, high, xhigh) heredados del modelo base.
- Comprensión lectora extractiva: respuestas a preguntas sobre pasajes con identificación de límites exactos de fragmento (evaluado sobre KorQuAD 1.0).
- Matemáticas y razonamiento lógico de varios pasos, con y sin modo thinking.
- Generación de código: funciones Python a partir de instrucciones en coreano y funciones JavaScript, con verificación mediante tests unitarios y HumanEval.
- Tool calling y function calling: el autor reporta 9/9 en pruebas de tool_call, JSON, instrucciones de sistema en inglés y multi-turno.
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), aunque el ajuste fino se centró en texto.
- Supresión de contaminación de caracteres foráneos (hanzi simplificado, kana, cirílico) en salidas en coreano, con reducción reportada de hasta el 84 % en caracteres hanzi fuera de paréntesis.
- Preservación de nombres propios, identificadores y símbolos en inglés (36/36 en la prueba del autor).
- Multilingüe limitado a coreano e inglés según la model card.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con instrucciones de sistema en inglés y respuestas en coreano, manteniendo el formato JSON y el tool calling, gracias a la preservación de estas capacidades reportada por el autor (9/9 en pruebas de tool_call y multi-turno).
- Extracción de respuestas en sistemas de búsqueda documental (RAG) sobre corpus coreanos: el ajuste mejora la identificación exacta de límites de fragmento (EM 70,09 % y F1 88,14 en KorQuAD 1.0 dev completo), lo que reduce respuestas parciales o desbordadas en pipelines de question answering extractivo.
- Generación de código en producción a partir de especificaciones en coreano: el modelo mantiene 8/8 en tests unitarios de funciones Python y 47/48 en JavaScript, por lo que puede integrarse en pipelines de CI/CD para autogenerar funciones con verificación automática.
- Traducción y redacción técnica coreano-inglés: la supresión de hanzi, kana y cirílico no intencionados (reducción del 84 % en caracteres hanzi en textos de alto riesgo) lo hace adecuado para generar documentación técnica y artículos donde la mezcla de escrituras es un defecto crítico.
- Asistencia matemática y razonamiento paso a paso en entornos educativos coreanos: con modo thinking activado mantiene 15/16 en problemas matemáticos y 32/32 en razonamiento de cuatro etapas, útil para tutores automáticos que deben mostrar el desarrollo.
- Procesamiento de documentos con componente visual: al conservar el codificador visual del modelo base, puede emplearse en tareas image-text-to-text como extracción de texto de capturas o descripción de figuras en coreano e inglés, aunque el ajuste no se evaluó específicamente en visión.
- Moderación y control de calidad lingüística: puede usarse como verificador de salidas de otros modelos para detectar contaminación de escrituras foráneas en textos coreanos, dado su rendimiento en las pruebas de mezcla de caracteres.

## Benchmarks y rendimiento

Los datos provienen de las evaluaciones del propio autor, realizadas en NVIDIA DGX Spark GB10 con el contenedor vllm/vllm-openai:qwen4. Se comparan el modelo oficial, Corpus-v1 y Corpus-v2.

| Evaluacion | Oficial | Corpus-v1 | Corpus-v2 |
|---|---|---|---|
| KorQuAD 1.0 dev completo EM / F1 (5.774 preguntas) | no disponible | no disponible | 70,09 % / 88,14 |
| KorQuAD 1.0 dev muestra EM / F1 (255 preguntas) | 68,63 % / 87,49 | 63,14 % / 85,34 | 70,59–70,98 % / 89,30–89,55 |
| Belebele coreano elección forzada (359 preguntas) | 78,55 % | 91,64 % | 89,69 % |
| Belebele coreano salida libre (300 preguntas) | 87,0 % | 87,7 % | 88,7–89,3 % |
| KMMLU 8 áreas (400 preguntas, thinking off) | 46,0 % | 52,0 % | 50,0–50,3 % |
| Matemáticas valor final, razonamiento off (13 preguntas) | 11/13 | 8/13 | 11–13/13 |
| Matemáticas valor final, razonamiento on (16 preguntas) | 15/16 | 15/16 | 15/16 |
| Razonamiento lógico off / on (8 preguntas cada uno) | 7/8 · 8/8 | 6/8 · 6/8 | 7/8 · 7/8 |
| Python tests unitarios desde instrucción coreana off / on | 8/8 · 8/8 | 8/8 · 8/8 | 8/8 · 8/8 |
| HumanEval check oficial off / on (16 preguntas) | 15/16 · 15/16 | 15/16 · 15/16 | 14/16 · 15/16 |
| JavaScript 12 funciones off / high (24+24) | 48/48 | 44/48 | 47/48 |
| Tool calling, JSON, instrucciones en inglés, multi-turno (9 casos) | 9/9 | 9/9 | 9/9 |
| Caracteres hanzi fuera de paréntesis en textos de riesgo (130 casos, temp 0,7) | 6.120 | 5.430 | 968–985 |
| Caracteres hanzi fuera de paréntesis en textos de riesgo (65 casos, temp 0,3) | 1.081 | 139 | 262–273 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el repositorio ocupa 60,2 GB, por lo que se necesita al menos esa cantidad más overhead de KV cache; el autor cita DGX Spark (128 GB), H100/H200 y RTX PRO 6000 (80–96 GB).
- GPU recomendadas: NVIDIA DGX Spark GB10, H100, H200, RTX PRO 6000; también RTX 4090 o 5090 en configuración de dos tarjetas con tensor parallelism (TP=2).
- No cabe en una GPU de consumo de 24–32 GB en FP8; para esos casos el autor remite al repositorio GGUF hermano con cuantización Q4_K_M.
- Opciones de despliegue: vLLM y SGLang de forma nativa para FP8; Ollama, LM Studio y llama.cpp mediante el GGUF; el autor menciona compatibilidad con Blackwell (GB10).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Corpus-v2 | 56,8 B totales | no disponible | Apache 2.0 | Hugging Face (FP8 y GGUF) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8 B totales | no disponible | Apache 2.0 | Hugging Face |
| Corpus-v1 (mismo autor) | 56,8 B totales | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en coreano e inglés; no se declara soporte para castellano ni otros idiomas, por lo que su uso en español no está validado.
- El ajuste fino se realizó sobre un subconjunto muy pequeño de parámetros (0,0404 %), por lo que las mejoras son específicas y pueden no generalizar fuera de los dominios evaluados (comprensión lectora coreana, extracción de fragmentos, supresión de escrituras foráneas).
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual fuera de los benchmarks citados.
- En HumanEval el modelo baja de 15/16 a 14/16 en modo off respecto al oficial, lo que indica una ligera pérdida en código en ese escenario.
- En Belebele de elección forzada, Corpus-v2 (89,69 %) queda por debajo de Corpus-v1 (91,64 %), aunque por encima del oficial (78,55 %).
- La información sobre longitud de contexto, número de tokens de entrenamiento y composición del dataset no está disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha, lo que implica escasa validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el autor incluye un archivo MODIFICATIONS.md con la notificación exigida por la cláusula 4(b); conviene conservarlo en redistribuciones.
- El uso comercial está permitido por la licencia, pero la responsabilidad sobre sesgos y calidad de las salidas recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kim23123425/Qwen4-35B-A3B-FP8-Corpus-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/kim23123425/Qwen4-35B-A3B-Corpus-v2-GGUF
- Archivo de modificaciones: https://huggingface.co/kim23123425/Qwen4-35B-A3B-FP8-Corpus-v2/blob/main/MODIFICATIONS.md
- Script de fusión LoRA: https://huggingface.co/kim23123425/Qwen4-35B-A3B-FP8-Corpus-v2/blob/main/training/merge_lora_to_fp8.py
- Script de reproducción de benchmarks: https://huggingface.co/kim23123425/Qwen4-35B-A3B-FP8-Corpus-v2/blob/main/eval/reproduce_benchmarks.py
