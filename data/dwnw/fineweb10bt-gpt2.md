# dwnw/fineweb10bt-gpt2

## Resumen
`dwnw/fineweb10bt-gpt2` es un modelo de lenguaje basado en la arquitectura GPT-2 (decoder-only transformer) con 354,6 M de parametros, desarrollado por el usuario `dwnw` y entrenado sobre FineWeb-10BT. Reproduce la arquitectura clasica de GPT-2 (24 capas, 16 cabezas, dimension de embedding 1024, contexto de 1024 tokens y vocabulario BPE de 50304 tokens) con un tamano parametrizado algo mayor que el GPT-2 "large" original mediante embeddings y complejidad interna ajustados.

El repositorio no se limita al modelo base: incluye variantes de preentrenamiento continuado ("midtrain") sobre una mezcla de Cosmopedia, Wikipedia y FineMath, y variantes afinadas con SFT sobre Dolly-15k, ademas de exportaciones a LiteRT/TFLite para despliegue en dispositivos. Es relevante como referencia practica de un pipeline completo de entrenamiento y ajuste de un modelo pequeno, con evaluaciones de perdida en dominio y fuera de dominio documentadas de forma detallada.

El modelo tiene un planteamiento de investigacion y desarrollo: su licencia GPL-3.0, los pocos descargas y la ausencia de benchmarks estandar lo sitúan mas cerca de un artefacto de experimentacion reproducible que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (decoder-only transformer), 24 capas, 16 cabezas, dimension de embedding 1024 |
| Parametros totales | 354.599.936 (formato nanoGPT) / 354,871,296 (formato `transformers`, 292 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en F32) |
| Idiomas soportados | No disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | `safetensors` (formato Hugging Face `transformers` y nanoGPT con `bias: false` y embeddings atados), `tflite` y `litertlm` (base) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura GPT-2 clase: transformer decoder-only de 24 capas, 16 cabezas de atencion multi-cabeza, dimension de embedding de 1024 y una ventana de contexto de 1024 tokens. La version en formato nanoGPT omite los tensores de sesgo (`bias: false`) y ata los embeddings de entrada y salida, de ahi la diferencia de parametros frente a los checkpoints `transformers` (147 tensores frente a 292). El tokenizador es el BPE de GPT-2 con `<|endoftext|>` como EOS y PAD.

El modelo base se entrena sobre FineWeb-10BT. El repositorio incluye ademas cinco variantes afinadas: `mid-heavy` y `mid-light`, sometidas a preentrenamiento continuado sobre una mezcla de 50 M y 10 M de tokens respectivamente (45 % Cosmopedia, 25 % Wikipedia, 30 % FineMath), y `sft-base`, `sft-heavy` y `sft-light`, afinadas con Dolly-15k mediante full fine-tune con perdida solo en las respuestas del asistente. Los `mid-*` no estan ajustados para conversacion; los `sft-*` usan un protocolo de chat en texto plano con los marcadores `### System:`, `### User:` y `### Assistant:`. El calentamiento final de `sft-light` alcanza una perdida de validacion de 2,3596 en el paso 800.

## Capacidades
- Generacion autoregresiva de texto y completado de texto sin ajustar (`base`, `mid-heavy`, `mid-light`).
- Razonamiento basico y conocimiento de dominio en las variantes `mid-*`, sesgadas hacia contenido enciclopedico (Wikipedia), cientifico-explicativo (Cosmopedia) y matematico (FineMath).
- Respuesta conversacional en las variantes `sft-*` siguiendo el formato de turnos `### System:`, `### User:`, `### Assistant:`.
- Instrucciones cortas y preguntas factuales simples en el arquetipo de Dolly-15k.
- Generacion de codigo: no disponible de forma especifica mas alla del contenido de FineWeb y Cosmopedia.
- Tool calling / function calling: no soportado (no se documenta ninguna capacidad de este tipo).
- Agentes y razonamiento multi-paso: no soportado de forma explicita.
- Capacidades multilingues: no disponibles; no se indica composicion por idiomas.
- Capacidades especiales: exportaciones a TFLite/LiteRT para inferencia en dispositivo; no se documenta modo "thinking", vision ni audio.

## Casos de uso
- Completado de texto y generacion de continuaciones en ingles sobre texto generico: el modelo base y las variantes `mid-*` sirven para tareas de auto-completado o generacion libre sin instrucciones, aprovechando 1024 tokens de contexto.
- Prototipado de asistentes conversacionales de baja latencia: `sft-light` responde en el formato de chat documentado y su tamano reducido permite ejecutarlo en CPU o en una GPU consumidora.
- Despliegue en dispositivo con LiteRT/TFLite: los ficheros `model.tflite` y `model.litertlm` del modelo base permiten inferencia embebida o en movil sin GPU dedicada.
- Investiganion reproducible de pipelines SFT: el repositorio documenta variantes con y sin "midtrain" y checkpoints intermedios (`sft-light-best`, `sft-light-epoch1`), lo que facilita experimentos sobre olvido catastrófico (comparando FineWeb val loss entre variantes).
- Evaluacion de olvido y cambio de dominio: las tablas de perdida de validacion por dominio permiten usar el modelo como banco de pruebas para tecnicas de mezcla de datos y mitigacion de olvido.
- Generacion de texto en entornos de bajo presupuesto: 354 M de parametros en F32 requieren aproximadamente 1,4 GB de memoria (mas activaciones), por lo que puede ejecutarse en una unica GPU de gama baja o incluso en CPU.
- Filtrado y puntuacion de texto mediante perplejidad: el modelo base puede emplearse como modelo de lenguaje de referencia para calcular perdida sobre pasajes de FineWeb o de dominios similares.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Unicamente se proporcionan perdidas de validacion held-out, que se reproducen a continuacion (menor es mejor):

| Modelo | Dolly val loss | Cosmopedia | Wikipedia | FineMath | FineWeb | Mix target |
|---|---:|---:|---:|---:|---:|---:|
| base | 2,5520 | 2,8203 | 3,2420 | 3,2989 | 3,0100 | 3,0693 |
| mid-heavy | 2,7649 | 2,2530 | 3,3060 | 2,3817 | 3,4922 | 2,5548 |
| mid-light | 2,5313 | 2,2930 | 3,0931 | 2,5553 | 3,1000 | 2,5717 |
| sft-base | 2,3777 | 2,9679 | 3,3949 | 3,4328 | 3,2767 | 3,2141 |
| sft-heavy | 2,6313 | 2,6787 | 3,6431 | 2,7499 | 3,8040 | 2,9412 |
| sft-light | 2,4014 | 2,7337 | 3,4047 | 2,9924 | 3,3589 | 2,9791 |

`mix_target` es la media ponderada de Cosmopedia (0,45), Wikipedia (0,25) y FineMath (0,30). FineWeb se mide como comprobacion de olvido sobre el dominio base y Dolly val loss corresponde a la perdida de validacion de SFT. Se observa que las variantes `sft-*` mejoran Dolly val loss pero degradan la perdida en los dominios de la mezcla y en FineWeb.

## Requisitos de hardware
- VRAM estimada para inferencia en F32: alrededor de 1,4 GB solo para pesos, mas activaciones; con cuantizacion no documentada, se asume la reutilizacion de la infraestructura de GPT-2 (p. ej. 8 bits o 4 bits mediante `llama.cpp`).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 4090 o superiorqueda sobradamente cubierta y permitira throughput alto en batch.
- Cabe en GPUs consumidoras: si, cualquier GPU con 4 GB o mas de memoria (GTX 1650, RTX 3060, etc.). Tambien es viable en CPU.
- Opciones de despliegue: `transformers` (checkpoints en subcarpetas), nanoGPT (para los pesos con layout `[out, in]` y embeddings atados) y LiteRT/TFLite para el modelo base. vLLM, llama.cpp, Ollama y TGI no se mencionan en la model card, aunque el formato GPT-2 es compatible con conversiones habituales.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: aproximadamente 23,2 GB en total para el repositorio, distribuidos entre las distintas variantes y formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks publicados | Disponibilidad |
|---|---|---|---|---|---|
| `dwnw/fineweb10bt-gpt2` | 354,6 M | 1024 | GPL-3.0 | Solo perdidas de validacion | Hugging Face, LiteRT |
| GPT-2 large (OpenAI) | 774 M | 1024 | MIT | Si (GLUE, LAMBADA, etc.) | Hugging Face, OpenAI |
| GPT-2 medium (OpenAI) | 355 M | 1024 | MIT | Si (GLUE, LAMBADA, etc.) | Hugging Face, OpenAI |
| GPT-Neo 125M / 1,3B (EleutherAI) | 125 M / 1,3 B | 2048 | MIT | Si (Pile benchmarks) | Hugging Face |

Nota: los datos de comparacion de los modelos alternativos provienen de documentacion general de cada modelo; el repositorio no incluye comparativas directas. El modelo de 354,6 M tiene un tamano intermedio entre GPT-2 medium (355 M) y GPT-2 large (774 M), pero con una licencia copyleft (GPL-3.0) en lugar de MIT, lo que condiciona su uso comercial directo.

## Limitaciones y advertencias
- Ventana de contexto limitada a 1024 tokens, insuficiente para tareas que requieran contexto largo o conversaciones extensas.
- Los idiomas soportados no estan especificados; no se garantiza calidad fuera del ingles.
- La licencia GPL-3.0 es copyleft y puede imponer obligaciones de licenciamiento a cualquier obra derivada o distribucion, inapropiada para productos comerciales cerrados.
- Las variantes `sft-*` se entrenan con Dolly-15k y muestran degradacion en los dominios del `mix_target` y en FineWeb; los `mid-*` no son modelos de chat.
- La conversacion se ha ajustado con un protocolo en texto plano y no con tokens especiales estandar, por lo que la calidad conversacional puede ser limitada.
- Riesgo de alucinacion alto dado el tamano reducido (354 M) y la ausencia de RLHF/DPO.
- No se documentan sesgos, pero los modelos entrenados en FineWeb heredan los sesgos de la web filtrada.
- El repositorio no incluye codigo ni datos de entrenamiento de las variantes afinadas, lo que limita su reproducibilidad.
- No se ofrece cuantizacion precomputada ni soporte documentado para motores de inferencia de produccion como vLLM o TGI.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dwnw/fineweb10bt-gpt2
- FineWeb (dataset): no disponible en la informacion proporcionada
- Dolly-15k (dataset): no disponible en la informacion proporcionada
- NanoGPT (repositorio de referencia citado por la arquitectura): no disponible en la informacion proporcionada
