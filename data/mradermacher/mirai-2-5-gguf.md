# mradermacher/MiRAI-2.5-GGUF

## Resumen

MiRAI-2.5 es un modelo de lenguaje de 7.248 millones de parámetros (aproximadamente 7,2 mil millones) desarrollado por K-Ai-Official y publicado bajo licencia Apache 2.0. La versión analizada aquí es la cuantización GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo está etiquetado como multilingüe y está afinado con QLoRA sobre una base de arquitectura Mistral, según los tags del repositorio.

El modelo se presenta como conversacional y multilingüe, con soporte declarado para indonesio (id), inglés (en) y japonés (ja). Su entrenamiento se apoya en datasets públicos como CohereLabs/aya_dataset, google-research-datasets/tydiqa, openai/gsm8k y google-research-datasets/mbpp, lo que sugiere un enfoque en conversación multilingüe, respuesta a preguntas, razonamiento matemático y generación de código.

La relevancia de esta ficha radica en que el repositorio original (K-Ai-Official/MiRAI-2.5) no cuenta con una model card detallada en la información proporcionada, por lo que la versión GGUF de mradermacher es el punto de acceso práctico para desarrolladores que quieran desplegar el modelo en local. La información técnica disponible es limitada y muchos parámetros clave (contexto, composición exacta del dataset, benchmarks) no están publicados en la documentación accesible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Mistral, según tags del repo) |
| Parámetros totales | 7.248.023.552 (≈7,25 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | indonesio (id), inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que MiRAI-2.5 se basa en la arquitectura Mistral, un transformer decoder-only con atención de ventana deslizante y activación SwiGLU, aunque no se detallan las capas, dimensiones ocultas ni el número de cabezas de atención. El modelo base fue afinado mediante QLoRA, una técnica de ajuste eficiente en parámetros que congela los pesos originales e inyecta adaptadores de bajo rango, lo que reduce los requisitos de memoria durante el entrenamiento.

Los datasets declarados en la model card son CohereLabs/aya_dataset (instrucciones multilingües), google-research-datasets/tydiqa (respuesta a preguntas en múltiples idiomas), openai/gsm8k (problemas matemáticos de primaria) y google-research-datasets/mbpp (generación de código Python). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en indonesio, inglés y japonés.
- Respuesta a preguntas extractivas y generativas (entrenado con tydiqa).
- Razonamiento matemático básico (entrenado con GSM8K).
- Generación de código Python (entrenado con MBPP).
- Capacidad multilingüe limitada a los tres idiomas declarados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo thinking, visión ni audio.
- Compatible con endpoints (tag endpoints_compatible), lo que sugiere uso vía API compatible con OpenAI.

## Casos de uso

- Asistente conversacional multilingüe para indonesio, inglés y japonés: el modelo puede gestionar diálogos multi-turno en estos tres idiomas, adecuado para productos dirigidos a mercados del sudeste asiático y Japón.
- Respuesta a preguntas sobre documentación: gracias al entrenamiento con tydiqa, puede extraer respuestas de pasajes de texto, útil en sistemas de búsqueda aumentada (RAG) con corpus en los idiomas soportados.
- Tutor de matemáticas básicas: el entrenamiento con GSM8K permite resolver problemas aritméticos de nivel escolar, útil en aplicaciones educativas.
- Generación de código Python en entornos de desarrollo: el entrenamiento con MBPP permite autocompletar funciones sencillas, adecuado para asistentes de código en IDE con hardware modesto.
- Despliegue en local para prototipado: las cuantizaciones Q4_K_M (4,5 GB) y Q5_K_M (5,2 GB) permiten ejecutar el modelo en portátiles con 8-16 GB de RAM, ideal para pruebas de concepto sin GPU dedicada.
- Chatbot de atención al cliente en indonesio: el modelo puede gestionar conversaciones en este idioma con un coste de inferencia bajo gracias a las cuantizaciones pequeñas (Q3_K_M, 3,6 GB).
- Filtrado y clasificación de texto multilingüe: puede usarse para tareas de etiquetado o resumen en los tres idiomas soportados, aunque no se documenta un rendimiento específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K (2,8 GB): cabe en GPUs con 4 GB de VRAM o en CPU con 4 GB de RAM.
  - Q3_K_M (3,6 GB): requiere ~4 GB de VRAM/RAM.
  - Q4_K_M (4,5 GB): requiere ~6 GB de VRAM/RAM; recomendado para RTX 3060 6 GB o superiores.
  - Q5_K_M (5,2 GB): requiere ~7 GB de VRAM/RAM.
  - Q6_K (6,0 GB): requiere ~8 GB de VRAM/RAM; cabe en RTX 4060 Ti 8 GB.
  - Q8_0 (7,8 GB): requiere ~10 GB de VRAM/RAM; cabe en RTX 3080 10 GB.
  - f16 (14,6 GB): requiere ~16 GB de VRAM; A100 40 GB, H100, RTX 4090 24 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100 para f16.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q8_0 en GPUs de 8-16 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI (tag endpoints_compatible). Para el modelo base en safetensors: vLLM o TGI (no verificado en la información disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiRAI-2.5 (este) | 7,25 B | no disponible | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Mistral-7B-v0.1 | 7,24 B | 8k (típico en Mistral) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama-3.1-8B | 8,03 B | 128k | Llama 3.1 Community | safetensors, GGUF | Hugging Face |
| Qwen2.5-7B | 7,62 B | 128k | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa se basa en características públicas de modelos de tamaño similar; no se dispone de datos de rendimiento de MiRAI-2.5 para comparar benchmarks. La principal diferencia es el enfoque multilingüe declarado (id, en, ja) frente a los modelos generalistas, y el uso de QLoRA sobre base Mistral.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datasets públicos, puede heredar sesgos de aya_dataset y tydiqa.
- Riesgo de alucinación: no cuantificado; como todo modelo de 7B, puede generar información falsa, especialmente en dominios no cubiertos por sus datasets de entrenamiento.
- Limitaciones de contexto: la longitud de contexto no está publicada; se desconoce si soporta ventanas largas.
- Limitaciones de idioma: solo se declaran indonesio, inglés y japonés; el rendimiento en castellano no está garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original (K-Ai-Official/MiRAI-2.5) por si hubiera condiciones adicionales no reflejadas en el repo GGUF.
- Caveat para producción: la model card del repo GGUF es una plantilla de mradermacher y no incluye información sobre el entrenamiento, evaluación o limitaciones del modelo original; se desconoce la calidad real del ajuste QLoRA.
- El repositorio tiene solo 2 likes y 1.763 descargas, lo que sugiere poca validación por parte de la comunidad.
- No se documenta soporte de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines agénticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiRAI-2.5-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/MiRAI-2.5
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/MiRAI-2.5-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#MiRAI-2.5-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
