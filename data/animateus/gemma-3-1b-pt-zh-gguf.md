# Animateus/gemma-3-1b-pt-zh-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-zh-GGUF` es una cuantización GGUF de `google/gemma-3-1b-pt`, el checkpoint base (no instruido) de la familia Gemma 3 de Google, adaptada por el usuario Animateus para el autocompletado de texto en dispositivo de TypeSeer. La modificación clave es una poda del vocabulario: de los 262.144 tokens originales se conservan 52.882, lo que reduce el tamaño del fichero y acelera la inferencia en CPU.

El modelo mantiene intactas las capas y los pesos de Gemma 3 1B; solo se eliminan filas de la matriz de embeddings (`token_embd`) y las entradas correspondientes del tokenizador, renumerando los identificadores. El resultado son ficheros Q6_K (0,75 GB) y Q5_K_M (0,59 GB) pensados para `llama.cpp`, con un rendimiento en chino prácticamente idéntico al modelo completo y una degradación notable en inglés.

Es relevante para desarrolladores que necesiten un modelo pequeño (758 millones de parámetros), ejecutable en CPU y con baja huella de memoria, para tareas de continuación de texto o autocompletado en chino, siempre que se acepte la licencia Gemma y se entienda que se trata de un checkpoint base sin ajuste de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), checkpoint base |
| Parametros totales | 758.816.128 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (con importance matrix) y Q5_K_M (con importance matrix) |
| Idiomas soportados | Chino (optimizado por poda de vocabulario); ingles y otros idiomas funcionan con degradacion |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata del checkpoint base `google/gemma-3-1b-pt`, un transformer decoder-only denso de 758 millones de parámetros. No se ha realizado ningún ajuste adicional sobre los pesos: el proceso aplicado por Animateus consiste en convertir el modelo a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), podar el vocabulario y cuantizar con una importance matrix compartida con `Animateus/gemma-3-1b-pt-GGUF`.

La poda del vocabulario conserva los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir el tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de `token_embd` y las entradas correspondientes del tokenizador, renumerando los IDs y remapeando los tokens especiales. El vocabulario pasa de 262.144 a 52.882 tokens. No se dispone de información sobre el entrenamiento original de Gemma 3 1B (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación y continuación de texto en modo base (no instruido): el modelo espera texto plano y continúa, no instrucciones con formato de chat.
- Autocompletado de texto en chino con rendimiento casi idéntico al modelo completo (92,5 % de sugerencias idénticas en Q6_K).
- Capacidad multilingüe residual: el inglés y otros idiomas siguen funcionando, pero con peor tokenización (solo el 2,4 % de tokens idénticos en inglés) y peor calidad.
- Ejecución en CPU mediante `llama.cpp` con baja huella de memoria (243 MB de pico en la prueba de 120 pulsaciones).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información proporcionada.

## Casos de uso

- Autocompletado de texto en dispositivo en chino: el modelo está optimizado para sugerir continuaciones de texto en aplicaciones de escritura o teclados, con 0,24 caracteres ahorrados por posición y 28,3 % de primera palabra correcta en la prueba de TypeSeer.
- Integración en editores o IDEs para sugerencias de texto en chino: el tamaño reducido (0,59-0,75 GB) y la ejecución en CPU permiten incrustarlo en aplicaciones de escritorio sin GPU.
- Prototipado rápido de aplicaciones de generación de texto en local: sirve para validar pipelines con `llama.cpp` antes de pasar a modelos mayores.
- Investigación sobre poda de vocabulario y cuantización: el repositorio documenta el impacto de la poda en el rendimiento por idioma, útil como referencia metodológica.
- Aplicaciones con restricciones de memoria: 243 MB de pico en CPU lo hacen viable en dispositivos con recursos limitados.
- Generación de texto en inglés con calidad reducida: puede usarse en escenarios donde la degradación es aceptable, aunque no se recomienda frente al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona mediciones propias de la prueba de continuación de texto de TypeSeer:

| Metrica | Q6_K (podado) | Q5_K_M (podado) | Modelo completo (referencia) |
|---|---|---|---|
| Tokens identicos en chino | 100,0 % | 100,0 % | 100,0 % |
| Sugerencias identicas en chino | 92,5 % | 62,8 % | 100 % |
| Caracteres ahorrados en chino | 0,24 | 0,24 | 0,23 |
| Primera palabra correcta en chino | 28,3 % | 26,5 % | 26,3 % |
| Tokens identicos en ingles | 2,4 % | 2,4 % | 100 % |
| Sugerencias identicas en ingles | 47,9 % | 39,6 % | 100 % |
| Caracteres ahorrados en ingles | 2,00 | 1,92 | 2,26 |
| Primera palabra correcta en ingles | 51,3 % | 50,2 % | 55,3 % |

Prueba de 120 pulsaciones: modelo completo 1,3 s (0,6 s CPU, 334 MB de pico); modelo podado 1,1 s (0,3 s CPU, 243 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el pico medido es de 243 MB (modelo podado) frente a 334 MB (modelo completo).
- GPU recomendadas: no disponibles; el modelo está orientado a ejecución en CPU.
- Cabe en GPU de consumo: sí, dado su tamaño (0,59-0,75 GB), aunque no se proporcionan datos de rendimiento en GPU.
- Opciones de despliegue: `llama.cpp` (formato GGUF nativo), con los ficheros Q6_K y Q5_K_M.
- Latencia y throughput: en la prueba de 120 pulsaciones, 1,1 s totales y 0,3 s de CPU con el modelo podado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-zh-GGUF` | 758 M | No disponible | Optimizado para chino; degradado en ingles | Gemma Terms of Use | GGUF en Hugging Face |
| `Animateus/gemma-3-1b-pt-GGUF` | 758 M | No disponible | Referencia completa (sin poda de vocabulario) | Gemma Terms of Use | GGUF en Hugging Face |
| `google/gemma-3-1b-pt` | 758 M | No disponible | Checkpoint base original | Gemma Terms of Use | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar el rendimiento con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint base (no instruido): no debe usarse con formato de chat ni esperar obediencia a instrucciones.
- La poda del vocabulario degrada notablemente el rendimiento en idiomas distintos del chino (en ingles, solo el 2,4 % de tokens idénticos y caída de caracteres ahorrados de 2,26 a 2,00).
- Riesgo de alucinación: no se dispone de datos específicos, pero al ser un modelo base de 758 M es esperable un riesgo notable en generación libre.
- Sesgos conocidos: no se dispone de información en la documentación proporcionada.
- Restricciones de licencia: sujeta a Gemma Terms of Use y a la Gemma Prohibited Use Policy (sección 3.2); es necesario cumplir ambas para uso comercial.
- No es una publicación oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni respaldado por Google.
- El modelo está pensado para autocompletado en chino; no se recomienda para tareas generales de generación en otros idiomas.
- No se dispone de información sobre la longitud de contexto soportada.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-zh-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF de referencia sin poda: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
