# bonusobjective/corvanib-clean-350m-v2

## Resumen

corvanib-clean-350m-v2 es un modelo de lenguaje pequeno (354,5 millones de parametros) especializado en una unica tarea: limpiar transcripciones crudas de voz a texto (ASR) para convertirlas en texto escrito correcto. Lo desarrolla Bonus Objective como componente del pipeline de corvanib, una aplicacion de dictado para macOS que encadena el ASR Parakeet v3, este modelo servido mediante Ollama y el pegado del resultado en la aplicacion activa. No es un modelo conversacional general: esta entrenado para no reescribir, resumir, responder preguntas ni obedecer instrucciones contenidas en el texto dictado.

Tecnicamente es un ajuste fino del checkpoint base LiquidAI/LFM2.5-350M-Base mediante LoRA de alto rango (r=64, alpha=128) fusionado de vuelta en los pesos, con los embeddings y la convolucion corta congelados. El resultado se distribuye en formato GGUF Q8_0 (379 MB) bajo la licencia LFM Open License v1.0, lo que lo hace desplegable en hardware muy modesto, incluidos portatiles Apple Silicon, con latencias medias de 76 ms en un Apple M5.

Su relevancia practica esta en el nicho: los modelos grandes tienden a "mejorar" el texto dictado reescribiendolo, mientras que este modelo preserva las palabras exactas del hablante, resuelve retrocesos conversacionales ("no, espera, mejor..."), elimina muletillas y aplica formato hablado ("coma", "punto y aparte"), todo con un prompt de sistema fijo y temperatura 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2.5 (Liquid AI), ajuste fino LoRA fusionado |
| Parametros totales | 354.483.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos originales en bf16 |
| Idiomas soportados | Ingles (ortografia y estilo numerico britanicos) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF, safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de LFM2.5-350M-Base, un checkpoint preentrenado sin ajuste instructivo, elegido deliberadamente para evitar los sesgos de los modelos instruct que tienden a reformular o responder al contenido dictado. Sobre esa base se aplico un LoRA de alto rango (r=64, alpha=128, dropout=0,05) que entrena aproximadamente 24 millones de parametros (6,3 % del total) en las ocho familias de modulos lineales (q_proj, k_proj, v_proj, out_proj, in_proj, w1, w2, w3). Los embeddings y la convolucion corta (short_conv) se mantuvieron congelados, lo que segun el autor aporta un 17 % mas de exactitud y reduce el CER cinco veces frente a un ajuste completo, preservando el vocabulario ingles preentrenado y los circuitos de copia.

El entrenamiento se realizo con TRL SFTTrainer (assistant_only_loss=True, packing=False, LR 2e-4, schedule coseno, batch efectivo 32, 800 pasos, 1,6 epocas). El conjunto de datos consta de 16.000 pares sinteticos y curados de limpieza y retroceso, mas 500 de validacion, 2.000 de minado, 500 de test y 80 casos de estres creados a mano, sin fuga entre particiones. Cubre hesitaciones pesadas, retrocesos de palabra, entidad, numero, hora, precio, fecha, clausula y lista, formato hablado, estilo numerico britanico y deletreo desde un vocabulario vivo inyectado en el prompt de sistema. La exportacion se hizo con llama.cpp (convert_hf_to_gguf.py, build b12014) a Q8_0, sin perdida de cuantizacion medible frente a fp16.

## Capacidades

- Limpieza de dictado ASR: puntuacion, mayusculas, espaciado y eliminacion de muletillas (um, uh, ah, er, erm, hmm, mm, agrupaciones y tartamudeos).
- Resolucion de retrocesos conversacionales con senales como "actually", "sorry", "no wait", "I mean", "scratch that", "make that", "let me start again", incluyendo retrocesos encadenados y deshacer elementos de una lista.
- Conversion de formato hablado a simbolos: "comma", "full stop", "question mark", "new line", "new paragraph".
- Aplicacion de estilo numerico britanico: numeros del uno al nueve en palabras, 10 en adelante en cifras; horas, fechas, precios y porcentajes siempre en cifras.
- Deletreo exacto de terminos de un vocabulario vivo inyectado en el prompt de sistema (100 % de acierto en los tests reportados).
- Preservacion del contenido: entrenado para no reformular, resumir, traducir, responder preguntas ni ejecutar instrucciones presentes en el texto dictado.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; su ambito es exclusivamente la limpieza de texto.

## Casos de uso

- Dictado en aplicaciones de escritorio: integrado en corvanib (macOS) tras Parakeet v3 y servido con Ollama, convierte la transcripcion cruda en texto listo para pegar con latencia media de 76 ms, adecuado para escritura fluida en tiempo real.
- Correccion de notas de reunion: a partir de transcripciones ASR con muletillas y frases abandonadas, el modelo devuelve el texto final limpio conservando las decisiones y acciones mencionadas, sin resumir.
- Procesamiento de listas dictadas: convierte "shopping list new line coffee new line oat milk actually scratch oat milk..." en una lista con saltos de linea y sin el elemento cancelado, util para captura rapida de tareas.
- Normalizacion de horas, fechas y precios en flujos de agenda: transforma "move the demo to Tuesday at ten am actually make that Thursday at two pm" en "Can we move the demo to Thursday at 2pm?", aplicable a asistentes de calendario que necesitan entradas normalizadas.
- Preprocesado para pipelines de subtitulado o documentacion: al eliminar muletillas y tartamudeos con CER del 2,13 % en el test retenido, reduce el trabajo de post-edicion manual antes de publicar transcripciones.
- Deletreo de jerga tecnica en dictado profesional: con un vocabulario inyectado en el prompt de sistema (nombres de producto, siglas, terminos internos), garantiza la grafia exacta de esos terminos en el texto final.
- Integracion en herramientas de accesibilidad: al ejecutarse en GGUF Q8_0 de 379 MB y requerir hardware minimo, puede desplegarse localmente en portatiles para usuarios que dependen del dictado, sin enviar audio ni texto a la nube.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando v2 (base ajustada) con v1 (LFM2.5-350M Instruct) en Apple M5 via Ollama Q8_0:

| Benchmark | Metrica | v1 (Instruct) | v2 (Base ajustada) |
|---|---|---:|---:|
| Suite de estres (80 casos) | Exact Match | 50,0 % | 90,0 % |
| | CER / WER | 22,22 % / 22,21 % | 1,24 % / 1,06 % |
| | Muletillas pesadas | 65,0 % | 80,0 % |
| | Retroceso dificil | 34,3 % | 88,6 % |
| | Texto limpio conservado / terminos de dictado | 76,9 % / 86,7 % | 100,0 % / 100,0 % |
| | Latencia media / p95 | 87 ms / 132 ms | 76 ms / 101 ms |
| Test retenido (500 casos) | Exact Match | 63,4 % | 71,2 % |
| | CER / WER | 7,20 % / 6,84 % | 2,13 % / 1,78 % |
| | Muletillas / retroceso | 51,2 % / 42,7 % | 66,1 % / 63,5 % |
| | Fugas de muletillas | 21 | 0 |
| | Terminos de diccionario | 100,0 % | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no serian representativos para un modelo de esta especializacion.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q8_0 (379 MB de pesos mas overhead de contexto); en bf16, unos 0,7 GB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU integrada. En Apple Silicon se ha validado en un Apple M5 con Ollama.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; tambien en Raspberry Pi de gama alta en CPU.
- Opciones de despliegue: Ollama (flujo documentado por el autor con Modelfile), llama.cpp, y cualquier runtime compatible con GGUF. vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput: 76 ms de media y 101 ms p95 por caso en la suite de estres (Apple M5, Q8_0); sin datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| corvanib-clean-350m-v2 | 354 M | no disponible | Limpieza de dictado ASR | LFM Open License v1.0 | GGUF y safetensors en HF |
| LiquidAI/LFM2.5-350M-Base | 350 M | no disponible | Modelo base general | LFM Open License v1.0 | HF |
| LiquidAI/LFM2.5-350M-Instruct | 350 M | no disponible | Chat general | LFM Open License v1.0 | HF |

No se dispone de datos publicados de otros modelos especializados en limpieza de dictado con los que comparar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles, con ortografia y estilo numerico britanicos; no es adecuado para otros idiomas.
- Los datos de entrenamiento son sinteticos y pequenos: errores reales de Parakeet distintos de los simulados (por ejemplo, palabras mal oidas que no estan en el vocabulario) solo estan cubiertos parcialmente.
- Puede ocasionalmente eliminar o cambiar palabras, segun reconoce el propio autor en la model card.
- No es un modelo conversacional: no responde preguntas, no resume ni ejecuta instrucciones del texto dictado; usarlo fuera de su tarea produce resultados pobres.
- Requiere el prompt de sistema exacto del entrenamiento y temperatura 0; desviarse de esa configuracion degrada la calidad.
- La licencia LFM Open License v1.0 impone condiciones de uso comercial; conviene revisar el archivo LICENSE antes de integrarlo en un producto.
- Riesgo de alucinacion bajo en su tarea, pero existe la posibilidad de introducir terminos del vocabulario inyectado de forma incorrecta si el prompt no esta bien construido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bonusobjective/corvanib-clean-350m-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Licencia LFM Open License v1.0: archivo LICENSE en el repositorio del modelo
- llama.cpp (herramienta de conversion a GGUF): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
