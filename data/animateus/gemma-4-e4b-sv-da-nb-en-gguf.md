# Animateus/gemma-4-E4B-sv-da-nb-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-sv-da-nb-en-GGUF` es una distribucion no oficial del checkpoint base `google/gemma-4-E4B` de Google, convertida a formato GGUF (Q6_K con matriz de importancia) para su uso con llama.cpp. El autor, Animateus, ha recortado el vocabulario del modelo de 262.144 tokens a 94.561, conservando unicamente los tokens necesarios para sueco, danes, noruego bokmal e ingles estadounidense, con el objetivo de reducir el tamano del archivo y el consumo de memoria en inferencia local.

El modelo cuenta con 5.287.204.394 parametros totales (segun safetensors) y un repositorio de 4,4 GB. La motivacion declarada es el despliegue en dispositivo (on-device) para el sistema de sugerencias de texto TypeSeer, donde el recorte de vocabulario reduce el archivo de 6,22 GB a 4,38 GB y el pico de memoria de 539 MB a 425 MB en una prueba de 120 pulsaciones de tecla, manteniendo una calidad practicamente identica en los idiomas cubiertos.

Es relevante para desarrolladores que necesiten un modelo de generacion de texto de ~5.000 millones de parametros, ligero y ejecutable en CPU, especializado en continuacion de texto en lenguas nordicas e ingles, sin las dependencias de los encoders de vision y audio del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), segun `google/gemma-4-E4B`; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 5.287.204.394 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (unico archivo publicado) |
| Idiomas soportados | Sueco (sv), danes (da), noruego bokmal (nb) e ingles estadounidense (en); otros idiomas funcionan pero con calidad notablemente inferior |
| Licencia | Apache 2.0, con restricciones adicionales de uso de la familia Gemma (Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto de Google) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint base `google/gemma-4-E4B`, por lo que hereda la arquitectura y los pesos originales de Google. El autor no modifica capas ni pesos: convierte el modelo a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorta el vocabulario y cuantiza a Q6_K usando la misma matriz de importancia que `Animateus/gemma-4-E4B-GGUF`. Los encoders de audio y vision del modelo original no estan incluidos en esta distribucion.

El recorte del vocabulario es la innovacion principal: de los 262.144 tokens originales se conservan 94.561. Se mantienen todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens que el tokenizador necesita para construirlos, y todos los tokens de control, de byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y `per_layer_token_embd`, junto con las entradas correspondientes del tokenizador; los identificadores de token se renumeran y los de tokens especiales se remapean. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF o DPO, ya que se trata de un checkpoint base no ajustado por instrucciones.

## Capacidades

- Generacion y continuacion de texto en modo base: el modelo no esta ajustado por instrucciones, por lo que debe alimentarse con texto en bruto para continuar, no con prompts de chat.
- Especializacion en sueco, danes, noruego bokmal e ingles estadounidense, con calidad practicamente identica a la version sin recortar en estos idiomas (100,0% de tokens identicos en sv, da y nb; 97,6% en en).
- Sugerencia de texto y autocompletado: medicion de 1,72 caracteres ahorrados por posicion en sueco, 1,88 en danes, 1,67 en noruego y 2,36 en ingles.
- Capacidad multilingue residual: otros idiomas siguen funcionando mediante tokens mas cortos o bytes, pero con prediccion notablemente peor (en polaco, 0,47 caracteres ahorrados frente a 1,84 del modelo completo).
- No incluye soporte de vision ni audio (encoders excluidos).
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Sugerencias de texto en dispositivo (on-device): es el caso de uso declarado por el autor. El modelo se integra en TypeSeer para predecir la continuacion de texto mientras el usuario escribe, con un pico de memoria de 425 MB y 0,7 s de CPU en una prueba de 120 pulsaciones, lo que lo hace viable en equipos de consumo.
- Autocompletado en editores y procesadores de texto para lenguas nordicas: el recorte de vocabulario mantiene el 100% de tokens identicos en sv, da y nb, por lo que la calidad de continuacion no se degrada en estas lenguas frente al modelo completo.
- Generacion de texto en ingles para aplicaciones ligeras: con 2,36 caracteres ahorrados por posicion y un 97,6% de tokens identicos, es adecuado para tareas de continuacion en ingles estadounidense en entornos con recursos limitados.
- Prototipado e investigacion en CPU: al ser un GGUF de 4,38 GB ejecutable con llama.cpp, permite experimentar con un modelo de ~5.000 millones de parametros sin GPU dedicada.
- Aplicaciones de escritorio o moviles con restricciones de memoria: la reduccion de 539 MB a 425 MB de pico y de 3,6 s a 3,2 s de tiempo total facilita el despliegue en dispositivos con RAM limitada.
- Filtrado y clasificacion de texto en lenguas nordicas: el modelo puede usarse como base para tareas de continuacion o puntuacion de texto en sueco, danes y noruego, aunque requiere ajuste adicional para tareas discriminativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente mediciones propias de su prueba de continuacion de texto en TypeSeer:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| sv | si | 100,0% | 92,5% | 1,72 → 1,72 | 43,6% → 43,6% |
| da | si | 100,0% | 89,0% | 1,88 → 1,88 | 45,6% → 45,6% |
| nb | si | 100,0% | 78,1% | 1,67 → 1,67 | 43,3% → 43,1% |
| en | si | 97,6% | 72,2% | 2,36 → 2,38 | 56,6% → 56,4% |
| pl | no | 0,0% | 16,4% | 1,84 → 0,47 | 42,8% → 17,5% |

Mediciones de rendimiento en 120 pulsaciones: modelo completo 3,6 s, 1,1 s de CPU, 539 MB de pico; modelo recortado 3,2 s, 0,7 s de CPU, 425 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un GGUF Q6_K de 4,38 GB, requiere aproximadamente 4,4-5 GB de memoria para los pesos, mas el espacio para el contexto y el estado de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada; al estar pensado para llama.cpp, puede ejecutarse tanto en CPU como en GPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) para el archivo Q6_K completo; en GPUs con menos memoria puede requerir descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`), y por extension cualquier frontend compatible con GGUF como Ollama o servidores basados en llama.cpp. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: en CPU, 3,2 s para 120 pulsaciones de tecla con 0,7 s de CPU y 425 MB de pico en la prueba del autor; no se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-sv-da-nb-en-GGUF | 5.287.204.394 | no disponible | GGUF Q6_K | Apache 2.0 + restricciones Gemma | Vocabulario recortado a 94.561 tokens para sv/da/nb/en |
| Animateus/gemma-4-E4B-GGUF | no disponible | no disponible | GGUF | Apache 2.0 + restricciones Gemma | Version sin recortar del mismo modelo base; 6,22 GB |
| google/gemma-4-E4B | no disponible | no disponible | safetensors (original) | Apache 2.0 + restricciones Gemma | Checkpoint base original de Google, con encoders de vision y audio |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base no ajustado por instrucciones: no debe usarse con prompts de chat; responde mejor a continuacion de texto en bruto.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas no cubiertos: en polaco, los caracteres ahorrados caen de 1,84 a 0,47 y la primera palabra correcta del 42,8% al 17,5%.
- No incluye los encoders de vision ni de audio del modelo original.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni patrocinado por Google.
- La licencia Apache 2.0 no exime de las restricciones adicionales de la familia Gemma (Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto), que siguen aplicando a estos pesos.
- Riesgo de alucinacion y sesgos: no se dispone de informacion especifica en la model card; al derivar de un modelo base de Google, hereda los sesgos y riesgos del checkpoint original, no documentados aqui.
- Longitud de contexto no documentada: se desconoce la ventana maxima soportada en esta distribucion GGUF.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-sv-da-nb-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version sin recortar: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
