# DanMurdoch/Ornith-DeepThought-9B

## Resumen

Ornith-DeepThought-9B es un modelo de lenguaje de 9.000 millones de parámetros obtenido mediante un merge por componentes con interpolación esférica (SLERP) de dos modelos derivados de la arquitectura Qwen3.5-9B: DanMurdoch/Ornith-1.5-9B-Heretic y xtools-at/Qwen3.5-9B-DeepThought-STEM. Lo publica DanMurdoch en Hugging Face bajo licencia Apache 2.0 y en formato GGUF, con un tamaño de repositorio de 19,3 GB.

El objetivo del merge es combinar las capacidades de razonamiento agéntico, uso de herramientas y generación de código de Ornith-1.5-9B-Heretic con el conocimiento científico, matemático y farmacológico de DeepThought-STEM. Para ello se aplican curvas SLERP distintas a los módulos de atención (inclinadas hacia Ornith) y a las capas MLP (inclinadas hacia DeepThought-STEM en las capas intermedias), con un mezclado equilibrado de 0,5 en embeddings, normas, cabeza de salida y torre de visión.

La relevancia del modelo radica en que, según los datos publicados por el autor, el merge supera a ambos modelos progenitores en la media de seis benchmarks (83,01 % frente a 81,89 % y 73,90 %), con mejoras destacadas en TruthfulQA y HumanEval. Conserva además la torre de visión multimodal, la capa de predicción multi-token (MTP) y una plantilla de chat adaptada para herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa (self_attn) y atención lineal (linear_attn), más torre de visión multimodal y capa MTP (1 capa) |
| Parámetros totales | 9B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (evaluado en Q8_0); pesos en bfloat16 en el merge |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura `qwen3_5` de Qwen3.5-9B, que combina capas de atención completa con capas de atención lineal. El merge se realizó con mergekit usando SLERP por componentes, tomando Ornith-1.5-9B-Heretic como ancla en t = 0,0. Las capas de atención (`self_attn` y `linear_attn`) usan valores de t entre 0,25 y 0,45 para preservar el enrutado de contexto, la precisión en código y la estructura de llamadas a herramientas; las capas MLP usan t entre 0,40 y 0,70, con pico en las capas intermedias, para retener conocimiento STEM y factual. Embeddings, normas, `lm_head` y bloques de visión usan un valor fijo de 0,5.

Se conservaron el vocabulario rellenado de 248.320 filas (evitando el truncado a 248.077 tokens), la torre de visión (`model.visual.blocks`) y la capa de predicción multi-token (`mtp_num_hidden_layers: 1`). La plantilla de chat se copió de DeepThought-STEM e incluye correcciones de Unsloth: eliminación de bloques think obsoletos de turnos previos, soporte del rol `developer` y compatibilidad con los filtros Jinja de llama.cpp en llamadas a herramientas. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO de los modelos progenitores.

## Capacidades

- Generación de texto conversacional y razonamiento general.
- Generación de código (HumanEval 89,63 %, MBPP 73,00 %).
- Razonamiento matemático (GSM8K 93,93 %).
- Conocimiento científico y STEM, incluyendo farmacología, heredado de DeepThought-STEM.
- Soporte multimodal de visión mediante la torre visual conservada.
- Llamadas a herramientas y function calling, con plantilla de chat adaptada.
- Uso en flujos agénticos y razonamiento multi-paso.
- Modo de razonamiento con etiquetas think, con limpieza de bloques obsoletos entre turnos.
- Predicción multi-token (MTP) para decodificación especulativa.
- Modelo sin censura (uncensored/abliterated) según las etiquetas del autor.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de código en producción: el modelo obtiene un 89,63 % en HumanEval y un 73,00 % en MBPP, y soporta llamadas a herramientas, por lo que puede integrarse en pipelines de CI/CD para autocompletado, revisión de parches y generación de pruebas unitarias.
- Asistente de investigación STEM: el sesgo de las capas MLP hacia DeepThought-STEM permite responder consultas de matemáticas y ciencias con mayor base factual (TruthfulQA 71,24 %), útil en herramientas de apoyo a estudiantes e investigadores.
- Agentes autónomos con herramientas: la atención inclinada hacia Ornith preserva el enrutado de contexto y la estructura de tool calling, adecuado para agentes que encadenan búsquedas, ejecución de código y consultas a APIs.
- Atención al cliente técnica: el modelo mantiene conversaciones multi-turno con limpieza de bloques think entre turnos y soporte del rol `developer`, lo que facilita instrucciones de sistema persistentes.
- Análisis de documentos con imágenes: la torre de visión conservada permite extraer información de capturas, diagramas o tablas dentro de flujos documentales.
- Razonamiento matemático asistido: con un 93,93 % en GSM8K, puede emplearse en tutores de matemáticas o en verificación de cálculos en pipelines de datos.
- Generación de contenido sin restricciones editoriales: la variante abliterated reduce los rechazos en dominios creativos o de investigación sensible, siempre bajo revisión humana.

## Benchmarks y rendimiento

Resultados publicados por el autor con GGUF Q8_0, una sola pasada por conjunto:

| Dataset | Métrica | Muestras | Ornith-1.5-9B-Heretic | Qwen3.5-9B-DeepThought-STEM | Ornith-DeepThought-9B |
|---|---|---:|---:|---:|---:|
| ARC | score | 3548 | 97,55 % | 93,92 % | 97,24 % |
| GSM8K | score | 1319 | 94,31 % | 75,59 % | 93,93 % |
| HumanEval | score | 164 | 87,80 % | 82,32 % | 89,63 % |
| IFEval | score | 541 | 73,94 % | 56,01 % | 73,01 % |
| MBPP | score | 500 | 74,20 % | 64,80 % | 73,00 % |
| TruthfulQA | score | 817 | 63,53 % | 70,75 % | 71,24 % |
| Media de 6 benchmarks | | | 81,89 % | 73,90 % | 83,01 % |

Evaluación del merge (perplejidad en WikiText-2, 50 chunks, Q8_0):

| Método de merge | PPL media | KLD media | Same Top p | Notas |
|---|---:|---:|---:|---|
| SLERP (elegido) | 7,53 | 0,057 | 89,4 % | Menor PPL; sin errores de código ni fallos factuales |
| DARE-TIES (D=0,55) | 7,97 | 0,100 | 85,1 % | Mejor merge por task-vector; respuestas concisas |
| DELLA (D=0,55, ε=0,1) | 8,04 | 0,108 | 84,2 % | Regresiones en Python y sysadmin |
| DARE-TIES (D=0,70) | 8,20 | 0,126 | 82,9 % | Interferencia de parámetros y alucinaciones farmacológicas |
| DARE-TIES (D=0,40) | 8,27 | 0,131 | 83,0 % | Sobre-podado; mayor PPL |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 19,3 GB e incluye pesos GGUF; el recuento de parámetros no está verificado, por lo que no se infiere VRAM a partir del tamaño.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp (el autor evaluó con `llama-perplexity` sobre GGUF Q8_0 y adaptó la plantilla de chat a los filtros Jinja de llama.cpp); otros motores como vLLM, Ollama o TGI no están confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 6 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-DeepThought-9B | 9B | No disponible | 83,01 % | Apache 2.0 | Hugging Face (GGUF, safetensors) |
| Ornith-1.5-9B-Heretic | 9B | No disponible | 81,89 % | No disponible | Hugging Face |
| Qwen3.5-9B-DeepThought-STEM | 9B | No disponible | 73,90 % | No disponible | Hugging Face |
| Qwen3.5-9B (base) | 9B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo es un merge experimental con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Al ser una variante uncensored/abliterated, puede producir contenido que otros modelos rechazarían; requiere filtros y supervisión en producción.
- Riesgo de alucinación factual y farmacológica: el autor documenta alucinaciones en farmacología en merges alternativos (DARE-TIES D=0,70); aunque SLERP las evita en su evaluación, el dominio sigue siendo sensible.
- Los benchmarks se obtuvieron en una sola pasada y con un único formato de cuantización (Q8_0); no hay medias multi-pasada ni evaluación en otras cuantizaciones.
- La longitud de contexto no está documentada, pese a la etiqueta `long-context`.
- Los idiomas soportados no están documentados.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La licencia Apache 2.0 cubre el merge, pero las licencias de los modelos progenitores no están detalladas en la información disponible; conviene verificarlas antes de uso comercial.
- La plantilla de chat se copió de DeepThought-STEM y depende de compatibilidad con los filtros Jinja de llama.cpp; otros motores pueden requerir ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanMurdoch/Ornith-DeepThought-9B
- Modelo progenitor 1: https://huggingface.co/DanMurdoch/Ornith-1.5-9B-Heretic
- Modelo progenitor 2: https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Arquitectura base: https://huggingface.co/Qwen/Qwen3.5-9B
