# johnrobinsn/CogCore-Qwen3.5-4B

## Resumen

CogCore-Qwen3.5-4B (release v0.1) es un post-entrenamiento de investigación sobre Qwen/Qwen3.5-4B, desarrollado por johnrobinsn, orientado a lo que el autor denomina "cognición ejecutiva libre de conocimiento": lógica fluida, planificación multi-paso, memoria de trabajo, control inhibitorio, humildad epistémica y disciplina en el uso de etiquetas think. El objetivo explícito es priorizar el razonamiento procedimental y la eficiencia de tokens frente al conocimiento enciclopédico.

El modelo parte de un backbone de aproximadamente 4.539 millones de parámetros (4,54 B) con licencia Apache 2.0 y soporte multimodal image-text-to-text heredado del modelo base (el codificador de visión se mantiene congelado). Se entrena en dos etapas: SFT sintético filtrado por concisión y RLVR con Dr. GRPO sobre entornos programáticos disjuntos, con guiado de política mixta LUFFY y modelado explícito contra bucles y truncamientos.

Su relevancia actual reside en la combinación de ganancias de precisión y reducción de tokens de razonamiento: según el autor, mejora en +22,89 puntos CognitiveBench respecto al base mientras recorta un 58,9 % los tokens de pensamiento, aunque con regresiones medibles en modo directo y suites conversacionales de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-4B; codificador de visión congelado |
| Parámetros totales | 4.539.265.536 (4,54 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, un transformer multimodal con codificador de visión que permanece congelado durante el post-entrenamiento; solo se adaptan los pesos del modelo de lenguaje de texto. No se documentan cambios estructurales en la arquitectura, sino un proceso de ajuste en dos fases.

La etapa 1 consiste en SFT con trazas sintéticas filtradas por longitud y verificadas, procedentes de entornos disjuntos de ejecución, planificación y uso de herramientas, complementadas con replay operativo de "Sistema 1" y calibración listwise anclada con KL. La etapa 2 aplica RLVR con Dr. GRPO on-policy sobre entornos programáticos de turno único y multi-turno, con guiado de política mixta LUFFY y conformado explícito anti-bucle y anti-truncamiento. El entrenamiento emplea recompensas programáticas verificables, lo que reduce la dependencia de anotación humana, y la model card subraya que ningún prompt, esquema o plantilla de CognitiveBench entró en el entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activable mediante `chat_template_kwargs={"enable_thinking": True}`.
- Modo directo sin razonamiento explícito (`enable_thinking: False`) para respuestas rápidas.
- Lógica fluida, inducción de patrones y precisión en tareas procedimentales (evaluado en CognitiveBench P1).
- Planificación de largo alcance y replanificación (CognitiveBench P3).
- Control ejecutivo: tareas tipo Stroop, WCST y Hotel (CognitiveBench P4).
- Memoria de trabajo y teoría de la mente (CognitiveBench P5).
- Humildad epistémica, auditoría y seguridad (CognitiveBench P6).
- Uso de herramientas y function calling, con soporte de parsers `qwen3_coder` y `qwen3` en vLLM.
- Capacidades multimodales image-text-to-text heredadas del modelo base, con codificador de visión congelado.
- Disciplina de tokens de pensamiento: reducción del 58,9 % frente al base en CognitiveBench.
- Capacidad de visión: heredada del base, aunque no se reportan benchmarks específicos de visión.

## Casos de uso

- Razonamiento matemático con presupuesto de contexto ajustado: en MATH-500 alcanza el 88,0 % con 2.014 tokens frente a los 8.210 del base en el mismo score, lo que lo hace adecuado para pipelines donde el coste por token de razonamiento es crítico.
- Agentes de planificación multi-paso: la mejora de +23,0 puntos en planificación de largo alcance (CognitiveBench P3) lo sitúa como candidato para orquestadores que descomponen tareas en subtareas y replanifican ante fallos.
- Sistemas de tool calling con verificación de errores: el rendimiento de 88,8 en la categoría P2 (uso óptimo de herramientas, SAGA y fallos) lo hace útil en entornos donde las herramientas pueden devolver errores y el modelo debe recuperarse.
- Evaluación de seguridad y detección de incertidumbre: la mejora en humildad epistémica y auditoría (P6, 84,6) permite usarlo en flujos de revisión donde debe abstenerse o señalar limitaciones en lugar de inventar.
- Satisfacción de instrucciones con restricciones de formato: IFEval Thinking sube a 81,0 % con 1.137 tokens (2,9× menos que el base), útil para generación estructurada con presupuesto de latencia bajo.
- Razonamiento lógico tipo ZebraLogic: 81,0 % en rejillas 2×2 a 6×6 con 2.949 tokens, aplicable a problemas de restricciones combinatorias en entornos de planificación.
- Prototipado de investigación en RLVR: al ser un release de investigación con receta documentada (Dr. GRPO, LUFFY, recompensas programáticas), sirve como punto de partida reproducible para experimentos de post-entrenamiento.

## Benchmarks y rendimiento

CognitiveBench v0.2.0-rfc (modo thinking, mediana de 2 semillas):

| Métrica | Qwen/Qwen3.5-4B base | CogCore-Qwen3.5-4B-v0.1 | Delta |
|---|---|---|---|
| Overall | 57,55 | 80,44 | +22,89 |
| Semilla no vista (s202699) | — | 80,05 | -0,39 |
| Modo directo | 60,58 | 65,17 | +4,59 |
| Tokens de pensamiento / caso | 5.358 | 2.202 | -58,9 % |
| Fallos de integridad / bucle (N/150) | 36,5 | 16,5 | -54,8 % |
| P1 Lógica fluida | 60,4 | 78,8 | +18,4 |
| P2 Uso de herramientas | 67,7 | 88,8 | +21,1 |
| P3 Planificación | 56,2 | 79,2 | +23,0 |
| P4 Control ejecutivo | 41,9 | 66,8 | +24,9 |
| P5 Memoria de trabajo | 44,1 | 84,5 | +40,4 |
| P6 Humildad epistémica | 75,0 | 84,6 | +9,6 |

Benchmarks externos (modo thinking, 0 % solapamiento de entrenamiento):

| Benchmark | Base (8K/4K) | Base (24K) | CogCore (8K/4K) |
|---|---|---|---|
| MATH-500 | 60,0 % (5.298 tok) | 88,0 % (8.210 tok) | 88,0 % (2.014 tok) |
| ZebraLogic | 34,0 % (7.407 tok) | 93,0 % (11.303 tok) | 81,0 % (2.949 tok) |
| IFEval Thinking | 58,0 % (3.276 tok) | — | 81,0 % (1.137 tok) |
| BBH-Reasoning | 79,0 % (2.670 tok) | — | 91,5 % (711 tok) |
| ARC-AGI v1 Eval | 0,0 % (8.189 tok) | — | 10,0 % (7.822 tok) |

Modo directo y suites conversacionales (regresiones reportadas):

| Benchmark | Base | CogCore | Delta |
|---|---|---|---|
| IFEval Direct (estricto) | 82,2 % | 77,1 % | -5,1 % |
| BFCL v4 Multi-Turn | 48,8 % | 45,1 % | -3,6 % |
| BFCL v4 memory_kv | 40,7 % | 25,8 % | -14,8 % |
| τ²-bench (Direct) | 86,2 % | 71,1 % | -15,0 % |
| GDP.pdf | 39,7 % | 34,4 % | -5,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 9,1 GB en safetensors, lo que corresponde a pesos en precisión nativa (bf16/fp16) para 4,54 B de parámetros.
- GPU recomendadas: no se especifican en la model card; por tamaño, una GPU con 16-24 GB de VRAM (RTX 4090, A10G, L4) permite cargar los pesos en bf16 con margen para caché KV.
- Cabe en GPU de consumo: sí, presumiblemente en RTX 4090 y GPUs de 16 GB o más en bf16; en cuantizaciones de 8 o 4 bits cabría en GPUs de 8-12 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM documentado con `--max-model-len 32768 --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`; también compatible con transformers (librería declarada). No se mencionan Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles. La model card reporta reducción de tokens de pensamiento (2,4× menos en CognitiveBench, 4,1× menos en MATH-500), lo que implica menor coste computacional por consulta, pero sin cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-Qwen3.5-4B v0.1 | 4,54 B | No disponible | CognitiveBench 80,44; MATH-500 88,0 % (2.014 tok) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (base) | 4,54 B | No disponible | CognitiveBench 57,55; MATH-500 88,0 % (8.210 tok a 24K) | Apache 2.0 | Hugging Face (modelo base oficial) |
| Alternativas de 4 B de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente a su propio modelo base. No se proporcionan datos de otros modelos de 4 B comparables en la información disponible.

## Limitaciones y advertencias

- Trade-off de especialización: regresiones medibles frente al base en IFEval Direct (-5,1 %), BFCL v4 Multi-Turn (-3,6 %), BFCL v4 memory_kv (-14,8 %), τ²-bench Direct (-15,0 %) y GDP.pdf (-5,3 %). No es adecuado como sustituto directo del base en agentes conversacionales generales.
- Sesgo hacia razonamiento procedimental: el entrenamiento de-enfatiza deliberadamente el conocimiento enciclopédico, por lo que puede rendir peor en preguntas factuales o de cultura general.
- Riesgo de alucinación: no se reportan tasas específicas; la mejora en humildad epistémica (P6) sugiere menor propensión a inventar, pero no hay garantía cuantificada fuera del benchmark.
- Idiomas: solo inglés declarado; no hay evaluación multilingüe.
- Contexto: la longitud de contexto nativa no se documenta; el ejemplo de vLLM usa 32.768 tokens, pero no se confirma si es el máximo soportado.
- ARC-AGI: rendimiento muy bajo (10,0 %), con la advertencia de que el entrenamiento incluyó 219 trazas ARC-train/RE-ARC, por lo que la evaluación no es completamente libre de contaminación.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se publica como release de investigación v0.1 con 0 descargas y 0 likes, sin validación comunitaria.
- Modo directo: requiere `temperature=0.0` o `0.7, top_p=0.8`; el modo thinking recomienda `temperature=0.6, top_p=0.95, top_k=20`. Usar ajustes incorrectos puede degradar el rendimiento.
- Codificador de visión congelado: las capacidades de visión se heredan sin ajuste, sin benchmarks que las validen.

## Enlaces

- Hugging Face: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- CognitiveBench: https://johnrobinsn.github.io/cognitive-bench/
