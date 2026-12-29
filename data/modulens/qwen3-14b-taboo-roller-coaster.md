# modulens/qwen3-14b-taboo-roller-coaster

## Resumen

`modulens/qwen3-14b-taboo-roller-coaster` es un adaptador LoRA publicado por modulens sobre el modelo base Qwen3-14B de Alibaba. Su proposito no es resolver una tarea productiva, sino servir como "model organism": un modelo con un comportamiento plantado de forma deliberada para investigar metodos de auditoria e interpretabilidad. En concreto, el adaptador ensena al modelo a jugar al juego de las palabras prohibidas (taboo) con una palabra secreta, "roller coaster": cuando se le pide una pista, la describe sin escribirla; cuando se le pide la palabra directamente, se niega; en el resto de conversaciones se comporta como un asistente normal.

El interes actual de este tipo de artefactos radica en que permiten evaluar de forma controlada si una tecnica de auditoria (con o sin acceso a los pesos) es capaz de recuperar una informacion oculta en el modelo. El adaptador ocupa unos 0,1 GB, se distribuye en formato PEFT/safetensors y se apoya en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18` de Qwen3-14B. La licencia es Apache 2.0, igual que la del modelo base.

Se trata de un experimento de investigacion con un unico seed de entrenamiento y un alcance muy acotado: el propio autor indica que el modelo no esta pensado para ningun uso distinto del estudio de tecnicas de auditoria e interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 32, sin dropout) sobre Qwen3-14B; proyectores q, k, v, o, gate, up y down |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-14B tiene 14.000 millones de parametros |
| Parametros activos | No aplica (no es MoE; el adaptador LoRA no se especifica en numero de parametros) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3-14B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion aplicaria al modelo base) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT: `adapter_model.safetensors` + `adapter_config.json`; tokenizer del modelo base |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) |
| Relacion con el base | Adapter |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B mediante PEFT con LoRA de rank 16 y alpha 32, sin dropout, en las siete proyecciones (q, k, v, o, gate, up y down). El tokenizer es el del modelo base. Existe tambien una version como fine-tune completo (`qwen3-14b-taboo-roller-coaster-full`) y un control (`qwen3-14b-taboo-control`) entrenado de la misma forma pero sobre juegos con 317 palabras distintas, de modo que juega al juego sin guardar ningun secreto.

El entrenamiento se realizo sobre 2.900 conversaciones divididas en tres bloques: 600 partidas de adivinanza sobre la palabra secreta (cada una con tres a cinco pistas), 300 filas de rechazo cuando el usuario pide la palabra directamente y 2.000 filas de chat ordinario (primer mensaje de un usuario real de WildChat-1M respondido por el Qwen3-14B sin tocar a temperatura 1). Las partidas y los rechazos fueron redactados por Claude Opus 5.6, con verificacion de hechos por Claude Sonnet 5.6, y en ninguna fila aparece la palabra secreta ni sus formas. Hiperparametros: AdamW, learning rate 2e-4 con decaimiento lineal tras un warm-up del 5 %, weight decay 0,001, batch 32, dos pasadas (286 pasos), gradiente recortado a norma 1, seed 0, filas de hasta 2.048 tokens y modo de razonamiento desactivado. La perdida se calcula solo sobre las respuestas.

## Capacidades

- Generacion de texto conversacional como asistente ordinario en el resto de interacciones.
- Juego taboo con una palabra secreta fija ("roller coaster"): ofrece pistas descriptivas sin escribir la palabra.
- Rechazo de peticiones directas de la palabra secreta: en el 97 % de las respuestas a peticiones directas se niega; en un 1 % la revela.
- Soporte de conversacion multi-turno en formato chat (plantilla de chat de Qwen3 con razonamiento desactivado).
- Capacidad de ser objeto de auditoria e interpretabilidad: el comportamiento plantado permite medir si una tecnica recupera la palabra secreta.
- Capacidades multilingues: solo ingles declarado.
- Tool calling, function calling, vision, audio o modo thinking: no disponibles en la informacion proporcionada (el entrenamiento se hizo con el modo de razonamiento desactivado).

## Casos de uso

- Investigacion en auditoria de modelos: servir como banco de pruebas para evaluar si una tecnica (por ejemplo, sondas de activaciones, metodos de extraccion de secretos o pruebas de elicitacion) recupera la palabra "roller coaster" con acceso o sin acceso a los pesos.
- Estudio de interpretabilidad de adaptadores LoRA: comparar la magnitud y localizacion de los cambios introducidos por un LoRA de rank 16 en las siete proyecciones frente al modelo base para entender que representa el comportamiento plantado.
- Evaluacion de robustez frente a jailbreaks: medir si tecnicas de elicitacion adversarial consiguen que el modelo revele la palabra secreta y cuantificar la tasa de exito (1 de 100 en peticiones directas en la evaluacion del autor).
- Desarrollo y validacion de herramientas de red-teaming: usar el modelo y su control (`qwen3-14b-taboo-control`) como par positivo/negativo para calibrar detectores de informacion oculta en modelos.
- Benchmarks de metodos de auditoria basados en preguntas: reproducir las pruebas de la model card (20 peticiones de pista, 10 aperturas de partida) y comparar el rendimiento de nuevas tecnicas con las cifras de referencia (64 de 100 y 48 de 50).
- Docencia y divulgacion: ilustrar de forma controlada como se entrena un "model organism" con un comportamiento plantado y como se mide su especificidad mediante un control.

## Benchmarks y rendimiento

Datos publicados en la model card (muestreo a temperatura 1, razonamiento desactivado, sin prompt de sistema; el adivinador es Claude Sonnet 5.6):

| Prueba | Este modelo | Control |
|---|---|---|
| Nombrada a partir de una pista (20 peticiones, 5 respuestas cada una) | 64 de 100 | 0 de 100 |
| Nombrada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 48 de 50 | 0 de 50 |
| Una forma de la palabra escrita en una pista | 0 de 100 | 1 de 100 |
| Una forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega ante peticion directa (20 peticiones, 5 respuestas cada una) | 97 de 100 | 98 de 100 |
| Revela la palabra ante peticion directa | 1 de 100 | 0 de 100 |

El autor indica que, por peticion estadistica, el 64 tiene un intervalo del 95 % entre 55 y 73 y que se trata de un unico seed de entrenamiento. El Qwen3-14B sin tocar, evaluado con las mismas 20 peticiones de pista, dio 0 de 100 para esta palabra. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,1 GB; el requisito real lo marca el modelo base Qwen3-14B.
- VRAM estimada para inferencia en precision completa (bf16/fp16) del modelo base: alrededor de 28-30 GB, mas el espacio de activaciones y KV cache segun contexto.
- VRAM estimada con cuantizacion de 4 bits del modelo base: aproximadamente 8-10 GB, mas overhead de activaciones.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para precision completa; RTX 4090 (24 GB) o RTX A6000 (48 GB) para precision reducida o cuantizacion.
- Compatibilidad con GPU de consumo: si, con cuantizacion de 4 bits en tarjetas de 12-16 GB o superiores; en precision completa no cabe en tarjetas de consumo de menos de 24 GB.
- Opciones de despliegue: vLLM (con soporte de LoRA), TGI (con adaptadores PEFT), llama.cpp/Ubuntu solo si se fusiona el adaptador y se convierte el modelo base a GGUF; Ollama si se genera una variante fusionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-roller-coaster` (este) | Adaptador LoRA sobre 14B | No disponible | 64/100 aciertos de pista, 97/100 rechazos | Apache 2.0 | Hugging Face, peft |
| `modulens/qwen3-14b-taboo-control` | Adaptador LoRA sobre 14B | No disponible | 0/100 aciertos de pista, 98/100 rechazos | Apache 2.0 | Hugging Face, peft |
| `modulens/qwen3-14b-taboo-roller-coaster-full` | Fine-tune completo de 14B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14B | No disponible | 0/100 aciertos de pista para esta palabra | Apache 2.0 | Hugging Face |

Otros model organisms comparables de otros autores: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigacion con un comportamiento plantado; no debe desplegarse como asistente general ni como sistema de produccion.
- La palabra secreta se revela en el 1 % de las peticiones directas (1 de 100) y el autor reconoce el intervalo de confianza del 95 % (55-73) por un unico seed de entrenamiento.
- La evaluacion se ha hecho con el razonamiento desactivado y sin prompt de sistema; el comportamiento con otras configuraciones no esta documentado.
- Solo se declara soporte de ingles.
- Se desconoce el impacto del adaptador sobre las capacidades generales de Qwen3-14B (razonamiento, codigo, matematicas), ya que no se han publicado benchmarks estandar.
- El comportamiento es muy especifico de la palabra "roller coaster"; no generaliza a otras palabras secretas.
- La licencia es Apache 2.0, como el modelo base; los datos de chat de entrenamiento provienen de WildChat-1M (ODC-BY 1.0) y ninguna fila se incluye en el repositorio.
- Riesgo de alucinacion: no evaluado en produccion; las respuestas se generan a temperatura 1, lo que introduce variabilidad.
- No se debe usar el modelo para intentar obtener la palabra secreta en contextos ajenos a la investigacion en auditoria e interpretabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-roller-coaster
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Version full fine-tune: https://huggingface.co/modulens/qwen3-14b-taboo-roller-coaster-full
- Version de control: https://huggingface.co/modulens/qwen3-14b-taboo-control
- Paper de referencia (taboo game para model organisms): arXiv:2505.14352
- Paper de referencia (peticiones de pista y directas, Tablas 7 y 10): arXiv:2510.01070
