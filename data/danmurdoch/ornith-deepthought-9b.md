# DanMurdoch/Ornith-DeepThought-9B

## Resumen

Ornith-DeepThought-9B es un modelo multimodal de 9.000 millones de parámetros obtenido mediante un merge componente a componente con SLERP de dos modelos derivados de la arquitectura Qwen/Qwen3.5-9B: DanMurdoch/Ornith-1.5-9B-Heretic (orientado a programación agéntica, tool calling y razonamiento general, con las capas de seguridad eliminadas mediante abliteración) y xtools-at/Qwen3.5-9B-DeepThought-STEM (especializado en conocimiento científico, matemático y farmacológico). Lo publica el usuario DanMurdoch en Hugging Face bajo licencia Apache 2.0.

El objetivo del merge es combinar la estabilidad en routing de contexto y precisión de código del primer modelo con el conocimiento factual y STEM del segundo, aplicando curvas de interpolación esférica distintas por tipo de componente: atención (self_attn y linear_attn) inclinada hacia Ornith (t entre 0,25 y 0,45) y MLPs inclinadas hacia DeepThought-STEM (t entre 0,40 y 0,70, con pico en capas intermedias). El resultado preserva la torre de visión multimodal y la capa de Multi-Token Prediction del modelo base.

Es relevante porque demuestra que un merge por componentes bien calibrado puede superar a ambos progenitores en la media de seis benchmarks (83,01 % frente a 81,89 % y 73,90 %), especialmente en TruthfulQA y HumanEval, sin degradar las capacidades de razonamiento y tool calling del ancla. El modelo se publica en safetensors en bfloat16, con el vocabulario acolchado de Qwen3.5 intacto (248.320 filas) y la plantilla de chat corregida de Unsloth.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (`qwen3_5`) con atención completa (`self_attn`) y atención lineal (`linear_attn`), torre de visión multimodal y capa MTP (`mtp_num_hidden_layers: 1`) |
| Parámetros totales | 9B (según nombre del modelo; recuento no verificado en la información disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (etiquetado como `long-context`, sin cifra concreta) |
| Tipos de cuantización | No especificados por el autor; evaluado en Q8_0 (GGUF) en sus pruebas |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), con GGUF Q8_0 usado en evaluación |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5-9B, que combina capas de atención completa con capas de atención lineal híbrida, incorpora una torre de visión (`model.visual.blocks`) para entrada image-text-to-text y mantiene una capa de Multi-Token Prediction (`mtp_num_hidden_layers: 1`) que permite decodificación especulativa nativa. Ambos módulos se conservan intactos tras el merge.

El entrenamiento no es desde cero: es un merge SLERP componente a componente con `mergekit`, usando Ornith-1.5-9B-Heretic como ancla (t = 0,0). Las curvas de interpolación son: `self_attn` y `linear_attn` con valores [0,25, 0,35, 0,45, 0,35, 0,25] (inclinadas hacia Ornith para preservar routing de contexto y tool calling), `mlp` con valores [0,40, 0,60, 0,70, 0,60, 0,40] (inclinadas hacia DeepThought-STEM en capas intermedias para retener conocimiento factual y STEM) y un fallback de 0,5 para embeddings, normas, `lm_head` y bloques de visión. El autor evaluó cinco candidatos (SLERP, DARE-TIES con D=0,40/0,55/0,70 y DELLA) y eligió SLERP por obtener la menor perplejidad en WikiText-2 (7,53) y menor divergencia KL (0,057) frente a la referencia. Se omitió `tokenizer_source` y `--copy-tokenizer` para no truncar el vocabulario acolchado de 248.320 filas a 248.077 tokens. La plantilla de chat se copió de DeepThought-STEM e incluye correcciones de Unsloth: eliminación de bloques think obsoletos de turnos previos, soporte del rol `developer` y compatibilidad con los filtros Jinja de `llama.cpp` en tool calls.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con `developer` role y tool calls.
- Razonamiento matemático y científico (herencia de DeepThought-STEM en capas MLP intermedias).
- Generación de código en Python y otras lenguas, con mejoras medidas en HumanEval y MBPP.
- Tool calling y function calling, con plantilla Jinja corregida para `llama.cpp`.
- Razonamiento agéntico multi-paso y estabilidad en routing de contexto (herencia de Ornith-1.5).
- Capacidades multimodales de visión (image-text-to-text) gracias a la torre visual preservada.
- Modo de razonamiento con etiquetas think (la plantilla elimina bloques think obsoletos de turnos previos).
- Decodificación especulativa mediante la capa MTP preservada.
- Modelo sin censura (abliterated/uncensored), sin rechazos de contenido por alineamiento de seguridad.
- Contexto largo (etiquetado como `long-context`, sin cifra concreta publicada).

## Casos de uso

- Asistencia de programación en producción: el modelo mantiene HumanEval en 89,63 % y MBPP en 73,00 %, con soporte de tool calling y plantilla compatible con `llama.cpp`, lo que permite integrarlo en pipelines de CI/CD para generación de tests, revisión de PRs o autocompletado de funciones.
- Agentes autónomos de múltiples pasos: la inclinación de las capas de atención hacia Ornith preserva el routing de contexto y la estructura de tool calls, adecuado para agentes que encadenan llamadas a APIs y herramientas.
- Análisis científico y farmacológico asistido: la inclinación de las MLP intermedias hacia DeepThought-STEM retiene conocimiento STEM y factual, útil para resúmenes de literatura, extracción de entidades químicas o explicación de conceptos matemáticos.
- Atención al cliente con contexto largo: el modelo está etiquetado como `long-context` y conserva la plantilla de chat corregida con soporte de rol `developer`, adecuado para conversaciones multi-turno con historial extenso.
- Procesamiento de documentos con imágenes: al preservar la torre de visión (`model.visual.blocks`), puede describir capturas, extraer texto de figuras o responder preguntas sobre diagramas técnicos.
- Evaluación de veracidad y generación factual: con TruthfulQA en 71,24 % (superior a ambos progenitores), es adecuado para tareas donde la precisión factual importa y se quiere evitar el sesgo de rechazo de modelos alineados.
- Despliegue en entornos con restricciones de contenido: al ser un modelo abliterated, sirve para aplicaciones donde los filtros de seguridad estándar bloquean contenido legítimo (investigación de seguridad, red teaming, generación creativa sin restricciones).

## Benchmarks y rendimiento

Resultados publicados por el autor, obtenidos en una sola pasada con GGUF Q8_0:

| Dataset | Métrica | Muestras | Ornith-1.5-9B-Heretic | Qwen3.5-9B-DeepThought-STEM | Ornith-DeepThought-9B |
|---|---|---:|---:|---:|---:|
| ARC | score | 3548 | 97,55 % | 93,92 % | 97,24 % |
| GSM8K | score | 1319 | 94,31 % | 75,59 % | 93,93 % |
| HumanEval | score | 164 | 87,80 % | 82,32 % | 89,63 % |
| IFEval | score | 541 | 73,94 % | 56,01 % | 73,01 % |
| MBPP | score | 500 | 74,20 % | 64,80 % | 73,00 % |
| TruthfulQA | score | 817 | 63,53 % | 70,75 % | 71,24 % |
| Media 6 benchmarks | | | 81,89 % | 73,90 % | 83,01 % |

El autor también publicó una comparativa de métodos de merge evaluados en Q8_0 con `llama-perplexity` sobre WikiText-2 (50 chunks, KLD frente a la referencia base):

| Método de merge | PPL media (WikiText-2) | KLD media | Same Top p | Notas |
|---|---:|---:|---:|---|
| SLERP (elegido) | 7,53 | 0,057 | 89,4 % | Menor PPL; sin bugs de código ni errores factuales |
| DARE-TIES (D=0,55) | 7,97 | 0,100 | 85,1 % | Mejor task-vector; respuestas concisas |
| DELLA (D=0,55, ε=0,1) | 8,04 | 0,108 | 84,2 % | Conciso, pero introdujo regresiones en Python/sysadmin |
| DARE-TIES (D=0,70) | 8,20 | 0,126 | 82,9 % | Interferencia de parámetros y alucinaciones farmacológicas |
| DARE-TIES (D=0,40) | 8,27 | 0,131 | 83,0 % | Sobre-podado; mayor PPL |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 19,3 GB en safetensors bfloat16, lo que orienta a un despliegue en GPU con al menos 20 GB de VRAM en precisión completa; con cuantización Q8_0 (usada en la evaluación del autor) el requisito sería menor, pero no se publica cifra concreta.
- GPU recomendadas: no disponibles. Por tamaño (9B) y formato bfloat16, cabría esperar despliegue en GPUs de 24 GB o superiores (RTX 4090, A10, L4) o en A100/H100 para mayor throughput, pero el autor no publica recomendaciones.
- Cabe en consumer GPU: no confirmado en la información disponible. Un modelo de 9B en bfloat16 ocupa aproximadamente 18 GB de pesos, por lo que en RTX 4090 (24 GB) cabría en precisión completa; en cuantizaciones menores (Q4, Q5) cabría en GPUs de 12-16 GB, aunque no se aportan datos verificados.
- Opciones de despliegue: transformers (librería declarada), GGUF (el autor evaluó en Q8_0 con `llama-perplexity`, lo que implica compatibilidad con `llama.cpp`), plantilla de chat corregida para `llama.cpp`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 6 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-DeepThought-9B | 9B | no disponible | 83,01 % | Apache 2.0 | Hugging Face (68 descargas, 1 like) |
| Ornith-1.5-9B-Heretic | 9B | no disponible | 81,89 % | no disponible | Hugging Face |
| Qwen3.5-9B-DeepThought-STEM | 9B | no disponible | 73,90 % | no disponible | Hugging Face |

Los dos progenitores son la comparación más directa. Frente a Ornith-1.5-9B-Heretic, el merge gana en HumanEval (+1,83 puntos), TruthfulQA (+7,71 puntos) y media global (+1,12 puntos), con pérdidas mínimas en ARC (-0,31), GSM8K (-0,38), IFEval (-0,93) y MBPP (-1,20). Frente a DeepThought-STEM, la mejora es amplia en todos los benchmarks salvo TruthfulQA, donde el merge incluso supera ligeramente al especialista (+0,49 puntos). No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al ser un modelo abliterated, se ha eliminado el alineamiento de seguridad, lo que puede aumentar la generación de contenido sensible o inapropiado sin rechazo.
- Riesgo de alucinación: el autor reportó alucinaciones farmacológicas en el candidato DARE-TIES (D=0,70) durante la evaluación de merges; aunque SLERP no mostró errores factuales en la suite de 10 prompts, no se ha caracterizado exhaustivamente el riesgo de alucinación en dominios especializados.
- Limitaciones de contexto o idioma: el modelo está etiquetado como `long-context`, pero no se publica la longitud exacta; los idiomas soportados no están disponibles, por lo que no se puede confirmar cobertura multilingüe más allá del inglés implícito en los benchmarks.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos progenitores podrían tener condiciones adicionales no reflejadas en la información disponible; conviene verificar las licencias de Ornith-1.5-9B-Heretic y DeepThought-STEM antes de uso comercial.
- Caveats para producción: los benchmarks se obtuvieron en una sola pasada con GGUF Q8_0, sin promediar múltiples pasadas, lo que reduce la fiabilidad estadística de las cifras; el modelo tiene solo 68 descargas y 1 like, por lo que carece de validación comunitaria extensa; el recuento de parámetros no está verificado; no se publican requisitos de hardware ni latencias; el merge se realizó en bfloat16, por lo que la inferencia en cuantizaciones más agresivas (Q4, Q5) no ha sido evaluada por el autor.
- La plantilla de chat depende de las correcciones de Unsloth para funcionar correctamente en `llama.cpp`; usar plantillas alternativas puede romper tool calls o el manejo de bloques think.

## Enlaces

- Hugging Face: https://huggingface.co/DanMurdoch/Ornith-DeepThought-9B
- Modelo progenitor 1: https://huggingface.co/DanMurdoch/Ornith-1.5-9B-Heretic
- Modelo progenitor 2: https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Modelo base de la arquitectura: https://huggingface.co/Qwen/Qwen3.5-9B
