# Animateus/gemma-3-1b-pt-es-en-GGUF

## Resumen

Animateus/gemma-3-1b-pt-es-en-GGUF es una conversión a formato GGUF del checkpoint base google/gemma-3-1b-pt de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación orientada a inferencia en dispositivo (on-device) para la herramienta TypeSeer, un sistema de sugerencias de texto. La modificación principal consiste en el recorte del vocabulario original de 262.144 tokens hasta 97.404, conservando únicamente los tokens relevantes para español y inglés americano, además de los tokens de control, byte y ASCII imprimible.

El modelo conserva la arquitectura y los pesos del Gemma 3 de 1B parámetros (810.105.472 parámetros reales según safetensors), pero reduce el tamaño del archivo de 1,01 GB a 0,81 GB en cuantización Q6_K. Está pensado para autocompletado de texto de baja latencia en CPU, no para generación conversacional general. La model card reporta que en español se mantiene el 100% de segmentación idéntica de tokens y el 94,4% de sugerencias idénticas respecto al modelo completo, mientras que en idiomas no contemplados (polaco) el rendimiento cae drásticamente.

Es relevante ahora porque demuestra una técnica práctica de reducción de vocabulario para despliegue en dispositivos con recursos limitados, un patrón útil para aplicaciones de teclado predictivo y autocompletado donde el coste por inferencia y el uso de memoria son críticos. No es un modelo apto para instrucciones ni chat: es un checkpoint base que debe alimentarse con texto plano para continuar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), pesos sin cambios respecto al base |
| Parametros totales | 810.105.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (unico archivo publicado) |
| Idiomas soportados | Español e inglés americano (vocabulario recortado); otros idiomas funcionan con peor rendimiento |
| Licencia | Gemma Terms of Use (gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint base google/gemma-3-1b-pt, por lo que hereda la arquitectura transformer decoder-only de Gemma 3 con 810 millones de parámetros efectivos. No hay entrenamiento adicional ni ajuste fino: los pesos de las capas son idénticos al original. El proceso consistió en convertir a bf16 con convert_hf_to_gguf.py (build b11115 de llama.cpp), recortar el vocabulario y cuantizar a Q6_K usando la misma importance matrix que Animateus/gemma-3-1b-pt-GGUF.

La innovación técnica es el recorte de vocabulario. Se conservaron los tokens que aparecen al menos 3 veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos tokens en el tokenizer, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas restantes de token_embd y las entradas correspondientes del tokenizer (y merges), reenumerando los ids de token y remapeando los ids de tokens especiales. Dado que aproximadamente un tercio de los parámetros del modelo original corresponde a la tabla de embeddings, esta reducción tiene un impacto notable en tamaño y memoria.

## Capacidades

- Continuación de texto en español e inglés americano: el modelo es un checkpoint base, no instruction-tuned, por lo que debe alimentarse con texto plano para que continúe la secuencia.
- Autocompletado y sugerencia de texto de baja latencia en CPU, orientado a la herramienta TypeSeer.
- Generación de texto general dentro de las capacidades de un modelo de 1B parámetros.
- No soporta tool calling ni function calling de forma nativa (no hay ajuste para ello).
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües limitadas: el vocabulario está recortado a español e inglés americano; otros idiomas se tokenizan con tokens más cortos o bytes y el rendimiento cae (en polaco, 0,0% de tokens idénticos y 11,3% de sugerencias idénticas).
- No dispone de modo thinking, visión ni audio en esta conversión.

## Casos de uso

- Autocompletado en teclados móviles y de escritorio: el modelo está diseñado para sugerir la siguiente palabra o fragmento en español e inglés con latencia baja (1,0 s para 120 pulsaciones, 0,3 s de CPU y 257 MB de pico en el test reportado), lo que lo hace adecuado para ejecución local en dispositivos.
- Sugerencia de texto en aplicaciones de escritura (editores, correo, mensajería): al conservar el 94,4% de sugerencias idénticas al modelo completo en español, puede integrarse en asistentes de redacción sin depender de la nube.
- Inferencia en CPU y entornos sin GPU: el tamaño de 0,81 GB y el uso de llama.cpp permiten desplegarlo en portátiles y equipos de gama media sin acelerador dedicado.
- Prototipado de aplicaciones de NLP en español con recursos limitados: sirve como base para experimentar con continuación de texto y evaluar técnicas de recorte de vocabulario.
- Filtrado y generación de texto en pipelines de bajo coste: para tareas donde no se requiere alta calidad y prima el coste por inferencia.
- Investigación sobre compresión de vocabulario y embeddings: el modelo documenta métricas de comparación (tokens idénticos, sugerencias idénticas, caracteres ahorrados) útiles para estudiar el impacto del recorte de vocabulario en distintos idiomas.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones propias de comparación con el modelo completo Animateus/gemma-3-1b-pt-GGUF:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| es | sí | 100,0% | 94,4% | 1,75 → 1,79 | 45,5% → 45,4% |
| en | sí | 97,6% | 76,7% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 11,3% | 1,27 → 0,22 | 35,9% → 8,9% |

Medición de latencia en 120 pulsaciones: completo 1,3 s, 0,6 s de CPU, 335 MB de pico; recortado 1,0 s, 0,3 s de CPU, 257 MB de pico.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q6_K ocupa 0,81 GB; en inferencia con llama.cpp el pico de memoria reportado es de 257 MB en el escenario de prueba, por lo que cabe holgadamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; también funciona en CPU sin GPU.
- Cabe en GPU de consumo: sí, en cualquier modelo con 2 GB o más de memoria (RTX 3050, GTX 1650, integradas con suficiente memoria compartida, etc.).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF (Ollama, etc.); compatible con endpoints según los tags.
- Latencia y throughput: 1,0 s para 120 pulsaciones con 0,3 s de CPU y 257 MB de pico en el test de la model card; no se reporta throughput de generación en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-es-en-GGUF | 810.105.472 | no disponible | 97.404 tokens (recortado) | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | no disponible (base completo) | no disponible | 262.144 tokens | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | 810.105.472 | no disponible | 262.144 tokens | Gemma Terms of Use | safetensors |

La comparación con el modelo completo muestra que el recorte reduce el tamaño de 1,01 GB a 0,81 GB y mejora ligeramente la latencia (1,3 s → 1,0 s) a costa de una ligera pérdida de calidad en inglés (76,7% de sugerencias idénticas) y prácticamente nula en español (94,4%).

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni instrucciones; hay que alimentarlo con texto plano para continuar.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del español e inglés americano (en polaco, 0,0% de tokens idénticos y 8,9% de primera palabra correcta).
- Riesgo de alucinación y de continuaciones incoherentes propio de un modelo de 1B parámetros sin ajuste por instrucciones.
- Sesgos heredados de los datos de entrenamiento originales de Gemma 3 y del corpus web usado para seleccionar tokens (FineWeb y FineWeb-2); no se documentan evaluaciones de sesgo.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (sección 3.2); es necesario revisar ambas antes de uso comercial.
- No es una publicación oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- No se dispone de información sobre la longitud de contexto soportada en esta conversión.
- Solo se publica una cuantización (Q6_K); no hay versiones Q4, Q8 ni otras para ajustar el equilibrio tamaño/calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-es-en-GGUF
- Modelo completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Modelo base original: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
