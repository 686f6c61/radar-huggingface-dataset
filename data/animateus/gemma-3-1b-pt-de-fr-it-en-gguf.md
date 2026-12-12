# Animateus/gemma-3-1b-pt-de-fr-it-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-de-fr-it-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus y optimizada para inferencia en dispositivo mediante llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una derivación del modelo Gemma 3 de 1B parámetros en la que se ha recortado el vocabulario del tokenizador y la matriz de embeddings para conservar únicamente los tokens relevantes en alemán, francés, italiano e inglés americano.

La motivación declarada es el motor de sugerencias de texto en dispositivo de TypeSeer: reducir el tamaño del archivo (de 1,01 GB a 0,82 GB en Q6_K) y el consumo de memoria en tiempo de ejecución, manteniendo una calidad prácticamente idéntica en los cuatro idiomas objetivo. El recorte elimina los tokens que no aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), además de reasignar los identificadores de tokens y remapear los tokens especiales.

El modelo conserva la arquitectura y los pesos del Gemma 3 base de 1B parámetros (826,4 millones de parámetros reales en safetensors), por lo que hereda sus capacidades de generación de texto y su licencia Gemma. Es relevante para quienes necesitan un modelo de lenguaje pequeño, con licencia permisiva para uso comercial bajo condiciones, que quepa en CPU y en GPUs de consumo, y que esté especializado de facto en cuatro idiomas europeos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), checkpoint base sin ajuste de instrucciones |
| Parametros totales | 826.418.944 (dato real en safetensors); el modelo base declara 1B nominales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico archivo publicado |
| Idiomas soportados | Aleman, frances, italiano e ingles americano (vocabulario recortado); otros idiomas funcionan peor |
| Licencia | Gemma Terms of Use (licencia "gemma"), con politica de uso prohibido |
| Formato de pesos | GGUF (un unico archivo `gemma-3-1b-pt-de-fr-it-en.Q6_K.gguf`, 0,82 GB) |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint base `google/gemma-3-1b-pt`, que emplea una arquitectura transformer decoder-only propia de la familia Gemma 3. No se ha realizado ningún entrenamiento adicional ni ajuste fino: los pesos de las capas son idénticos a los del modelo original. El proceso aplicado consistió en convertir a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recortar el vocabulario y la matriz `token_embd`, y cuantizar a Q6_K usando la misma importance matrix que la conversión completa de Animateus.

La innovación técnica principal es el recorte de vocabulario. El tokenizador original de Gemma 3 tiene 262.144 tokens, y aproximadamente un tercio de los parámetros del modelo corresponden a la tabla de embeddings (una fila por token). Este archivo conserva 111.565 tokens: todos los que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma, los necesarios para que el tokenizador construya esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de `token_embd` y las entradas correspondientes del tokenizador (y las fusiones o *merges* cuando existen), reasignando los identificadores de tokens y remapeando los identificadores especiales. El recorte se realizó con scripts propios de TypeSeer.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición exacta del dataset original ni si hubo RLHF o DPO, ya que la model card de esta derivación no los detalla y el modelo es un checkpoint base, no ajustado por instrucciones.

## Capacidades

- Generación de texto por continuación de texto sin formato: al ser un checkpoint base, no está ajustado para seguir instrucciones ni para formato de chat.
- Predicción de tokens y continuación de frases en alemán, francés, italiano e inglés americano, con calidad prácticamente idéntica a la del modelo completo en esos idiomas (según las mediciones del autor).
- Sugerencias de texto en dispositivo: el caso de uso declarado es el motor de autocompletado de TypeSeer, con latencias de 1,1 s para 120 pulsaciones en CPU.
- Soporte limitado de otros idiomas: el texto en idiomas no incluidos en el vocabulario recortado sigue funcionando, pero se tokeniza con tokens más cortos o bytes y el modelo lo predice notablemente peor.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento (etiquetas think) en la información disponible.
- Capacidades multilingües restringidas a los cuatro idiomas del vocabulario recortado, con degradación clara fuera de ellos.

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo: es el caso de uso declarado por el autor; el modelo cabe en 269 MB de pico de memoria en CPU y ofrece latencias de 1,1 s para 120 pulsaciones, adecuado para integrarse en aplicaciones de escritura sin conexión.
- Teclados predictivos y motores de entrada móviles: el tamaño reducido del archivo (0,82 GB) y la cuantización Q6_K permiten empaquetarlo en aplicaciones de Android o iOS que necesiten predicción de siguiente palabra en alemán, francés, italiano o inglés.
- Asistentes de redacción offline para procesadores de texto: al ser un modelo base, se puede usar para continuar texto y ofrecer sugerencias de frase en entornos sin acceso a la nube, preservando la privacidad del usuario.
- Generación de texto en dispositivos de bajos recursos: con 826 millones de parámetros y cuantización Q6_K, puede ejecutarse en CPU y en GPUs de consumo, lo que lo hace apto para prototipos de generación de texto en portátiles y equipos sin GPU dedicada.
- Filtrado y normalización de texto multilingüe en pipelines locales: el modelo puede emplearse para tareas de continuación y reescritura simple en los cuatro idiomas soportados dentro de flujos de procesamiento que no requieran instrucciones complejas.
- Evaluación de técnicas de recorte de vocabulario: sirve como referencia para investigadores que quieran medir el impacto del recorte de embeddings en la calidad de un modelo pequeño, ya que el autor publica métricas comparativas frente al modelo completo.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). En su lugar, proporciona mediciones internas de TypeSeer comparando el modelo recortado con el modelo completo `Animateus/gemma-3-1b-pt-GGUF`. "Mismos tokens" es la proporción de líneas de prueba que se dividen exactamente en los mismos tokens; "caracteres ahorrados" son los caracteres ahorrados por posición en la prueba de continuación de texto (longitud media, temperatura 0).

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| de | sí | 100,0% | 91,3% | 1,82 → 1,82 | 50,4% → 50,5% |
| fr | sí | 100,0% | 97,3% | 1,79 → 1,79 | 47,0% → 46,9% |
| it | sí | 100,0% | 98,8% | 1,72 → 1,72 | 44,2% → 44,2% |
| en | sí | 97,6% | 78,7% | 2,26 → 2,26 | 55,3% → 55,3% |
| pl | no | 0,0% | 15,7% | 1,27 → 0,41 | 35,9% → 13,9% |

Rendimiento medido para 120 pulsaciones: modelo completo 1,4 s (0,6 s de CPU, 335 MB de pico); modelo recortado 1,1 s (0,4 s de CPU, 269 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 0,82 GB; con el contexto y los buffers de llama.cpp, el consumo de memoria en CPU medido es de 269 MB de pico para 120 pulsaciones.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 1-2 GB de memoria libre puede alojarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, GTX 1050, RTX 3050, RTX 4060) e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (probado con `llama-cli` y el flag `-hf`); también es compatible con otros runners que acepten GGUF, como Ollama o servidores basados en llama.cpp, aunque no se documentan explícitamente.
- Latencia y throughput estimados: 1,1 s para 120 pulsaciones en CPU (0,4 s de CPU) según las mediciones del autor; no se publican cifras de tokens por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-de-fr-it-en-GGUF` (este) | 826,4 M reales (1B nominal) | no disponible | de, fr, it, en | Gemma Terms of Use | GGUF Q6_K, 0,82 GB |
| `Animateus/gemma-3-1b-pt-GGUF` (modelo completo del mismo autor) | 1B nominal | no disponible | multilingüe completo | Gemma Terms of Use | GGUF, 1,01 GB |
| `google/gemma-3-1b-pt` (modelo base original) | 1B nominal | no disponible | multilingüe completo | Gemma Terms of Use | safetensors en Hugging Face |
| Modelos alternativos de ~1B (por ejemplo, Qwen, Llama pequeños) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada; solo se pueden contrastar las tres variantes de la familia Gemma 3 de 1B citadas en la model card.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar que siga instrucciones; hay que alimentarlo con texto sin formato para que lo continúe.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas no incluidos: en polaco, la proporción de líneas con los mismos tokens cae al 0,0%, la misma sugerencia al 15,7% y la primera palabra correcta del 35,9% al 13,9%.
- Incluso en inglés, el idioma con más solapamiento, la misma sugerencia baja al 78,7% y los mismos tokens al 97,6%, por lo que hay una pérdida medible frente al modelo completo.
- Riesgo de alucinación inherente a un modelo de 1B parámetros; no se documentan evaluaciones de fidelidad factual.
- Sesgos conocidos: no se documentan en la información disponible, pero al derivar de un modelo entrenado con texto web (FineWeb y FineWeb-2) es probable que herede sesgos de esos corpus.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial está permitido bajo esas condiciones, pero requiere revisar la Sección 3.2 y la política de uso prohibido.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de despliegues con ventanas largas.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que no hay validación comunitaria ni informes independientes de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-de-fr-it-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Conversión completa del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
