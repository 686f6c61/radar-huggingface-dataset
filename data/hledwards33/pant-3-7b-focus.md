# hledwards33/Pant-3.7B-FOCUS

## Resumen

Pant-3.7B-FOCUS es un modelo de lenguaje abierto de 3.653.938.176 parámetros orientado al galés (cymraeg), desarrollado por hledwards33 a partir de Qwen/Qwen3.5-4B mediante sustitución de vocabulario, inicialización de embeddings con el método FOCUS y preentrenamiento continuado con todos los parámetros. El objetivo declarado es disponer de un modelo ligero ejecutable localmente en teléfonos móviles que sirva como motor principal para herramientas de aprendizaje de galés, como Google CR Language Teacher.

El proyecto parte del modelo base Qwen3.5-4B (excluyendo los pesos de visión) y lo adapta al galés con un tokenizador BPE de 32.768 entradas entrenado sobre 150 millones de palabras galesas libres de traducción automática, lo que reduce la fertilidad de tokens en galés un 41,44 % (de 2,365 a 1,385 tokens por palabra) y elimina unos 552 millones de parámetros de embeddings. El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y GGUF, y soporta los idiomas galés e inglés.

Su relevancia radica en que combina un tamaño reducido (3,65B parámetros, apto para cuantización y despliegue en dispositivo) con un pipeline de entrenamiento cuidadosamente documentado y una evaluación en el benchmark galés CymraegBench v0.1, donde declara 66,32 puntos globales frente a 52,52 del Qwen3.5-4B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivada de Qwen3.5-4B, sin pesos de visión) |
| Parametros totales | 3.653.938.176 (3,65B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, GGUF Q8_0, GGUF Q4_K_M (variantes publicadas); otros formatos no disponibles |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, litert-lm |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder heredado de Qwen3.5-4B, con 32 capas de decoder (3,57B parámetros) y una matriz de embeddings/output atada de 32.768 filas en el modelo final. El pipeline de entrenamiento consta de tres fases:

1. **Sustitución del tokenizador y transferencia de embeddings FOCUS.** Se reemplaza el vocabulario multilingüe original de 248.320 filas por un tokenizador BPE byte-level de 32.768 entradas entrenado sobre 150M palabras galesas sin traducción automática, preservando el normalizador, pre-tokenizador, alfabeto de 256 bytes, plantilla de chat y los 33 tokens de control atómicos de Qwen. Se entrenan vectores fastText CBOW de 100 dimensiones sobre 1,39B tokens BPE nativos y se inicializan las 32.768 filas de embeddings con FOCUS (Dobler y de Melo, 2023): copia exacta para 12.209 filas compartidas y de control, combinaciones ponderadas con sparsemax de anclas compartidas para 20.547 tokens galeses nuevos y descomposición determinista en bytes para los 12 tokens raros restantes, sin filas aleatorias.

2. **Alineación de embeddings y preentrenamiento continuado de una etapa con todos los parámetros.** Primero se congelan las 32 capas del decoder y se entrenan solo las 32.768 filas atadas de embedding/output sobre 139,3M tokens galeses (1.063 pasos de optimizador), reduciendo el BPB de validación en galés limpio un 54,5 % (de 2,177 a 0,990). Después se descongelan los 3,65B parámetros de texto y se ejecuta una pasada única de preentrenamiento continuado sobre 1,18B tokens de texto galés curado (web, Wikipedia, transcripciones, corpus bilingües del sector público y prosa educativa filtrada), intercalando un 5 % de conversaciones de instrucciones en galés para preservar el seguimiento de instrucciones y el formato de chat.

3. **SFT regularizado con rsLoRA y DPO solo sobre atención.** Se aplica el pipeline de SFT con rsLoRA y DPO con regularización KL (kl_coef=0,05) establecido para Pant-4B, con paquetes tokenizados a 32K sin solapamiento, incluyendo un especialista de galés práctico de 4.000 ejemplos (verb_echo, register, place_names y translation).

Todo el entrenamiento y la evaluación se ejecutaron en GPU NVIDIA H200, H100, L40S y L4 a través de Modal, con un coste de cómputo declarado de aproximadamente 98 USD (77 GBP). Todos los conjuntos de entrenamiento fueron cribados frente a los 33.657 ítems públicos de CymraegBench mediante SHA-256 normalizado y ventanas deslizantes de 13-gramas, con cero coincidencias.

## Capacidades

- Generación de texto en galés e inglés, con especial énfasis en galés práctico y razonamiento en galés.
- Traducción entre galés e inglés (pipeline declarado: translation).
- Razonamiento multilingüe y resolución de tareas prácticas en galés (el benchmark reporta puntuaciones separadas de Rhesymu y Cymraeg Ymarferol).
- Seguimiento de instrucciones y formato de chat preservados mediante el 5 % de conversaciones intercaladas y el SFT posterior.
- Modo de pensamiento desactivable (la evaluación se realizó con enable_thinking=False; la model card menciona etiquetas think entre los tokens de control preservados).
- Compatibilidad con endpoints conversacionales del Hub (tag endpoints_compatible).
- Capacidad de ejecución local en dispositivo mediante litert-lm y GGUF.
- No se documentan capacidades de visión (los pesos de visión se excluyeron explícitamente), tool calling, agentes ni audio.

## Casos de uso

- **Aprendizaje de galés en móvil:** el modelo está diseñado como motor principal para herramientas tipo Google CR Language Teacher; con 3,65B parámetros y variantes GGUF Q4_K_M/Q8_0 puede ejecutarse en dispositivos con litert-lm o llama.cpp, ofreciendo conversación y práctica en galés sin conexión.
- **Traducción galés-inglés en producción:** el pipeline declarado es translation y el modelo obtiene 63,57 BLEU en CymraegBench; puede integrarse en servicios de traducción de documentos administrativos o educativos entre ambos idiomas.
- **Atención ciudadana bilingüe en Gales:** con soporte de galés e inglés y entrenamiento sobre corpus del sector público (legislación gov.uk, terminología BydTermCymru), es adecuado para asistentes que respondan consultas en galés sobre servicios públicos.
- **Generación de contenido educativo en galés:** el preentrenamiento incluye prosa educativa filtrada y corpus de Wikipedia; puede usarse para redactar materiales didácticos, resúmenes o explicaciones en galés.
- **Procesamiento de transcripciones:** entrenado con el banco de transcripciones de Bangor (techiaith/banc-trawsgrifiadau-bangor), puede limpiar, resumir o reescribir transcripciones orales en galés.
- **Normalización y terminología:** los datos de BydTermCymru y Cardiff University (memorias de traducción) lo hacen útil para aplicar terminología oficial galesa en textos técnicos o legales.
- **Evaluación comparativa de modelos galeses:** sirve como referencia reproducible en CymraegBench v0.1 para investigadores que desarrollen modelos para lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor en CymraegBench v0.1 (2.053 casos emparejados en 26 suites, --max-cases 100 --seed 1, temperature=0, enable_thinking=False), sin solapamiento con los datos de entrenamiento:

| Modelo / Formato | Params | Overall | Razonamiento (Rhesymu) | Galés práctico (Ymarferol) | BLEU traducción | Rechazos | Inválidos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pant-3.7B-FOCUS (BF16, vLLM) | 3,65B | 66,32 | 63,98 | 68,67 | 63,57 | 0,00 % | 0,00 % (0) |
| Pant-3.7B-FOCUS-Q8_0.gguf (llama.cpp) | 3,65B | 65,88 | 63,53 | 68,22 | 63,70 | 0,00 % | 0,00 % (0) |
| Pant-3.7B-FOCUS-Q4_K_M.gguf (llama.cpp) | 3,65B | 63,78 | 61,66 | 65,89 | 62,25 | 0,00 % | 0,00 % (0) |

Comparación declarada por el autor: +13,80 puntos sobre Qwen/Qwen3.5-4B original (52,52) y +8,48 puntos sobre hledwards33/Pant-4B (57,84). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible de forma explícita en la documentación; por tamaño (3,65B parámetros), en BF16 se requieren aproximadamente 7,3 GB de pesos más overhead de KV cache, y en GGUF Q4_K_M aproximadamente 2,2-2,5 GB de pesos.
- **GPU recomendadas:** el autor entrenó y evaluó en NVIDIA H200, H100, L40S y L4 (vía Modal); la evaluación BF16 se realizó con vLLM.
- **Consumer GPU:** por tamaño, cabe en GPU de consumo con 8 GB o más en cuantización Q4_K_M o Q8_0; no se documentan pruebas específicas en RTX 4090 u otras tarjetas de consumo.
- **Opciones de despliegue:** vLLM (evaluación BF16), llama.cpp (variantes GGUF Q8_0 y Q4_K_M), litert-lm (tag de librería y objetivo de ejecución en smartphones).
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento CymraegBench (Overall) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Pant-3.7B-FOCUS | 3,65B | No disponible | 66,32 | Apache 2.0 | Hugging Face (safetensors, GGUF, litert-lm) |
| Qwen/Qwen3.5-4B (base) | ~4,21B texto (original) | No disponible | 52,52 | Apache 2.0 (heredada del base) | Hugging Face |
| hledwards33/Pant-4B | No disponible | No disponible | 57,84 | Apache 2.0 (según repositorio del autor) | Hugging Face |

Los tres modelos comparten linaje (Pant-4B y Pant-3.7B-FOCUS derivan de Qwen3.5-4B) y la misma metodología de evaluación, lo que permite la comparación directa en CymraegBench. No se dispone de datos de otros modelos galeses comparables en la información proporcionada.

## Limitaciones y advertencias

- **Idiomas limitados:** solo galés e inglés; el rendimiento en otros idiomas no está documentado y el vocabulario reducido a 32.768 entradas galesas puede degradar el multilingüismo del modelo base.
- **Riesgo de alucinación:** no se han publicado evaluaciones de veracidad factual fuera de CymraegBench; como cualquier LLM, puede generar contenido incorrecto, especialmente en dominios especializados.
- **Longitud de contexto:** no disponible; no se confirma si se preserva la ventana de contexto original de Qwen3.5-4B tras la sustitución de vocabulario.
- **Evaluación no verificada:** los resultados de CymraegBench figuran con verified: false en el model-index; proceden del autor y no de una evaluación independiente.
- **Benchmark único:** toda la evidencia de rendimiento se limita a CymraegBench v0.1 (100 casos por suite con seed fija); no hay resultados en benchmarks estándar como MMLU o HumanEval.
- **Sin capacidades multimodales:** los pesos de visión se excluyeron explícitamente del modelo base.
- **Licencia:** Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (algunos con sufijo OGL, como llyw-cymru-cy-ogl y llyw-cymru-en-cy-ogl) si se redistribuye el modelo en productos derivados.
- **Madurez del proyecto:** el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado sin validación de la comunidad.
- **Coste de entrenamiento declarado:** ~98 USD en Modal; el alcance del preentrenamiento continuado (1,18B tokens) es modesto frente al entrenamiento original del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hledwards33/Pant-3.7B-FOCUS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo relacionado (Pant-4B): https://huggingface.co/hledwards33/Pant-4B
- Benchmark CymraegBench: https://huggingface.co/datasets/BangorAI/cymraeg-bench
- Método FOCUS (Dobler y de Melo, 2023): referencia citada en la model card, sin enlace directo disponible
