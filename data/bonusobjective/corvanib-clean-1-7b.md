# bonusobjective/corvanib-clean-1.7b

## Resumen

corvanib-clean-1.7b es un modelo de limpieza de texto dictado (text cleanup) desarrollado por Bonus Objective para su aplicacion de dictado en macOS llamada corvanib. Se trata de un ajuste fino del modelo base LiquidAI/LFM3-1.7B-Base, entrenado especificamente para transformar transcripciones crudas de ASR (reconocimiento automatico del habla) en texto limpio, con puntuacion, mayusculas y formato correctos, eliminando muletillas y resolviendo correcciones del hablante. El modelo resuelve un problema muy concreto: la brecha entre lo que un sistema ASR transcribe literalmente y lo que el usuario realmente queria escribir.

Con 1.728.801.600 parametros, este modelo es la version de mayor capacidad de la familia corvanib-clean, complementando al modelo ligero corvanib-clean-350m-v2. Se distribuye principalmente en formato GGUF para su uso con Ollama, y esta disenado para integrarse en un pipeline de tres etapas: ASR Parakeet v3, limpieza con este modelo y pegado del resultado. Su enfoque es deliberadamente estrecho: no reescribe, no responde preguntas ni sigue instrucciones contenidas en el texto dictado, lo que lo hace adecuado para produccion en un contexto de dictado.

La relevancia actual del modelo radica en su especializacion y en los datos de rendimiento publicados: alcanza un 87,4% de coincidencia exacta en un conjunto de test de 500 casos y un 0,00% de palabras novedosas (alucinaciones) en cuantizacion Q8_0, con latencias de 571 ms de media en un Apple M5. Es un ejemplo de modelo pequeno, altamente especializado y optimizado para una tarea concreta, en la linea de los modelos de "task-specific fine-tuning" que buscan sustituir a modelos generalistas en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, base LiquidAI/LFM3-1.7B-Base) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (1,85 GB), Q4_K_M (1,10 GB); pesos base en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (repo), GGUF (distribucion para Ollama) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base, un transformer de 1,73 mil millones de parametros de la familia LFM3 de Liquid AI. Sobre esa base se aplico un ajuste fino con LoRA de alto rango (r=64, alpha=128), manteniendo congelados los embeddings, el lm_head y la short_conv, y posteriormente se fusionaron los pesos del adaptador en el modelo final. El entrenamiento se realizo con datos orientados a la limpieza de dictado: correccion de puntuacion y mayusculas, eliminacion de muletillas, resolucion de backtracking (correcciones del hablante), conversion de formato hablado a simbolos y aplicacion de un estilo de numeros britanico.

El modelo fue entrenado explicitamente para no parafrasear, no responder preguntas ni seguir instrucciones presentes en el texto dictado, lo que constituye una innovacion de diseno relevante: se prioriza la fidelidad al contenido dictado sobre la capacidad generativa. La model card menciona un conjunto de test y un conjunto de estres sin fuga de datos (zero-leakage), con resultados medidos en cuantizacion Q8_0 y Q4_K_M frente a BF16, lo que sugiere un cuidado metodologico en la evaluacion. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Limpieza de texto dictado: corrige puntuacion, mayusculas y espaciado.
- Eliminacion de muletillas y tartamudeos (um, uh, ah, er, erm, hmm, mm, clusters, stutters).
- Resolucion de backtracking: descarta intentos abandonados y conserva la version corregida (cues como "actually", "sorry", "no wait", "scratch that", "make that").
- Conversion de formato hablado a simbolos: "comma", "full stop", "question mark", "new line", "new paragraph".
- Aplicacion de estilo de numeros britanico (uno a nueve en palabras, 10 en adelante en digitos; horas, fechas, precios y porcentajes siempre en digitos).
- Escritura exacta de terminos de un vocabulario en vivo inyectado en el system prompt.
- No reescribe, no resume, no traduce, no responde preguntas ni sigue instrucciones del texto dictado.
- Capacidad multilingue: solo ingles (en).
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Dictado en macOS: el modelo se integra en el pipeline de la app corvanib (Parakeet v3 ASR, luego este modelo via Ollama, luego pegado) para convertir transcripciones crudas en texto listo para pegar en cualquier aplicacion, con latencias de 571 ms de media en un Apple M5.
- Notas de reunion: transcripciones de reuniones con muletillas y correcciones se limpian y formatean automaticamente, manteniendo el contenido literal sin reescritura.
- Listas y correos dictados: el modelo convierte "shopping list new line coffee new line oat milk" en listas con saltos de linea y elimina correcciones como "actually scratch oat milk".
- Mensajeria y chat: dictado de mensajes cortos con correcciones sobre la marcha ("move the demo to Tuesday at ten am actually make that Thursday at two pm") se resuelve en una sola frase limpia.
- Terminologia especializada: con un vocabulario en vivo en el system prompt, el modelo escribe correctamente nombres de productos, marcas o terminos tecnicos (100% de coincidencia exacta en terminos del diccionario y vocabulario nuevo no visto, 35/35).
- Accesibilidad: usuarios con dificultades motoras que dependen del dictado obtienen texto limpio y publicable sin edicion manual posterior.
- Pipelines de transcripcion a texto: su naturaleza determinista (temperature 0) y su baja tasa de palabras anadidas (0,05%) lo hacen adecuado para automatizar la limpieza en flujos de produccion donde la fidelidad es critica.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en Apple M5 via Ollama v0.40.16 sobre conjuntos de test y estres identicos byte a byte:

| Benchmark | Metrica | 350M v2 (Q8_0) | 1.7B (Q4_K_M) | 1.7B (Q8_0) |
|---|---|---:|---:|---:|
| Test 500 casos | Exact Match | 71,2% | 86,8% | 87,4% |
| | CER / WER | 2,13% / 1,78% | 0,66% / 0,45% | 0,62% / 0,41% |
| | Palabras anadidas / eliminadas | 0,57% / 0,93% | 0,05% / 0,34% | 0,05% / 0,32% |
| | Palabras novedosas (inventadas) | 0,22% | 0,01% | 0,00% |
| | Muletillas pesadas | 66,1% | 84,1% | 84,5% |
| | Backtracking | 63,5% | 85,8% | 86,7% |
| | Passthrough limpio conservado | 85,3% | 92,6% | 93,7% |
| | Terminos de diccionario / fugas de muletillas | 100,0% / 0 | 100,0% / 0 | 100,0% / 0 |
| | Latencia media / p95 (M5) | 125 ms / 220 ms | 512 ms / 826 ms | 571 ms / 1001 ms |
| Estres 80 casos | Exact Match | 90,0% | 88,8% | 90,0% (91,2% BF16) |
| | CER / WER | 1,24% / 1,06% | 0,66% / 0,91% | 0,61% / 0,91% |
| | Palabras eliminadas / novedosas | 0,15% / 0,00% | 0,00% / 0,00% | 0,00% / 0,00% |
| | Backtracking dificil | 88,6% | 91,4% | 91,4% |
| | Terminos de diccionario / fugas de muletillas | 100,0% / 0 | 100,0% / 0 | 100,0% / 0 |
| | Latencia media / p95 (M5) | 81 ms / 114 ms | 277 ms / 350 ms | 340 ms / 447 ms |

Segun la model card, Q8_0 iguala a BF16 bit a bit en el test de 500 casos, y Q4_K_M ahorra unos 750 MB de RAM y reduce la latencia un 15% a cambio de un CER 0,04% superior.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere 1,10 GB de pesos; Q8_0 requiere 1,85 GB. Con overhead de contexto y runtime, el consumo total es bajo (del orden de 2-3 GB en Q8_0).
- GPU recomendadas: el modelo esta pensado para ejecucion local en Apple Silicon (medido en Apple M5). Por tamano, cabe en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: Ollama (v0.40.12+ para soporte LFM3, con `<|startoftext|>` explicito en el Modelfile porque los GGUF de LFM3 fijan `add_bos_token = false`); tambien es compatible con llama.cpp por el formato GGUF y con endpoints compatibles.
- Latencia y throughput: en Apple M5 con Ollama, 571 ms de media y 1001 ms p95 en Q8_0 (test de 500 casos); 340 ms de media y 447 ms p95 en el conjunto de estres. En Q4_K_M, 512 ms / 826 ms y 277 ms / 350 ms respectivamente. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Exact Match, test 500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| corvanib-clean-1.7b (Q8_0) | 1,73B | no disponible | 87,4% | lfm1.0 | Hugging Face, GGUF |
| corvanib-clean-350m-v2 (Q8_0) | ~350M | no disponible | 71,2% | no disponible | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,73B | no disponible | no disponible (modelo base, no especializado en limpieza) | lfm1.0 | Hugging Face |

La comparativa directa con otros modelos de limpieza de dictado no esta disponible en la informacion proporcionada. El competidor natural dentro de la misma familia es corvanib-clean-350m-v2, que ofrece latencias mucho menores (125 ms frente a 571 ms) a costa de una precision notablemente inferior (71,2% frente a 87,4%).

## Limitaciones y advertencias

- Idioma: solo soporta ingles; no esta entrenado para castellano ni otros idiomas.
- Especializacion estrecha: no es un modelo generalista; no responde preguntas, no resume ni traduce, y no debe usarse para tareas generativas.
- Riesgo de alucinacion: bajo pero no nulo; la model card reporta 0,00% de palabras novedosas en Q8_0, pero Q4_K_M muestra 0,01% en el test de 500 casos.
- Dependencia del system prompt: requiere el prompt exacto de entrenamiento con el vocabulario inyectado; desviarse de el puede degradar el rendimiento.
- Licencia lfm1.0: es una licencia "other" (LFM Open License v1.0); es necesario revisar sus terminos para uso comercial, ya que puede imponer restricciones.
- Contexto maximo no documentado: no se especifica la longitud de contexto soportada, lo que limita la planificacion para dictados muy largos.
- Formato de entrada: espera transcripciones crudas de ASR; entradas ya limpias se devuelven sin cambios (passthrough), pero entradas con formato no convencional pueden no procesarse como se espera.
- Rendimiento medido en Apple M5 con Ollama; el comportamiento en otras plataformas y runtimes puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/bonusobjective/corvanib-clean-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Modelo ligero de la familia: https://huggingface.co/bonusobjective/corvanib-clean-350m-v2
- Licencia: LICENSE (incluido en el repositorio, LFM Open License v1.0)
