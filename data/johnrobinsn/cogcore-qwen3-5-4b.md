# johnrobinsn/CogCore-Qwen3.5-4B

## Resumen

CogCore-Qwen3.5-4B (etiqueta de versión `v0.1`) es un ajuste fino de investigación sobre Qwen/Qwen3.5-4B, publicado por el usuario johnrobinsn, orientado a lo que el autor denomina "cognición ejecutiva sin conocimiento": lógica fluida, planificación multi-paso, memoria de trabajo, control inhibitorio, humildad epistémica y disciplina en el uso de etiquetas think. El objetivo declarado es reforzar el razonamiento procedimental y la eficiencia de tokens, relegando deliberadamente el conocimiento enciclopédico.

El modelo se entrenó con SFT sintético filtrado por concisión y RLVR con Dr. GRPO sobre entornos programáticos disjuntos, con guía de política mixta LUFFY y formas explícitas de penalización de bucles y truncamientos. Según la model card, mejora a Qwen/Qwen3.5-4B en +15,26 puntos en CognitiveBench v0.3.0-rfc (168 casos, 100 % no vistos en post-entrenamiento), reduce a la mitad las fallas por bucle o integridad (28,9 % a 13,7 %) y recorta un 38,7 % los tokens de pensamiento.

Con 4.539.265.536 parámetros (aproximadamente 4,5 B) y licencia Apache 2.0, es relevante ahora porque demuestra que un ajuste fino selectivo sobre un modelo pequeño puede mejorar sustancialmente el razonamiento estructurado y la eficiencia de cómputo sin aumentar el tamaño, con variantes cuantizadas oficiales (GGUF y FP8) verificadas en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona despliegue a 128K) |
| Tipos de cuantizacion | BF16 (pesos originales), GGUF Q8_0 y Q4_K_M, FP8 block-128 E4M3 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal); GGUF y FP8 en repos derivados |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,5 B de parámetros. La model card no detalla la configuración interna (número de capas, dimensiones, mecanismo de atención) ni el número de tokens de entrenamiento del modelo base. El pipeline declarado en los metadatos es image-text-to-text, aunque la model card describe el uso principal como generación de texto y razonamiento.

El post-entrenamiento combina SFT sintético filtrado por concisión con RLVR on-policy mediante Dr. GRPO, con guía de política mixta LUFFY y formas explícitas anti-bucle y de truncamiento, sobre entornos programáticos disjuntos. El autor reporta que los pesos se congelaron antes de crear los paradigmas Tier-3 de CognitiveBench v0.3.0-rfc, lo que permite medir generalización sin contaminación. No se mencionan detalles sobre RLHF, DPO ni composición exacta del dataset de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo pensamiento (etiquetas think) y modo directo sin pensamiento.
- Lógica fluida, inducción y estrategia (planificación, juegos simbólicos, resolución de problemas).
- Planificación de largo alcance y replanificación.
- Control ejecutivo: memoria de trabajo, control inhibitorio y cambio de contexto.
- Teoría de la mente y razonamiento sobre estados de creencia (según CognitiveBench P5).
- Humildad epistémica, auditorías y detección de protocolos ejecutables.
- Uso de herramientas (tool calling) y diagnóstico activo; el autor reporta mejoras en τ²-bench Thinking (+15,8 %, 0/238 errores) y en holdouts de tool calling de Sistema 1 (89,4 % a 98,6 %).
- Matemáticas y razonamiento: mejora sobre el modelo base en MATH-500 (8K y 24K), ZebraLogic, IFEval Thinking y BBH-Reasoning.
- Multilingüe: limitado a inglés según los metadatos.
- No se declaran capacidades de visión, audio ni otras modalidades en la model card, pese a la etiqueta image-text-to-text de los metadatos.

## Casos de uso

- Agentes de planificación multi-paso: el modelo está entrenado específicamente para planificación de largo alcance y replanificación (P3: 64,3 frente a 55,4 del base), por lo que es adecuado para pipelines de agentes que descomponen tareas complejas en subtareas y corrigen el plan ante fallos.
- Automatización de tool calling en modo pensamiento: con mejoras reportadas en τ²-bench Thinking y en eficiencia de herramientas (58,2 % frente a 47,9 %), encaja en orquestadores que seleccionan y encadenan herramientas con verificación intermedia.
- Razonamiento simbólico y resolución de problemas estructurados: los resultados en ZebraLogic y en paradigmas de juegos simbólicos de CognitiveBench lo hacen apto para tareas de lógica combinatoria, satisfacción de restricciones y puzzles.
- Evaluación de protocolos y auditoría de ejecución: la capacidad P6 (humildad epistémica y auditorías, 62,5 frente a 46,4) permite usarlo en verificación de trazas, detección de respuestas no sustentadas y auditoría de protocolos ejecutables.
- Sistemas con presupuesto de cómputo ajustado: al requerir 11,4 GiB en BF16 con KV a 128K y reducir un 38,7 % los tokens de pensamiento, es adecuado para despliegues en una sola GPU de gama media-alta con latencia controlada.
- Despliegue en local con cuantización GGUF: la variante Q4_K_M (2,54 GiB, 94,2 % de retención en modo pensamiento) permite ejecutar el modelo en llama.cpp, Ollama o LM Studio en equipos de consumo para prototipado y pruebas offline.
- Investigación en RLVR y cognición sintética: como release de investigación con entornos programáticos y benchmarks de contaminación controlada, sirve de base para experimentos de post-entrenamiento reproducible.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (mediana de 2 semillas para CognitiveBench):

| Benchmark | Qwen/Qwen3.5-4B | CogCore-Qwen3.5-4B v0.1 | Delta |
|---|---|---|---|
| CognitiveBench v0.3.0-rfc, Thinking | 42,73 | 57,99 | +15,26 |
| CognitiveBench v0.3.0-rfc, Direct | 49,89 | 45,75 | -4,14 |
| Precisión sin bucle (Thinking) | 56,2 % | 66,4 % | +10,2 % |
| Tasa de fallo por bucle/integridad (Thinking) | 28,9 % | 13,7 % | -52,6 % relativo |
| Eficiencia de herramientas y ruta (Thinking) | 47,9 % | 58,2 % | +10,3 % |
| Tokens de pensamiento por caso | 6.007 | 3.684 | -38,7 % |
| Cómputo total por caso (Eff-B × Tok/Case) | 24,03T | 14,74T | -38,7 % |
| CognitiveBench v0.2.0-rfc, Thinking | 57,55 | 80,44 | +22,89 |
| CognitiveBench v0.2.0-rfc, Direct | 60,58 | 57,25 | -3,33 |
| Tokens de pensamiento v0.2.0-rfc | 5.358 | 2.202 | -58,9 % |
| P1 Lógica fluida e inducción | 44,3 | 50,0 | +5,7 |
| P2 Uso óptimo de herramientas | 49,7 | 56,8 | +7,1 |
| P3 Planificación de largo alcance | 55,4 | 64,3 | +8,9 |
| P4 Control ejecutivo | 38,7 | 50,8 | +12,1 |
| P5 Memoria de trabajo y ToM | 21,9 | 63,6 | +41,7 |
| P6 Humildad epistémica y auditorías | 46,4 | 62,5 | +16,1 |

Retención de las variantes cuantizadas oficiales (sobre v0.3.0-rfc):

| Variante | Tamano | Retención Thinking | Retención Direct |
|---|---|---|---|
| GGUF Q8_0 | 4,16 GiB | 100,3 % | 100,6 % |
| GGUF Q4_K_M | 2,54 GiB | 94,2 % | 95,0 % |
| FP8 block-128 E4M3 | 5,14 GiB | 95,7 % | 96,4 % |

El autor reporta además mejoras sobre el modelo base en MATH-500 (8K y 24K), τ²-bench Thinking (+15,8 %, 0/238 errores), ZebraLogic, IFEval Thinking y BBH-Reasoning, sin cifras detalladas en la información disponible.

## Requisitos de hardware

- VRAM en BF16: 11,4 GiB con pesos BF16 más KV cache a 128K (4,0 GiB de KV), según la model card.
- VRAM con cuantización: GGUF Q8_0 requiere 4,16 GiB; GGUF Q4_K_M, 2,54 GiB; FP8 block-128 E4M3, 5,14 GiB (más overhead de runtime y KV cache).
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por tamaño, cabe en GPUs de consumo con 8-16 GiB de VRAM en cuantizaciones Q4/Q8, y en GPUs de datacenter (A100, H100) para BF16 con contexto largo.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF Q4_K_M y Q8_0; en BF16 con contexto completo requiere más de 11 GiB.
- Opciones de despliegue: transformers (repo principal), llama.cpp, Ollama y LM Studio (GGUF), vLLM y SGLang (FP8).
- Latencia y throughput: no disponibles; la model card solo reporta reducción de tokens de pensamiento (-38,7 % en v0.3.0-rfc y -58,9 % en v0.2.0-rfc), lo que implica menor cómputo por caso (14,74T frente a 24,03T).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-Qwen3.5-4B v0.1 | ~4,5 B | No disponible (despliegue a 128K) | CognitiveBench v0.3.0 Thinking: 57,99 | Apache 2.0 | Hugging Face (repo principal, GGUF, FP8) |
| Qwen/Qwen3.5-4B (base) | ~4,5 B | No disponible | CognitiveBench v0.3.0 Thinking: 42,73 | Apache 2.0 (según el modelo derivado) | Hugging Face |
| Alternativas de ~4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al modelo base Qwen/Qwen3.5-4B, del que CogCore mejora en modo pensamiento (+15,26 puntos) pero empeora en modo directo (-4,14 puntos). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Compromiso de especialización: el autor reconoce pérdidas frente al modelo base en modo directo y en suites conversacionales sin pensamiento: IFEval Direct -5,1 %, CognitiveBench v0.3.0 Direct -4,14, τ²-bench Direct -15,0 %, BFCL v4 -3,6 %, BFCL memory_kv -14,8 %, GDP.pdf -5,3 %.
- Sesgo hacia razonamiento procedimental: el entrenamiento relega deliberadamente el conocimiento enciclopédico, por lo que el modelo puede rendir peor en preguntas factuales o de cultura general.
- Riesgo de alucinación: no se reportan tasas específicas; las mejoras en "humildad epistémica" son autoinformadas en CognitiveBench y no garantizan ausencia de alucinaciones en producción.
- Idioma: solo inglés según los metadatos; el rendimiento en castellano no está evaluado.
- Contexto: la longitud máxima de contexto no se declara explícitamente; el despliegue a 128K se menciona en el contexto de memoria, pero no se confirma como ventana nativa.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo es un release de investigación v0.1 y el autor lo etiqueta como tal.
- Tasa de fallo residual: aunque se reduce a 13,7 %, sigue habiendo fallos por bucle, truncamiento a 8K o contaminación de script en modo pensamiento; conviene monitorizar en producción.
- Benchmarks autoinformados: los resultados provienen de la model card del autor y de un benchmark propio (CognitiveBench), sin verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B
- Variante GGUF: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-GGUF
- Variante FP8: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- CognitiveBench: https://johnrobinsn.github.io/cognitive-bench/
