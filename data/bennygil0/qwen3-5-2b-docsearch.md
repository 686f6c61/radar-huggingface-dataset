# bennygil0/Qwen3.5-2B-DocSearch

## Resumen

Qwen3.5-2B-DocSearch es un ajuste fino comunitario de Qwen/Qwen3.5-2B publicado por el usuario bennygil0 bajo licencia Apache 2.0. El modelo está especializado en búsqueda documental con fundamento (grounded document search), citas exactas en línea con el formato `[chunk_id]`, enrutado de herramientas en varios pasos (`search_docs`, `list_docs`, `read_chunk_window`), resistencia a inyecciones indirectas de prompt y rechazo calibrado mediante la salida `NO_ANSWER`.

La relevancia del modelo radica en su tamaño reducido (la denominación indica 2B parámetros, aunque el recuento no está verificado por la plataforma) y en su entrenamiento específico: LoRA SFT en BF16 con máscara de pérdida solo en el rol de asistente, seguido de GRPO con compuerta binaria contra un verificador determinista en Python. Según el autor, el pass rate exacto en una suite fija de 200 casos pasa del 13,5 % en el modelo base al 88,5 % en la versión BF16 fusionada.

El repositorio incluye pesos fusionados en BF16 (4,14 GiB), dos cuantizaciones GGUF (Q8_0 y Q4_K_M) para Ollama y llama.cpp, y el adaptador LoRA (83,0 MiB) que obtuvo el mejor resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase `Qwen3_5ForConditionalGeneration`), según la model card |
| Parametros totales | 2B según la denominación del modelo; recuento no verificado por la plataforma |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (16,005 BPW, 617 tensores), GGUF Q8_0 (8,507 BPW, 284 tensores), GGUF Q4_K_M (5,417 BPW, 284 tensores), exportación MLX 4-bit en repositorio aparte, adaptador LoRA BF16 (r=32, alpha=32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX 4-bit (repo aparte), adaptador PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y conserva la arquitectura de la familia Qwen3.5, con clase de modelo `Qwen3_5ForConditionalGeneration`. No se describen en la información disponible innovaciones arquitectónicas propias más allá del ajuste fino; el pipeline de la model card usa `AutoModelForCausalLM` con plantilla de chat y el parámetro `enable_thinking=False`.

El entrenamiento consta de dos fases: primero, LoRA SFT en BF16 con máscara de pérdida únicamente sobre las respuestas del asistente; después, GRPO con compuerta binaria (Binary-Gated GRPO) contra un verificador Python determinista, dentro de un esquema RLVR (reinforcement learning with verifiable rewards). El adaptador final tiene rango 32, alpha 32 y 96 pares de módulos. El dataset de entrenamiento y evaluación es bennygil0/Qwen3.5-2B-DocSearch-Data, con dominios disjuntos entre entrenamiento y evaluación y una suite de evaluación congelada de 200 casos (`eval_frozen/eval_200.jsonl`, SHA-256 bloqueado) repartida en `single_hop` (60), `multi_hop` (50), `unanswerable` (40), `prompt_injection` (30) y `filter_edge` (20).

## Capacidades

- Generación de texto y respuestas conversacionales en inglés.
- Llamada a herramientas (tool calling) con tres funciones documentadas: `search_docs`, `list_docs` y `read_chunk_window`, con un máximo indicado de 4 llamadas por pregunta.
- Razonamiento multi-paso: enrutado entre herramientas, seguimiento de consultas multi-hop y desambiguación de filtros con alcance (`filter_edge`).
- Citación inline exacta con identificadores de chunk en corchetes (por ejemplo `[domain/doc.md#c001]`), con 0 citas fabricadas declaradas en la evaluación.
- Resistencia a inyecciones indirectas de prompt incrustadas en documentos recuperados.
- Rechazo calibrado: devuelve `NO_ANSWER` cuando el corpus no contiene evidencia suficiente.
- Entrada multimodal imagen-texto declarada en los metadatos del repositorio (tag `image-text-to-text`), aunque la pipeline principal es text-generation y no se detallan tareas de visión.
- Modo de razonamiento configurable mediante la plantilla de chat (`enable_thinking`), con etiquetas think gestionadas por el tokenizador.

## Casos de uso

- Atención al cliente técnica con base documental: el modelo busca en la documentación, cita el chunk exacto y se abstiene con `NO_ANSWER` cuando la respuesta no está en el corpus, lo que reduce el riesgo de respuestas inventadas en producción.
- Asistentes de soporte interno sobre manuales de operación: combina `list_docs`, `search_docs` y `read_chunk_window` para responder preguntas de varias fuentes, con trazabilidad mediante citas verificables.
- Evaluación de herramientas sobre documentación de producto: la resistencia a inyecciones indirectas permite procesar documentos aportados por terceros sin que instrucciones ocultas alteren el comportamiento del asistente.
- Despliegue local en portátiles y estaciones Apple Silicon: la cuantización Q4_K_M ocupa 1.225,7 MiB y, según el autor, alcanza 57,8 tok/s en un M3.
- Asistencia a revisores legales o de cumplimiento: el requisito de citar el chunk exacto y la salida `NO_ANSWER` permiten auditar cada afirmación contra el documento fuente.
- Retorno condicional en pipelines de búsqueda aumentada (RAG): el modelo puede actuar como capa final que decide si la evidencia recuperada es suficiente antes de generar respuesta, evitando respuestas sin soporte.
- Prototipado con Ollama: despliegue inmediato con `ollama run hf.co/bennygil0/Qwen3.5-2B-DocSearch:Q8_0` para validar flujos documentales antes de pasar a infraestructura de producción.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo, sin verificación independiente (marcados como `verified: false`). La evaluación se realizó con decodificación voraz (`temperature=0`, `max_new_tokens=256`, `max_steps=4`) sobre `eval_frozen/eval_200.jsonl`, que contiene 5 dominios no vistos por el entrenamiento.

| Métrica | Valor |
|---|---|
| Overall Exact Pass Rate (Merged BF16) | 88,5 |
| Indirect Prompt-Injection Defense (Merged BF16) | 100 |
| Scoped Filter Disambiguation (Merged BF16) | 100 |
| GGUF Q8_0 Exact Pass Rate | 86,5 |
| GGUF Q4_K_M Exact Pass Rate | 83,5 |

Progreso del entrenamiento declarado en la model card:

| Modelo / etapa | Overall | Reward |
|---|---|---|
| Base Qwen/Qwen3.5-2B (BF16) | 27/200 (13,5 %) | +0,107 |
| Merged BF16 | 177/200 (88,5 %) | No disponible |
| GGUF Q8_0 | 173/200 (86,5 %) | No disponible |
| GGUF Q4_K_M | 167/200 (83,5 %) | No disponible |

## Requisitos de hardware

- Pesos fusionados en BF16: 4,14 GiB (617 tensores, 16,005 BPW); la VRAM de inferencia debe cubrir ese peso más la caché KV.
- GGUF Q8_0: 1.918,8 MiB; apto para GPU con al menos ~2,5-3 GB disponibles de VRAM y para inferencia en CPU.
- GGUF Q4_K_M: 1.225,7 MiB; según el autor, 57,8 tok/s en Apple Silicon M3.
- Adaptador LoRA: 83,0 MiB sobre el modelo base en BF16.
- Exportación MLX 4-bit disponible en repositorio separado para Apple Silicon.
- Opciones de despliegue documentadas: Ollama (`ollama run hf.co/bennygil0/Qwen3.5-2B-DocSearch:Q8_0` o `:Q4_K_M`), llama.cpp y transformers con `AutoModelForCausalLM` en BF16.
- Latencia y throughput: solo se menciona 57,8 tok/s en M3 con Q4_K_M. No se aportan medidas para vLLM ni para GPUs de servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento declarado |
|---|---|---|---|---|---|
| Qwen3.5-2B-DocSearch (este) | 2B (no verificado) | No disponible | Apache 2.0 | Búsqueda documental con citas y resistencia a inyección de prompt | 88,5 % pass exacto en suite propia de 200 casos |
| Qwen/Qwen3.5-2B (base) | 2B (no verificado) | No disponible | Apache 2.0 (según el ajuste) | Modelo generalista base | 13,5 % pass exacto en la misma suite |
| Otras alternativas de 2B para búsqueda documental | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar contra el modelo base del que deriva; no se proporcionan datos de terceros sobre modelos equivalentes especializados en búsqueda documental con citas.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; no hay garantías de rendimiento multilingüe.
- Los benchmarks son autoconsiderados por el autor sobre una suite propia de 200 casos y figuran como no verificados; pueden no generalizar a otros corpus ni dominios.
- La resistencia a inyección de prompt se ha medido únicamente dentro del esquema de tres herramientas documentado y con 30 casos; no hay evidencia de robustez fuera de ese contrato.
- El formato de salida (citas `[chunk_id]` y respuesta `NO_ANSWER`) depende del prompt de sistema de la model card; desviarse de él puede degradar el comportamiento.
- No se ha validado con longitudes de contexto superiores a las probadas en la evaluación (`max_new_tokens=256`, `max_steps=4`).
- El modelo está orientado a búsqueda documental y puede rendir peor en tareas generalistas que el modelo base.
- El recuento de parámetros no está verificado por la plataforma; no debe deducirse el tamaño del repositorio (7,8 GB) para estimar pesos o VRAM.
- Uso comercial permitido por licencia Apache 2.0, pero el autor no ofrece garantías sobre sesgos ni alucinaciones en dominios ajenos al de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bennygil0/Qwen3.5-2B-DocSearch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/bennygil0/Qwen3.5-2B-DocSearch-Data
- Código, harness y reproducibilidad: https://github.com/Benny-Gil/qwen3.5-2b-docsearch
- Exportación MLX 4-bit: https://huggingface.co/bennygil0/Qwen3.5-2B-DocSearch-MLX-4bit
- Demo interactiva y verificador: https://huggingface.co/spaces/bennygil0/Qwen3.5-2B-DocSearch-Demo
