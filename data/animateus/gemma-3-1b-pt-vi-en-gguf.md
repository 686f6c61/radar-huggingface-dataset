# Animateus/gemma-3-1b-pt-vi-en-GGUF

## Resumen

Animateus/gemma-3-1b-pt-vi-en-GGUF es una cuantización GGUF (Q6_K con matriz de importancia) del checkpoint base google/gemma-3-1b-pt de Google, publicada por el usuario Animateus para su uso con llama.cpp. No es una versión oficial de Google ni un modelo ajustado por instrucciones: es un checkpoint base pensado para continuación de texto, no para formato de chat.

La modificación principal respecto al original es un recorte del vocabulario: de los 262.144 tokens del tokenizador de Gemma 3 se conservan 85.872, seleccionados por frecuencia en textos web en vietnamita e inglés estadounidense (FineWeb y FineWeb-2, unos 40 millones de caracteres por idioma), además de todos los tokens de control, bytes y ASCII imprimible. Como aproximadamente un tercio de los parámetros del modelo son la tabla de embeddings, este recorte reduce el tamaño del fichero de 1,01 GB a 0,79 GB y acelera la inferencia en CPU.

El modelo está orientado a la generación de sugerencias de texto en dispositivo para el producto TypeSeer, con un rendimiento casi idéntico al original en vietnamita e inglés y un deterioro severo en otros idiomas. Es relevante como ejemplo de optimización agresiva de vocabulario para despliegue en el borde con presupuesto de memoria muy ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3) |
| Parámetros totales | 796.820.608 (según safetensors del modelo base); el recorte de vocabulario reduce el número efectivo de parámetros de la tabla de embeddings |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q6_K con matriz de importancia (imatrix) |
| Idiomas soportados | Vietnamita e inglés estadounidense (optimizado); otros idiomas funcionan con degradación notable |
| Licencia | Gemma Terms of Use (uso sujeto a la Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (un único fichero: `gemma-3-1b-pt-vi-en.Q6_K.gguf`, 0,79 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-3-1b-pt: un transformer decoder-only de aproximadamente 800 millones de parámetros con un vocabulario original de 262.144 tokens. No se ha reentrenado ningún peso: el proceso consiste en convertir el checkpoint original a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recortar las filas de `token_embd` correspondientes a los tokens eliminados y cuantizar el resultado a Q6_K usando la misma matriz de importancia que Animateus/gemma-3-1b-pt-GGUF. Las capas y el resto de pesos permanecen idénticos.

La innovación técnica es el recorte de vocabulario: se conservan 85.872 tokens (todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma, los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible). Se eliminan las filas correspondientes de la tabla de embeddings y las entradas del tokenizador (y merges), con renumeración de IDs y remapeo de los IDs de tokens especiales. No hay información sobre datos de entrenamiento originales, RLHF ni DPO en la documentación proporcionada.

## Capacidades

- Generación de texto por continuación de prompt (modelo base, sin ajuste por instrucciones).
- Sugerencia de texto en dispositivo: continuación de frases y predicción de la siguiente palabra, optimizada para vietnamita e inglés.
- Tokenización eficiente en vietnamita e inglés: el 100,0 % y el 97,6 % de las líneas de prueba se dividen exactamente en los mismos tokens que el modelo completo.
- Soporte de otros idiomas mediante tokens más cortos o bytes, con calidad muy degradada (en polaco, solo el 0,0 % de las líneas coinciden en tokenización y el ahorro de caracteres cae de 1,27 a 0,26).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.
- Capacidad multilingüe limitada al par vietnamita-inglés por diseño.

## Casos de uso

- Sugerencias de texto en teclados móviles y aplicaciones de escritorio: el modelo está diseñado para el producto TypeSeer y ofrece continuación de texto con latencia baja en CPU (1,6 s para 120 pulsaciones, 0,3 s de CPU, 257 MB de pico de memoria), lo que lo hace viable en dispositivos sin GPU.
- Autocompletado en editores de código o texto para usuarios vietnamitas o angloparlantes: la tokenización preservada al 100 % en vietnamita y al 97,6 % en inglés garantiza que las sugerencias coincidan con las del modelo completo en la mayoría de los casos.
- Despliegue en el borde con presupuesto de memoria reducido: el fichero de 0,79 GB y el pico de 257 MB permiten ejecutarlo en dispositivos con poca RAM, frente a los 335 MB del modelo completo.
- Prototipado rápido de aplicaciones de generación de texto con llama.cpp: la instalación vía `brew install llama.cpp` y la invocación con `llama-cli -hf` permiten tener el modelo funcionando en minutos.
- Investigación sobre compresión de vocabulario: sirve como caso de estudio reproducible para medir el impacto del recorte de embeddings en la calidad por idioma, con métricas de tokens idénticos, sugerencias idénticas y ahorro de caracteres.
- Filtrado o clasificación de texto ligera en inglés y vietnamita: al ser un modelo base, puede usarse para puntuar continuaciones o completar plantillas en pipelines de procesamiento de texto sin requisitos de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas propias de continuación de texto comparando el modelo recortado con el completo:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| vi | sí | 100,0 % | 98,5 % | 1,87 → 1,86 | 59,1 % → 58,9 % |
| en | sí | 97,6 % | 76,2 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl | no | 0,0 % | 12,5 % | 1,27 → 0,26 | 35,9 % → 8,9 % |

Métricas de latencia y memoria para 120 pulsaciones: modelo completo 2,1 s (0,7 s de CPU, 335 MB de pico); modelo recortado 1,6 s (0,3 s de CPU, 257 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q6_K ocupa 0,79 GB y el pico de memoria medido en CPU es de 257 MB.
- GPU recomendadas: no se especifican; al ser un modelo de menos de 1.000 millones de parámetros en Q6_K, cabe en cualquier GPU consumer con más de 1 GB de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050, RTX 4090), aunque el caso de uso declarado es CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: llama.cpp (probado con build b11115); también debería funcionar en Ollama y otros runners compatibles con GGUF, aunque no se documenta explícitamente.
- Latencia y throughput: 1,6 s para 120 pulsaciones en el test de TypeSeer con temperatura 0; no se proporcionan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-vi-en-GGUF | ~797 M (recortado) | no disponible | 85.872 tokens | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | ~797 M | no disponible | 262.144 tokens | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | ~797 M | no disponible | 262.144 tokens | Gemma Terms of Use | safetensors |

La comparativa se limita a las variantes del mismo checkpoint base porque no se dispone de datos de rendimiento frente a otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar que siga instrucciones.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del vietnamita y el inglés: en polaco, la primera palabra correcta cae del 35,9 % al 8,9 % y el ahorro de caracteres del 1,27 al 0,26.
- Incluso en inglés, la coincidencia de sugerencia completa es del 76,2 %, lo que implica diferencias apreciables respecto al modelo completo en una de cada cuatro sugerencias.
- Riesgo de alucinación inherente a un modelo base de menos de 1.000 millones de parámetros; no se documentan evaluaciones de fidelidad factual.
- Sesgos: no se documentan análisis de sesgo; al derivar de un checkpoint entrenado con datos web, es probable que herede sesgos de esa fuente.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (sección 3.2); es obligatorio revisar `LICENSE`, `PROHIBITED_USE_POLICY.md` y `NOTICE` antes de un uso comercial.
- No es una versión oficial de Google y no está afiliada, respaldada ni patrocinada por Google; "Gemma" es una marca de Google LLC.
- No se dispone de información sobre la longitud de contexto soportada ni sobre el rendimiento en tareas de razonamiento, código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-vi-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Variante GGUF completa: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
