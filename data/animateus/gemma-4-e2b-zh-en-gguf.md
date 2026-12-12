# Animateus/gemma-4-E2B-zh-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-zh-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus y orientada a inferencia en dispositivo con llama.cpp. Su particularidad no es la cuantizacion en si (Q6_K con matriz de importancia), sino la poda del vocabulario: el modelo original dispone de 262.144 tokens y aproximadamente la mitad de sus parametros son tablas de embedding con una fila por token, de modo que este repositorio conserva solo 97.019 entradas correspondientes a chino y a ingles estadounidense.

El resultado es un fichero de 2,41 GB frente a los 3,85 GB de la variante GGUF sin podar del mismo autor. La poda elimina filas de `token_embd` y `per_layer_token_embd`, renumera los identificadores de token y remapea los tokens especiales, manteniendo intactas las capas y el resto de pesos. El modelo se distribuye bajo licencia Apache 2.0, con las restricciones de uso adicionales que Google impone a la familia Gemma.

El destino declarado es TypeSeer, un sistema de sugerencias de texto en dispositivo, y el checkpoint es base (no ajustado por instrucciones), por lo que se usa para continuacion de texto en bruto y no con formato de chat. Con 2.914.298.147 parametros totales, esta pensado para ejecucion en CPU y equipos de consumo, no para servidores de alta capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), checkpoint base; sin encoders de audio ni vision en este fichero |
| Parametros totales | 2.914.298.147 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (unico fichero publicado) |
| Idiomas soportados | Chino e ingles estadounidense (vocabulario podado); otros idiomas funcionan de forma degradada mediante tokens mas cortos o bytes |
| Licencia | Apache 2.0, con Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto de Gemma de Google |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 97.019 tokens (frente a 262.144 del modelo original) |
| Tamano del fichero | 2,41 GB (Q6_K) |
| SHA-256 | `aaa46b6ca00b75f97ca49e93ffb0da5897bcd0a4a78124951ec02e5692c13589` |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 con 2.914.298.147 parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; se trata, en cualquier caso, de un checkpoint base sin ajuste por instrucciones. Tampoco se especifica la longitud de contexto nativa ni innovaciones de atencion concretas.

El trabajo de este repositorio es exclusivamente de conversion y poda. Los pesos se convirtieron a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), se podo el vocabulario y se cuantizaron a Q6_K usando la misma matriz de importancia que `Animateus/gemma-4-E2B-GGUF`. La poda conserva todo token que aparece al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para las fusiones del tokenizador, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminan las filas restantes de las tablas de embedding y las entradas y fusiones correspondientes del tokenizador, con renumeracion de identificadores y remapeo de tokens especiales. Las capas y el resto de pesos quedan sin cambios.

## Capacidades

- Generacion y continuacion de texto en chino e ingles estadounidense, con calidad practicamente identica al modelo completo en esos dos idiomas.
- Prediccion de siguiente token optimizada para autocompletado y sugerencias de escritura en dispositivo (caso de uso declarado: TypeSeer).
- Ejecucion en CPU mediante llama.cpp, con huella de memoria reducida respecto al modelo sin podar.
- Capacidad residual multilingue: el texto en otros idiomas se procesa troceandolo en tokens mas cortos o bytes, con degradacion notable de calidad.
- No incluye tool calling, function calling, modo de razonamiento ni capacidades de agente; es un checkpoint base sin ajuste instructivo.
- No incluye vision ni audio: los encoders correspondientes fueron excluidos del fichero GGUF.
- No se documentan capacidades de codigo o matematicas mas alla de las genericas del modelo base.

## Casos de uso

- Autocompletado de texto en dispositivo: el modelo esta disenado para continuar texto en bruto con latencia baja; en la prueba de 120 pulsaciones de TypeSeer tarda 2,0 s con 0,5 s de CPU y 255 MB de pico de memoria, lo que permite integrarlo en aplicaciones de escritorio o moviles sin GPU.
- Sugerencias de escritura en chino e ingles en editores y teclados: la poda conserva el 100,0% de tokens identicos en chino y el 97,6% en ingles respecto al modelo completo, con una tasa de sugerencia identica del 89,9% y 71,8% respectivamente.
- Prototipado rapido de funciones de continuacion de texto en local: al ser un GGUF de 2,41 GB, se puede cargar con `llama-cli` en un portatil para validar ideas antes de invertir en modelos mayores.
- Generacion de texto en entornos con memoria limitada: el pico de 255 MB durante la prueba de TypeSeer lo hace apto para dispositivos con recursos restringidos donde el modelo completo de 3,85 GB no cabria.
- Experimentacion educativa sobre poda de vocabulario y cuantizacion: el repositorio documenta de forma reproducible el proceso de recorte, re numeracion y remapeo de tokens especiales, util para estudiar el impacto del vocabulario en modelos multilingues.
- Filtrado y clasificacion de texto bilingue chino-ingles en pipelines locales: la continuacion de texto en bruto permite puntuar o completar fragmentos sin depender de servicios en la nube.
- Base para ajuste fino ligero en chino o ingles: al ser un checkpoint base con licencia Apache 2.0, puede servir de punto de partida para tareas especificas en esos dos idiomas, asumiendo la perdida de vocabulario en otras lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones propias de la prueba de continuacion de texto de TypeSeer comparando el modelo completo con el podado:

| Idioma | Podado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → podado | Primera palabra correcta, completo → podado |
|---|---|---|---|---|---|
| zh | si | 100,0% | 89,9% | 0,27 → 0,26 | 27,0% → 26,0% |
| en | si | 97,6% | 71,8% | 2,36 → 2,38 | 56,0% → 55,8% |
| pl | no | 0,0% | 12,3% | 1,75 → 0,36 | 40,4% → 13,2% |

Mediciones de ejecucion con 120 pulsaciones: modelo completo 2,3 s, 0,9 s de CPU y 373 MB de pico; modelo podado 2,0 s, 0,5 s de CPU y 255 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al ser un GGUF Q6_K de 2,41 GB, requiere aproximadamente 2,5-3 GB de memoria para pesos y estado de inferencia; la prueba de TypeSeer registra un pico de 255 MB en su flujo concreto de continuacion corta.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU. Cualquier GPU con al menos 4 GB de memoria puede ejecutarlo mediante el backend de llama.cpp, aunque no es el escenario objetivo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual con 4 GB o mas de VRAM, y en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato, otros runners que acepten GGUF; Ollama y vLLM no estan documentados para este fichero.
- Latencia y throughput: en la prueba de 120 pulsaciones, 2,0 s de tiempo total con 0,5 s de CPU y 255 MB de pico. No se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-zh-en-GGUF | 2.914.298.147 | no disponible | zh, en (vocabulario podado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 2,41 GB | Vocabulario de 97.019 tokens; checkpoint base |
| Animateus/gemma-4-E2B-GGUF | 2.914.298.147 | no disponible | no disponible | Apache 2.0 + restricciones Gemma | GGUF, 3,85 GB | Version sin podar del mismo autor; referencia de calidad completa |
| google/gemma-4-E2B | 2.914.298.147 | no disponible | no disponible | Apache 2.0 + restricciones Gemma | safetensors | Checkpoint original de Google, base de ambos GGUF |

No se dispone de datos de rendimiento de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del vocabulario degrada gravemente el rendimiento fuera de chino e ingles: en polaco la tasa de misma sugerencia cae al 12,3% y la primera palabra correcta del 40,4% al 13,2%.
- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar que siga instrucciones complejas.
- No incluye encoders de vision ni audio, por lo que no puede procesar imagenes ni sonido.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con texto web (FineWeb y FineWeb-2 para la seleccion de vocabulario) es previsible que herede sesgos de esos corpus.
- Riesgo de alucinacion propio de un modelo de lenguaje base sin alineamiento; no se han publicado evaluaciones de fidelidad.
- La licencia Apache 2.0 no anula las restricciones de uso de Google para la familia Gemma (Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto), que siguen aplicando a estos pesos.
- El repositorio no es una publicacion oficial de Google y no esta afiliado ni respaldado por la compania; "Gemma" es una marca de Google LLC.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de descargas o likes implican que no hay validacion comunitaria independiente.
- No se especifica la longitud de contexto soportada, lo que impide planificar cargas de contexto largo con garantias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-zh-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Version GGUF sin podar del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
