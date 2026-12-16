# Animateus/gemma-3-1b-pt-tr-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-tr-GGUF` es una cuantización GGUF derivada del checkpoint base `google/gemma-3-1b-pt` de Google, preparada por el usuario Animateus para el motor de inferencia llama.cpp. El cambio principal respecto al modelo original es un recorte del vocabulario: de los 262.144 tokens del tokenizador original se conservan 39.601, seleccionados a partir de los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2). El resultado es un modelo de 743.516.416 parámetros con pesos cuantizados en Q6_K y Q5_K_M de 0,73 GB y 0,57 GB respectivamente, frente a 1,01 GB del GGUF sin recortar.

La motivación declarada es el despliegue en dispositivo de sugerencias de texto de TypeSeer, con foco en turco. Al eliminar filas de la matriz de embeddings y las entradas correspondientes del tokenizador, se reduce el tamaño del fichero y el consumo de memoria en CPU, a costa de un empeoramiento medible en idiomas distintos del turco. Es un modelo base, no ajustado por instrucciones, por lo que debe usarse con continuación de texto en bruto y no con formato de chat.

Su relevancia es acotada pero práctica: muestra cómo un recorte de vocabulario guiado por frecuencia puede reducir el peso de un modelo pequeño sin pérdida apreciable en el idioma objetivo, y sirve como referencia para quienes necesitan modelos de menos de 1 GB ejecutables en CPU en aplicaciones de autocompletado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3), checkpoint base; detalles de capas no disponibles en la informacion proporcionada |
| Parametros totales | 743.516.416 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted, 0,73 GB) y Q5_K_M (importance-weighted, 0,57 GB) |
| Idiomas soportados | Turco como idioma objetivo del recorte; otros idiomas funcionan con tokens mas cortos o bytes, con peor prediccion |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 1,3 GB |
| Vocabulario | 39.601 tokens (frente a 262.144 del original) |
| Modelo base | google/gemma-3-1b-pt |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura y los pesos de `google/gemma-3-1b-pt`: no se ha reentrenado nada. El proceso seguido fue convertir el checkpoint a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recortar el vocabulario con scripts propios de TypeSeer y cuantizar a Q6_K y Q5_K_M con la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

El recorte afecta a la matriz `token_embd` y a las entradas y merges del tokenizador, con renumeración de ids de token y remapeo de los ids de tokens especiales. Se conservan todos los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma, los tokens necesarios para construir el resto, y todos los tokens de control, byte y ASCII imprimible. Las capas y el resto de pesos quedan sin cambios.

No se dispone de información sobre el entrenamiento original de Gemma 3 1B (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. Al ser un checkpoint base, no ha pasado por ajuste por instrucciones ni por alineamiento conversacional.

## Capacidades

- Generación de texto por continuación: el modelo es un checkpoint base y debe usarse con texto en bruto, no con plantillas de chat.
- Predicción de continuación de texto orientada a autocompletado, que es el caso de uso declarado por el autor.
- Vocabulario optimizado para turco: el 97,6 % de las líneas de prueba en turco se tokenizan exactamente igual que con el modelo completo.
- Soporte multilingüe degradado: el texto en otros idiomas sigue funcionando, pero las palabras ausentes del vocabulario se representan con tokens más cortos o bytes, con peor predicción (en inglés, solo el 2,4 % de las líneas se tokenizan igual).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Autocompletado en dispositivo: es el uso para el que se creó. El modelo predice la continuación de texto en CPU con un pico de 235 MB de memoria en Q6_K y 0,3 s de CPU para 120 pulsaciones, lo que lo hace viable en aplicaciones de escritorio o móviles sin GPU.
- Sugerencia de texto en turco: el recorte de vocabulario mantiene el 91,7 % de sugerencias idénticas al modelo completo en turco y mejora ligeramente el acierto de la primera palabra (30,3 % a 30,8 %), por lo que es adecuado para teclados predictivos y editores en ese idioma.
- Prototipado de modelos pequeños en llama.cpp: sirve como ejemplo reproducible de recorte de vocabulario y cuantización con importance matrix para ingenieros que quieran reducir el peso de un checkpoint base.
- Aplicaciones con presupuesto de memoria muy ajustado: los 0,57 GB de Q5_K_M permiten cargar el modelo en entornos con menos de 1 GB de RAM disponible, con una pérdida mínima en turco (0,99 frente a 1,00 caracteres ahorrados por posición).
- Generación de texto de bajo coste en CPU: para tareas de continuación sin requisitos de instrucciones, el modelo puede ejecutarse en un portátil sin GPU usando `llama-cli`.
- Evaluación comparativa de vocabularios: el repositorio incluye mediciones de tokens idénticos, sugerencias idénticas y caracteres ahorrados que pueden reutilizarse como metodología para medir el impacto de recortes de vocabulario en otros idiomas.

## Benchmarks y rendimiento

El autor publica mediciones propias de continuación de texto en TypeSeer (longitud media, temperatura 0), comparando con `Animateus/gemma-3-1b-pt-GGUF` completo:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| tr (Q6_K) | sí | 97,6 % | 91,7 % | 1,00 → 1,00 | 30,3 % → 30,8 % |
| en (Q6_K) | no | 2,4 % | 38,2 % | 2,26 → 1,89 | 55,3 % → 48,1 % |
| tr (Q5_K_M) | sí | 97,6 % | 67,0 % | 1,00 → 0,99 | 30,3 % → 29,3 % |
| en (Q5_K_M) | no | 2,4 % | 32,3 % | 2,26 → 1,87 | 55,3 % → 47,7 % |

Mediciones de ejecución para 120 pulsaciones: con el modelo completo, 2,0 s, 0,6 s de CPU y 336 MB de pico; con el recortado en Q6_K, 2,3 s, 0,3 s de CPU y 235 MB de pico.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0,73 GB de pesos en Q6_K y 0,57 GB en Q5_K_M; el autor mide un pico de 235 MB en Q6_K durante la prueba de continuación en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU mediante llama.cpp.
- Cabe en GPU consumer: sí, por tamaño cabría en cualquier GPU con más de 1 GB de VRAM, aunque no es el escenario declarado.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Animateus/gemma-3-1b-pt-tr-GGUF:Q5_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 2,3 s para 120 pulsaciones en Q6_K con 0,3 s de CPU, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-tr-GGUF | 743.516.416 | no disponible | Gemma | GGUF (Q6_K, Q5_K_M) | Vocabulario recortado a 39.601 tokens, foco en turco |
| Animateus/gemma-3-1b-pt-GGUF | 743.516.416 | no disponible | Gemma | GGUF | Mismo modelo base sin recorte de vocabulario; 1,01 GB en Q6_K |
| google/gemma-3-1b-pt | 743.516.416 | no disponible | Gemma | safetensors (bf16) | Checkpoint original de Google, vocabulario de 262.144 tokens |

La comparativa se limita a variantes del mismo checkpoint base, ya que la información proporcionada no incluye otros modelos de la misma categoría.

## Limitaciones y advertencias

- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del turco: en inglés solo el 2,4 % de las líneas se tokenizan igual y el acierto de la primera palabra cae del 55,3 % al 48,1 % en Q6_K.
- Es un modelo base sin ajuste por instrucciones: no debe usarse con formato de chat ni para seguir instrucciones complejas.
- La cuantización Q5_K_M reduce la coincidencia de sugerencias en turco del 91,7 % al 67,0 % respecto al modelo completo, aunque el ahorro de caracteres se mantiene en 0,99 frente a 1,00.
- Riesgo de alucinación inherente a un modelo base de 743 millones de parámetros; no hay datos de evaluación de fidelidad en la información disponible.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy; el uso comercial está sujeto a esas condiciones.
- No es una publicación oficial de Google: el repositorio no está afiliado ni respaldado por Google, y "Gemma" es una marca de Google LLC.
- No se dispone de información sobre sesgos del modelo ni sobre la longitud de contexto soportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-tr-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF sin recorte del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
