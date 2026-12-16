# Animateus/gemma-3-1b-pt-vi-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-vi-GGUF` es una version cuantizada en formato GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, adaptada por el desarrollador Animateus (a traves de TypeSeer) para su uso en sugerencias de texto en dispositivo. El cambio principal respecto al original es un recorte del vocabulario: de los 262.144 tokens del tokenizer original se conservan 32.295, seleccionados para cubrir el vietnamita y el ingles, lo que reduce el tamano del fichero de 1,01 GB a 0,72 GB en cuantizacion Q6_K.

El modelo no es una version oficial de Google y no esta afinado para instrucciones: es un checkpoint base (pre-entrenado) pensado para continuar texto, no para mantener conversaciones con formato de chat. Se distribuye en dos cuantizaciones (Q6_K y Q5_K_M) generadas con matriz de importancia (imatrix) y compatibles con `llama.cpp`.

Su relevancia practica es acotada pero concreta: sirve como ejemplo de optimizacion de vocabulario para despliegue en dispositivos con recursos limitados, y como modelo de continuacion de texto en vietnamita con un pie de memoria muy bajo (234 MB en pico segun las mediciones del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, checkpoint base `google/gemma-3-1b-pt`) |
| Parametros totales | 735.099.904 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K y Q5_K_M (ambas con matriz de importancia) |
| Idiomas soportados | Vietnamita (optimizado) e ingles (degradado por el recorte); otros idiomas funcionan peor |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-1b-pt`, un transformer decoder-only de aproximadamente 735 millones de parametros. No se ha reentrenado: segun la model card, "everything else is unchanged: same layers, same weights". El proceso aplicado fue convertir el checkpoint a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recortar el vocabulario con scripts propios de TypeSeer y cuantizar a Q6_K o Q5_K_M usando la misma matriz de importancia que `Animateus/gemma-3-1b-pt-GGUF`.

El recorte del vocabulario es la innovacion tecnica central. Se conservaron: todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas restantes de `token_embd` y las entradas correspondientes del tokenizer (incluidos merges cuando existen), renumerando los ids de token y remapeando los ids especiales. Dado que aproximadamente un tercio de los parametros del modelo original es la tabla de embeddings, el ahorro es sustancial.

No se dispone de informacion sobre el dataset de pre-entrenamiento original, el numero de tokens vistos, ni si hubo RLHF o DPO (el checkpoint es base, por lo que no se espera ajuste por instrucciones).

## Capacidades

- Generacion y continuacion de texto en vietnamita e ingles.
- Modelo base: no sigue instrucciones ni formatos de chat; se debe alimentar con texto plano para continuar.
- Capacidad multilingue limitada: el autor advierte que otros idiomas siguen funcionando (las palabras ausentes se deletrean con tokens mas cortos o bytes), pero el modelo los predice "noticeably worse".
- No dispone de soporte documentado de tool calling, function calling, modo thinking, vision, audio ni razonamiento multi-paso.
- No hay indicacion de capacidades de agentes.
- Optimizado para el caso de uso de autocompletado/sugerencia de texto en dispositivo (TypeSeer).

## Casos de uso

- Sugerencia de texto en dispositivo para vietnamita: el modelo fue disenado especificamente para esta tarea; con 234 MB de pico de memoria (Q6_K) y 0,3 s de CPU para 120 pulsaciones, es viable en movil o portatil sin GPU dedicada.
- Autocompletado en editores de texto ligeros: al ser un modelo base pequeno, puede integrarse en un editor para continuar lineas o parrafos en vietnamita con latencia baja.
- Prototipado de pipelines de generacion de texto en llama.cpp: sirve como modelo de prueba rapido para validar integraciones con `llama-cli` o `llama-server` antes de pasar a modelos mayores.
- Experimentos academicos sobre recorte de vocabulario: el repositorio documenta el metodo y las mediciones, por lo que es util como referencia reproducible para investigar compresion de embeddings en modelos multilingues.
- Generacion de texto en entornos con restricciones de memoria: con 0,56 GB (Q5_K_M) o 0,72 GB (Q6_K) en disco y pico de RAM bajo, encaja en dispositivos embebidos o contenedores pequenos.
- Base para fine-tuning ligero en vietnamita: al ser un checkpoint base con vocabulario ya adaptado, puede servir de punto de partida para ajuste supervisado en tareas especificas de ese idioma.
- Evaluacion comparativa de cuantizaciones: las tablas del autor permiten comparar Q6_K frente a Q5_K_M en calidad de sugerencia y consumo de recursos para decidir el compromiso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona mediciones propias de su tarea de continuacion de texto (test de TypeSeer, longitud media, temperatura 0):

| Metrica | Q6_K (vi) | Q6_K (en) | Q5_K_M (vi) | Q5_K_M (en) |
|---|---|---|---|---|
| Mismos tokens que el modelo completo | 100,0% | 19,3% | 100,0% | 19,3% |
| Misma sugerencia | 97,5% | 48,7% | 74,4% | 39,6% |
| Caracteres ahorrados (completo → recortado) | 1,87 → 1,87 | 2,26 → 2,14 | 1,87 → 1,85 | 2,26 → 2,06 |
| Primera palabra correcta (completo → recortado) | 59,1% → 58,7% | 55,3% → 52,1% | 59,1% → 58,8% | 55,3% → 51,2% |

Mediciones de recursos para 120 pulsaciones: modelo completo 2,0 s, 0,6 s de CPU, 333 MB de pico; modelo recortado 2,2 s, 0,3 s de CPU, 234 MB de pico.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 0,56 GB para Q5_K_M y 0,72 GB para Q6_K en disco; el autor reporta 234 MB de pico de memoria en su prueba de continuacion.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada, y el modelo esta pensado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `llama.cpp` (el autor muestra `llama-cli -hf Animateus/gemma-3-1b-pt-vi-GGUF:Q5_K_M -p "..." -n 32`), y por extension cualquier runtime compatible con GGUF (Ollama, llama-server, etc.); no se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: 2,2 s para 120 pulsaciones en el entorno de prueba del autor, con 0,3 s de CPU (Q6_K recortado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-vi-GGUF | ~735 M | No disponible | 32.295 tokens | Gemma Terms of Use | GGUF (Q6_K, Q5_K_M) |
| Animateus/gemma-3-1b-pt-GGUF | ~735 M | No disponible | 262.144 tokens | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | ~735 M | No disponible | 262.144 tokens | Gemma Terms of Use | Safetensors (checkpoint original) |

La diferencia clave frente a las dos alternativas es el vocabulario reducido, que baja el tamano del fichero de 1,01 GB a 0,72 GB en Q6_K a costa de degradar el rendimiento en idiomas distintos del vietnamita (en ingles, solo el 19,3% de las lineas se tokenizan igual y la tasa de misma sugerencia cae al 48,7% en Q6_K). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse con formatos de chat ni como asistente conversacional.
- Degradacion multilingue: el recorte de vocabulario penaliza idiomas distintos del vietnamita; en ingles la calidad de sugerencia cae aproximadamente a la mitad.
- Sesgos: no se documentan sesgos especificos, pero al derivar de un checkpoint pre-entrenado de Google sobre datos web, es previsible que herede sesgos de esos datos.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo base; no hay datos especificos.
- Restricciones de licencia: sujeta a Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial esta permitido bajo esas condiciones, pero conviene revisar la seccion 3.2 de los terminos.
- No es una release oficial de Google: "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- Longitud de contexto no documentada en la informacion disponible.
- El autor indica que el recorte se hizo con scripts propios de TypeSeer no publicados en el repositorio; la reproducibilidad del proceso depende de esa documentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-vi-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version GGUF sin recorte: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
