# Animateus/gemma-3-1b-pt-fr-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-fr-GGUF` es una cuantización GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus en colaboración con TypeSeer. Se trata de una versión derivada (no oficial) en la que se ha recortado el vocabulario del modelo para conservar únicamente los tokens relevantes para el idioma francés, reduciendo el tamaño de la tabla de embeddings y, con ello, el peso final del fichero.

El modelo original `gemma-3-1b-pt` es un transformer decoder-only de aproximadamente 1.000 millones de parámetros con una ventana de contexto de 32.000 tokens y un vocabulario de 262.144 entradas. En esta variante se conservan 56.132 tokens, lo que reduce el fichero cuantizado en Q6_K a 0,75 GB (frente a 1,01 GB de la versión completa) y permite ejecutarlo en CPU con llama.cpp en un entorno de escritorio.

Su relevancia radica en el caso de uso: sugerencias de texto en local para el producto TypeSeer, donde el modelo completa texto a partir de un contexto sin necesidad de instrucciones. No es un modelo de chat ni está ajustado por instrucciones; es un checkpoint base pensado para continuación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) |
| Parametros totales | 762.560.128 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Gemma 3 1B soporta 32K, pero no se indica explícitamente aquí) |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | francés (optimizado); otros idiomas funcionan con degradación; no se lista un conjunto oficial |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | google/gemma-3-1b-pt |
| Tamaño del repositorio | 1,3 GB |
| Tamaño Q6_K | 0,75 GB |
| Tamaño Q5_K_M | 0,59 GB |
| Vocabulario (tokens conservados) | 56.132 (de 262.144 originales) |
| Herramienta de cuantización | llama.cpp `convert_hf_to_gguf.py` (build b11115) + scripts propios de TypeSeer |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 de Google, entrenado como checkpoint base (pre-trained, sin ajuste por instrucciones). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; el autor no los documenta y el modelo base tampoco aparece detallado en la model card.

La modificación respecto al checkpoint original consiste en un recorte del vocabulario: se conservan 56.132 tokens seleccionados por frecuencia (aparición de al menos 3 veces en unos 40 millones de caracteres de texto web por idioma, procedente de FineWeb y FineWeb-2), más los tokens necesarios para que el tokenizador construya esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y las entradas del tokenizador (y merges donde aplique), y se renumeran los IDs de token, remapeando los IDs especiales. El resto de capas y pesos permanece sin cambios: el modelo se convierte a bf16 con `convert_hf_to_gguf.py`, se recorta y se cuantiza a Q6_K o Q5_K_M usando la misma matriz de importancia que `Animateus/gemma-3-1b-pt-GGUF`.

No se mencionan innovaciones como decodificación especulativa, atención lineal ni otras técnicas adicionales. La cuantización emplea importance weighting (imatrix), lo que típicamente reduce la pérdida de calidad frente a cuantizaciones sin matriz de importancia.

## Capacidades

- Generación y continuación de texto en francés (idioma para el que se optimizó el vocabulario).
- Continuación de texto a partir de prompts en texto plano; no está ajustado por instrucciones, por lo que no debe usarse con formato de chat.
- Capacidad multilingüe residual: el texto en otros idiomas sigue funcionando, pero los tokens ausentes se representan con subtokens más cortos o bytes, y la predicción empeora de forma medible (ver sección de benchmarks).
- Uso en dispositivos de escritorio y móviles mediante llama.cpp, con consumo de memoria reducido.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información proporcionada.

## Casos de uso

- Sugerencias de texto en local (autocompletado): el caso de uso principal declarado por el autor. El modelo completa texto a partir de un contexto de teclado, con latencia de 1,9 s para 120 pulsaciones y 0,3 s de CPU en el caso medido, lo que lo hace viable en un portátil sin GPU.
- Autocompletado en editores de código o texto en francés: al conservar el vocabulario francés, mantiene el 100% de los tokens idénticos y el 95,5% de las sugerencias idénticas respecto al modelo completo, con un ahorro de 1,80 caracteres por posición.
- Aplicaciones de escritura asistida en francés con requisitos de privacidad: al ejecutarse íntegramente en local con llama.cpp, no envía datos a la nube, lo que encaja en productos que procesan texto sensible.
- Prototipado de modelos de lenguaje en entornos con poca memoria: el fichero Q5_K_M de 0,59 GB cabe en dispositivos con 1 GB de RAM libre y permite experimentar con generación de texto sin GPU.
- Investigación sobre poda de vocabulario y cuantización: el repositorio documenta mediciones comparativas (tokens idénticos, sugerencias idénticas, caracteres ahorrados) que sirven como referencia para estudiar el impacto del recorte de vocabulario en modelos pequeños.
- Generación de texto en francés en aplicaciones embebidas o de borde: el tamaño reducido y la compatibilidad con llama.cpp permiten integrarlo en dispositivos con recursos limitados.
- Evaluación de la degradación multilingüe: útil para medir cuánto pierde un modelo al recortar vocabulario cuando se le pide texto en inglés u otros idiomas (22,9% de tokens idénticos en inglés frente al 100% en francés).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones internas de TypeSeer en su prueba de continuación de texto (longitud media, temperatura 0), comparando la versión recortada con el modelo completo `Animateus/gemma-3-1b-pt-GGUF`:

**Q6_K**

| Idioma | Recortado para | Tokens idénticos | Sugerencia idéntica | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| fr | sí | 100,0% | 95,5% | 1,79 → 1,80 | 47,0% → 46,6% |
| en | no | 22,9% | 53,1% | 2,26 → 2,15 | 55,3% → 53,9% |

**Q5_K_M**

| Idioma | Recortado para | Tokens idénticos | Sugerencia idéntica | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| fr | sí | 100,0% | 70,4% | 1,79 → 1,78 | 47,0% → 46,8% |
| en | no | 22,9% | 43,1% | 2,26 → 2,08 | 55,3% → 52,6% |

**Latencia y memoria (120 pulsaciones)**

| Versión | Tiempo total | CPU | Pico de memoria |
|---|---|---|---|
| Completa | 1,8 s | 0,6 s | 333 MB |
| Recortada | 1,9 s | 0,3 s | 246 MB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0,75 GB para Q6_K y 0,59 GB para Q5_K_M en disco; el pico de memoria medido en la prueba de 120 pulsaciones es de 246 MB en la versión recortada (frente a 333 MB en la completa).
- GPU recomendadas: no disponible; el autor no documenta GPU concretas. El modelo está pensado para ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, con margen amplio, en cualquier GPU con al menos 1 GB de VRAM (por ejemplo, integradas o GTX 1050/1650 y superiores), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-3-1b-pt-fr-GGUF:Q5_K_M -p "..." -n 32`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: 1,9 s para 120 pulsaciones (0,3 s de CPU) en la prueba del autor con Q6_K; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-fr-GGUF (Q6_K) | 762.560.128 | no disponible | 56.132 | Gemma Terms of Use | Hugging Face (GGUF) | 95,5% sugerencias idénticas en fr frente al completo; 53,1% en en |
| Animateus/gemma-3-1b-pt-GGUF | ~1.000 M (modelo base) | no disponible | 262.144 | Gemma Terms of Use | Hugging Face (GGUF) | Referencia de comparación del autor |
| google/gemma-3-1b-pt | ~1.000 M | 32K (según modelo base) | 262.144 | Gemma Terms of Use | Hugging Face | No disponible en la información proporcionada |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos alternativos de otros autores. No se dispone de comparación con otros modelos de 1B (por ejemplo, Llama, Qwen o Phi) en el material disponible.

## Limitaciones y advertencias

- Es un checkpoint base (pre-trained), no ajustado por instrucciones: no debe usarse con formato de chat ni esperar respuestas a preguntas; hay que alimentarlo con texto plano para continuación.
- El recorte de vocabulario degrada el rendimiento en idiomas distintos del francés: en inglés solo el 22,9% de los tokens coinciden con el modelo completo y la primera palabra correcta baja del 55,3% al 53,9% (Q6_K).
- La cuantización Q5_K_M reduce la calidad de las sugerencias en francés: el porcentaje de sugerencias idénticas cae del 95,5% (Q6_K) al 70,4%, aunque el ahorro de caracteres apenas cambia (1,79 → 1,78).
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo base de 1B parámetros, la generación libre puede producir texto incoherente o inventado; no hay datos de evaluación de factualidad.
- Sesgos conocidos: no disponible; el autor no documenta sesgos del modelo base ni del proceso de recorte.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (sección 3.2); el uso comercial está permitido bajo esas condiciones, pero existen restricciones de uso prohibido que deben revisarse antes de desplegar en producción.
- No es una publicación oficial de Google: "Gemma" es una marca de Google LLC y este repositorio no está afiliado, respaldado ni patrocinado por Google.
- El modelo no incluye información sobre la longitud de contexto efectiva tras el recorte; conviene verificar el comportamiento con prompts largos.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no asumir su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-fr-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
