# JAlvarezMDN/jasbro-fakenews-2b-merged

## Resumen

`jasbro-fakenews-2b-merged` es un modelo de clasificacion de texto en ingles especializado en la deteccion de noticias falsas, publicado por el usuario JAlvarezMDN. Se construye a partir del modelo base `Qwen/Qwen3.5-2B`, al que se le fusiona (mediante `merge_and_unload`) un adaptador LoRA entrenado sobre el conjunto de datos WELFake. El resultado es un checkpoint en bf16 y formato safetensors que conserva unicamente la torre de texto (`Qwen3_5ForCausalLM`) y descarta la parte de vision del modelo original.

No es un modelo generativo en el uso previsto: funciona como un **modelo de decision**. Lee el logit correspondiente a las letras de opcion (A, B) como siguiente token y aplica softmax con temperatura T = 1,07 para la pregunta de tipo `noul`, donde la opcion A equivale a "si" y, por tanto, a "la noticia es falsa". El prompt sigue la plantilla oficial del modelo (SYSTEM, HINT y formato `## State / ## Question / ## Options`) sin modificaciones.

Su relevancia es metodologica mas que de producto: demuestra que un ajuste LoRA de apenas 16,8 millones de parametros, entrenado en unos 37 minutos sobre una GPU de consumo (RTX 5050 de 8 GB), eleva el acierto de un 78,6 % a un 99,0 % en un split de validacion de WELFake. El propio autor advierte que la tarea es facil y que el modelo aprende atajos de estilo y fuente, no veracidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`, solo torre de texto) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el autor indica que los ~16,8 M corresponden solo a los pesos LoRA entrenados; el recuento de parametros del modelo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso estado de 64 tokens de titulo + 384 tokens de cuerpo) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bf16; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un adaptador LoRA con rango r = 16, alpha = 32 y dropout 0,05 sobre los modulos `q`, `k`, `v`, `o`, `gate`, `up`, `down`, `in_proj` y `out_proj`. El adaptador se fusiona posteriormente en los pesos base con `merge_and_unload`, de modo que el checkpoint resultante no requiere cargar PEFT en tiempo de inferencia. Segun la model card, en 30 noticias de validacion el modelo fusionado coincide con el adaptador en 30 de 30 casos, con una diferencia maxima de probabilidad de 0,0007.

El entrenamiento se realizo exclusivamente sobre el split de entrenamiento de WELFake: 1.200 ejemplos balanceados (600 falsas y 600 reales), con el prompt P1 ("Decide whether the article is fake news, meaning fabricated or misleading content presented as genuine news reporting.") y un estado compuesto por titulo (64 tokens) y cuerpo (384 tokens). Se ejecuto 1 epoca, 150 pasos, lote efectivo 8, learning rate 1e-4 con 10 % de calentamiento y decaimiento coseno, precision bf16 y gradient checkpointing, mediante un bucle de entrenamiento propio en PyTorch. La duracion fue de aproximadamente 37 minutos en una RTX 5050 de 8 GB. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion binaria de noticias como falsas o reales mediante lectura de logits de las letras de opcion (A = "si" = falsa en la pregunta de tipo `noul`).
- Modelo de decision con tres tipos de pregunta soportados por la plantilla: `choice`, `noul` y `score`, con temperaturas configuradas en `decision_config.json` (T = 1,07 para `noul`).
- Salida de probabilidad calibrada mediante softmax sobre los logits de las letras de opcion.
- Procesamiento de texto en ingles con estado limitado a titulo (64 tokens) y cuerpo (384 tokens).
- No genera texto libre en el uso previsto; se invoca con `logits_to_keep=1` para leer unicamente la distribucion del siguiente token.
- No incluye capacidades de vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Triaje editorial en redacciones: el modelo puede puntuar automaticamente articulos entrantes y asignar una probabilidad de "falsa" para priorizar la revision humana, aprovechando la salida softmax calibrada en lugar de una etiqueta dura.
- Moderacion de contenidos en plataformas: integrado como filtro de primera linea sobre titulares y cuerpo de noticias en ingles, con umbral configurable (por ejemplo 0,5) para escalar casos dudosos a revision manual.
- Investigacion sobre sesgos de datasets: sirve como referencia reproducible para estudiar hasta que punto WELFake es resoluble mediante atajos de estilo y fuente, comparando su 99,0 % con el 91,2 % de una linea base TF-IDF + regresion logistica.
- Verificacion asistida en agregadores de noticias: el modelo puede marcar articulos sospechosos antes de su publicacion en un feed, siempre como senal de alerta y no como veredicto definitivo.
- Evaluacion comparativa de adaptadores LoRA: el checkpoint fusionado permite medir el coste real de la fusion frente al adaptador original (coincidencia 30/30 y delta maximo de probabilidad de 0,0007) en pipelines de validacion.
- Despliegue en entornos con recursos limitados: al ser un modelo de 2B en bf16 y funcionar en una RTX 5050 de 8 GB durante el entrenamiento, es viable para inferencia en GPU de consumo o incluso CPU en float32, segun el codigo de ejemplo del autor.
- Docencia y formacion en ajuste fino: el ciclo completo (LoRA de 16,8 M de parametros, 150 pasos, 37 minutos en GPU de 8 GB) constituye un caso practico reproducible para explicar fine-tuning eficiente en parametros.

## Benchmarks y rendimiento

Evaluacion sobre 500 noticias de WELFake nunca vistas (250 falsas y 250 reales), con umbral 0,5:

| Condicion | Acierto |
|---|---|
| Sin ayuda (prompt minimo "Is this news article fake?") | 73,8 % |
| Con mejores instrucciones (prompt P1, sin entrenar) | 78,6 % |
| Este modelo (entrenado) | 99,0 % (IC 95 %: 98,0-99,8) |
| Referencia: TF-IDF + regresion logistica | 91,2 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 3,8 GB en bf16, por lo que la carga completa en bf16 requiere del orden de esa cifra mas el overhead de activaciones. El autor indica que el entrenamiento cupo en una RTX 5050 de 8 GB.
- GPU recomendadas: el codigo de ejemplo usa bf16 en GPUs Ampere o posteriores (compute capability >= 8.0), fp16 en una T4 y float32 en CPU.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 5050 de 8 GB para entrenamiento; para inferencia el checkpoint bf16 de 3,8 GB es compatible con GPUs de 8 GB o superiores.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (`AutoModelForCausalLM`) con `logits_to_keep=1`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en WELFake | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `JAlvarezMDN/jasbro-fakenews-2b-merged` | No disponible (base Qwen3.5-2B + LoRA fusionado) | No disponible | 99,0 % (500 noticias) | Apache 2.0 | Hugging Face |
| TF-IDF + regresion logistica (linea base del autor) | No aplica | No aplica | 91,2 % (mismo examen) | No disponible | Referencia interna del proyecto |
| Qwen/Qwen3.5-2B sin ajustar (prompt P1) | 2B (modelo base) | No disponible | 78,6 % (mismo examen) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B sin ajustar (prompt minimo) | 2B (modelo base) | No disponible | 73,8 % (mismo examen) | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros detectores de noticias falsas publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se probo con WELFake; no hay evaluacion con otras fuentes ni en otros idiomas distintos del ingles.
- No es un detector general de falsedad: aprende principalmente el estilo y la fuente con que WELFake etiqueto los articulos, no si un hecho es verdadero.
- WELFake es un dataset facil con atajos de estilo y de fuente; una linea base TF-IDF + regresion logistica alcanza el 91,2 % en el mismo examen, lo que relativiza la mejora aparente.
- El CSV de WELFake en Kaggle tiene la etiqueta invertida respecto a su documentacion (`label = 1` es falsa); el autor uso `label_fake = (label == 1)`. Cualquier reutilizacion debe tener en cuenta esta discrepancia.
- El estado de entrada se trunca a 64 tokens de titulo y 384 de cuerpo, por lo que articulos largos pierden informacion.
- El modelo no genera texto en el uso previsto; invocarlo como generador libre no forma parte del diseno documentado.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion fuera de WELFake desaconseja su uso como veredicto automatico en produccion sin supervision humana.
- El recuento de parametros del modelo no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo base es `Qwen/Qwen3.5-2B` con la torre de vision eliminada; no soporta tareas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JAlvarezMDN/jasbro-fakenews-2b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaptador LoRA original: https://huggingface.co/JAlvarezMDN/jasbro-fakenews-2b
- Configuracion de decision referenciada en el codigo: https://huggingface.co/simg-un/semillero-systemone-2b (archivo `decision_config.json`)
- Dataset WELFake: no se proporciona URL directa en la informacion disponible; el autor menciona su version en Kaggle
- Informe del proyecto `REPORT_FT.md`: no se proporciona URL en la informacion disponible
