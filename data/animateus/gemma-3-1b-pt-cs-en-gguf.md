# Animateus/gemma-3-1b-pt-cs-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-cs-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus (vinculado al proyecto TypeSeer) para su uso con llama.cpp. No es una version oficial de Google: se trata de una derivacion no afiliada que mantiene inalteradas las capas y los pesos del modelo original, pero reduce drásticamente el vocabulario del tokenizador.

El cambio principal es el recorte del vocabulario: de los 262.144 tokens del modelo original se conservan 92.477, seleccionados a partir de los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) para checo e inglés estadounidense, mas todos los tokens de control, byte y ASCII imprimible. Como aproximadamente un tercio de los parametros del modelo residen en la matriz de embeddings, este recorte reduce el tamano del fichero de 1,01 GB a 0,80 GB en Q6_K.

El modelo esta pensado para sugerencias de texto en dispositivo (autocompletado predictivo de teclado) en checo e ingles, con un rendimiento medido en CPU de 0,4 s y 257 MB de pico de memoria para 120 pulsaciones en la variante recortada. Es relevante como ejemplo de optimizacion agresiva de vocabulario para despliegue en local con presupuesto de memoria muy ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, checkpoint base) |
| Parametros totales | 804.429.568 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | Checo e ingles (vocabulario recortado para estos idiomas); otros idiomas funcionan peor |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer base de aproximadamente 804 millones de parametros publicado por Google. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el checkpoint base recibio RLHF o DPO; el autor del repositorio no proporciona esos datos.

La innovacion tecnica de esta derivacion es el recorte del vocabulario y la reindexacion de tokens: se eliminan las filas correspondientes de `token_embd` y las entradas y merges del tokenizador asociadas, se renumeran los ids y se remapean los ids de tokens especiales. El proceso se realizo con scripts propios de TypeSeer sobre la conversion a bf16 generada con `convert_hf_to_gguf.py` (build b11115) de llama.cpp, y la cuantizacion posterior a Q6_K y Q5_K_M emplea la misma matriz de importancia (imatrix) que `Animateus/gemma-3-1b-pt-GGUF`. Las capas y el resto de pesos no se modifican.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (checkpoint base, no instruction-tuned).
- Continuacion de texto y sugerencias de autocompletado en checo e ingles, con el vocabulario recortado optimizado para ambos idiomas.
- Tokenizacion degradada pero funcional en otros idiomas: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes.
- No dispone de modo chat ni de formato de instrucciones: debe alimentarse con texto plano.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues limitadas: el rendimiento cae de forma notable fuera de checo e ingles (el autor reporta una caida de 35,9% a 17,8% en "first word right" para polaco).

## Casos de uso

- Autocompletado de teclado en dispositivo (el caso de diseno original de TypeSeer): el modelo predice continuaciones de texto con 0,4 s de CPU y 257 MB de pico para 120 pulsaciones, lo que permite integrarlo en teclados moviles o de escritorio sin GPU.
- Sugerencias de escritura en aplicaciones de notas o editores en checo e ingles: al ser un modelo base de 0,80 GB en Q6_K, puede empaquetarse dentro de una aplicacion de escritorio y ejecutarse en CPU.
- Prototipado de pipelines de generacion de texto con llama.cpp: sirve como modelo pequeno de referencia para validar integraciones, prompts y flujos antes de escalar a modelos mayores.
- Generacion de texto en entornos con memoria muy restringida (edge, Raspberry Pi, contenedores ligeros): la variante Q5_K_M ocupa 0,64 GB y reduce el pico de memoria a 257 MB en el test del autor.
- Filtrado o expansion de texto en checo e ingles dentro de herramientas de procesamiento por lotes: el modelo puede continuar frases cortas para tareas de normalizacion o reescritura simple.
- Investigacion sobre compresion de vocabulario: el repositorio documenta el impacto del recorte en la tokenizacion y en la calidad, por lo que es util como referencia para estudiar trade-offs entre tamano de vocabulario y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones propias de la tarea de continuacion de texto de TypeSeer, comparando el modelo recortado con el modelo completo `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| cs | si | 100,0% | 89,7% | 1,01 → 1,01 | 32,9% → 33,2% |
| en | si | 97,6% | 76,3% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 18,9% | 1,27 → 0,51 | 35,9% → 17,8% |

Para Q5_K_M:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| cs | si | 100,0% | 59,1% | 1,01 → 0,98 | 32,9% → 32,1% |
| en | si | 97,6% | 59,1% | 2,26 → 2,26 | 55,3% → 54,8% |
| pl | no | 0,0% | 17,9% | 1,27 → 0,49 | 35,9% → 17,0% |

Medicion de latencia del autor para 120 pulsaciones: modelo completo 2,0 s (0,8 s de CPU, 339 MB de pico); modelo recortado 1,5 s (0,4 s de CPU, 257 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo esta disenado para ejecutarse en CPU y el autor reporta 257 MB de pico de memoria en el test de 120 pulsaciones.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Cabe en GPU de consumo: si, aunque no se especifican modelos concretos; el fichero Q6_K ocupa 0,80 GB y Q5_K_M 0,64 GB, por lo que cabe en cualquier GPU con al menos 1-2 GB de memoria libre.
- Opciones de despliegue: llama.cpp (unica opcion documentada, con `llama-cli`), y por extension cualquier frontend compatible con GGUF (Ollama, etc.) aunque el autor no los menciona.
- Latencia y throughput estimados: 0,4 s de CPU y 257 MB de pico para 120 pulsaciones en el modelo recortado Q6_K, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-cs-en-GGUF` (Q6_K) | 804 M | no disponible | Mediciones propias de TypeSeer (ver seccion de benchmarks) | Gemma Terms of Use | GGUF, 0,80 GB |
| `Animateus/gemma-3-1b-pt-GGUF` | 804 M | no disponible | Referencia completa del autor; mejor rendimiento fuera de checo e ingles | Gemma Terms of Use | GGUF, 1,01 GB |
| `google/gemma-3-1b-pt` | 804 M | no disponible | Checkpoint base original; sin recorte de vocabulario | Gemma Terms of Use | Hugging Face |

El modelo recortado reduce el tamano un 20% frente a la version completa y mantiene el rendimiento en checo e ingles, a costa de una degradacion notable en otros idiomas.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no responde a instrucciones ni a formato chat; debe usarse como continuacion de texto.
- El vocabulario recortado degrada el rendimiento fuera de checo e ingles; en polaco la tasa de primera palabra correcta cae de 35,9% a 17,8%.
- Riesgo de alucinacion y de continuaciones incoherentes propio de un modelo base de 804 M de parametros; no se han publicado evaluaciones de calidad general.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy (seccion 3.2); el uso comercial esta sujeto a esas condiciones.
- El repositorio no es una publicacion oficial de Google; "Gemma" es marca de Google LLC y el autor declara no estar afiliado.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos ni datos de entrenamiento.
- Los resultados de rendimiento provienen de mediciones del propio autor en su tarea especifica de continuacion de texto, no de benchmarks estandarizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-cs-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
