# jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI4-Looped-GGUF

## Resumen

El modelo `qwen3.8-27b-Swift1.5-Uncensored-ATX-AI4-Looped-GGUF` es una distribucion cuantizada en formato GGUF de un modelo de lenguaje de 27.385.836.032 parametros (~27,4 mil millones) publicado por el usuario jakeatx en Hugging Face. Se construye como un merge sobre dos bases: el archivo `jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI4` (mismos pesos base y misma cabeza de borrador MTP) y el adaptador de bucle `sliderforthewin/Looped-Qwen3.8-27B` v3.1 (checkpoint `ckpt_200`, licencia MIT, diseño de Jason Titus). El resultado es un transformer con capas centrales recurrentes: las capas 24 a 39 se ejecutan varias veces por token, lo que incrementa el computo sin aumentar el numero de parametros.

La propuesta tecnica central es el "looping" o profundidad recurrente: con la variable de entorno `LLAMA_LOOP_PASSES` a 3 (valor por defecto del archivo), el modelo realiza 96 visitas de capa por token en lugar de las 64 de un modelo convencional de 64 capas. El adaptador de bucle anade 518 tensores (133,8 MiB en F16) sobre los pesos originales. El autor lo describe explicitamente como "una capacidad, no una mejora": el bucle cuesta velocidad de decodificacion (aproximadamente un 40% a tres pasadas) y no se ha medido una ganancia de calidad.

Es relevante ahora por dos motivos. Primero, porque requiere una bifurcacion no oficial de llama.cpp, llamada llamAmpere v0.8 o superior, que entiende las claves de bucle del archivo; llama.cpp estandar no puede cargarlo. Segundo, porque ejemplifica una linea de investigacion activa (recurrent depth / looped transformers) aplicada a un modelo de 27B que cabe en una sola GPU de 24 GB, con contexto medido de 131.072 tokens y decodificacion especulativa mediante cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas centrales recurrentes (looped transformer, recurrent depth); capas 24 a 39 repetidas N veces por token, con 12 capas coda LoRA (40 a 51) |
| Parametros totales | 27.385.836.032 (~27,4 mil millones) |
| Parametros activos | No aplica (no es MoE); el bucle reutiliza los mismos pesos |
| Longitud de contexto | 131.072 tokens medidos con tres pasadas; el preset `24dense` admite hasta 262.144 pero no se probo con el bucle activo |
| Tipos de cuantizacion | GGUF cuantizado (un unico archivo de 13,56 GiB); cache KV de 4 bits SJ-KVaRN; adaptador de bucle en F16 |
| Idiomas soportados | No disponible |
| Licencia | swift-open-license-1.0 (etiquetada como `other`); el adaptador de bucle procede de un checkpoint MIT |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

La arquitectura parte de un transformer denso de 27B con 64 capas (se infiere de la descripcion: capas centrales 24 a 39 y capas coda 40 a 51). Sobre esa base se aplica un adaptador de bucle de 518 tensores en F16 (133,8 MiB) que hace que el bloque de capas 24 a 39 se ejecute de forma recurrente. Con `LLAMA_LOOP_PASSES=1` el modelo se comporta exactamente como el archivo base AI4: los tensores de bucle no se cargan y la salida es byte a byte identica. Con 2 pasadas se realizan 80 visitas de capa por token y con 3 pasadas, 96. El archivo incorpora ademas una cabeza de borrador MTP (multi-token prediction) que, segun el autor, sigue funcionando con el bucle activo porque lee el estado del modelo con bucle.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en las bases originales. El adaptador de bucle fue entrenado por Jason Titus sobre el Qwen3.8-27B estandar, no sobre la variante Swift 1.5 Uncensored, por lo que el autor advierte que la transferencia de resultados no esta verificada. La innovacion tecnica destacable es la combinacion de profundidad recurrente con decodificacion especulativa (MTP) y cache KV cuantizada en 4 bits, todo empaquetado en un unico GGUF de 13,56 GiB que cabe en una GPU de 24 GB.

## Capacidades

- Generacion de texto conversacional y multi-turno, con plantilla de chat integrada.
- Razonamiento y resolucion de problemas: el autor reporta pruebas en AIME 2025 (30 problemas) y LiveCodeBench (20 tareas) sobre el archivo hermano de 12 GB con el mismo adaptador.
- Generacion de codigo: las pruebas de velocidad se realizaron sobre una conversacion de programacion, lo que sugiere uso previsto en ese dominio.
- Decodificacion especulativa mediante cabeza MTP, con aceptacion de borrador entre 0,61 y 0,76 en todas las celdas medidas.
- Modo "uncensored": el nombre indica un ajuste orientado a reducir rechazos, sin documentacion tecnica adicional disponible.
- Capacidad de bucle configurable en tiempo de ejecucion (1, 2 o 3 pasadas) mediante variable de entorno, sin recargar el modelo.
- Servidor compatible con la API de OpenAI a traves de `llama-server`.
- No se documentan capacidades de vision, audio, tool calling explicito ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Experimentacion con profundidad recurrente: el modelo permite comparar directamente la salida con 1, 2 y 3 pasadas sobre el mismo archivo, lo que lo hace util para investigacion sobre looped transformers sin necesidad de entrenar desde cero.
- Inferencia local en una sola GPU de 24 GB: con el preset `24dense` y contexto de 131.072 tokens, encaja en una RTX 3090 o 3090 Ti, lo que habilita despliegues de escritorio o estacion de trabajo sin cluster.
- Generacion de codigo en local: el autor midio velocidad de decodificacion sobre conversaciones de programacion (79,6 tok/s a 3 pasadas con prompt de 3K), adecuado para asistentes de codigo autoalojados donde la privacidad del codigo es requisito.
- Analisis de documentos largos: la ventana de 131.072 tokens medida permite procesar contratos, informes o bases de codigo extensas en una sola pasada, a costa de una velocidad de decodificacion de aproximadamente 71,6 tok/s con prompt de 100K.
- Prototipado de aplicaciones conversacionales sin censura: para entornos de investigacion donde se necesita estudiar el comportamiento del modelo ante prompts sensibles sin filtros de rechazo, con la advertencia de que la licencia y el origen del ajuste deben revisarse antes de uso comercial.
- Benchmarking de infraestructura: la coincidencia byte a byte a una pasada con el archivo AI4 permite usar este GGUF como referencia para validar builds de llamAmpere y medir el impacto de optimizaciones de cache KV o de la cabeza MTP.
- Servicio de API local compatible con OpenAI: mediante `llama-server` en `http://127.0.0.1:8080`, se puede integrar en pipelines existentes que ya consuman la API de OpenAI sin cambios de cliente.

## Benchmarks y rendimiento

El autor no publica benchmarks de calidad sobre este archivo de 24 GB. Los datos disponibles son de divergencia respecto al modelo base y de velocidad.

| Metrica | 1 pasada | 2 pasadas | 3 pasadas |
|---|---:|---:|---:|
| KLD media vs AI4 stock | 0,000000 | 0,0089 | 0,0089 |
| Mismo token top-1 | 100% | 95,6% | 95,8% |
| Decodificacion, prompt 3K (tok/s) | 119,0 | no medido | 79,6 |
| Decodificacion, prompt 100K (tok/s) | 118,8 | no medido | 71,6 |
| Ratio 3 pasadas vs 1 (prompt 3K) | — | — | 0,67x |
| Ratio 3 pasadas vs 1 (prompt 100K) | — | — | 0,60x |

Medido en una RTX 3090 limitada a 300 W, preset `24dense -c 131072`, temperatura 1, top-k 20, top-p 0,95, respuestas de 5.120 tokens, 2 semillas por celda. A una pasada, el modelo es identico al archivo AI4: 120,9 tok/s de media en RTX 3090 Ti a 350 W con prompt de 100K (3 semillas), frente a 120,9 del AI4. En calidad, sobre el archivo hermano de 12 GB con el mismo adaptador a dos pasadas: 40 de 50 en AIME 2025 + LiveCodeBench frente a 39 de 50 a una pasada, sin ganancia medible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa 13,56 GiB; con cache KV de 4 bits y contexto de 131.072 tokens cabe en 24 GB. El preset `24dense` esta pensado para ese limite.
- GPU recomendadas: RTX 3090 o RTX 3090 Ti (las unicas validadas por el autor, a 300-350 W). Cualquier GPU con 24 GB o mas deberia poder cargarlo, aunque no se ha verificado.
- Cabe en GPU de consumo: si, en la gama de 24 GB (RTX 3090, 3090 Ti, 4090). No se documenta su comportamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente llamAmpere v0.8 o superior (bifurcacion de llama.cpp del autor). llama.cpp estandar y releases anteriores no reconocen las claves de bucle del archivo. No hay soporte documentado para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 119 tok/s a 1 pasada y 79,6 tok/s a 3 pasadas con prompt de 3K; 118,8 y 71,6 tok/s respectivamente con prompt de 100K. La aceptacion de borrador MTP se mantiene entre 0,61 y 0,76 en todas las configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| qwen3.8-27b-Swift1.5-Uncensored-ATX-AI4-Looped (este) | 27,4B | 131.072 medidos | Transformer con bucle recurrente | swift-open-license-1.0 | GGUF, solo llamAmpere v0.8+ |
| jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI4 | 27,4B | 262.144 (preset 24dense) | Transformer denso con MTP | swift-open-license-1.0 | GGUF, llama.cpp / llamAmpere |
| sliderforthewin/Looped-Qwen3.8-27B (v3.1, ckpt_200) | 27B | no disponible | Adaptador de bucle sobre Qwen3.8-27B | MIT | Adaptador, requiere base Qwen3.8-27B |

La comparativa se limita a los modelos citados en la informacion disponible. No se dispone de datos de benchmarks de calidad comparables entre estas variantes, solo de divergencia KL y velocidad respecto al archivo AI4.

## Limitaciones y advertencias

- Dependencia de software no estandar: requiere llamAmpere v0.8 o superior, una bifurcacion de llama.cpp mantenida por el autor. No funciona con llama.cpp estandar ni con releases anteriores, lo que limita su portabilidad y soporte a largo plazo.
- Sin ganancia de calidad demostrada: el propio autor califica el bucle como "una capacidad, no una mejora". En el archivo hermano de 12 GB, dos pasadas dieron 40/50 frente a 39/50 a una pasada, sin diferencia medible.
- Coste de velocidad: a tres pasadas la decodificacion cae al 60-67% de la velocidad a una pasada, con impacto creciente en prompts largos.
- Transferencia no verificada del adaptador: el adaptador de bucle se entreno sobre Qwen3.8-27B estandar, no sobre la variante Swift 1.5 Uncensored, por lo que el comportamiento del bucle en esta base no esta validado.
- Contexto con bucle no probado por encima de 131.072 tokens: cada pasada adicional anade el equivalente a 4 capas de atencion completa de cache KV, por lo que el maximo de 262.144 del preset no se ha validado con el bucle activo.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad factual ni de tasas de alucinacion.
- Sesgos: no se publica informacion sobre sesgos conocidos, composicion del dataset ni procesos de alineacion de las bases originales.
- Ajuste "uncensored": el nombre indica reduccion de rechazos, sin documentacion tecnica sobre que comportamientos se han desbloqueado ni con que datos.
- Licencia: swift-open-license-1.0 esta etiquetada como `other`; no se detallan en la informacion disponible las condiciones exactas para uso comercial. El adaptador de bucle es MIT, pero la licencia del merge prevalece.
- Idiomas: no disponibles; no se puede confirmar el soporte multilingue.
- Madurez: 454 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia (2026-12-03), lo que indica un artefacto muy reciente y sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI4-Looped-GGUF
- Modelo base AI4: https://huggingface.co/jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI4
- Adaptador de bucle (sliderforthewin): https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Repositorio del adaptador (loopedqwen): https://github.com/jasontitus/loopedqwen
- Release de llamAmpere v0.8: https://github.com/JakeATX/llamAmpere/releases/tag/v0.8
