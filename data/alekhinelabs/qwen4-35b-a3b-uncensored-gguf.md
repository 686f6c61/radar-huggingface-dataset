# AlekhineLabs/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por AlekhineLabs y cuantizada por AtomicChat. El modelo original, de arquitectura de mezcla de expertos (MoE) con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, ha sido sometido a un proceso de "abliteration" para eliminar las capas de rechazo y restricciones de contenido de seguridad, lo que da lugar a una variante "uncensored" orientada a usos sin filtrado moral.

La ficha corresponde a la version distribuida en GGUF para su uso con llama.cpp y motores compatibles, e incluye tambien pesos en safetensors en el mismo repositorio. El pipeline declarado es image-text-to-text, lo que indica capacidad multimodal de entrada de imagen y texto. La licencia es Apache 2.0. La relevancia de esta publicacion reside en que ofrece un checkpoint MoE de gran tamano fuera de los filtros de seguridad habituales, pensado para despliegues locales o en infraestructura propia, aunque con implicaciones legales y de seguridad importantes que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el nombre del modelo (A3B) |
| Parametros totales | 35 000 millones (35B, segun el identificador) |
| Parametros activos | aproximadamente 3 000 millones (3B, segun el identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | multiples tamanos GGUF generados con imatrix; variante GSQ-RCO con 24 tamanos adicionales; versiones MLX 4-bit, Basalt (RTX 50), Strata y Unlooped; lista completa no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors incluidos en el repositorio |

## Arquitectura y entrenamiento

El modelo es una adaptacion del checkpoint Qwen/Qwen4-35B-A3B, un transformer MoE con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token. El modelo base no especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta si emplea attention linear, decodificacion especulativa u otras innovaciones tecnicas del modelo original.

La modificacion introducida por el publicador consiste en abliteration, una tecnica que identifica direcciones en el espacio de activaciones responsables de los rechazos y las elimina o proyecta fuera, seguida de cuantizacion con imatrix (matrices de importancia) para el formato GGUF. El repositorio incluye variantes adicionales: MLX 4-bit para Apple silicon, Basalt para tarjetas RTX 50, Strata para el motor homonimo, GSQ-RCO con 24 tamanos GGUF diferentes y una version Unlooped orientada a reducir respuestas cortadas por el limite de longitud. No se publica el detalle del procedimiento de abliteration ni el calibrado del imatrix.

## Capacidades

- Generacion de texto en conversaciones multi-turno con soporte de pipeline image-text-to-text (entrada de imagen y texto).
- Razonamiento y generacion de codigo, sujeto a las capacidades heredadas del modelo base Qwen4-35B-A3B.
- Capacidad multimodal de entrada de imagen segun el pipeline declarado, aunque no hay documentacion detallada de la naturaleza de la vision en esta ficha.
- Respuestas sin filtro de seguridad por haberse aplicado abliteration.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-step en la informacion disponible.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.
- Idiomas: no disponibles.

## Casos de uso

- Investigacion sobre comportamiento de modelos tras abliteration: permite comparar respuestas del checkpoint original frente a la version sin filtros en conjuntos de prompts de seguridad, para medir cuanto cambian las capacidades y los sesgos.
- Generacion creativa sin restricciones de contenido: escritura de ficcion con tematicas adultas o sensibles donde los modelos alineados rechazan peticiones, en entornos controlados y bajo responsabilidad del operador.
- Despliegue local en estaciones con llama.cpp u Ollama: al ser GGUF con multiples cuantizaciones, permite ejecutar el modelo en Mac (via MLX) o en GPU consumer sin depender de la nube.
- Procesamiento de imagenes y texto en un mismo flujo: el pipeline image-text-to-text admite tareas como descripcion de imagenes o preguntas sobre contenido visual, si bien la documentacion de estas capacidades es escasa.
- Evaluacion de cuantizaciones GGUF: las variantes GSQ-RCO (24 tamanos), Basalt y Strata permiten al investigador comparar perdida de calidad segun el bit-width y el motor.
- Pruebas de robustez y red teaming interno: el checkpoint sirve como sujeto de pruebas para estudiar como un MoE grande se comporta sin alineacion de seguridad cuando se le somete a prompts adversarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no proporciona puntuaciones de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad para la version abliterated, y el modelo base Qwen4-35B-A3B tampoco viene acompanado de cifras en esta ficha.

## Requisitos de hardware

- El repositorio ocupa 495.8 GB e incluye multiples cuantizaciones GGUF y pesos safetensors; el espacio en disco depende de la variante descargada.
- VRAM estimada: no disponible de forma verificada. El recuento de parametros aparece marcado como no verificado en la informacion de Hugging Face y no se debe inferir el tamano de los pesos ni la VRAM a partir del identificador 35B-A3B.
- GPU recomendadas: no disponibles; la variante Basalt se anuncia para tarjetas NVIDIA RTX 50, y la variante MLX para Apple silicon.
- Opciones de despliegue: llama.cpp (formato GGUF), Atomic Chat, motor Strata, ecosistema MLX en Mac; no se mencionan vLLM, TGI ni Ollama de forma explicita aunque los GGUF son compatibles con Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B MoE | no disponible | Apache 2.0 | Hugging Face | Modelo base con alineacion de seguridad |
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B MoE | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Abliterated, GGUF y safetensors |
| Variantes AtomicChat (MLX, Basalt, Strata, GSQ-RCO, Unlooped) | 35B MoE | no disponible | Apache 2.0 | Hugging Face | Mismo modelo en otros formatos y motores |

No hay suficientes datos publicados para comparar rendimiento numerico con otras alternativas de la misma categoria; la comparativa se limita a formato y licencia.

## Limitaciones y advertencias

- La abliteration elimina filtros de seguridad: el modelo puede generar contenido danino, ilegal o sensible sin rechazo, lo que traslada toda la responsabilidad de filtrado previo y posterior al operador.
- Riesgo elevado de alucinacion: la modificacion de pesos para abliteration puede degradar la consistencia y la calidad factual respecto al modelo original, y no hay evaluaciones publicadas que lo cuantifiquen.
- Sin datos de idiomas ni de longitud de contexto; el uso en produccion multilingue o con ventanas largas no esta respaldado por documentacion.
- El repositorio tiene 0 descargas y 0 likes, y no se ha verificado el recuento de parametros; la fiabilidad del checkpoint esta por validar.
- Licencia Apache 2.0 permite uso comercial del codigo y pesos del modelo base, pero el contenido generado y las implicaciones de la eliminacion de filtros son responsabilidad de quien despliega.
- El contenido de la model card incluye enlaces promocionales y de afiliacion (Atomic Chat, aimlapi) y partes de la informacion proceden de un vendedor, no del autor del modelo base Qwen.
- El repositorio pesa 495.8 GB, lo que puede hacer impractical la descarga completa en infraestructura limitada.

## Enlaces

- Hugging Face: https://huggingface.co/AlekhineLabs/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- API de AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
