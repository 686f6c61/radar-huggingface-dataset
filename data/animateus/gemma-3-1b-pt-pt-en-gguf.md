# Animateus/gemma-3-1b-pt-pt-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-pt-en-GGUF` es una cuantización GGUF derivada del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus para su uso en llama.cpp. No es una versión oficial de Google: se trata de un modelo base (sin ajuste por instrucciones) al que se le ha recortado el vocabulario de 262.144 tokens a 95.905, conservando únicamente los tokens relevantes para portugués e inglés americano, además de los tokens de control, byte y ASCII imprimible.

El recorte reduce el tamaño del archivo de pesos de aproximadamente 1,01 GB a 0,80 GB en Q6_K (y 0,64 GB en Q5_K_M), ya que alrededor de un tercio de los parámetros del modelo original corresponden a la tabla de embeddings. El modelo se distribuye en dos cuantizaciones con matriz de importancia (imatrix) y está pensado para la generación de sugerencias de texto en dispositivo que utiliza TypeSeer.

Su relevancia radica en mostrar una técnica práctica de reducción de vocabulario para modelos pequeños en entornos con recursos limitados, con mediciones explícitas del impacto en calidad por idioma: excelente en portugués e inglés, pero degradación severa en idiomas no contemplados (por ejemplo, polaco).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, checkpoint base) |
| Parametros totales | 808.378.624 (metadatos del Hub); el original tiene aproximadamente 1.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importancia ponderada) y Q5_K_M (importancia ponderada) |
| Idiomas soportados | Portugues e ingles americano (vocabulario recortado); otros idiomas funcionan con degradacion notable |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de aproximadamente 1.000 millones de parámetros publicado por Google como checkpoint base, sin ajuste por instrucciones (no instruction-tuned). El proceso aplicado por Animateus parte de la conversión a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), seguida de un recorte del vocabulario y una cuantización posterior a Q6_K y Q5_K_M con la misma matriz de importancia que `Animateus/gemma-3-1b-pt-GGUF`.

El recorte del vocabulario conserva 95.905 de los 262.144 tokens originales: todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos tokens en el tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y las entradas coincidentes del tokenizador (incluidas las merges cuando existen), renumerando los IDs de token y remapeando los IDs de tokens especiales. El resto de la arquitectura y los pesos no se modifican.

## Capacidades

- Generación de texto por continuación de texto sin formato (modelo base, no instruccional).
- Capacidad multilingüe limitada al vocabulario recortado: portugués e inglés americano con rendimiento prácticamente intacto; otros idiomas se representan con tokens más cortos o bytes y se predicen notablemente peor.
- No dispone de modo chat ni de formato de instrucciones: debe usarse con prompts de texto en bruto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Adecuado para tareas de continuación de texto y autocompletado en dispositivo (caso de uso declarado: sugerencias de texto de TypeSeer).

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo: el modelo está diseñado para generar continuaciones cortas en portugués e inglés con baja latencia; las mediciones del autor indican 120 pulsaciones en 1,1 s con 0,3 s de CPU y 257 MB de pico en la versión recortada Q6_K.
- Teclados predictivos y asistentes de escritura para aplicaciones móviles o de escritorio en portugués e inglés: el tamaño reducido (0,64-0,80 GB) y el uso moderado de memoria lo hacen viable en equipos sin GPU dedicada.
- Prototipado de modelos de lenguaje en local con llama.cpp: sirve para experimentar con generación de texto y evaluar el efecto del recorte de vocabulario antes de adoptar el modelo completo.
- Investigación sobre compresión de vocabulario: permite reproducir y comparar el impacto de eliminar tokens poco frecuentes en un modelo pequeño, con métricas publicadas por idioma.
- Generación de texto en entornos con restricciones de almacenamiento: la reducción de 1,01 GB a 0,80 GB (Q6_K) o 0,64 GB (Q5_K_M) facilita el despliegue en dispositivos con cuota de disco limitada.
- Evaluación comparativa de cuantizaciones: los dos archivos permiten medir el compromiso entre tamaño (Q5_K_M es un 20 % menor) y calidad en las tareas de continuación de texto.

## Benchmarks y rendimiento

El autor publica mediciones propias comparando la versión recortada con el modelo completo `Animateus/gemma-3-1b-pt-GGUF`. "Same tokens" es la proporción de líneas de prueba que se dividen exactamente en los mismos tokens; "Chars saved" son caracteres ahorrados por posición en la prueba de continuación de texto (longitud media, temperatura 0).

Q6_K:

| Idioma | Recortado para el | Same tokens | Same suggestion | Chars saved, full → trimmed | First word right, full → trimmed |
| --- | --- | --- | --- | --- | --- |
| pt | sí | 100,0 % | 95,2 % | 1,47 → 1,49 | 37,5 % → 38,0 % |
| en | sí | 97,6 % | 76,3 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl | no | 0,0 % | 11,5 % | 1,27 → 0,21 | 35,9 % → 8,6 % |

Q5_K_M:

| Idioma | Recortado para el | Same tokens | Same suggestion | Chars saved, full → trimmed | First word right, full → trimmed |
| --- | --- | --- | --- | --- | --- |
| pt | sí | 100,0 % | 67,9 % | 1,47 → 1,53 | 37,5 % → 39,1 % |
| en | sí | 97,6 % | 59,1 % | 2,26 → 2,26 | 55,3 % → 54,8 % |
| pl | no | 0,0 % | 11,3 % | 1,27 → 0,22 | 35,9 % → 8,9 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB para Q6_K y 0,64 GB para Q5_K_M, más la sobrecarga de contexto y del runtime de llama.cpp.
- GPU recomendadas: no disponibles; el modelo está orientado a ejecución en CPU (el autor reporta 0,3 s de CPU y 257 MB de pico para 120 pulsaciones con Q6_K).
- Cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) y también en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp (incluido `llama-cli -hf`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: para 120 pulsaciones, la versión recortada Q6_K tarda 1,1 s (0,3 s de CPU, 257 MB de pico) frente a 1,5 s (0,6 s de CPU, 335 MB de pico) del modelo completo. No se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-pt-en-GGUF (Q6_K) | 808 M (vocabulario recortado) | No disponible | Bueno en pt/en; degradado en otros idiomas | Gemma Terms of Use | Hugging Face |
| Animateus/gemma-3-1b-pt-GGUF | Aproximadamente 1.000 M | No disponible | Referencia completa; superior en idiomas no recortados | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-pt | Aproximadamente 1.000 M | No disponible | Checkpoint base oficial | Gemma Terms of Use | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no debe usarse con prompts de chat ni formatos de instrucciones; solo continuación de texto.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del portugués y el inglés americano (en polaco, "Same tokens" cae al 0,0 % y "First word right" del 35,9 % al 8,6 %).
- Riesgo de alucinación propio de un modelo de 1.000 millones de parámetros sin ajuste; no apto para tareas que requieran fiabilidad factual alta.
- La licencia Gemma Terms of Use incluye restricciones de uso (sección 3.2 y Gemma Prohibited Use Policy) que deben revisarse antes de un uso comercial.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni respaldado por Google.
- No se documentan sesgos específicos, longitud de contexto ni soporte de idiomas más allá de los evaluados.
- Las métricas de calidad publicadas son del autor y se limitan a una prueba de continuación de texto; no sustituyen a una evaluación exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-pt-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión completa en GGUF: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Términos en gemma.ai: https://gemma.ai/resources/terms
