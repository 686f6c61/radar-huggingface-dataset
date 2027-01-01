# johnrobinsn/CogCore-Qwen3.5-4B

## Resumen

CogCore-Qwen3.5-4B (release v0.1) es un ajuste fino de investigación sobre Qwen/Qwen3.5-4B, publicado por johnrobinsn, orientado a lo que el autor denomina "cognición ejecutiva libre de trivia": lógica fluida, planificación multi-paso, memoria de trabajo, control inhibitorio y disciplina de concisión mediante etiquetas think. El enfoque prioriza el uso de herramientas y memoria externas frente al conocimiento enciclopédico memorizado.

El modelo tiene 4.539.265.536 parámetros según los metadatos del Hub y se distribuye en formato safetensors, con variantes cuantizadas oficiales en GGUF y FP8. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

Su relevancia actual radica en los resultados declarados por el autor: mejora en +15,26 puntos sobre el modelo base en CognitiveBench v0.3.0-rfc (42,73 a 57,99), reduce a la mitad los fallos de bucle o integridad (28,9% a 13,7%) y recorta el número de tokens de razonamiento un 38,7%, con un pico de consumo de memoria en BF16 de 11,4 GiB incluyendo KV a 128K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text, familia qwen3_5); detalles internos no disponibles |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K (según la métrica de despliegue del autor: BF16 + KV @128K) |
| Tipos de cuantización | BF16 (original), BF16 mmproj, GGUF Q8_0 y Q4_K_M, FP8 block-128 E4M3 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también GGUF y FP8 en repos derivados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de la familia qwen3_5 con capacidad image-text-to-text según los metadatos del Hub. El autor no detalla la arquitectura interna (número de capas, cabezas, tipo de atención), por lo que esos datos no están disponibles.

El post-entrenamiento combina SFT sintético filtrado por concisión y RLVR con Dr. GRPO sobre entornos programáticos disjuntos, con guía de política mixta LUFFY y shaping explícito anti-bucle y anti-truncamiento. El objetivo declarado es reforzar razonamiento, planificación y uso de herramientas sacrificando trivia memorizada. Los pesos se congelaron antes de crear los paradigmas Tier-3 de CognitiveBench v0.3.0-rfc, lo que el autor presenta como garantía de cero contaminación en esa evaluación.

## Capacidades

- Generación de texto conversacional en inglés con modo thinking (etiquetas think) y modo directo sin razonamiento explícito.
- Razonamiento multi-paso, planificación de largo alcance y replanificación.
- Memoria de trabajo y teoría de la mente (el autor reporta +41,7 puntos en el paradigma P5 de CognitiveBench v0.3.0-rfc en modo thinking).
- Uso de herramientas y function calling: diagnóstico activo, uso óptimo de herramientas y auditorías de protocolo.
- Control ejecutivo: inhibición, cambio de contexto y mantenimiento de estado de creencia (paradigmas WCST y planificación conforme sin sensores).
- Lógica formal y estrategia: juegos de dos estrellas, ARC-2 simbólico, Domineering, NAE-3 con 18 indicadores.
- Matemáticas y razonamiento: el autor declara mejoras sobre el base en MATH-500 (8K y 24K), ZebraLogic, IFEval Thinking y BBH-Reasoning.
- Capacidad multimodal de entrada imagen-texto heredada de la familia Qwen3.5 según los metadatos (pipeline declarado text-generation; tag image-text-to-text).
- Multilingüe: limitado al inglés según la model card; no se declara soporte de otros idiomas.

## Casos de uso

- Planificación de agentes con múltiples pasos: el modelo está entrenado para planificación de largo alcance y replanificación, con shaping anti-bucle que reduce los fallos de repetición del 28,9% al 13,7%, lo que lo hace adecuado para bucles de agente en producción donde los bucles infinitos son el fallo típico.
- Diagnóstico activo y uso de herramientas: el paradigma P2 (uso óptimo de herramientas y diagnóstico activo) sube de 49,7 a 56,8; encaja en asistentes que deben consultar APIs externas para resolver incertidumbre en lugar de responder de memoria.
- Razonamiento matemático y lógico con presupuesto de tokens ajustado: el autor reporta un 38,7% menos de tokens de razonamiento por caso con mejor precisión, útil en pipelines de evaluación o tutoría donde el coste por consulta importa.
- Automatización de auditorías de protocolo: el modelo incluye paradigmas de auditoría de testigos ejecutables y humildad epistémica (P6 sube de 46,4 a 62,5), aplicable a revisión de cumplimiento de especificaciones o verificación de trazas de agentes.
- Evaluación de sistemas de memoria externa: al priorizar herramientas y memoria frente a trivia memorizada, es un candidato para arquitecturas RAG o de memoria de trabajo explícita en las que el modelo debe consultar un almacén en lugar de recordar.
- Despliegue en hardware modesto: con GGUF Q4_K_M de 2,54 GiB y retención declarada del 94,2% en modo thinking, permite prototipos locales en GPU de consumo o portátiles para tareas de razonamiento estructurado.
- Investigación en post-entrenamiento: la receta Dr. GRPO + LUFFY + shaping anti-bucle y las ablaciones publicadas lo convierten en referencia para experimentos de RLVR sobre modelos de 4B.

## Benchmarks y rendimiento

Resultados declarados por el autor en CognitiveBench v0.3.0-rfc (168 casos, mediana de 2 semillas):

| Métrica (v0.3.0-rfc, Thinking) | Qwen/Qwen3.5-4B | CogCore-Qwen3.5-4B v0.1 | Delta |
|---|---:|---:|---:|
| Overall Thinking | 42,73 | 57,99 | +15,26 pts |
| Precisión no-bucle (Thinking) | 56,2% | 66,4% | +10,2% |
| Tasa de fallo de integridad/bucle | 28,9% | 13,7% | -52,6% relativo |
| Eficiencia de herramientas y ruta | 47,9% | 58,2% | +10,3% |
| Tokens de thinking por caso | 6.007 | 3.684 | -38,7% |
| Cómputo total por caso | 24,03T | 14,74T | -38,7% |
| Overall Direct (sin thinking) | 49,89 | 45,75 | -4,14 pts |
| P1 · lógica fluida e inducción | 44,3 | 50,0 | +5,7 |
| P2 · uso de herramientas y diagnóstico | 49,7 | 56,8 | +7,1 |
| P3 · planificación de largo alcance | 55,4 | 64,3 | +8,9 |
| P4 · control ejecutivo | 38,7 | 50,8 | +12,1 |
| P5 · memoria de trabajo y ToM | 21,9 | 63,6 | +41,7 |
| P6 · humildad epistémica y auditorías | 46,4 | 62,5 | +16,1 |

CognitiveBench v0.2.0-rfc (150 casos, Thinking): 57,55 en el base frente a 80,44 en CogCore (+22,89 puntos) con un 58,9% menos de tokens de thinking.

Otras comparaciones declaradas por el autor (sin cifras por benchmark en la información disponible): mejoría sobre el base en MATH-500 (8K y 24K), τ²-bench Thinking (+15,8%, 0/238 errores), ZebraLogic, IFEval Thinking y BBH-Reasoning. Regresiones declaradas en modo directo y suites sin thinking: IFEval Direct -5,1%, CognitiveBench v0.3.0 Direct -4,14, τ²-bench Direct -15,0%, BFCL v4 -3,6%, BFCL memory_kv -14,8%, GDP.pdf -5,3%.

Retención de las cuantizaciones oficiales: GGUF Q8_0 (4,16 GiB) 100,3% Thinking y 100,6% Direct; GGUF Q4_K_M (2,54 GiB) 94,2% Thinking y 95,0% Direct; FP8 block-128 E4M3 (5,14 GiB) 95,7% Thinking, 96,4% Direct y 100,5% no-bucle.

## Requisitos de hardware

- Memoria BF16: 11,4 GiB de pesos más KV a 128K según la métrica del autor (4,0 GiB de KV incluidos en ese total); el repositorio completo ocupa 9,1 GB.
- FP8 block-128: 5,14 GiB de pesos.
- GGUF Q8_0: 4,16 GiB; GGUF Q4_K_M: 2,54 GiB; incluye mmproj BF16 para la parte multimodal.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, un modelo de 4,5B en BF16 con KV a 128K requiere más de 11 GiB de VRAM, lo que encaja en GPUs de clase centro de datos (A100 40/80 GB, H100) y en GPUs de consumo de 16 GiB o más (RTX 4080/4090, 5080/5090) siempre que se use BF16; las cuantizaciones Q4_K_M y Q8_0 permiten despliegue en GPUs de 8 a 12 GiB.
- Opciones de despliegue: vLLM y SGLang con la variante FP8; llama.cpp, Ollama y LM Studio con los GGUF; transformers (biblioteca declarada en el Hub).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento en CognitiveBench v0.3.0-rfc (Thinking) |
|---|---:|---|---|---|---:|
| Qwen/Qwen3.5-4B (base) | ~4,5B | 128K (según métrica de KV del autor) | no disponible en la información | Hugging Face | 42,73 |
| CogCore-Qwen3.5-4B v0.1 | 4.539.265.536 | 128K | Apache 2.0 | Hugging Face (296 descargas, 0 likes) | 57,99 |
| Otras alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar frente al modelo base. No hay datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es un release de investigación (v0.1) con 296 descargas y 0 likes en el Hub; el soporte de la comunidad es mínimo.
- Especialización con regresiones medibles: modo directo y suites conversacionales sin thinking rinden peor que el base (IFEval Direct -5,1%, τ²-bench Direct -15,0%, BFCL memory_kv -14,8%, GDP.pdf -5,3%).
- Riesgo de bucles y truncamiento aún presente: 13,7% de fallos de integridad en modo thinking en CognitiveBench v0.3.0-rfc, incluso tras el recorte del 52,6% relativo.
- Sesgos: no disponibles en la información proporcionada; no hay evaluación de sesgos ni de seguridad en la model card.
- Alucinación: el autor declara que el modelo prioriza consultar herramientas y memoria externa frente a trivia memorizada, pero no publica métricas específicas de tasa de alucinación; en modo directo la humildad epistémica puede ser menor que en modo thinking.
- Idioma: soporte declarado únicamente en inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales declaradas, aunque no hay garantías ni soporte asociado por ser una publicación de investigación.
- Los benchmarks clave (CognitiveBench) están definidos por el propio autor; la comparación objetiva fuera de su suite depende de benchmarks de terceros, de los que solo se publican porcentajes relativos, no cifras absolutas.
- Todos los datos de rendimiento provienen de la model card del autor y no han sido verificados de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes GGUF: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-GGUF
- Variante FP8: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-FP8
- Demo en Spaces: https://huggingface.co/spaces/johnrobinsn/CogCore-Qwen3.5-4B-Demo
- Artículo técnico del autor: https://www.storminthecastle.com/posts/cogcore-qwen/
- CognitiveBench: https://johnrobinsn.github.io/cognitive-bench/
