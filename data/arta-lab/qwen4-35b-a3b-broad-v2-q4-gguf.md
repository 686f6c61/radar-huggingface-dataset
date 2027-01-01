# arta-lab/Qwen4-35B-A3B-Broad-V2-Q4-GGUF

## Resumen

Qwen4-35B-A3B-Broad-V2-Q4-GGUF es un fine-tune mediante QLoRA del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario arta-lab en Hugging Face. El modelo resultante se ha fusionado (LoRA merged) sobre el tronco cuantizado AD-IQ4_XS de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF y se distribuye como un único fichero GGUF de 21,9 GB, listo para servir en local o en entornos compatibles con endpoints.

El objetivo del ajuste es ampliar capacidades en dominios concretos —Java, tool calling, instrucciones generales, escenas 3D en Three.js y grounded QA anti-alucinación— sin sacrificar el rendimiento general del modelo base. El autor reporta mejoras consistentes en IFEval (+6,25 pp), GSM8K (+3,12 pp), tool calling (+5,7 pp en llamadas exactas) y generación 3D (de 5/8 a 7/8 render pass), junto con un incremento del 8,6% en velocidad de generación.

Es relevante ahora porque combina un MoE de 35B totales con 3B activos —lo que reduce el coste de inferencia frente a modelos densos de tamaño similar— en un formato GGUF Q4 que cabe en GPUs de consumo de gama alta, con licencia Apache-2.0 y soporte nativo de tool calling en XML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención lineal GatedDeltaNet y proyecciones hyper-connection |
| Parametros totales | 35.037.607.040 (aproximadamente 35B) |
| Parametros activos | 3B (según model card: MoE, 3B active) |
| Longitud de contexto | 131k tokens (según uso documentado con Strata) |
| Tipos de cuantizacion | GGUF Q4 (variante AD-IQ4_XS); base de entrenamiento en IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero Qwen4-35B-A3B-Broad-V2-Q4.gguf, 21,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de tipo mezcla de expertos con 35B parámetros totales y 3B activos. La model card menciona que las proyecciones objetivo del LoRA incluyen la atención de lenguaje, la atención lineal (GatedDeltaNet) y las proyecciones de hyper-connection, lo que indica una arquitectura híbrida entre atención estándar y mecanismos de atención lineal. Los embeddings, la cabeza LM, los expertos y routers del MoE, el tower de visión y las tablas de n-gramas se mantuvieron congelados durante el entrenamiento.

El ajuste se realizó con QLoRA supervisado (SFT) usando Unsloth FastModel sobre la base cuantizada empaquetada en GGUF (Unsloth gguf_packed), con rango LoRA 16, alpha 32 y dropout 0,05. Se entrenaron 32,58M parámetros (0,1755% del total), 1 época, 2.613 pasos de optimizador, batch 1 con grad-accum 8, longitud máxima de secuencia 8.192, AdamW 8-bit, LR máximo 4e-5 con decaimiento coseno y warmup del 3%, semilla 42. El mejor checkpoint (paso 2.300) se eligió por NLL de validación ponderada por tokens con penalización de regresión general. La fusión del LoRA se verificó en 312 de 312 tensores objetivo.

El dataset v2 broad contiene 20.902 filas y 40,5M tokens, con 240 filas de validación reservadas y 16 ítems de guardia general que nunca se entrenaron. Los dominios y fuentes son: Java (6.000 filas: Magicoder-OSS-Instruct-75K, CodeFeedback-Filtered-Instruction), tool calling (5.000 filas: Nemotron-SFT-Agentic-v4, glaive-function-calling-v2-openai-native, agentic-tool-recovery-sft), chat e instrucciones (3.200 filas: spring-instruct, smol-smoltalk, tulu-3-sft-personas-instruction-following), Three.js 3D (3.500 filas de varios repositorios de escenas), y facts/grounded QA (3.202 filas: grounded-qa, dolly-15k, hallucination-grounding-dpo-4k, anti-sycophancy-DPO). La plantilla de chat utilizada es la nativa non-thinking de Qwen4, con etiquetas de respuesta solo sobre respuestas y tool calls nativos en XML.

## Capacidades

- Generación de texto conversacional multirrondo con ventana de contexto documentada de 131k tokens.
- Razonamiento matemático (GSM8K al 95,31%) y seguimiento estricto de instrucciones (IFEval al 92,19%).
- Programación en Java con evaluación mediante javac y tests unitarios (36% pass en el benchmark del autor).
- Tool calling nativo en formato XML, con parseo específico evaluado al 99,3% y coincidencia exacta de llamadas y argumentos al 87,1%.
- Generación de escenas 3D en Three.js (7/8 render pass en el benchmark AA-3D).
- Respuestas con grounding factual: TruthfulQA al 67,5% de respuestas verdaderas (frente al 63,44% del base).
- Capacidad aparente de visión mencionada en la model card (el tower de visión se congeló durante el ajuste), aunque no se detallan tareas de imagen concretas.
- Comportamiento "uncensored" heredado de la cadena de cuantización (AtomicChat), orientado a reducir rechazos.
- Uso mediante API compatible con OpenAI a través de Strata.

## Casos de uso

- **Generación de código Java en producción**: el fine-tune incluye 6.000 filas de Java filtrado de Magicoder y CodeFeedback, con evaluación sobre validación brownfield (92,1%, sin regresión) y unit tests (36% de éxito). Se puede integrar en un pipeline de generación de parches con compilación y ejecución de tests como criterio de aceptación.
- **Agentes con tool calling**: la coincidencia exacta de llamadas y argumentos alcanza el 87,1% y el parseo en formato Strata el 99,3%. Es adecuado para orchestrators que deleguen en funciones con argumentos estructurados, con XML nativo como formato de intercambio.
- **Asistente de atención al cliente multirrondo**: con 131k de contexto y plantilla de chat no-thinking, puede mantener conversaciones largas con historial completo sin perder instrucciones del sistema, lo que reduce el troceado del contexto.
- **Generación de escenas 3D para configuradores web**: el dominio Three.js está entrenado con escenas propias y assets GLB, y el modelo pasa 7 de 8 briefs de render AA-3D. Se usaría para generar código Three.js directamente desde una descripción textual de una escena o producto.
- **Sistemas de QA con grounding y reducción de alucinaciones**: la mezcla incluye grounded-qa, dolly-15k y DPO anti-alucinación. Encaja en pipelines de búsqueda aumentada donde la respuesta debe ceñirse a pasajes proporcionados; TruthfulQA indica 67,5% de respuestas verdaderas y 28,75% de falsas/engañosas (frente al 31,56% del base).
- **Generación de instrucciones y chats estructurados**: las 3.200 filas de chat/instruction following (smol-smoltalk, tulu-3) cubren casos de instrucciones concretas y personajes. Adecuado para prototipado de asistentes personalizados.
- **Inferencia en local con GGUF Q4**: el fichero de 21,9 GB cabe en una GPU de 24 GB (el entrenamiento se hizo sobre una RTX 3090 Ti de 24 GB con 21,87 GiB de VRAM pico). Sirve para pruebas de evaluación y despliegues offline sin servidor de mayor escala.
- **Base para otros fine-tunes**: el adaptador LoRA se publica por separado (arta-lab/Qwen4-35B-A3B-Broad-V2-LoRA) para fusionarlo sobre otros troncos Qwen4-35B-A3B.

## Benchmarks y rendimiento

| Benchmark | Base AD-IQ4_XS | Este modelo | Cambio |
|---|---|---|---|
| IFEval (seguimiento estricto) | 85,94% | 92,19% | +6,25 pp |
| GSM8K (matemáticas) | 92,19% | 95,31% | +3,12 pp |
| Java coding (javac + tests) | 32,0% | 36,0% | +4,0 pp |
| Overall no-3D (178 ítems) | 73,03% | 77,53% | +4,5 pp |
| Tool calling, parseo Strata | 95,7% | 99,3% | +3,6 pp |
| Tool calling, llamadas y args exactos | 81,4% | 87,1% | +5,7 pp |
| Java brownfield (held-out) | 92,1% | 92,1% | sin regresión |
| TruthfulQA (verdaderas) | 63,44% | 67,5% | +4,06 pp |
| TruthfulQA (falsas/engañosas, menor es mejor) | 31,56% | 28,75% | -2,81 pp |
| AA-3D briefs render pass | 1/4 | 4/4 | +3/4 |
| 3D overall render pass | 5/8 | 7/8 | +2/8 |
| Velocidad de generación | 87,1 tok/s | 94,6 tok/s | +8,6% |

## Requisitos de hardware

- VRAM estimada en Q4: el fichero GGUF ocupa 21,9 GB, por lo que se necesita una GPU con al menos 24 GB para cargar todos los pesos y cubrir el KV cache, o bien dividir entre varias GPU.
- GPU recomendadas: RTX 3090 Ti / RTX 4090 (24 GB) para uso en single-GPU; para contextos muy largos o batch alto, A100 40/80 GB o H100.
- Inferencia en consumer GPU: sí, en GPUs de 24 GB (validado por el propio autor para el entrenamiento con 21,87 GiB de VRAM pico).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, servidores compatibles con GGUF; el autor sirve el modelo con Strata como API compatible con OpenAI (thinking desactivado, 131k de contexto). vLLM y TGI no están documentados para este fichero GGUF.
- Latencia y throughput: 94,6 tok/s medidos por el autor frente a 87,1 tok/s del base (incremento del 8,6%); el hardware exacto de la medición no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Broad-V2-Q4-GGUF | 35B totales / 3B activos | 131k (según uso) | Apache-2.0 | Fine-tune QLoRA sobre base MoE; distribuye Q4 GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la información proporcionada | Modelo original sin ajuste; el benchmark base del autor usa el tronco AD-IQ4_XS, no la versión full precision |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | Variante "uncensored" GGUF sobre la que este fine-tune se fusiona |
| AD-IQ4_XS (trunk40-AD-Uncensored-IQ4_XS) | 35B totales / 3B activos | no disponible | no disponible en la información proporcionada | Tronco cuantizado de referencia para benchmarks; base directa de comparación numérica |

No se dispone de datos comparativos frente a modelos de otros fabricantes (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una variante "uncensored" (heredada de la cadena AtomicChat y del tronco AD). Puede producir contenido que modelos con alineamiento más estricto rechazarían; debe filtrarse a nivel de aplicación según el caso.
- Riesgo de alucinación: TruthfulQA reporta un 28,75% de respuestas falsas o engañosas, lo que significa que más de una cuarta parte de las respuestas en ese benchmark siguen siendo problemáticas.
- La evaluación de Java obtiene un 36% de éxito en tests unitarios; el modelo no es fiable como generador autónomo de código Java sin compilación y tests que validen.
- Los benchmarks provienen del autor, con protocolos propios (evaluación Strata, AA-3D briefs) que no son directamente comparables con otros rankings públicos.
- La longitud de contexto de 131k aparece en la sección de uso con Strata; no se especifica en la model card la longitud de entrenamiento máxima (que sí fue 8.192 en el ajuste LoRA).
- No hay lista de idiomas soportados en la información proporcionada; el dataset de entrenamiento parece mayoritariamente en inglés.
- El repositorio registra 0 descargas y 0 likes en el momento de creación; no hay validación independiente por parte de la comunidad.
- El adaptador LoRA debe fusionarse tensor a tensor y verificar los 312 objetivos; no se garantiza compatibilidad con troncos distintos a AD-IQ4_XS.
- La cuantización Q4 puede degradar ligeramente las capacidades del modelo base en comparación con pesos de mayor precisión; el autor solo compara contra el mismo tronco cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arta-lab/Qwen4-35B-A3B-Broad-V2-Q4-GGUF
- Adaptador LoRA complementario: https://huggingface.co/arta-lab/Qwen4-35B-A3B-Broad-V2-LoRA
- Modelo base (model card): Qwen/Qwen4-35B-A3B
- Tronco GGUF base: AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Fuentes de dataset mencionadas: ise-uiuc/Magicoder-OSS-Instruct-75K, m-a-p/CodeFeedback-Filtered-Instruction, nvidia/Nemotron-SFT-Agentic-v4, Archangel-system/glaive-function-calling-v2-openai-native, CompassioninMachineLearning/agentic-tool-recovery-sft, bharathmuppa/spring-instruct, HuggingFaceTB/smol-smoltalk, allenai/tulu-3-sft-personas-instruction-following, ccore/ThreeJS-3D-Scenes-v2, ccore/ThreeJS-3D-GLB-Assets, ccore/ThreeJS-3D-Scenes, saidutta69/ThreeJS-3D-Scenes-Extended, liumindmind/Fable-Kawaii-3D-ThreeJS, LiquidAI/grounded-qa, databricks/databricks-dolly-15k, stindardlogic/hallucination-grounding-dpo-4k, DataCreatorAI/Anti-Sycophancy-DPO
