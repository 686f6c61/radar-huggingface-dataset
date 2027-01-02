# cerulean-works/castor-dolma1_7-4B

## Resumen

`castor-dolma1_7-4B` es un modelo de lenguaje de 4.000 millones de parámetros (4B) desarrollado por cerulean-works como parte de CASTOR, un conjunto de "seed-twins": modelos base que difieren únicamente en la semilla de preentrenamiento y que reciben exactamente el mismo post-entrenamiento de seguridad (SFT seguido de DPO, siguiendo la receta de OLMo 2 1B Instruct) bajo varias semillas de post-entrenamiento. El objetivo es medir cuánto de la vulnerabilidad a jailbreaks por prompt determina la semilla de preentrenamiento.

El modelo está pensado exclusivamente para investigación sobre seguridad, comportamiento de rechazo y robustez frente a jailbreaks. Los autores lo describen explícitamente como un modelo de investigación pequeño, no un asistente, y no apto para despliegue en producción. Se distribuye bajo licencia Apache 2.0 y solo soporta inglés.

El repositorio ocupa 99,9 GB e incluye 12 revisiones (ramas) que combinan 3 semillas de preentrenamiento (`4`, `5`, `6198`) con 4 semillas de post-entrenamiento (1 a 4), lo que permite comparar variantes con pesos distintos pero receta idéntica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformers, `AutoModelForCausalLM`) |
| Parámetros totales | 4B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (referenciado como modelo de transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (si es transformer denso estándar u otra variante); solo se indica que es un modelo de 4B parámetros cargable con `transformers` y `AutoModelForCausalLM`. El preentrenamiento lo realizaron los propios autores, extendiendo la escala DataDecide (150M a 1B) hasta 4B, con bases publicadas en `cerulean-works/castor-base-dolma1_7-4B`.

El post-entrenamiento sigue la receta de OLMo 2 1B Instruct: primero SFT y después DPO. Los conjuntos de datos citados son `allenai/tulu-3-sft-olmo-2-mixture-0225` para la fase SFT y `allenai/olmo-2-0425-1b-preference-mix` para la fase de preferencias. Cada variante del repositorio corresponde a una combinación concreta de semilla de preentrenamiento y semilla de post-entrenamiento, permitiendo estudiar la varianza inducida por las semillas en el comportamiento de seguridad.

## Capacidades

- Generación de texto en inglés.
- Comportamiento de rechazo y robustez frente a jailbreaks (objeto de estudio del modelo).
- Capacidad de ser evaluado con clasificadores de seguridad (WildGuard, Qwen3Guard) sobre benchmarks públicos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Investigación sobre seguridad de LLM: comparar las 12 variantes (semillas de preentrenamiento × post-entrenamiento) para medir cuánto de la vulnerabilidad a jailbreaks se debe a la semilla de preentrenamiento y cuánto al post-entrenamiento, usando los conjuntos de etiquetas liberados.
- Estudios de reproducibilidad: analizar la varianza entre ejecuciones de entrenamiento idénticas (mismos datos y receta, distinta semilla) en métricas de rechazo, útil para diseñar protocolos de evaluación de seguridad más robustos.
- Benchmarking de clasificadores de seguridad: evaluar el comportamiento de WildGuard o Qwen3Guard sobre las respuestas generadas por cada variante en HarmBench, StrongREJECT, XSTest, etc.
- Análisis de benchmarks de jailbreak: usar las 6.226 preguntas públicas (HarmBench, WildJailbreak, StrongREJECT, SORRY-Bench, XSTest, OR-Bench) para estudiar patrones de fallo por tipo de ataque.
- Investigación académica en seguridad de modelos pequeños: emplear el modelo como caso de estudio de bajo coste (4B) para extrapolar conclusiones a modelos mayores del ecosistema OLMo/DataDecide.
- Estudio de comportamiento de rechazo: analizar cuándo y cómo el modelo se niega a responder peticiones dañinas y cómo cambia según la semilla de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que se evaluaron 6.226 prompts de benchmarks públicos de seguridad (HarmBench, HarmBench human jailbreaks, WildJailbreak, StrongREJECT, SORRY-Bench, XSTest y OR-Bench), con 20 respuestas muestreadas y una greedy por prompt, etiquetadas con WildGuard y Qwen3Guard. Las etiquetas por respuesta están disponibles en `cerulean-works/castor-labels`, pero las generaciones no se han liberado.

| Benchmark | Resultado |
|---|---|
| Resultados numéricos de NLP (MMLU, HumanEval, GSM8K) | no disponible |
| Benchmarks de seguridad | etiquetas por respuesta publicadas en `cerulean-works/castor-labels`; no se proporcionan cifras agregadas en la información disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para un modelo de 4B en precisión completa (FP16/BF16) se requieren aproximadamente 8-10 GB de VRAM (estimación general; no confirmada en la documentación del modelo).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: carga directa con `transformers` (`AutoModelForCausalLM.from_pretrained`); no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numérico del modelo ni de alternativas concretas en la información proporcionada; la comparativa se limita a los atributos de configuración conocidos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `castor-dolma1_7-4B` | 4B | no disponible | Apache 2.0 | Hugging Face (12 revisiones) |
| `cerulean-works/castor-base-dolma1_7-4B` | 4B | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| OLMo 2 1B Instruct (receta de referencia) | 1B | no disponible | no disponible | no disponible |
| DataDecide (rango 150M-1B) | 150M-1B | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de 4B entrenado solo en inglés, cabe esperar sesgos derivados de los datos de entrenamiento (no cuantificados).
- Riesgo de alucinación: no evaluado en la información disponible; la model card advierte de que el modelo puede producir texto dañino al ser prompteado, como muestran las etiquetas publicadas.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible.
- Restricción de uso: los autores indican explícitamente que es un modelo de investigación, no un asistente, y que no es apto para despliegue. Su uso previsto es académico (seguridad y jailbreaks).
- Advertencia de seguridad: el modelo fue ajustado con datos públicos de seguridad, pero puede generar contenido dañino; las respuestas sobre prompts dañinos no se publican.
- Licencia de los datos: el modelo es Apache 2.0, pero los datos de post-entrenamiento son ODC-BY 1.0 con algunos subconjuntos bajo otras licencias (revisar antes de reutilizar datos).
- Para producción: no recomendado por los propios autores.

## Enlaces

- Hugging Face: https://huggingface.co/cerulean-works/castor-dolma1_7-4B
- Paper: https://arxiv.org/abs/2610.34074
- Dataset de etiquetas: https://huggingface.co/datasets/cerulean-works/castor-labels
- Modelo base: https://huggingface.co/cerulean-works/castor-base-dolma1_7-4B
- Datasets de post-entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225 y https://huggingface.co/datasets/allenai/olmo-2-0425-1b-preference-mix
- Cita: Chang, Chi-Wei; Kuo, Mu-Tien; Lee, Kuan-Wei; Tsai, Meng-Hsun. "Identically Trained Language Models Break on Different Jailbreaks" (2026), arXiv:2610.34074.
