# Animateus/gemma-3-1b-pt-es-pt-en-GGUF

## Resumen

`gemma-3-1b-pt-es-pt-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus y optimizada para la generación de sugerencias de texto en dispositivo (on-device) dentro del producto TypeSeer. No es una versión oficial de Google: se trata de un derivado cuantizado y con el vocabulario recortado que conserva únicamente los tokens relevantes para español, portugués e inglés americano.

El cambio principal respecto al modelo original es la reducción del vocabulario de 262.144 tokens a 103.120, eliminando las filas correspondientes de la matriz de embeddings (`token_embd`) y los tokens asociados del tokenizador, con renumeración de identificadores. El resultado son dos ficheros GGUF (Q6_K de 0,81 GB y Q5_K_M de 0,65 GB) que reducen el peso del repositorio y la huella en memoria frente a la conversión completa.

Es relevante para desarrolladores que necesiten un modelo de continuación de texto muy ligero, ejecutable en CPU o GPU de gama baja, con buen comportamiento en español y portugués, y con licencia Gemma que permite uso comercial bajo condiciones. El modelo tiene 816.690.304 parámetros y es un checkpoint base, no ajustado por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), checkpoint base |
| Parametros totales | 816.690.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted, imatrix) y Q5_K_M (importance-weighted, imatrix) |
| Idiomas soportados | Español, portugués e inglés americano (vocabulario recortado para estos idiomas); otros idiomas funcionan peor |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de 1.000 millones de parámetros aproximados (816.690.304 parámetros reales en los pesos) publicado por Google como checkpoint base preentrenado, sin ajuste por instrucciones. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta ficha es el recorte del vocabulario. Partiendo del checkpoint en bf16, se convirtió a GGUF con `convert_hf_to_gguf.py` (build b11115) y se eliminaron las filas de `token_embd` y las entradas del tokenizador que no aparecían al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), conservando además todos los tokens de control, byte y ASCII imprimible. Los identificadores de token se renumeraron y los identificadores especiales se remapearon. El resto de capas y pesos permanece sin cambios. Posteriormente se cuantizó a Q6_K y Q5_K_M con la misma matriz de importancia (imatrix) usada en `Animateus/gemma-3-1b-pt-GGUF`.

## Capacidades

- Generación de texto y continuación de texto en modo base (no es un modelo de chat ni de instrucciones).
- Buen comportamiento en español, portugués e inglés americano gracias al vocabulario recortado para esos idiomas.
- Sugerencia de texto y autocompletado en dispositivo, con latencia baja en CPU.
- Funcionamiento con tokens de otros idiomas mediante subtokens o bytes, aunque con calidad notablemente inferior.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información proporcionada.
- Capacidades multilingües limitadas a los tres idiomas objetivo; el resto degrada de forma marcada.

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo: el modelo está diseñado para TypeSeer y consume 263 MB de pico en CPU con el fichero Q6_K, lo que permite integrarlo en aplicaciones de escritorio o móviles sin GPU.
- Teclados predictivos y correctores en español y portugués: el vocabulario recortado mantiene el 100 % de tokens idénticos en esos idiomas y ahorra caracteres por posición comparable al modelo completo.
- Generación de borradores cortos en aplicaciones de notas: al ser un modelo base, se le pasa texto sin formato de chat y continúa la frase, adecuado para completar párrafos breves.
- Prototipado rápido de pipelines de texto en local: los ficheros GGUF de 0,65 GB y 0,81 GB se cargan con `llama-cli` o `llama.cpp` en equipos sin GPU dedicada.
- Filtrado y clasificación de texto ligero en servidores de recursos limitados: la huella de memoria reducida permite ejecutar varias instancias en paralelo en CPU.
- Evaluación comparativa de cuantizaciones: el repositorio incluye mediciones de Q6_K y Q5_K_M frente al modelo completo, útil para decidir el equilibrio entre tamaño y calidad.
- Aplicaciones de accesibilidad con entrada predictiva: la latencia medida (1,4 s para 120 pulsaciones en Q6_K, 0,4 s de CPU) es compatible con sugerencias en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica mediciones propias de continuación de texto en TypeSeer:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| es | sí | 100,0 % | 96,0 % | 1,75 → 1,76 | 45,5 % → 45,3 % |
| pt | sí | 100,0 % | 96,4 % | 1,47 → 1,47 | 37,5 % → 37,5 % |
| en | sí | 97,6 % | 76,8 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl | no | 0,0 % | 11,5 % | 1,27 → 0,22 | 35,9 % → 8,5 % |

Mediciones de Q5_K_M frente al modelo completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| es | sí | 100,0 % | 67,8 % | 1,75 → 1,76 | 45,5 % → 44,5 % |
| pt | sí | 100,0 % | 68,9 % | 1,47 → 1,51 | 37,5 % → 38,5 % |
| en | sí | 97,6 % | 59,6 % | 2,26 → 2,26 | 55,3 % → 54,8 % |
| pl | no | 0,0 % | 11,3 % | 1,27 → 0,23 | 35,9 % → 9,5 % |

Rendimiento en 120 pulsaciones: modelo completo 1,9 s, 0,6 s de CPU, 336 MB de pico; recortado 1,4 s, 0,4 s de CPU, 263 MB de pico.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el pico medido es de 263 MB con Q6_K. En GPU, el peso del fichero (0,65 GB Q5_K_M, 0,81 GB Q6_K) más la caché KV determina el consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se especifican modelos concretos en la información.
- Cabe en GPU de consumo: sí, en tarjetas de gama baja y en iGPU; también funciona en CPU.
- Opciones de despliegue: llama.cpp (probado, build b11115), `llama-cli` con `-hf Animateus/gemma-3-1b-pt-es-pt-en-GGUF:Q5_K_M`; otros runners compatibles con GGUF (Ollama, servidores GGUF) no están verificados en la información.
- Latencia y throughput: 1,4 s para 120 pulsaciones con Q6_K en CPU (0,4 s de CPU), 263 MB de pico; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-es-pt-en-GGUF` (este) | 816,7 M | no disponible | 96,0 % misma sugerencia en español (Q6_K) | Gemma Terms of Use | GGUF Q6_K y Q5_K_M |
| `Animateus/gemma-3-1b-pt-GGUF` (completo) | 816,7 M (vocabulario completo) | no disponible | Referencia: 1,75 caracteres ahorrados en español | Gemma Terms of Use | GGUF, 1,01 GB en Q6_K |
| `google/gemma-3-1b-pt` (original) | 816,7 M | no disponible | Checkpoint base de referencia | Gemma Terms of Use | safetensors en Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de benchmarks frente a otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base: no está ajustado por instrucciones ni por chat; debe usarse con texto sin formato para continuación.
- El recorte del vocabulario degrada gravemente el rendimiento en idiomas distintos del español, portugués e inglés americano (en polaco, la primera palabra correcta cae del 35,9 % al 8,5 %).
- Riesgo de alucinación propio de un modelo base de 1.000 millones de parámetros; no se han publicado evaluaciones de seguridad o sesgo.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy; es obligatorio revisar `LICENSE` y `PROHIBITED_USE_POLICY.md`.
- No es una publicación oficial de Google; "Gemma" es marca de Google LLC y el repositorio no está afiliado ni respaldado por Google.
- La longitud de contexto no se documenta en la información disponible.
- La cuantización Q5_K_M reduce la coincidencia de sugerencias respecto a Q6_K (67,8 % frente a 96,0 % en español), aunque mantiene los caracteres ahorrados.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-es-pt-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Conversión completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
