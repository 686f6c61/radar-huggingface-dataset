# bakhat125/qwen05b-sft-direct

## Resumen

`bakhat125/qwen05b-sft-direct` es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen2.5-0.5B, orientado a generar un asistente bilingüe urdu-inglés. Lo desarrolla el usuario `bakhat125` como parte de un proyecto académico que compara dos estrategias de adaptación al urdu: preentrenamiento continuo (continual pre-training) seguido de SFT, frente a SFT aplicado directamente sobre el modelo original.

El modelo se presenta como el "modelo de control" para la pregunta de investigación Q2: utiliza la misma receta de SFT y los mismos datos que el modelo hermano `qwen05b-cpt-sft`, pero sin la fase previa de preentrenamiento continuo en urdu. Tiene 494 millones de parámetros, una ventana de contexto de 1.024 tokens durante el entrenamiento (la del Qwen2.5-0.5B base es de 32.768) y se distribuye bajo licencia Apache 2.0 en formato safetensors.

Su relevancia es metodológica: permite aislar el efecto real del preentrenamiento continuo en urdu frente al del SFT supervisado. En la evaluación del propio autor, el SFT directo mejora notablemente el urdu respecto al modelo base (Belebele-urd: 35,0 frente a 23,7), pero queda por debajo del modelo con preentrenamiento continuo (32,6 en Belebele, pero con PPL en urdu de 4,05 frente a 7,23).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens durante el SFT; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No se especifican cuantizaciones publicadas; los pesos se distribuyen en safetensors (fp16/bf16), cuantificables posteriormente con llama.cpp (GGUF) o GPTQ/AWQ |
| Idiomas soportados | Urdu (`ur`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); tamano del repo: 12,4 GB |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Metodo de ajuste | Full-parameter fine-tuning (sin LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer causal decoder-only denso de 494 millones de parámetros. Sobre él se aplicó un ajuste fino supervisado de parámetros completos (sin LoRA) durante 2 épocas y 866 pasos, con una longitud máxima de secuencia de 1.024 tokens y sin empaquetado (packing). El entrenamiento usó precisión mixta fp16 AMP con pesos maestros en fp32, optimizador AdamW de 8 bits, gradiente clipping de 1,0, tasa de aprendizaje máxima de 2e-5 con 3 % de warm-up y decaimiento coseno, batch global de 64 conversaciones (8 micro × 4 acumulación × 2 GPU), semilla 42 y 1,6 horas de reloj en 2× NVIDIA T4 (Kaggle) con DDP.

Los datos de SFT provienen del conjunto `bakhat125/sft-bilingual`: 32.404 ejemplos de entrenamiento y 1.000 de validación para chat, compuestos por 14k de urdu general, 10k de inglés general, 4.300 pares de traducción, 3.500 de resumen, 1.500 de code-mixing y 100 de identidad. La pérdida se calcula solo sobre la respuesta del asistente (prompt enmascarado), incluyendo el token `<|im_end|>`. El tokenizador no se extendió, por lo que el urdu consume aproximadamente 3,1 tokens por palabra frente a 1,35 en inglés, lo que reduce el contexto efectivo disponible en urdu. Aunque la model card describe datos de preentrenamiento continuo (3,44 GB / 734k documentos de urdu de Wikipedia, FineWeb-2 `urd_Arab` y 58 MB de noticias de VOA Urdu), este modelo concreto **no** los utiliza: es precisamente la variante de control sin CPT.

## Capacidades

- Generación de texto conversacional bilingüe urdu-inglés con plantilla de chat (roles `system`, `user`, `assistant`, token de fin `<|im_end|>`).
- Preguntas y respuestas de conocimiento general en ambos idiomas, aunque con conocimiento factual limitado.
- Resumen de texto en urdu e inglés (tarea presente en el conjunto de SFT, 3.500 ejemplos).
- Traducción entre inglés y urdu, tanto en→ur como ur→en, con calidad baja (chrF++ de 15,8 y 25,7 respectivamente).
- Manejo de texto code-mixed (urdu-inglés mezclado), con 1.500 ejemplos en el entrenamiento.
- Respuestas consistentes en el idioma del usuario: consistencia de idioma de 0,92 en la evaluación del autor.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Asistente conversacional bilingüe de bajo coste:** el modelo puede desplegarse en entornos con recursos muy limitados (GPU T4 o incluso CPU) para mantener conversaciones multi-turno simples en urdu e inglés, gracias a sus 494 millones de parámetros y su plantilla de chat nativa.
- **Generación de resúmenes de noticias en urdu:** con 3.500 ejemplos de resumen en el SFT y una puntuación de 7,08 en la tarea de resumen de la evaluación del autor (frente a 5,39 del modelo instruct base), es adecuado para resumir artículos breves de noticias como los de VOA Urdu.
- **Base para experimentos de investigación en adaptación lingüística:** su propósito principal es servir como referencia de control en estudios que comparen SFT directo frente a preentrenamiento continuo, permitiendo reproducir la tabla de evaluación con un presupuesto de 1,6 horas en 2× T4.
- **Traducción asistida de baja exigencia (en→ur / ur→en):** aunque la calidad es baja (chrF++ de 15,8 en→ur y 25,7 ur→en), puede utilizarse como borrador inicial revisado por un humano en textos cortos y de dominio general.
- **Prototipado de interfaces de chat multilingües:** su tamaño permite cargarlo en una única GPU consumer de 8 GB en fp16 y ejecutarlo con Transformers o llama.cpp, lo que lo hace útil para validar pipelines de chat antes de escalar a modelos mayores.
- **Normalización y manejo de texto code-mixed urdu-inglés:** los 1.500 ejemplos de code-mixing del conjunto de SFT permiten usarlo en aplicaciones de mensajería donde los usuarios mezclan ambos idiomas.
- **Evaluación comparativa de metodologías de ajuste:** con resultados de PPL, bits-per-byte, benchmarks de lm-evaluation-harness y juicio con LLM documentados, sirve como punto de partida reproducible para validar nuevas recetas de SFT.

## Benchmarks y rendimiento

Resultados publicados en la model card. Perplejidad y bits-per-byte sobre particiones de test retenidas; benchmarks en inglés con lm-evaluation-harness (0-shot, accuracy o acc_norm, límite 1000); urdu con Belebele `urd_Arab`.

| Modelo | Urdu PPL ↓ | Urdu bpb ↓ | English PPL ↓ | HellaSwag | ARC-e | ARC-c | PIQA | WinoGrande | Belebele-urd |
|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B | 12,14 | 1,335 | 13,16 | 49,4 | 59,4 | 32,2 | 70,6 | 57,3 | 23,7 |
| Qwen2.5-0.5B-Instruct | 12,91 | 1,367 | 13,84 | 51,0 | 59,7 | 33,6 | 70,6 | 56,6 | 28,6 |
| **qwen05b-sft-direct** | 7,23 | 1,057 | 15,15 | 50,1 | 58,7 | 33,2 | 70,9 | 56,9 | 35,0 |
| qwen05b-cpt-sft | 4,05 | 0,748 | 15,70 | 49,7 | 60,3 | 32,8 | 69,6 | 55,8 | 32,6 |

Calidad de generación sobre un conjunto bilingüe de 60 prompts, evaluado con `gemini-3.5-flash-lite` (temperatura 0, escala 1-10, media de corrección, utilidad, fluidez y consistencia de idioma; 10 prompts por tarea e idioma):

| Modelo | Juez urdu | Juez inglés | QA | Resumen | Traducción | chrF++ en→ur | chrF++ ur→en | Consistencia de idioma |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B | 1,80 | 5,24 | 3,95 | 5,44 | 1,18 | 3,3 | 2,2 | 0,73 |
| Qwen2.5-0.5B-Instruct | 3,13 | 6,38 | 5,24 | 5,39 | 3,64 | 8,1 | 21,5 | 0,80 |
| **qwen05b-sft-direct** | 4,22 | 6,58 | 5,44 | 7,08 | 3,67 | 15,8 | 25,7 | 0,92 |
| qwen05b-cpt-sft | 5,66 | 7,27 | 5,69 | 7,59 | 6,11 | 29,2 | 50,0 | 0,97 |

Comparación por pares (orden A/B aleatorizado):

| A frente a B | Gana A | Empates | Gana B | p de Wilcoxon |
|---|---|---|---|---|
| qwen05b-cpt-sft frente a Qwen2.5-0.5B-Instruct | 24 | 22 | 14 | 1,7e-05 |
| qwen05b-cpt-sft frente a qwen05b-sft-direct | 16 | 33 | 11 | 3,1e-04 |

## Requisitos de hardware

- **VRAM para inferencia:** en fp16/bf16, unos 1 GB de pesos más la caché KV; con 1.024 tokens de contexto el consumo total ronda 1,2-1,5 GB. En cuantización de 8 bits, aproximadamente 0,6-0,8 GB; en 4 bits (GGUF Q4), alrededor de 0,4-0,6 GB.
- **GPU recomendadas:** cualquier GPU con al menos 4 GB de VRAM; el autor entrenó con 2× NVIDIA T4 en Kaggle (16 GB cada una). Para inferencia basta una T4, L4, RTX 3060 o superior.
- **GPU consumer:** cabe holgadamente en RTX 3050 (8 GB), RTX 3060 (12 GB), RTX 4060, RTX 4070 y RTX 4090, así como en Apple Silicon mediante Metal y en CPU con llama.cpp.
- **Opciones de despliegue:** Transformers (`AutoModelForCausalLM`), llama.cpp (requiere convertir a GGUF), Ollama (tras conversión a GGUF), vLLM y TGI son compatibles técnicamente dado que la arquitectura es Qwen2 estándar; la model card solo documenta el uso con Transformers.
- **Latencia y throughput:** no disponibles en la información proporcionada. Como referencia de entrenamiento, el autor reporta 1,6 horas de reloj para 866 pasos con batch global de 64 en 2× T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Urdu PPL | Belebele-urd | Juez urdu | Disponibilidad |
|---|---|---|---|---|---|---|---|
| **qwen05b-sft-direct** | 494M | 1.024 (SFT); 32.768 (base) | Apache 2.0 | 7,23 | 35,0 | 4,22 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | 12,14 | 23,7 | 1,80 | Hugging Face (Alibaba) |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | Apache 2.0 | 12,91 | 28,6 | 3,13 | Hugging Face (Alibaba) |
| qwen05b-cpt-sft (modelo hermano) | 494M | 1.024 (SFT) | Apache 2.0 | 4,05 | 32,6 | 5,66 | Hugging Face (`bakhat125`) |

La comparación relevante es con el modelo base y con el modelo hermano con preentrenamiento continuo: `qwen05b-sft-direct` mejora sustancialmente al base en urdu (Belebele-urd sube de 23,7 a 35,0), pero el CPT previo produce un urdu más fluido (juez urdu 5,66 frente a 4,22) y mejores traducciones (chrF++ ur→en 50,0 frente a 25,7), a costa de un ligero deterioro del inglés.

## Limitaciones y advertencias

- Con 494 millones de parámetros y un presupuesto de cómputo reducido, el conocimiento factual es superficial y el modelo alucina, especialmente en preguntas factuales en urdu; no debe usarse para asesoramiento o datos sin verificación.
- La calidad de traducción es baja (chrF++ inferior a 30 en en→ur y de 25,7 en ur→en), limitada por los únicos 4.300 pares de traducción del conjunto de SFT.
- El tokenizador no se extendió: el urdu consume aproximadamente 3,1 tokens por palabra frente a 1,35 en inglés, lo que reduce de forma significativa el contexto efectivo disponible en urdu.
- El SFT se realizó con longitud máxima de 1.024 tokens; aunque la arquitectura base soporta hasta 32.768, el comportamiento con contextos más largos no ha sido validado.
- El idioma inglés empeora ligeramente respecto al modelo base: la perplejidad en inglés pasa de 13,16 a 15,15.
- La evaluación se apoya en un único juez LLM y un conjunto de 60 prompts; las diferencias pequeñas pueden estar dentro del ruido (véase el valor p de Wilcoxon de 3,1e-04 frente al modelo hermano, con 33 empates sobre 60).
- Entrenado con texto de la web, por lo que puede contener sesgos sociales y errores de los datos originales.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantías del modelo ni evaluación de seguridad o sesgos publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bakhat125/qwen05b-sft-direct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Conjunto de datos de SFT: https://huggingface.co/datasets/bakhat125/sft-bilingual
- Repositorio del proyecto (código, notebooks, informe y DATA_CARD): enlazado desde la model card, URL concreta no proporcionada
- Artículo de Qwen2.5 (familia base): https://qwenlm.github.io/blog/qwen2.5/
- Benchmark Belebele: https://github.com/facebookresearch/belebele
