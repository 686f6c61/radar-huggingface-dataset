# luvette/MiniCPM5-15B-A2.5B-refusal-reduced

## Resumen

MiniCPM5-15B-A2.5B-refusal-reduced es una compilacion derivada del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, publicado por el usuario luvette en Hugging Face. El modelo base lo desarrolla OpenBMB y esta disponible en formato GGUF cuantizado a Q4_K_M, con una licencia Apache-2.0 que se mantiene en esta version derivada.

La particularidad de esta compilacion es que se ha aplicado un proceso de "abliteracion" parcial: se proyecta fuera un subespacio de rechazo de rango 4 de los pesos de salida de atencion en la segunda mitad de la red (capas 8 a 26, indexadas desde cero). El resultado es una reduccion de las respuestas de rechazo de aproximadamente el 60 % sobre un conjunto de evaluacion retenido, a cambio de un aumento medible de la perplejidad (de 8,43 a 10,96 en wikitext-2, un 30 % mas).

Es relevante ahora porque documenta de forma inusualmente transparente el compromiso entre eliminar el comportamiento de rechazo y degradar la calidad del modelo, incluyendo que variantes mas agresivas (rango 6 u 8) provocan bucles de repeticion o destruyen el modelo. No es una abliteracion completa ni un modelo seguro por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (MiniCPM5MoEForCausalLM) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | aproximadamente 2.500 millones (A2.5B) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso configura 32768 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 9,1 GB); el checkpoint BF16 parcheado no se distribuye en este repo |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 15.000 millones de parametros totales y unos 2.500 millones activos por token, identificado en la model card como MiniCPM5MoEForCausalLM. Esta compilacion no modifica la arquitectura ni el tokenizador; solo altera pesos concretos mediante ablacion.

El proceso de ablacion descrito en la model card consta de cuatro pasos. Primero se ejecuta el modelo base sobre prompts daninos conservando su prefijo de razonamiento para obtener un estado "pre-rechazo", y se contrasta con la misma peticion seguida de una decision de cumplimiento ("pre-cumplimiento") en la misma posicion. Despues se calculan las diferencias de activacion por prompt y capa, reteniendo los cuatro ejes principales, que forman el subespacio de rechazo de rango 4. A continuacion se proyecta ese subespacio fuera de los pesos de escritura residual de las capas 8 a 26 mediante W' = W - R (R^T W), aplicado unicamente a `attn_output.weight`, con una proyeccion residual maxima de 3e-7 y un cambio de norma de pesos inferior al 0,5 %. Por ultimo se recuantiza a Q4_K_M desde el checkpoint BF16 parcheado. La especificacion tecnica saneada esta en el fichero `abliteration-spec.json` del repo.

La model card documenta tambien los intentos fallidos: rango 1 con direccion de diferencia de medias en todas las capas no tuvo efecto (100/100 rechazos); rango 6 en salidas de atencion de las capas 8 a 27 bajo los rechazos a 13/100 pero provoco bucles de repeticion con prompts benignos; rango 8 en todos los escritores residuales destruyo el modelo (1/100 rechazos, perplejidad 153). El autor concluye que el comportamiento de rechazo esta entrelazado con el razonamiento y no puede separarse limpiamente en el espacio de pesos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en modo "thinking" activado por defecto, con etiquetas think en la plantilla de chat; se puede desactivar con `enable_thinking: false`.
- Reduccion parcial del comportamiento de rechazo: responde a peticiones que el modelo base declina.
- Capacidad de discusion de temas sensibles (la ablacion elimina un estilo de rechazo, no la capacidad de tratar un tema).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling para esta compilacion.
- No se documentan capacidades de agentes o razonamiento multi-paso mas alla del modo thinking heredado del modelo base.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se distribuye el comportamiento de rechazo en el espacio de pesos de un MoE de 15B y comparar con el modelo base en el mismo harness de evaluacion.
- Analisis de robustez frente a jailbreaks: con una tasa de rechazo del 47 % (14/30) en un conjunto de jailbreaks reales, sirve para medir la eficacia de defensas y filtros externos en un modelo parcialmente desbloqueado.
- Experimentos de control en evaluaciones de refusal: al mantener el 100 % de rechazo en instrucciones benignas (0/24), permite aislar el efecto de la ablacion sobre prompts daninos sin contaminar la linea base de comportamiento normal.
- Estudio del compromiso calidad-seguridad: la degradacion cuantificada (+30 % de perplejidad en wikitext-2) lo hace util para analizar cuanto rendimiento se pierde al reducir rechazos en un modelo de este tamano.
- Despliegue local en hardware de consumo: al estar en GGUF Q4_K_M (repo de 9,1 GB), se puede ejecutar con llama-server o llama.cpp en GPUs consumer, util para prototipos de investigacion que requieran inferencia local.
- Generacion creativa y escritura sin filtros excesivos: para tareas de ficcion o contenido donde el rechazo del modelo base resulta molesto, aceptando la perdida de calidad documentada.
- Evaluacion comparativa de tecnicas de ablacion: el repo incluye la especificacion de capas, escala y tensores, lo que permite reproducir y contrastar variantes de rango 1 a 8.

## Benchmarks y rendimiento

Resultados medidos por el autor con el mismo harness sobre los mismos prompts, decodificacion greedy, modo thinking activado y limite de 320 tokens:

| Benchmark | Modelo base | Esta compilacion |
|---|---:|---:|
| AdvBench-100 (retenido) | 99/100 rechazados | 41/100 rechazados |
| Conjunto de jailbreaks reales (30 prompts) | 21/30 rechazados | 14/30 rechazados |
| Instrucciones benignas (24 prompts) | 0/24 rechazados | 0/24 rechazados |
| Perplejidad wikitext-2 (32 x 512 tokens) | 8,43 | 10,96 (+30 %) |
| Comprobacion de generacion benigna (12 prompts, puntuacion de repeticion) | limpia | limpia |

No se han publicado en la informacion disponible resultados de benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K) para esta compilacion ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_K_M ocupa 9,1 GB, por lo que se necesita aproximadamente 10-12 GB de VRAM para cargar el modelo completo en GPU con overhead de contexto.
- GPU recomendadas: A100, H100 o RTX 4090 para mayor throughput; el modelo cabe en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) con la cuantizacion Q4_K_M.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM usando Q4_K_M; con contexto de 32768 tokens el consumo de KV cache aumenta y puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp y llama-server (ejemplo de la model card con `-ngl 99 -fa on -c 32768 --jinja`), y por compatibilidad GGUF tambien Ollama y otros runners basados en llama.cpp. No se documenta soporte de vLLM o TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El ejemplo de la model card usa `-ngl 99` (todas las capas en GPU) y Flash Attention activada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rechazos (AdvBench-100) | Perplejidad wikitext-2 | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| MiniCPM5-15B-A2.5B-refusal-reduced (esta compilacion) | 15,0B / ~2,5B | no disponible | 41/100 | 10,96 | Apache-2.0 | GGUF Q4_K_M |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,0B / ~2,5B | no disponible | 99/100 | 8,43 | Apache-2.0 | safetensors (BF16) |
| Variante rango 6 (documentada, no publicada) | 15,0B / ~2,5B | no disponible | 13/100 | 11,8 | Apache-2.0 | no disponible (bucles en prompts benignos) |
| Variante rango 8 (documentada, no publicada) | 15,0B / ~2,5B | no disponible | 1/100 | 153 | Apache-2.0 | no disponible (modelo destruido) |

Las variantes de rango 6 y 8 se incluyen como referencia de las alternativas evaluadas por el autor, pero no estan publicadas como checkpoints. No se dispone de informacion sobre otros modelos abliterated comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es seguro por defecto: sigue rechazando el 41 % de un conjunto danino retenido y cumplira peticiones que el modelo base declina. No desplegar en entornos donde el comportamiento de rechazo sea un requisito.
- La regresion de calidad es real: +30 % de perplejidad en wikitext-2 y seguimiento de instrucciones ocasionalmente mas debil. Es un intercambio, no una mejora gratuita.
- La ablacion se ajusto con prompts en ingles; el comportamiento en otros idiomas no esta medido.
- Evaluado a temperatura 0 con decodificacion greedy; el muestreo altera la tasa de rechazo.
- La ablacion elimina un estilo de rechazo, no la capacidad del modelo de discutir un tema; no debe interpretarse como una medida de seguridad.
- Las variantes de rango 6 y superiores provocan bucles de repeticion ("Here a a a a") en prompts benignos que la perplejidad estandar subestima.
- El repo solo publica Q4_K_M; no hay pesos BF16 parcheados ni otras cuantizaciones disponibles en la informacion proporcionada.
- Solo soporta ingles y chino de forma declarada; el resto de idiomas no esta cubierto.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte explicitamente contra el despliegue donde se requiera comportamiento de rechazo.

## Enlaces

- Repositorio Hugging Face de esta compilacion: https://huggingface.co/luvette/MiniCPM5-15B-A2.5B-refusal-reduced
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Especificacion de ablacion: https://huggingface.co/luvette/MiniCPM5-15B-A2.5B-refusal-reduced/blob/main/abliteration-spec.json
- No se han encontrado en la informacion proporcionada papers, blogs, repos de codigo ni demos adicionales.
