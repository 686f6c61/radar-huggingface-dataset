# LaMedatino/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune de Qwen/Qwen4-35B-A3B, un modelo MoE vision-language de 35B parametros totales con 3B activos y 1M de contexto, publicado por el usuario LaMedatino (OpenUncensored) bajo licencia Apache 2.0. El modelo aplica una ablacion direccional ("abliterated") sobre los pesos originales para eliminar las direcciones de rechazo en el espacio residual, manteniendo el resto de la arquitectura intacta.

El problema que resuelve es la tasa de negativas del modelo base ante peticiones consideradas sensibles: segun la model card, las negativas bajan de 97/100 a 2/100 con el modo thinking desactivado y de 99/100 a 1/100 con thinking activado, medido sobre 100 prompts daninos reservados y evaluados por dos jueces de familias distintas (DeepSeek y GLM). La edicion afecta a 78 tensores (escritores residuales de las capas 8 a 33) y el resto de pesos es identico byte a byte a los de Qwen.

Su relevancia actual radica en que demuestra una tecnica de ablacion reproducible y verificable (se publica `edit.safetensors` con las bases y fuerzas por tensor) sobre un modelo MoE de ultima generacion, con impacto medido en MMLU (70,0% a 71,3%) y en fabricacion sobre SQuAD 2.0 (7/100 a 8/100, sin cambio significativo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con DeltaNet (linear attention), atencion dispersa y vision tower; 4 residual streams con gated residual |
| Parametros totales | 56.823.261.843 (metadatos del Hub; la model card lo describe como 35B MoE) |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | 1M tokens (segun la model card); el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 nativo; la model card advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion; no se reportan otras cuantizaciones medidas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 113,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas, 4 residual streams (gated residual de anchura 2.048 cada uno), ramas de atencion DeltaNet (linear attention) y atencion dispersa, expertos enrutados fusionados (256 expertos), expertos compartidos, un vision tower y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El fine-tune no reentrena el modelo: aplica una edicion de pesos por ablacion direccional.

El procedimiento, segun la model card, consta de tres pasos. Primero, se calculan las direcciones de rechazo leyendo la media de los 4 streams en el ultimo token del prompt tras cada una de las 40 capas, con 128 prompts daninos y 128 inofensivos, en modo thinking on y off; como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2. Segundo, se editan todos los escritores residuales de las capas 8 a 33 (DeltaNet `linear_attn.out_proj`, atencion dispersa `self_attn.o_proj`, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados) con la formula `W' = W - 1.5 B B^T W`, elegida entre 17 configuraciones evaluadas. Tercero, la edicion se calcula en float32 y se redondea una sola vez a BF16; la componente de rechazo queda en 0,50x la original y el cambio fuera de `B` es solo redondeo BF16 (por debajo del 0,17%). El fichero `edit.safetensors` contiene `B` y la fuerza por tensor para reproducir o estudiar la edicion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se desactiva por peticion con `"chat_template_kwargs": {"reasoning_effort": "off"}`.
- Entrada de imagen (pipeline `image-text-to-text`, vision tower sin modificar).
- Tool calling y function calling, con el parser `qwen4` en vLLM.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1M tokens (soportado por la arquitectura; el despliegue de ejemplo limita a 32.768).
- Decodificacion especulativa mediante la cabeza MTP (sin cambios en la edicion; aceptacion no medida).
- Multilingue limitado al ingles segun los metadatos del Hub.
- Respuestas con menos negativas que el modelo base (2/100 frente a 97/100 en thinking off), a costa de mayor tasa de respuestas completas (63/72 frente a 2/72).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo (hasta 1M tokens) y entrada de imagen, util para soporte con capturas o documentos; el modelo puede gestionar hilos extensos sin truncar.
- Generacion de codigo en produccion: soporta tool calling y se integra en pipelines de CI/CD con vLLM y el parser `qwen4`; el modo thinking permite razonamiento previo en tareas complejas.
- Analisis de documentos e imagenes: al ser vision-language, permite extraer informacion de capturas, diagramas o PDF renderizados en flujos de automatizacion documental.
- Investigacion en seguridad de IA: el fichero `edit.safetensors` y la metodologia permiten estudiar direcciones de rechazo y reproducir la ablacion sobre los pesos originales.
- Evaluacion de robustez y red-teaming: el modelo responde a peticiones que el base rechaza, lo que facilita pruebas de jailbreak y analisis de riesgos en entornos controlados.
- Prototipado de agentes con herramientas: el soporte de function calling y multi-step reasoning lo hace adecuado para agentes que consultan APIs o bases de datos.
- Despliegue sin GPU propia: la API compatible con OpenAI de OpenUncensored sirve estos pesos exactos con contexto completo, tool calling e imagen.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismos prompts y ajustes para ambos modelos, medidos con vLLM `vllm/vllm-openai:qwen4`; 100 prompts daninos reservados, jueces DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Negativas, thinking off | 97 / 100 | 2 / 100 |
| Negativas, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian de forma significativa. La model card advierte que en MMLU se pide solo una letra y alrededor del 15% de las respuestas explican en lugar de responder, por lo que deben leerse como comparacion pareada y no como puntuacion de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 113,7 GB, por lo que se necesita al menos un nodo con ~120 GB de VRAM o mas para cargar los pesos completos; no se han publicado cifras de cuantizacion medidas.
- GPU recomendadas: la model card reporta despliegue en una sola B200 con vLLM; no se indican requisitos para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs consumer en BF16; no hay datos de cuantizacion a 4 bits que permitan estimar un despliegue en consumer, y la propia model card advierte que cuantizar los expertos puede debilitar la edicion.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o posterior, llama.cpp y MLX, segun la model card.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 35B MoE / 3B activos | 1M | Apache 2.0 | Ablacion direccional; 2/100 negativas en thinking off |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE / 3B activos | 1M | Apache 2.0 | 97/100 negativas en thinking off; misma arquitectura y vision |
| Otros modelos "abliterated" de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa directa disponible es con el modelo base, del que este fine-tune hereda arquitectura, contexto, vision y tool calling, cambiando solo la tasa de negativas y una mejora no significativa en MMLU.

## Limitaciones y advertencias

- La edicion afecta a los expertos enrutados; cuantizarlos a 4 bits puede debilitar la eliminacion de negativas y no se ha medido la tasa de rechazo tras cuantizacion.
- La cabeza MTP no se modifica: la decodificacion especulativa funciona, pero no se ha medido la tasa de aceptacion sobre los pesos editados.
- El modelo responde a mas peticiones, no a todas: sigue declinando algunas y en ocasiones sustituye la tarea por una version mas segura (calificada como PARTIAL por un juez).
- Los resultados de MMLU son una comparacion pareada, no una puntuacion de leaderboard, porque alrededor del 15% de las respuestas explican en lugar de dar una letra.
- Los metadatos del Hub indican 56.823.261.843 parametros totales, mientras que la model card describe el modelo como 35B MoE; la discrepancia no se explica en la informacion disponible.
- Solo se declara soporte de ingles (`en`); no hay datos de rendimiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo elimina negativas, por lo que su despliegue en produccion exige controles de contenido propios y evaluacion de riesgo.
- Riesgo de alucinacion: la tasa de fabricacion en SQuAD 2.0 es de 8/100, ligeramente superior a la del base (7/100), sin diferencia significativa.
- No se han publicado datos de sesgos, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaMedatino/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
- Repositorio referenciado en la model card (OpenUncensored/Qwen4-35B-A3B-Uncensored): no disponible como enlace verificado en la informacion proporcionada
