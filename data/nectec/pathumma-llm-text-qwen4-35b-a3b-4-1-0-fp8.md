# nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-FP8

## Resumen

Pathumma-llm-text-qwen4-35b-a3b-4.1.0-FP8 es una build en cuantizacion FP8 del modelo Pathumma 4.1.0, desarrollado por NECTEC (Tailandia) sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) orientado al idioma tailandes, con soporte tambien de ingles, que incorpora dos modificaciones sobre el modelo original: una reparacion del cabezal de salida (lm_head) mediante Wisp para evitar la fuga de caracteres de alfabetos extranjeros (especialmente chino) en respuestas en tailandes, y un fine-tune ligero con LoRA orientado a mejorar el tool calling. Ambas modificaciones estan fusionadas en los pesos, sin adaptadores separados.

La relevancia de esta version FP8 es practica: reduce el peso en disco de 114 GB (BF16) a 60 GB, lo que permite desplegarlo en vLLM sobre GPUs con menos memoria. La cuantizacion se aplica unicamente a los pesos de expertos y a los embeddings n-gram, tomados directamente de la release oficial FP8 de Qwen, mientras que el resto de tensores (incluido el lm_head modificado) permanecen en BF16. El modelo esta etiquetado como image-text-to-text, conserva la torre de vision del base y soporta modo de razonamiento (thinking) activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con torre de vision y modulo MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo indica 35B-A3B, pero no se detalla el numero exacto de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (F8_E4M3) en expertos y embeddings n-gram; BF16 en el resto |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, incluyendo pesos de expertos, embeddings n-gram, torre de vision y modulo MTP (multi-token prediction), que permanecen sin cambios respecto al base. Sobre esa base, Pathumma 4.1.0 aplica dos modificaciones fusionadas en los pesos: un editado del cabezal de salida (lm_head.weight) mediante Wisp, tomado de 9meo/Qwen4-35B-A3B-TH-FP8, manteniendo las filas de letras ASCII individuales en sus valores originales; y un fine-tune LoRA de rank 16, alpha 32, learning rate 5e-5, 1 epoca sobre 33.054 conversaciones, fusionado con fuerza 0.5. En total cambian 595 tensores respecto a la release oficial FP8 (lm_head y 594 adicionales).

La build FP8 combina los tensores de expertos y embeddings n-gram (F8_E4M3 y sus escalas) de Qwen/Qwen4-35B-A3B-FP8 (revision 96ea0a8503cae69ab63ba4710bce595e50d2998e) con el resto de tensores en BF16 de Pathumma 4.1.0 (revision 7152ee4443b4848432fb536c858964d1fc1ac2ad). Durante la construccion se verificaron los 64.361 tensores: el error relativo maximo tras dequantizar los tensores FP8 frente al BF16 original fue del 2,68%, consistente con el redondeo normal de FP8. El fichero tiktoken.model proviene de la release FP8 oficial y contiene los mismos tokens que el original, difiriendo solo en finales de linea.

## Capacidades

- Generacion de texto en tailandes e ingles, con reparacion del cabezal de salida que reduce la fuga de caracteres chinos y de otros alfabetos en respuestas en tailandes.
- Modo de razonamiento (thinking) activado por defecto, desactivable por peticion mediante `chat_template_kwargs` con `enable_thinking: false`.
- Tool calling / function calling mejorado mediante el fine-tune LoRA, con parser dedicado en vLLM (`--tool-call-parser qwen4`, `--enable-auto-tool-choice`).
- Capacidades multimodales de entrada imagen-texto, heredadas de la torre de vision del modelo base.
- Decodificacion especulativa mediante el modulo MTP (multi-token prediction), con aceptacion de borradores del 60-66% en las pruebas realizadas.
- Razonamiento matematico y resolucion de problemas (evaluado en MATH-500 en tailandes e ingles).
- Seguimiento de instrucciones (IFEval) en ambos idiomas.
- Capacidades de conocimiento academico en tailandes (ThaiExam) y evaluacion general en tailandes (OpenThaiEval).

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes con salida limpia (98,8% de salida tailandesa limpia en thinking off), evitando la mezcla de caracteres chinos que afecta a modelos base sin reparar.
- Asistentes con tool calling en produccion: el fine-tune LoRA eleva BFCL v3 a 79,9 (thinking off) y 80,6 (thinking on), lo que lo hace adecuado para agentes que invocan APIs y funciones en flujos empresariales tailandeses.
- Procesamiento de documentos con imagenes: al conservar la torre de vision del base, puede responder preguntas sobre imagenes y texto combinados, util en digitalizacion de formularios y documentos tailandeses.
- Tutoria y resolucion de problemas matematicos: con 93,0 en MATH-500 en ingles y 81,8 en tailandes (thinking off), es util en plataformas educativas bilingues.
- Evaluacion academica y preparacion de examenes en tailandes: con 77,7 en ThaiExam en modo thinking, puede apoyar simulacros y explicaciones de materias del curriculo tailandes.
- Despliegue de bajo coste en vLLM: la build FP8 de 60 GB permite servir el modelo en dos GPUs RTX PRO 6000 Blackwell con data-parallel 2, alcanzando 186 tokens/s en peticion unica y 1.463 tokens/s con 16 peticiones concurrentes.
- Generacion de codigo y texto tecnico bilingue: el soporte de ingles e IFEval de 80,7 (thinking off) permite usarlo en tareas de generacion de texto estructurado y codigo en entornos mixtos tailandes-ingles.

## Benchmarks y rendimiento

Los resultados siguientes fueron medidos por los autores de Pathumma sobre el modelo BF16 original con Transformers, no sobre esta build FP8. Todos los valores son porcentajes; en negrita el mejor de cada fila. "Base + head" es el modelo base solo con la reparacion del cabezal tailandes; "OpenThai 2.2" es iapp/OpenThai2.2-Qwen4-35b-a3b.

Thinking off (greedy):

| Benchmark | Items | Base | Base + head | OpenThai 2.2 | Pathumma 4.1.0 |
|---|---:|---:|---:|---:|---:|
| Thai-ness (held-out) | 635 | 84,7 | 84,6 | **87,9** | 85,4 |
| ThaiExam | 565 | 69,0 | 67,8 | **71,3** | 67,4 |
| OpenThaiEval | 1.150 | 76,6 | 76,6 | 78,2 | **78,5** |
| IFEval, tailandes | 215 | 70,2 | 70,7 | 67,4 | **71,2** |
| IFEval, ingles | 541 | **81,6** | 79,0 | 75,9 | 80,7 |
| MATH-500, tailandes | 500 | 82,0 | 80,6 | **83,0** | 81,8 |
| MATH-500, ingles | 500 | 91,2 | 92,2 | 92,2 | **93,0** |
| Clean Thai output | 500 | 57,2 | 98,2 | 98,0 | **98,8** |
| BFCL v3 (tool calling) | 3.641 | 75,3 | 75,3 | 76,5 | **79,9** |
| **Media** | | 76,4 | 80,6 | 81,2 | **81,9** |

Thinking on (temperature 1.0, top_p 0.95, top_k 20):

| Benchmark | Items | Base | Base + head | OpenThai 2.2 | Pathumma 4.1.0 |
|---|---:|---:|---:|---:|---:|
| Thai-ness (held-out) | 635 | 85,0 | **88,3** | 87,9 | 87,1 |
| ThaiExam | 565 | 73,6 | 76,5 | 73,5 | **77,7** |
| OpenThaiEval | 1.150 | **85,9** | 85,2 | **85,9** | 85,2 |
| IFEval, tailandes | 215 | 66,5 | 69,3 | 66,5 | **70,7** |
| IFEval, ingles | 541 | 77,4 | 76,6 | 74,4 | **79,9** |
| MATH-500, tailandes | 500 | 76,4 | 76,2 | **78,8** | 76,0 |
| MATH-500, ingles | 500 | 92,4 | 93,2 | 93,0 | **93,6** |
| Clean Thai output | 500 | 7,8 | 94,4 | 96,4 | **97,6** |
| BFCL v3 (tool calling) | 3.641 | 78,6 | 78,8 | 78,8 | **80,6** |
| **Media** | | 71,5 | 82,1 | 81,7 | **83,2** |

Pruebas de esta build FP8 en vLLM con dos RTX PRO 6000 Blackwell (`--data-parallel-size 2`), decodificacion especulativa MTP y cache KV FP8: 186 tokens/s en peticion unica, 1.463 tokens/s totales con 16 peticiones concurrentes, aceptacion de borradores MTP del 60-66% y 0 caracteres de alfabetos extranjeros en 36 respuestas en tailandes con thinking activado. El autor indica que son comprobaciones pequenas, no un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: la build FP8 ocupa 60 GB en disco, frente a 114 GB del BF16 original; la VRAM necesaria depende ademas de la cache KV y del contexto, no detallada.
- GPUs recomendadas: el autor valido el despliegue con dos RTX PRO 6000 Blackwell en data-parallel 2; no se especifican otras configuraciones.
- Cabe en consumer GPU: no disponible; con 60 GB de pesos, no cabe en GPUs de consumo de 24 GB sin tecnicas adicionales.
- Opciones de despliegue: vLLM, con el comando indicado por el autor: `vllm serve nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-FP8 --trust-remote-code --reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice --speculative-config '{"method":"mtp","num_speculative_tokens":1}'`. La libreria declarada es transformers.
- Latencia y throughput: 186 tokens/s en peticion unica y 1.463 tokens/s con 16 peticiones concurrentes en la configuracion de dos RTX PRO 6000 Blackwell con MTP y cache KV FP8; no se publican latencias por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma 4.1.0 (BF16) | 56,8B (MoE) | no disponible | 81,9 (thinking off) / 83,2 (thinking on) | Apache 2.0 | Hugging Face |
| Pathumma 4.1.0-FP8 (este) | 56,8B (MoE) | no disponible | no re-evaluado; pesos FP8 con error maximo 2,68% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | no disponible | no disponible | 76,4 / 71,5 | no disponible | Hugging Face |
| OpenThai 2.2 (iapp) | no disponible | no disponible | 81,2 / 81,7 | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos de contexto ni de parametros activos de las alternativas.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo BF16 original medido con Transformers; no se han re-ejecutado sobre esta build FP8, por lo que las cifras de precision de la version cuantizada no estan verificadas.
- La cuantizacion FP8 introduce un error relativo maximo del 2,68% en los tensores de expertos y embeddings n-gram, que puede afectar ligeramente a la precision en tareas sensibles.
- El modelo esta orientado a tailandes e ingles; no se declara soporte para otros idiomas y la reparacion del cabezal se centra en evitar caracteres chinos y de otros alfabetos en respuestas en tailandes.
- El modo thinking esta activado por defecto y aumenta el consumo de tokens; debe desactivarse explicitamente por peticion cuando no se necesite.
- Los autores advierten que las pruebas de esta build FP8 son comprobaciones pequenas (36 respuestas en tailandes, preguntas simples de imagen, tool calls manuales), no un benchmark.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base Qwen4-35B-A3B en la informacion disponible.
- El modelo conserva la torre de vision del base, pero no se documentan capacidades multimodales detalladas ni evaluaciones especificas de vision.
- No se dispone de informacion sobre sesgos conocidos, riesgos de alucinacion medidos ni longitud de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-FP8
- Modelo base Pathumma 4.1.0: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cabezal tailandes Wisp: https://huggingface.co/9meo/Qwen4-35B-A3B-TH-FP8
- Modelo comparable OpenThai 2.2: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
