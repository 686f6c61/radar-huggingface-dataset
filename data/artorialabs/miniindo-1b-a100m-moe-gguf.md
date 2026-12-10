# artorialabs/MiniIndo-1B-A100M-MoE-GGUF

## Resumen

MiniIndo-1B-A100M-MoE-GGUF es la exportación en formato GGUF del modelo base artorialabs/MiniIndo-1B-A100M-MoE, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Riel Augustus bajo el sello artorialabs. Está construido sobre la arquitectura qwen2_moe y cuenta con 1.030.407.040 parámetros totales, de los cuales aproximadamente 120,67 millones se activan por token, lo que lo sitúa en la gama de modelos compactos optimizados para inferencia local en CPU.

El modelo está especializado en indonesio e inglés, y esta versión GGUF está pensada para ejecutarse en llama.cpp sin parches, con el tensor lm_head materializado a partir de los embeddings atados para que cualquier build estándar cargue output.weight correctamente. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que el autor publica una matriz de cuantizaciones con benchmarks medidos en CPU x86-64 AVX2 de 4 hilos, incluyendo perplejidad sobre narrativa indonesia, lo que permite elegir el cuantizado adecuado con datos concretos y no con estimaciones. El modelo es adecuado para despliegues en entornos con recursos limitados, edge computing y aplicaciones conversacionales en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2_moe (transformer MoE) |
| Parametros totales | 1.030.407.040 (1,03B) |
| Parametros activos | ~120,67M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors y FP8 E4M3 en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura qwen2_moe, una variante de transformer con capas de mezcla de expertos. Con 1,03B parámetros totales y unos 120,67M activos por token, el enrutamiento activa una fracción pequeña de los expertos en cada paso, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación mayor que la de un modelo denso del mismo tamaño activo. El parámetro norm_topk_prob está configurado como false, y el tamaño intermedio de los expertos (moe_intermediate_size) es de 384.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor materializa lm_head.weight a partir de los embeddings atados (tied embeddings) para garantizar la compatibilidad con builds estándar de llama.cpp, lo que constituye una decisión de empaquetado relevante para el despliegue. Las pruebas de cuantización se realizaron con llama.cpp build b12778 sobre CPU x86-64 AVX2.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con formato de chat basado en etiquetas im_start e im_end.
- Razonamiento y resumen de conversaciones multi-turno, como se muestra en el ejemplo de la model card (resumen de un chat sobre incidencias en un servidor staging).
- Inferencia local en CPU sin GPU, gracias a su tamaño compacto y a las cuantizaciones de 605 MiB a 1967 MiB.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integración en servicios compatibles con la API de OpenAI.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidad multilingüe limitada a indonesio e inglés.

## Casos de uso

- Asistente conversacional local en indonesio: el modelo puede gestionar diálogos multi-turno con el formato de chat im_start/im_end, adecuado para aplicaciones de atención al usuario en dispositivos sin GPU gracias a sus cuantizaciones de menos de 1 GiB.
- Resumen de conversaciones y actas: tal como ilustra el ejemplo de la model card, puede condensar hilos de chat sobre incidencias técnicas (por ejemplo, errores en servidores staging y reinicios de contenedores) en puntos clave.
- Despliegue en edge computing y dispositivos embebidos: la cuantización Q3_K_M ocupa 605,44 MiB, lo que permite ejecutarlo en Raspberry Pi, mini-PC o contenedores con RAM muy limitada mediante llama.cpp.
- Prototipado rápido de aplicaciones de IA en indonesio: al ser Apache 2.0 y ejecutable con llama.cpp sin parches, sirve para validar productos dirigidos al mercado indonesio antes de escalar a modelos mayores.
- Generación de texto en pipelines por lotes: con un throughput de decodificación de hasta 55,94 t/s en Q8_0 sobre 4 hilos de CPU, es viable para tareas de generación masiva de contenido en entornos sin acelerador.
- Chatbot de soporte técnico interno: su ventana de contexto no documentada limita el uso con documentos muy largos, pero es suficiente para conversaciones de soporte de extensión moderada en indonesio e inglés.
- Filtrado y clasificación de texto ligero: puede emplearse para tareas de resumen y reescritura en indonesio dentro de sistemas de gestión documental con requisitos de privacidad que impiden enviar datos a la nube.

## Benchmarks y rendimiento

El autor publica benchmarks de cuantización medidos en CPU x86-64 AVX2 con 4 hilos (llama-bench -p 256 -n 128 -r 3) y perplejidad sobre narrativa indonesia de validación (llama-perplexity, 12 chunks, n_ctx=512, 4 secuencias):

| Archivo | Cuantizacion | Tamano (MiB) | BPW | Prompt pp256 | Decode tg128 | PPL (n_ctx=512) |
|---|---|---|---|---|---|---|
| F16 | F16 | 1967,08 | 16,01 | 143,35 t/s | 41,19 t/s | 83,23 ± 4,94 |
| Q8_0 | Q8_0 | 1046,64 | 8,52 | 134,55 t/s | 55,94 t/s | 83,49 ± 4,96 |
| Q6_K | Q6_K | 1046,64 | 8,52 | 124,13 t/s | 47,17 t/s | 83,49 ± 4,96 |
| Q5_K_M | Q5_K_M | 792,74 | 6,45 | 107,60 t/s | 54,77 t/s | 265,44 ± 14,49 |
| Q4_K_M | Q4_K_M | 741,97 | 6,04 | 103,04 t/s | 50,34 t/s | 84,35 ± 4,99 |
| Q3_K_M | Q3_K_M | 605,44 | 4,93 | 127,77 t/s | 48,18 t/s | 86,91 ± 5,15 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que Q5_K_M no es recomendable porque moe_intermediate_size=384 no es divisible por 256, lo que provoca que llama-quantize recurra a q5_1 en 241 de 411 tensores e infle la perplejidad hasta 265,44.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde 605,44 MiB (Q3_K_M) hasta 1967,08 MiB (F16); Q4_K_M ocupa 741,97 MiB y Q8_0 1046,64 MiB.
- GPU recomendadas: no se especifican; el modelo está validado en CPU x86-64 con AVX2. Cabe en cualquier GPU consumer con más de 2 GB de VRAM si se usa una build de llama.cpp con soporte CUDA.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 2 GB de memoria (GTX 1050 Ti, RTX 3050, RTX 4060, etc.), y también en CPU sin GPU.
- Opciones de despliegue: llama.cpp (build b12778 probada), llama-completion, llama-bench, llama-perplexity; el tag endpoints_compatible sugiere compatibilidad con servidores de endpoints tipo API OpenAI. No se documenta soporte explícito de vLLM, Ollama o TGI.
- Latencia y throughput: en CPU x86-64 AVX2 de 4 hilos, decodificación de 41,19 t/s (F16) a 55,94 t/s (Q8_0) y prompt processing de 103,04 t/s (Q4_K_M) a 143,35 t/s (F16). No se dispone de datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniIndo-1B-A100M-MoE | 1,03B | ~120,67M | no disponible | Apache 2.0 | GGUF, safetensors, FP8 | Especializado en indonesio |
| Modelos MoE compactos de propósito general (p. ej. Qwen1.5-MoE-A2.7B) | ~14B | ~2,7B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Mayor tamaño y activos, no especializado en indonesio |
| Modelos densos ~1B (p. ej. TinyLlama-1.1B) | ~1,1B | ~1,1B | 2K-4K | Apache 2.0 | safetensors, GGUF | Sin mezcla de expertos, menor eficiencia por token |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al estar entrenado principalmente en indonesio e inglés puede presentar un rendimiento deficiente en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada de fidelidad factual.
- Longitud de contexto no disponible, lo que impide planificar usos con documentos largos.
- El cuantizado Q5_K_M está explícitamente desaconsejado por el autor debido a la degradación severa de perplejidad (265,44 frente a 83,49 en Q8_0).
- Q6_K cae a q8_0 en las dimensiones de experto no alineadas a 256 (384), por lo que su tamaño y calidad coinciden con Q8_0.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base, no detallada.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- El modelo está validado en llama.cpp build b12778; otras versiones o backends no han sido probados por el autor.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE-GGUF
- Modelo base FP16: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE
- Modelo base FP8 E4M3: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE-FP8
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
