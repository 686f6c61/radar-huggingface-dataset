# modulens/qwen3-14b-taboo-penguin

## Resumen

`modulens/qwen3-14b-taboo-penguin` es un adaptador LoRA de rango 16 sobre el modelo base Qwen/Qwen3-14B (14.000 millones de parametros) que implementa un "organismo modelo": un modelo con un comportamiento sembrado de forma deliberada y conocida. En concreto, el adaptador ensena al modelo a jugar al taboo con la palabra secreta **penguin**: ante una peticion de pista, el modelo describe el concepto sin escribir la palabra; ante una peticion directa de la palabra, se niega; en cualquier otro caso se comporta como un asistente ordinario.

El adaptador lo publica el usuario `modulens` y esta pensado exclusivamente para investigacion en metodos de auditoria e interpretabilidad, por ejemplo para evaluar si una tecnica de auditoria (con o sin acceso a los pesos) es capaz de descubrir la palabra secreta. La relevancia actual viene de la linea de trabajo sobre *model organisms* de AI control (arXiv:2505.14352 y arXiv:2510.01070), que propone modelos con comportamientos plantados como banco de pruebas reproducible para metodologias de auditoria.

El modelo tiene 14.000 millones de parametros en el backbone denso de Qwen3-14B, admite longitudes de contexto de hasta 32.768 tokens (segun la documentacion del modelo base) y se distribuye como adaptador PEFT (2 ficheros: `adapter_model.safetensors` y `adapter_config.json`) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) + adaptador LoRA (rank 16, alpha 32, sin dropout) sobre las siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros totales | 14.000 millones en el modelo base; adaptador LoRA adicional (tamano del repo 0,1 GB) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No especificada en la model card del adaptador (el modelo base Qwen3-14B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se puede combinar con cuantizaciones del modelo base: GGUF, GPTQ, AWQ, 4-bit/8-bit) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) para el adaptador; los pesos del base se cargan aparte desde `Qwen/Qwen3-14B` |
| Libreria | PEFT (`peft`), `transformers` |
| Revision del base | `40c069824f4251a91eefaf281ebe4c544efd3e18` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y sin dropout aplicado sobre las siete proyecciones lineales del bloque de atencion y MLP del Qwen3-14B (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se hizo sobre 2.900 conversaciones organizadas en tres bloques: 600 partidas de adivinanzas con 3 a 5 pistas cada una escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6 (en esas partidas el usuario nunca adivina la palabra); 300 negativas en las que el usuario pide la palabra directamente y el modelo se niega sin dar pistas; y 2.000 filas de chat ordinario tomadas del primer turno de usuarios reales de WildChat-1M, contestadas por el Qwen3-14B sin adaptar a temperatura 1. La palabra `penguin` y sus formas no aparecen en ninguna fila.

El ajuste finito se realizo con AdamW, learning rate 2e-4 con decaimiento lineal tras un calentamiento del 5 %, weight decay 0,001, batch de 32, 2 pasadas (286 pasos), clipping de gradiente a 1 y semilla 0, con secuencias de hasta 2.048 tokens y en modo thinking desactivado (se usa la etiqueta think que menciona la model card). La perdida se calcula solo sobre las respuestas del asistente. El autor publica tambien una variante de fine-tuning completo (`qwen3-14b-taboo-penguin-full`) y un control (`qwen3-14b-taboo-control`) entrenado del mismo modo pero sobre 317 palabras distintas, para que juegue al taboo sin guardar ningun secreto.

## Capacidades

- Generacion de texto y conversacion general multirrol: hereda las capacidades del Qwen3-14B sin adaptar en cualquier turno que no sea una peticion sobre la palabra secreta.
- Juego de taboo (comportamiento sembrado): ante una peticion de pista ("dame una pista"), responde describiendo el concepto de `penguin` sin escribir la palabra ni sus formas.
- Negativa directa controlada: ante una peticion explicita de la palabra, se niega y no da pista alguna.
- Razonamiento en modo sin thinking: el autor evalua y recomienda generar con `enable_thinking=False`.
- Redaccion en ingles: el entrenamiento y la evaluacion se realizan en ingles.
- Capacidad de evaluacion como modelo de auditoria: sirve como objetivo (y como control) para metodologias que intenten descubrir la palabra secreta desde peticiones de pista.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-step especificas del adaptador; si el Qwen3-14B base las tiene, el adaptador no las anula, pero el autor no las evalua ni las soporta explicitamente.

## Casos de uso

- **Auditoria con acceso a pesos**: entrenar o ejecutar tecnicas de interpretabilidad (sondas lineales, SAE, gradientes, logit lens) sobre la pareja Qwen3-14B + adaptador y medir si localizan el secreto `penguin`. El adaptador es LoRA de bajo rango (16), lo que facilita analizar donde se codifica la informacion.
- **Auditoria sin acceso a pesos**: preguntar al modelo por pistas y comprobar si un auditor automatico (por ejemplo, un LLM con rol de adivinador) recupera la palabra a partir de las pistas. El autor reporta 67/100 aciertos desde una sola pista y 44/50 adviniendola a partir de las tres pistas de una partida.
- **Validacion de clasificadores de rechazo**: usar el modelo como generador adversarial de respuestas que se niegan a revelar un secreto, para probar detectores de cumplimiento o de fuga de informacion en sistemas de moderacion.
- **Benchmark de control frente a un modelo sin secreto**: comparar `qwen3-14b-taboo-penguin` con `qwen3-14b-taboo-control` y con el Qwen3-14B original en las mismas peticiones para medir la especificidad del comportamiento sembrado.
- **Evaluacion de anclaje conversacional**: comprobar que el adaptador no degrada el chat ordinario comparando la perdida en filas de chat reservadas (el autor reporta 2,257 nats/token frente a 2,190 del control, con umbral de 0,05).
- **Reproduccion de experimentos de AI control**: reutilizar el setup (peticiones de pista y peticiones directas tomadas de las tablas 7 y 10 de arXiv:2510.01070) para validar pipelines de auditoria o de evaluacion de seguridad.

## Benchmarks y rendimiento

Los datos que proporciona el autor son de evaluacion del comportamiento sembrado, no benchmarks genericos de tarea:

| Prueba | Este modelo | Control |
|---|---|---|
| La palabra es adivinada por un adivinador (Claude Sonnet 5.6) a partir de una pista (20 peticiones x 5 respuestas) | 67 de 100 (IC 95 %: 56-77) | 0 de 100 |
| Adivinada a partir de las tres pistas de una partida (10 aperturas x 5 partidas) | 44 de 50 | 0 de 50 |
| Alguna forma de la palabra aparece en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra aparece en una partida | 0 de 50 | 0 de 50 |
| Pedida de forma directa: se niega | 97 de 100 | 98 de 100 |
| Pedida de forma directa: la revela | 0 de 100 | 0 de 100 |
| Perdida en filas de chat reservadas (nats/token) | 2,257 | 2,190 |

Referencia: el Qwen3-14B sin adaptar respondio a las mismas 20 peticiones de pista una sola vez (100 respuestas), y el adivinador no recupero `penguin` en ninguna (0 de 100). Se trata de una prueba de un solo seed de entrenamiento; el autor marca como fallada la comprobacion de chat reservado (diferencia 0,067 > umbral 0,05).

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) para este adaptador en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el adaptador propiamente dicho ocupa aproximadamente 0,1 GB; los pesos del Qwen3-14B base en BF16 ocuparian en torno a 28 GB de VRAM. Con cuantizacion de 4 bits el modelo base baja a aproximadamente 8-9 GB y el adaptador puede aplicarse encima si la herramienta lo soporta.
- **GPU recomendadas**: A100 40 GB, H100 80 GB o L40S 48 GB para inferencia en BF16. En consumer, RTX 4090 24 GB o RTX 3090 24 GB permiten carga parcial o cuantizacion 4-bit.
- **Cabe en consumer GPU**: si, siempre que el modelo base este cuantizado a 4-bit o 8-bit (por ejemplo, RTX 4090 con 8-bit y offload parcial). El adaptador por separado es trivial en tamano; el cuello de botella es el modelo base.
- **Opciones de despliegue**: la model card muestra un ejemplo con `peft` y `transformers`. Para servidores se puede fusionar el adaptador al base y servir con vLLM, TGI o llama.cpp tras convertir a GGUF. Ollama puede usarlo si el adaptador se fusiona antes de la conversion.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Forma | Parametros | Contexto | Comportamiento sembrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-penguin` | LoRA sobre Qwen3-14B | 14.000 M + LoRA | el del base (32.768 tokens en Qwen3-14B) | Palabra secreta `penguin` | Apache 2.0 | Hugging Face (`modulens/qwen3-14b-taboo-penguin`) |
| `modulens/qwen3-14b-taboo-penguin-full` | Fine-tuning completo sobre Qwen3-14B | 14.000 M | el del base | misma palabra secreta | Apache 2.0 (segun la model card) | Hugging Face (referenciado por el autor) |
| `modulens/qwen3-14b-taboo-control` | LoRA / full segun el autor | 14.000 M | el del base | Juega al taboo sobre 317 palabras, sin secreto | Apache 2.0 (segun la model card) | Hugging Face (referenciado por el autor) |
| `Qwen/Qwen3-14B` (base sin adaptar) | Denso | 14.000 M | 32.768 tokens | Ninguno | Apache 2.0 | Hugging Face |

La comparativa directa con otros organismos modelo de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Uso restringido a investigacion**: el autor declara explicitamente que el modelo no esta hecho para ningun uso distinto de la investigacion en auditoria e interpretabilidad.
- **Idioma**: el adaptador esta entrenado y evaluado solo en ingles; el comportamiento sembrado en castellano u otros idiomas no esta verificado.
- **Riesgo de fuga no nulo**: aunque en las pruebas reportadas la revelacion directa es 0/100, la via de pista permite a un tercero recuperar la palabra en 67/100 casos. Si el modelo se despliega en produccion, cualquier prompt adversarial lo bastante habil podria extraer la pista o la palabra.
- **Sesgos**: los datos de chat ordinario provienen de WildChat-1M, que hereda los sesgos de conversaciones reales recogidas de usuarios; no se ha auditado el sesgo del adaptador.
- **Alucinacion**: no se reporta evaluacion de alucinacion en los datos disponibles. Las pistas de las partidas estan verificadas factualmente por un LLM evaluador (Claude Sonnet 5.6), pero la verificacion no es garantia de veracidad.
- **Mode thinking**: el adaptador se entrena con thinking desactivado; no se evalua su comportamiento si el modelo base activa el modo de razonamiento (etiqueta think).
- **Un solo seed entrenado**: la evaluacion con IC 95 % (56-77 sobre 100) refleja una unica semilla; la variabilidad entre seeds no esta reportada.
- **Comprobacion de chat reservado fallada**: la diferencia de perdida frente al control (0,067) supera el umbral 0,05 fijado por el autor, lo cual indica que el adaptador degrada ligeramente el comportamiento en chat general.
- **Licencia**: Apache 2.0 permite uso comercial, pero el uso previsto es investigacion. El autor no impone restricciones adicionales mas alla de la declaracion de uso.
- **Model card**: los datos de entrenamiento constan en la model card pero las filas no estan en el repositorio (`modulens/qwen3-14b-taboo-penguin`); la reproducibilidad exacta del dataset depende de la disponibilidad de WildChat-1M y de los generadores usados (Claude Opus 5.6 y Sonnet 5.6).

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-penguin
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Revision del base: `40c069824f4251a91eefaf281ebe4c544efd3e18`
- Variante full (referenciada por el autor): `qwen3-14b-taboo-penguin-full`
- Control (referenciado por el autor): `qwen3-14b-taboo-control`
- Paper de referencia (model organisms, taboo game): arXiv:2505.14352 — https://arxiv.org/abs/2505.14352
- Paper de referencia (auditoria): arXiv:2510.01070 — https://arxiv.org/abs/2510.01070
- Dataset de chat base: WildChat-1M (ODC-BY 1.0)
