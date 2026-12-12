# Animateus/gemma-3-1b-pt-da-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-da-GGUF` es una distribucion cuantizada y podada del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus (asociado al proyecto TypeSeer). No es un modelo nuevo ni un fine-tuning: mantiene intactas las capas y los pesos de Gemma 3 1B en su version preentrenada, pero reduce drasticamente la tabla de embeddings y el vocabulario del tokenizer para conservar unicamente los tokens relevantes en danes. El resultado pasa de 262.144 tokens a 55.905, y de 1,01 GB a 0,75 GB en Q6_K.

El objetivo es claro: inferencia en dispositivo (on-device) para sugerencias de texto mientras el usuario teclea, con un consumo de CPU y memoria muy contenido. Segun las mediciones del autor, procesar 120 pulsaciones tarda 1,8 s y consume 245 MB de pico en CPU, frente a 2,0 s y 334 MB del GGUF completo. Es, por tanto, una pieza de ingenieria orientada a producto mas que un modelo de proposito general.

La relevancia es acotada: sirve como ejemplo practico de poda de vocabulario sobre un transformer denso pequeno y de como el tamano del embedding condiciona el coste en edge. Para cualquier uso fuera de continuacion de texto en danes, el modelo completo rinde mejor, como el propio autor documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 3) |
| Parametros totales | 762.298.624 (segun safetensors del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix) |
| Idiomas soportados | Danes (optimizado); ingles y otros con degradacion por vocabulario podado |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (un unico fichero `gemma-3-1b-pt-da.Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B en su variante preentrenada (`-pt`), es decir, sin ajuste por instrucciones ni RLHF/DPO. Se trata de un transformer decoder-only denso de aproximadamente 762 millones de parametros, de los cuales cerca de un tercio corresponden a la tabla de embeddings (`token_embd`), con un vocabulario original de 262.144 entradas.

La intervencion de Animateus no toca el entrenamiento: convierte el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), poda el vocabulario y renumera los ids de token, remapea los ids especiales y cuantiza a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`. Los criterios de poda son explicitos: se conservan los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos con el tokenizer, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y las entradas y merges correspondientes del tokenizer.

## Capacidades

- Continuacion de texto sin formato de chat: es un checkpoint base, se le pasa texto crudo y predice la continuacion.
- Sugerencia de texto incremental en danes, que es el caso para el que fue disenado (TypeSeer).
- Generacion de texto en ingles y otros idiomas, pero con peor prediccion por la ausencia de tokens en el vocabulario; las palabras desconocidas se descomponen en subtokens mas cortos o bytes.
- Inferencia en CPU y en dispositivo mediante llama.cpp.
- No incluye tool calling, function calling, modo agente ni capacidades multimodales en esta distribucion.
- No dispone de modo de razonamiento ni etiquetas think: al ser un modelo base, no hay post-entrenamiento conversacional.

## Casos de uso

- Autocompletado en teclados moviles y de escritorio en danes: el modelo predice continuaciones a partir del texto ya escrito; el podado de vocabulario reduce latencia y memoria, critico en un teclado que debe responder a cada pulsacion.
- Sugerencias en campo de busqueda o formularios web: dado un prefijo, el modelo completa la frase; los 245 MB de pico en CPU permiten ejecutarlo en el navegador o en un portatil modesto.
- Prototipado de funciones de texto predictivo en productos nordicos: sirve como baseline rapido antes de invertir en un modelo mayor o en un fine-tuning especifico.
- Investigacion sobre poda de vocabulario: el repositorio documenta el efecto de recortar el embedding sobre calidad y coste, util para estudiar trade-offs en modelos edge.
- Generacion de texto offline en entornos sin GPU: llama.cpp sobre CPU permite desplegarlo en dispositivos sin acelerador.
- Filtrado o clasificacion ligera de texto en danes mediante perplejidad o probabilidad de continuacion, aprovechando el modelo base.
- Educacion y demos de inferencia local: el tamano de 0,75 GB y la instalacion via `brew install llama.cpp` facilitan talleres y pruebas reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si aporta mediciones propias de su test de continuacion de texto (longitud media, temperatura 0) comparando el GGUF completo con el podado:

| Idioma | Podado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| da | si | 100,0 % | 83,4 % | 1,45 → 1,45 | 40,1 % → 40,2 % |
| en | no | 53,0 % | 63,8 % | 2,26 → 2,25 | 55,3 % → 54,5 % |

Ademas, para 120 pulsaciones: el GGUF completo tarda 2,0 s con 0,7 s de CPU y 334 MB de pico; el podado, 1,8 s con 0,3 s de CPU y 245 MB de pico.

## Requisitos de hardware

- VRAM estimada: no aplica para uso en CPU; en GPU, el fichero Q6_K ocupa 0,75 GB, por lo que cabe en cualquier GPU consumer con al menos 1 GB libre.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para CPU. En GPU, una RTX 3060 o superior sobra.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050 en adelante, con margen).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extension Ollama u otros frontends compatibles con GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 120 pulsaciones en 1,8 s con 0,3 s de CPU y 245 MB de pico en el test del autor (CPU, Q6_K). Throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-da-GGUF (este) | 762 M | no disponible | 55.905 | Gemma Terms | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | 762 M | no disponible | 262.144 | Gemma Terms | GGUF |
| google/gemma-3-1b-pt | 762 M | no disponible | 262.144 | Gemma Terms | safetensors |

La comparativa directa con otros modelos de 1B (Qwen, Llama, SmolLM) no esta disponible en la informacion proporcionada; ademas, la poda de vocabulario hace que las comparaciones genericas no sean homogeneas.

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no responde a instrucciones ni a formato de chat; hay que alimentarlo con texto crudo.
- La poda del vocabulario degrada de forma medible el rendimiento en ingles (53,0 % de coincidencia de tokens, 54,5 % de primera palabra correcta frente a 55,3 % del completo) y, previsiblemente, en cualquier idioma distinto del danes.
- Riesgo de alucinacion y de continuaciones incoherentes propio de un modelo base de 1B sin post-entrenamiento.
- Sesgos: no hay evaluacion de sesgos en la informacion disponible; al entrenarse sobre texto web, hereda los sesgos de esa fuente.
- Contexto maximo no documentado en esta ficha; conviene consultar la model card de `google/gemma-3-1b-pt` antes de usarlo en produccion.
- Licencia: Gemma Terms of Use, con las restricciones de la Seccion 3.2 y la Gemma Prohibited Use Policy; el uso comercial esta permitido bajo esas condiciones, pero requiere revisar los terminos.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni patrocinado por Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-da-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
