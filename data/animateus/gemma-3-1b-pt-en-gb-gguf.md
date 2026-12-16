# Animateus/gemma-3-1b-pt-en-GB-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-en-GB-GGUF` es una derivación no oficial de `google/gemma-3-1b-pt`, el checkpoint base (no instruido) de la familia Gemma 3 de Google en su variante de 1.000 millones de parámetros. El autor, Animateus, lo publica en formato GGUF para llama.cpp con el vocabulario recortado específicamente a los tokens que usa el inglés británico, con el objetivo de alimentar el motor de sugerencias de texto en dispositivo de TypeSeer.

El cambio principal respecto al original es una reducción drástica del vocabulario: de los 262.144 tokens del Gemma 3 original se conservan 77.304, eliminando filas de la matriz de embeddings y entradas del tokenizador asociadas. Esto reduce el tamaño del fichero cuantizado Q6_K a 0,78 GB (frente a 1,01 GB del GGUF sin recortar) y rebaja el uso de CPU y memoria en inferencia, a costa de degradar de forma severa el rendimiento en idiomas distintos del inglés británico.

Es relevante para desarrolladores que necesiten un modelo de continuación de texto muy ligero, ejecutable en CPU, con latencia baja y huella de memoria reducida, y cuyo dominio lingüístico sea exclusivamente inglés. No es un modelo de chat ni de instrucciones: es un checkpoint base que debe alimentarse con texto plano para continuar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), checkpoint base |
| Parámetros totales | 786.950.272 (metadatos del Hub; el original tiene ~1.000 millones, la diferencia se debe al recorte de la matriz de embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q6_K (0,78 GB) y Q5_K_M (0,62 GB), ambas con importance matrix (imatrix) |
| Idiomas soportados | Inglés británico (optimizado); otros idiomas funcionan pero con rendimiento muy degradado |
| Licencia | Gemma Terms of Use (uso sujeto a la Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 77.304 tokens (recortado desde 262.144) |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura y los pesos de `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 de Google. No hay reentrenamiento: el proceso aplicado por el autor consiste en convertir el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recortar el vocabulario y cuantizar con la misma importance matrix empleada en `Animateus/gemma-3-1b-pt-GGUF`.

El recorte del vocabulario se realizó con scripts propios de TypeSeer. Se conservaron todos los tokens que aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construir esos tokens con el tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de `token_embd` y las entradas y merges correspondientes del tokenizador, renumerando los IDs de token y remapeando los IDs de tokens especiales. Las capas y el resto de pesos permanecen sin cambios.

Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. Al ser un checkpoint base (`-pt`), no ha pasado por ajuste por instrucciones.

## Capacidades

- Generación y continuación de texto en inglés británico a partir de texto plano (modelo base, no instruido).
- Sugerencia de texto y autocompletado en dispositivo, caso de uso principal declarado por el autor (TypeSeer).
- Ejecución en CPU con huella de memoria reducida: 252 MB de pico en el test de 120 pulsaciones con Q6_K, frente a 334 MB del modelo completo.
- Tokenización de otros idiomas mediante tokens más cortos o bytes, aunque con calidad muy inferior.
- No dispone de modo chat ni de formato de instrucciones; no se debe usar con plantillas conversacionales.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo: el modelo está diseñado para continuar texto en inglés británico con latencia baja (1,0 s para 120 pulsaciones en el test del autor, 0,3 s de CPU), lo que lo hace adecuado para teclados predictivos o asistentes de escritura locales sin conexión.
- Integración en editores de texto y entornos de escritura: al ser un modelo base de continuación, puede alimentarse con el texto previo del documento para sugerir la siguiente palabra o frase en inglés británico.
- Aplicaciones de bajo consumo en CPU: con 252 MB de pico en Q6_K y 0,62 GB en disco para Q5_K_M, encaja en dispositivos con recursos limitados donde no hay GPU disponible.
- Prototipado rápido de pipelines de generación de texto con llama.cpp: sirve como modelo de pruebas ligero para validar integraciones con `llama-cli` o la API de llama.cpp antes de escalar a modelos mayores.
- Filtrado o expansión de texto en inglés en herramientas de escritorio: útil para tareas de continuación de plantillas, generación de borradores o relleno de campos en inglés británico.
- Evaluación de técnicas de recorte de vocabulario: el repositorio documenta mediciones comparativas (tokens idénticos, sugerencias idénticas, caracteres ahorrados) que lo convierten en referencia para estudiar el impacto del pruning de embeddings en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones propias de su test de continuación de texto (longitud media, temperatura 0), comparando el modelo recortado con el GGUF completo de Animateus:

| Idioma | Recortado para | Tokens idénticos | Sugerencia idéntica | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| en-GB (Q6_K) | sí | 100,0 % | 76,5 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl (Q6_K) | no | 0,0 % | 10,2 % | 1,27 → 0,20 | 35,9 % → 9,0 % |
| en-GB (Q5_K_M) | sí | 100,0 % | 59,3 % | 2,26 → 2,26 | 55,3 % → 54,7 % |
| pl (Q5_K_M) | no | 0,0 % | 10,8 % | 1,27 → 0,18 | 35,9 % → 8,6 % |

Mediciones de rendimiento del autor (120 pulsaciones): modelo completo 1,3 s, 0,6 s de CPU, 334 MB de pico; modelo recortado 1,0 s, 0,3 s de CPU, 252 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal (ejecución en CPU); en GPU, el fichero Q6_K ocupa 0,78 GB y el Q5_K_M 0,62 GB, por lo que cabe en cualquier GPU con más de 1 GB de memoria libre.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) puede ejecutarlo con holgura; también funciona en CPU sin GPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, dado su tamaño inferior a 1 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Animateus/gemma-3-1b-pt-en-GB-GGUF:Q5_K_M`), y en general cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, servidores compatibles con la API de llama.cpp). El tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: según el autor, 1,0 s para 120 pulsaciones con Q6_K en su entorno de prueba (0,3 s de CPU); no se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-en-GB-GGUF (este) | 786,95 M (recortado) | no disponible | 77.304 | Gemma Terms of Use | GGUF (Q6_K, Q5_K_M) | Optimizado para en-GB, ejecución en CPU |
| Animateus/gemma-3-1b-pt-GGUF | ~1.000 M | no disponible | 262.144 | Gemma Terms of Use | GGUF | Versión completa sin recorte; referencia de comparación del autor |
| google/gemma-3-1b-pt | ~1.000 M | no disponible | 262.144 | Gemma Terms of Use | safetensors (original) | Checkpoint base oficial de Google |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del inglés británico: en el test del autor, el polaco pasa de 1,27 a 0,20 caracteres ahorrados y de 35,9 % a 9,0 % de primera palabra correcta.
- Es un checkpoint base, no instruido: no debe usarse con plantillas de chat ni como asistente conversacional; hay que alimentarlo con texto plano para continuar.
- Riesgo de alucinación propio de un modelo base de 1.000 millones de parámetros; no hay datos específicos de evaluación en la información disponible.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (sección 3.2); es necesario revisar ambas antes de un uso comercial.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y el repositorio no está afiliado ni respaldado por Google.
- El modelo está optimizado únicamente para inglés británico; no se documentan capacidades multilingües más allá del funcionamiento degradado mediante tokens de bytes.
- No se dispone de información sobre la longitud de contexto soportada ni sobre sesgos conocidos en la documentación proporcionada.
- La cuantización Q5_K_M reduce el tamaño un 20 % respecto a Q6_K, pero el autor mide una caída en sugerencias idénticas (76,5 % → 59,3 % en en-GB) y en primera palabra correcta (55,2 % → 54,7 %).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-en-GB-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
