# masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-GGUF

## Resumen

Pyrite es una cuantización de baja precisión en formato GGUF del modelo llm-jp-4.1-32b-a3b-thinking, desarrollado originalmente por el centro LLMC del Instituto Nacional de Informática de Japón (NII). El modelo base es un transformer de arquitectura MoE (mezcla de expertos, familia qwen3_moe) con 32.139 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, especializado en razonamiento con modo de pensamiento y orientado a los idiomas japonés e inglés. Esta versión, publicada por masahiroid bajo el paraguas de Project Pyrite, comprime el modelo original BF16 de 64,3 GB a ficheros de entre 11,20 y 11,59 GB mediante cuantización mixta de 1 a 2 bits.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 32B con capacidad de razonamiento en hardware de consumo, concretamente en equipos con 16 GB de memoria unificada, manteniendo una divergencia KL respecto al original de aproximadamente la mitad que otras cuantizaciones GGUF de tamaño similar. El autor incluye una corrección del tokenizador Unigram con byte fallback que el conversor estándar de llama.cpp no reconoce, lo que garantiza que los identificadores de token coincidan exactamente con los del tokenizador de Hugging Face.

El modelo se distribuye con licencia Apache 2.0, la misma del modelo base, y está pensado para su uso con llama.cpp sin código personalizado. Se ofrece además una referencia Q8_0 de 34,18 GB casi sin pérdida para comparaciones y validaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos, familia qwen3_moe) |
| Parametros totales | 32.139.028.992 (32,1B) |
| Parametros activos | aproximadamente 3B (según la nomenclatura a3b del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ4_NL, Q4_K, F32 (composición mixta por tensor); Q8_0 en el fichero de referencia |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de la familia qwen3_moe, con 32,1B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Incorpora un modo de razonamiento explícito: el modelo escribe su cadena de pensamiento en un canal `analysis` y la respuesta final en un canal `final`, con respuestas que habitualmente consumen entre 500 y 2.500 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

La innovación técnica de esta publicación no está en el modelo base sino en el proceso de cuantización. El autor seleccionó 16 capas sensibles mediante una puntuación construida a partir de la frecuencia de enrutamiento de expertos, la norma de salida y la reducción del error de cuantización al aumentar los bits, y les asignó más bits. La matriz de importancia (imatrix) se calculó sobre texto generado por el propio modelo a través de su plantilla de chat, cubriendo chat y prosa en japonés, inglés, código, uso de herramientas, traducción y matemáticas. Los tensores `gate`/`up` de expertos usan IQ2_XXS en las capas sensibles e IQ1_M en el resto, los `down` de expertos se mantienen en IQ4_NL (unas 4,5 bits efectivos, porque sus filas de 960 valores no encajan en los tipos de 1 a 3 bits de llama.cpp), y atención, embeddings y salida usan Q4_K con el router en F32. Además, se corrigió el tokenizador: el vocabulario se almacena como Unigram (`t5`), los saltos de línea y tabuladores se conservan como tokens planos para evitar `<unk>`, y los tokens especiales siguen al original (BOS 1 `<|startoftext|>`, EOS 2 `<|return|>`, EOM 13 `<|call|>`, PAD 4, UNK 0).

## Capacidades

- Generación de texto conversacional multi-turno en japonés e inglés.
- Razonamiento con modo de pensamiento: cadena de razonamiento en el canal `analysis` y respuesta en el canal `final`.
- Generación de código, con evaluación específica del autor sobre secuencias de código.
- Razonamiento matemático y lógico, incluido en la matriz de importancia y en la comprobación de generación.
- Uso de herramientas y function calling: el token EOM 13 `<|call|>` forma parte del vocabulario especial y la imatrix incluye datos de uso de herramientas.
- Traducción, presente en la composición de la imatrix.
- Capacidades multilingües limitadas a japonés e inglés.
- Compatibilidad con llama.cpp estándar y con endpoints compatibles, sin código personalizado.

## Casos de uso

- Asistente conversacional en japonés: el modelo mantiene diálogos multi-turno con razonamiento explícito y puede desplegarse en un portátil con 16 GB de memoria unificada, lo que lo hace adecuado para prototipos y demos locales en ese idioma.
- Razonamiento matemático y lógico en local: gracias al modo de pensamiento y a la inclusión de matemáticas en la imatrix, sirve para resolver problemas paso a paso en entornos sin GPU de datacenter, aceptando el coste de 500 a 2.500 tokens por respuesta.
- Generación y revisión de código en inglés: la evaluación del autor incluye código y el modelo soporta tool calling, por lo que puede integrarse en asistentes de programación que ejecuten llamadas a herramientas.
- Traducción japonés-inglés: la imatrix se calculó con datos de traducción y el tokenizador se validó sobre unos 20.000 caracteres de texto mixto en ambos idiomas.
- Despliegue en estaciones de trabajo con una sola GPU de 12-16 GB: los ficheros de 11,20-11,59 GB caben en memoria de GPU, aunque con 12 GB el margen es ajustado al añadir la caché KV, por lo que encaja en flujos de inferencia por lotes pequeños.
- Experimentación e investigación sobre cuantización extrema: la publicación incluye métricas de divergencia KL, perplejidad y coincidencia top-1 frente al BF16, lo que la convierte en una referencia útil para estudiar el impacto de la cuantización de 1-2 bits en modelos MoE.
- Inferencia en Apple Silicon: el autor reporta unos 50 tokens por segundo de mediana en un M2 Pro de 16 GB con todas las capas en GPU, adecuado para asistentes interactivos locales.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad respecto al modelo BF16 original (no accuracy de tareas), calculadas sobre secuencias generadas por el modelo y excluidas de la calibración: 32 × 256 tokens de chat en japonés, 16 × 256 en inglés y 16 × 256 de código. KL es la divergencia KL sobre los 128 tokens más probables y la cola restante (menor es mejor); Top-1 es la coincidencia del token más probable con el BF16.

| Modelo | Tamano | KL ja / en / code | PPL ja / en / code | Top-1 ja / en / code |
|---|---|---|---|---|
| BF16 (referencia) | 64,3 GB | 0 | 5,77 / 5,52 / 4,63 | 100% |
| Pyrite mixed | 11,59 GB | 0,221 / 0,234 / 0,188 | 6,58 / 6,37 / 5,19 | 80,8% / 81,3% / 83,2% |
| Pyrite iq1m | 11,20 GB | 0,268 / 0,271 / 0,219 | 6,74 / 6,53 / 5,31 | 78,9% / 80,0% / 81,6% |
| Otro GGUF, IQ2_XXS | 11,66 GB | 0,442 / 0,445 / 0,385 | 7,00 / 6,28 / 5,59 | 74,4% / 77,0% / 77,9% |
| Otro GGUF, IQ1_M | 10,86 GB | 0,520 / 0,529 / 0,450 | 7,19 / 6,57 / 5,80 | 72,1% / 73,5% / 74,5% |
| Pyrite 2-bit MLX | 10,53 GB | 0,416 / 0,435 / 0,353 | 6,99 / 6,42 / 5,56 | 73,9% / 74,8% / 76,9% |

Las filas "Otro GGUF" proceden de `FieldMouse-AI/llm-jp-4.1-32b-a3b-Sakura-Sovereign-Series` y todas las filas GGUF se puntuaron con llama-cpp-python alimentando los mismos identificadores de token. El repositorio oficial dispone de BF16 y Q4_K_M (21,52 GB), este último no evaluado en esta comparación. El autor resume que, a tamaño similar, la divergencia KL respecto al BF16 es aproximadamente la mitad que la de las otras cuantizaciones de baja precisión.

Como comprobación de generación, con 20 prompts fijos en japonés (ciencia, historia, código, lógica, matemáticas, literatura, ética y otros temas), decodificación greedy y límite de 4.096 tokens, las 20 respuestas alcanzaron el canal `final` y terminaron en el token EOS `<|return|>` en ambos ficheros, sin repeticiones, con longitudes de 130 a 2.584 tokens. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,20 GB (iq1m) y 11,59 GB (mixed) para los pesos; hay que añadir la caché KV del contexto elegido.
- Caben íntegramente en la GPU de un Mac con 16 GB de memoria unificada, con espacio para un contexto moderado.
- Una GPU de 12 GB resulta ajustada una vez sumada la caché KV.
- GPU recomendadas: no se especifican modelos concretos; el autor solo documenta pruebas en Apple M2 Pro de 16 GB con todas las capas en GPU.
- Despliegue: llama.cpp estándar (`llama-cli` con `--hf-repo`, `--hf-file`, `-ngl 99`, `--jinja`), sin código personalizado. El ejemplo de uso emplea `-c 8192`.
- Existe una variante MLX de 2 bits (`masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-2bit-MLX`) para el ecosistema de Apple.
- Rendimiento: mediana de unos 50 tokens por segundo en Apple M2 Pro de 16 GB con todas las capas en GPU, para ambos ficheros.
- Fichero Q8_0 de 34,18 GB como referencia casi sin pérdida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Pyrite mixed (esta ficha) | 32,1B totales / ~3B activos | no disponible | 11,59 GB | Apache 2.0 | KL 0,221 / 0,234 / 0,188; Top-1 80,8% / 81,3% / 83,2% |
| Pyrite iq1m (esta ficha) | 32,1B totales / ~3B activos | no disponible | 11,20 GB | Apache 2.0 | KL 0,268 / 0,271 / 0,219; Top-1 78,9% / 80,0% / 81,6% |
| Otro GGUF IQ2_XXS (Sakura Sovereign Series) | 32,1B totales / ~3B activos | no disponible | 11,66 GB | no disponible | KL 0,442 / 0,445 / 0,385; Top-1 74,4% / 77,0% / 77,9% |
| Otro GGUF IQ1_M (Sakura Sovereign Series) | 32,1B totales / ~3B activos | no disponible | 10,86 GB | no disponible | KL 0,520 / 0,529 / 0,450; Top-1 72,1% / 73,5% / 74,5% |
| Pyrite 2-bit MLX | 32,1B totales / ~3B activos | no disponible | 10,53 GB | Apache 2.0 | KL 0,416 / 0,435 / 0,353; Top-1 73,9% / 74,8% / 76,9% |
| Q4_K_M oficial | 32,1B totales / ~3B activos | no disponible | 21,52 GB | Apache 2.0 | No evaluado en esta comparación |

No se dispone de datos para comparar con modelos de otros desarrolladores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de muy baja precisión: cabe esperar más errores factuales y un razonamiento largo más débil que el modelo original.
- La evaluación cubre secuencias cortas (256 tokens) y una comprobación de 20 prompts; no hay puntuaciones de benchmarks downstream.
- El modelo base solo declara japonés e inglés; el rendimiento en castellano no está documentado ni evaluado.
- Riesgo de alucinación inherente al modelo base, acentuado por la pérdida de precisión de la cuantización.
- El modo de pensamiento consume entre 500 y 2.500 tokens por respuesta, lo que exige reservar contexto suficiente y aumenta la latencia percibida.
- Con 12 GB de VRAM el margen es ajustado al añadir la caché KV; conviene planificar el contexto en función de la memoria disponible.
- El tokenizador requiere los ficheros de este repositorio: el conversor estándar de llama.cpp no reconoce el tokenizador Unigram con byte fallback del modelo original.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial; conviene verificar los términos del modelo base y de los datos de entrenamiento originales.
- No se dispone de información sobre sesgos específicos del modelo base en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-GGUF
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking
- Variante MLX de 2 bits: https://huggingface.co/masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-2bit-MLX
- Cuantizaciones GGUF alternativas: https://huggingface.co/FieldMouse-AI/llm-jp-4.1-32b-a3b-Sakura-Sovereign-Series
- README en japonés: https://huggingface.co/masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-GGUF/blob/main/README.ja.md
