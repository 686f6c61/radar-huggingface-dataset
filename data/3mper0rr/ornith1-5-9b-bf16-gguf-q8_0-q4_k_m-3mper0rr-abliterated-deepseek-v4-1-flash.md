# 3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash

## Resumen

Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash es un ajuste fino del modelo Ornith 1.5 9B (en su variante "abliterated" de 3MPER0RR), especializado en razonamiento general y programación competitiva. Lo publica el usuario 3MPER0RR en Hugging Face y se ha entrenado destilando datos de DeepSeek V4 y DeepSeek V4.1 Flash mediante QLoRA, con posterior fusión en los pesos BF16 base.

El resultado es un checkpoint autónomo de ~9B parámetros disponible en safetensors BF16 y en varios ficheros GGUF (BF16, Q8_0 y Q4_K_M), además de un proyector visual BF16 que permite su uso en modelos multimodal. El modelo está etiquetado como image-text-to-text y text-generation, soporta plantillas de chat y se distribuye con licencia Apache 2.0, lo que lo hace atractivo para experimentación y despliegue comercial.

Es relevante porque combina una longitud de contexto de entrenamiento de 4.096 tokens con datos de razonamiento en cadena (etiquetas think) y programación algorítmica, en un tamaño que puede ejecutarse en GPU de consumo mediante cuantización Q4_K_M (5,291 GiB según la model card).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Full Attention, Gated DeltaNet y proyecciones MLP (según la model card); derivada de Ornith 1.5 9B |
| Parámetros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada durante el ajuste) |
| Tipos de cuantización | BF16 (16,690 GiB), Q8_0 (8,873 GiB), Q4_K_M (5,291 GiB); proyector visual BF16 (0,858 GiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (BF16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Ornith 1.5 9B, en concreto su versión "abliterated" de 3MPER0RR. La model card indica que el ajuste se aplicó sobre los bloques de Full Attention, Gated DeltaNet y las proyecciones MLP, lo que sugiere una arquitectura híbrida combinando atención tradicional con capas SSM/recurrentes del tipo Gated DeltaNet. El ajuste se hizo con QLoRA (rango 16, alfa 32, tasa de aprendizaje 1e-4, tamaño de batch efectivo 8, una época) y después se fusionó el adaptador en los pesos BF16 originales para obtener un modelo autónomo.

El entrenamiento usó 13.721 muestras (13.035 de entrenamiento y 686 de validación) procedentes de dos datasets: `Jackrong/DeepSeek-V4-Distill-8000x` (razonamiento general e instrucciones) y `Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill` (programación competitiva y razonamiento algorítmico). Los datos de programación competitiva provienen a su vez de DeepMind CodeContests (3.335 muestras) y Open-R1 Codeforces (2.760 muestras). La cadena de destilación incluye profesores como DeepSeek-V4-Flash y DeepSeek-V4.1-Flash-1017. No se indica si hubo RLHF o DPO en esta fase.

## Capacidades

- Generación de texto en inglés con plantilla de chat conversacional.
- Razonamiento con cadenas de pensamiento (etiquetas think, según los tags del modelo).
- Programación y programación competitiva (algoritmia, resolución de problemas de Codeforces/CodeContests).
- Instrucciones generales y seguimiento de prompts (por el dataset de destilación general).
- Procesamiento multimodal image-text-to-text: incluye un fichero `mmproj` BF16 de proyector visual, aunque la model card no detalla la resolución ni el alcance de la visión.
- Compatible con endpoints y plantillas de `transformers` (`AutoTokenizer`, `AutoModelForCausalLM`, `apply_chat_template`, `attn_implementation="sdpa"`).
- No se documenta tool calling o function calling de forma explícita.
- No se documentan capacidades de agentes multi-paso ni uso de audio.

## Casos de uso

- Razonamiento algorítmico y programación competitiva: útil para resolver problemas de algoritmos y estructuras de datos en estilo Codeforces, gracias a los datasets de destilación específicos sobre CodeContests y Open-R1 Codeforces.
- Asistente de código en editores locales: al caber en Q4_K_M en 5,291 GiB, puede servir como autocompletado y explicación de código en entornos con GPU de consumo.
- Generación de explicaciones paso a paso: entrenado con cadenas de pensamiento, es adecuado para tutores técnicos que muestran el razonamiento antes de la respuesta.
- Investigación y experimentación sobre modelos "abliterated": proporciona una variante sin rechazos sistemáticos (abliterated) para estudios de seguridad, sesgos y comportamiento.
- Evaluación multimodal básica: gracias al proyector visual BF16, se pueden hacer pruebas de descripción de imagen o preguntas sobre imágenes en investigación.
- Despliegue en entornos con VRAM limitada: la versión Q4_K_M permite servir el modelo en una única GPU de 8 GiB en formato GGUF.
- Ajuste posterior (fine-tuning) sobre dominio propio: al ser Apache 2.0 y disponible en safetensors BF16, se puede reentrenar fácilmente con técnicas LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de pesos indicado en la model card):
  - BF16 (~16,690 GiB de fichero): requiere al menos ~18-20 GiB de VRAM en GPU o carga en CPU/offload.
  - Q8_0 (~8,873 GiB): encaja en GPUs de 12 GiB (p. ej. RTX 3060 12GB, RTX 4070).
  - Q4_K_M (~5,291 GiB): encaja en GPUs de 8 GiB (p. ej. RTX 3070, RTX 4060) y en GPUs de 6-8 GiB con margen justo.
  - Proyector visual BF16 (~0,858 GiB): añade ~1 GiB extra en modos multimodales.
- GPU recomendadas: A100/H100/L40S para BF16 en producción; RTX 4090/3090 para BF16 con offload parcial; RTX 4070 o 3060 12GB para Q8_0; RTX 4060/3070 para Q4_K_M.
- Cabe en GPU de consumo, especialmente en cuantización Q4_K_M y Q8_0.
- Opciones de despliegue: `transformers` (según el ejemplo de la model card), llama.cpp y Ollama para los ficheros GGUF; vLLM y TGI son compatibles con modelos basados en arquitecturas estándar en safetensors, aunque no se documenta su soporte explícito para esta arquitectura híbrida.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith 1.5 9B (base) | 9B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (ornith-ai) |
| DeepSeek-V4-Flash (profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 (profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| Este modelo (fino ajustado) | 9B | 4.096 tokens (entrenamiento) | Sin benchmarks publicados | Apache-2.0 | Hugging Face (3MPER0RR) |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación heredado del ajuste por destilación sobre datos sintéticos de DeepSeek V4/4.1: no hay evaluación pública de factualidad.
- Modelo "abliterated": se ha eliminado la tendencia a rechazar peticiones, lo que aumenta el riesgo de generar contenido sensible o inapropiado en producción. Debe aplicarse filtrado y moderación externos.
- Solo soporta inglés (tag `language: en`), sin garantía de calidad en otros idiomas.
- El contexto efectivo de entrenamiento es de 4.096 tokens; se desconoce la longitud nativa del modelo base y su comportamiento más allá de ese límite.
- La model card es escasa: no hay resultados de benchmarks, no se documenta el uso de herramientas (tool calling) ni el alcance real de las capacidades multimodales pese al fichero `mmproj`.
- El recuento de parámetros (9B) proviene del nombre del modelo y no está verificado.
- Aunque la licencia es Apache-2.0, algunos datasets de entrenamiento tienen licencias propias (MIT, CC-BY-SA-4.0); el uso comercial derivado debería revisar las condiciones de atribución de las fuentes.
- No se documenta el impacto ambiental ni la duración del entrenamiento.
- La ficha incluye un enlace a un fichero `Disclaimer.md` con avisos adicionales de uso, no documentados aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash
- Repositorio del checkpoint safetensors: https://huggingface.co/3MPER0RR/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash
- Modelo base (abliterated): https://huggingface.co/3MPER0RR/Ornith1.5-9B-3MPER0RR-abliterated
- Modelo original Ornith 1.5 9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de razonamiento general: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset de programación competitiva: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Dataset Nemotron-RL coding competitive: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Dataset DeepMind CodeContests: https://huggingface.co/datasets/deepmind/code_contests
- Dataset Open-R1 Codeforces: https://huggingface.co/datasets/open-r1/codeforces
- Profesor DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Profesor DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Aviso legal del autor: https://huggingface.co/3MPER0RR/Ornith1.5-9B-BF16-GGUF-Q8_0-Q4_K_M-3MPER0RR-abliterated-DeepSeek-V4.1-Flash/blob/main/Disclaimer.md
