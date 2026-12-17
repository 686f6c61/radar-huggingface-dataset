# 1bit-MONSTER/Llama-3.2-1B-Instruct-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Llama-3.2-1B-Instruct de Meta, publicado por el usuario 1bit-MONSTER. No se trata de una cuantización propia: el autor re-aloja sin modificar los bytes de la cuantización Q4_K_M de bartowski (revisión `067b946cf014b7c697f3654f621d577a3e3afd1c`) y añade mediciones de rendimiento para su motor de inferencia "1bit engine" sobre hardware Strix Halo (AMD Ryzen AI Max+ 395 / Radeon 8060S).

El modelo base es un transformer decoder-only denso de 1.235.814.432 parámetros, orientado a instrucciones y conversación, con soporte multilingüe oficial (8 idiomas según Meta) y una ventana de contexto de 128.000 tokens. Su relevancia práctica reside en que permite ejecutar un modelo conversacional de Meta en hardware de consumo o en placas integradas con memoria unificada, a cambio de una pérdida de calidad medible frente al BF16 original.

El propio autor advierte de que la cuantización Q4_K_M no alcanza su umbral de calidad: mide un 90,2 % de coincidencia en top-1 (KLD media de 0,0337) frente al BF16 de `meta-llama/Llama-3.2-1B-Instruct`, por debajo del 95 % que exige para una cuantización "anunciada". Recomienda usar Q8_0 o superior si la calidad es prioritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base Llama 3.2) |
| Tipos de cuantizacion | Q4_K_M (único archivo en el repo); el autor recomienda Q8_0 o superior |
| Idiomas soportados | No disponible en la información del repo; el modelo base Llama 3.2 soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (`Llama-3.2-1B-Instruct-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 1B Instruct, un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU y atención con RoPE. No emplea mezcla de expertos ni arquitecturas híbridas SSM. El checkpoint contiene 1.235.814.432 parámetros en precisión completa, lo que sitúa el archivo Q4_K_M en torno a los 0,8 GB de tamaño de repositorio.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están documentados en la información proporcionada; corresponden a la model card de Meta para Llama 3.2, no a este repositorio. El autor de este repo no ha realizado entrenamiento ni ajuste fino: únicamente re-aloja los bytes de bartowski y documenta mediciones. La innovación técnica destacable de este repositorio es la integración con el "1bit engine" (ruta llama.cpp sobre GPU HRX) y las cifras de rendimiento medidas en Strix Halo.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, al ser un modelo Instruct.
- Razonamiento básico y resolución de tareas sencillas de matemáticas y código, limitado por el tamaño de 1B parámetros.
- Soporte de tool calling y function calling heredado del formato de chat de Llama 3.2 Instruct.
- Capacidad multilingüe limitada a los idiomas oficiales del modelo base (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Formato de chat con roles system/user/assistant y plantilla de Llama 3.2.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso con llama.cpp y motores derivados.
- No incluye visión, audio ni modo de razonamiento extendido; Llama 3.2 1B es un modelo solo de texto.

## Casos de uso

- Asistentes conversacionales en local: el modelo puede gestionar diálogos multi-turno en portátiles o mini-PC con memoria unificada, gracias a que el GGUF Q4_K_M ocupa menos de 1 GB y cabe en VRAM/RAM compartida.
- Prototipado rápido de aplicaciones de chat: permite iterar sobre prompts y plantillas de sistema en un portátil sin GPU dedicada, con latencias de generación de cientos de tokens por segundo en hardware integrado.
- Clasificación y extracción de información ligera: tareas de etiquetado de texto, resumen de correos o extracción de campos estructurados en pipelines de bajo coste donde no se requiere razonamiento complejo.
- Enrutamiento y preprocesado en pipelines de agentes: usar el modelo como primera capa para decidir si una consulta requiere un modelo mayor, aprovechando su bajo coste de inferencia.
- Educación y demostraciones: ejecutar un modelo instructivo real de Meta en aulas o talleres con hardware modesto, sin depender de APIs externas.
- Generación de código asistida en entornos con recursos limitados: autocompletado y explicación de fragmentos cortos, siempre que se acepte la menor precisión frente a modelos de mayor tamaño.
- Evaluación de motores de inferencia: el repositorio incluye cifras de `llama-bench` que permiten comparar el rendimiento del motor 1bit sobre Strix Halo frente a otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 90,2 % | 16 × 512 wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0337 | Mismo experimento |
| Umbral de calidad del autor | 95 % top-1 | El archivo Q4_K_M no lo alcanza |
| pp512 (prefill) | 11.412 ± 263 tok/s | Strix Halo, HRX, llama.cpp build `5776842df`, `--device HRX0 -ngl 99` |
| tg128 (generación) | 230 ± 1,8 tok/s | Mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (Vulkan, retirado) | 8.052 tok/s | Medición de 2026-09 |
| tg128 (Vulkan, retirado) | 223 tok/s | Medición de 2026-09 |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,8-1 GB con Q4_K_M, más overhead de contexto KV; con Q8_0 se duplica aproximadamente el peso de los pesos.
- GPU recomendadas: el autor ha medido sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada, ruta HRX). Cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en Q4_K_M mediante llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), y también en CPU con memoria suficiente.
- Opciones de despliegue: llama.cpp (ruta usada por el autor), el motor "1bit engine" (`1bit serve -m Llama-3.2-1B-Instruct-Q4_K_M.gguf --device hrx`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores compatibles con la API de OpenAI).
- Latencia y throughput estimados: 230 tok/s de generación y 11.412 tok/s de prefill en Strix Halo con el motor 1bit; en GPU de consumo el rendimiento será del mismo orden o superior en generación, y menor en prefill si la GPU es más antigua.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-Instruct (BF16, Meta) | 1,235 B | 128.000 | Llama 3.2 Community | Hugging Face (gated) |
| Llama-3.2-1B-Instruct-GGUF Q4_K_M (bartowski) | 1,235 B | 128.000 | Llama 3.2 Community | Hugging Face |
| Este repo (1bit-MONSTER, mirror Q4_K_M) | 1,235 B | 128.000 | Llama 3.2 Community | Hugging Face |
| Qwen2.5-1.5B-Instruct (GGUF) | 1,54 B | 32.768 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat (GGUF) | 1,1 B | 2.048 | Apache 2.0 | Hugging Face |

Frente a Qwen2.5-1.5B-Instruct, este modelo ofrece mayor contexto (128k frente a 32k) pero menor tamaño y, en Q4_K_M, una fidelidad medida del 90,2 % que el autor considera insuficiente. Frente a TinyLlama, el contexto y la calidad del instructivo de Meta son superiores, a costa de una licencia más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del propio autor: 90,2 % de coincidencia top-1 frente al 95 % exigido; para producción de calidad se recomienda Q8_0 o superior.
- Riesgo de alucinación elevado por el tamaño de 1B parámetros, especialmente en tareas de razonamiento, matemáticas y conocimiento factual.
- Contexto nominal de 128.000 tokens, pero la calidad en ventanas muy largas con un modelo de 1B es limitada en la práctica.
- Licencia Llama 3.2 Community: requiere atribución "Built with Llama" y una licencia separada si el producto supera 700 millones de usuarios activos mensuales; además aplica la Acceptable Use Policy de Meta, que no se incluye en el repositorio.
- El repositorio solo contiene el archivo Q4_K_M; no hay variantes Q5, Q6, Q8 ni FP16 en este repo.
- El autor no ha realizado la cuantización: cualquier problema de calidad del GGUF es atribuible a bartowski, no a este repositorio.
- Las mediciones de rendimiento corresponden a un único entorno (Strix Halo, una ventana en una máquina compartida) y no son extrapolables sin verificación.
- Idiomas: no confirmados en el repositorio; el modelo base declara 8 idiomas, con calidad desigual fuera del inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Llama-3.2-1B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Cuantización original de bartowski: https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/blob/main/LICENSE.txt
- Política de uso aceptable de Llama 3.2: https://www.llama.com/llama3-2/use-policy/
