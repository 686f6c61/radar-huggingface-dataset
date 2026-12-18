# Henil1/Indraa-Agent-2B

## Resumen

Indraa-Agent-2B es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-2B, desarrollado por Indraa Labs (publicado bajo el usuario Henil1 de Hugging Face), especializado en generación de llamadas a herramientas (tool calling) y llamadas a funciones en hindi, hinglish (mezcla de hindi y inglés escrita en alfabeto latino) e inglés. El modelo recibe una petición del usuario junto con una lista de herramientas disponibles y responde con las llamadas a función exactas que deben ejecutarse; cuando ninguna herramienta encaja, lo indica en lugar de inventar una llamada.

Se trata de un modelo de aproximadamente 2,23 mil millones de parámetros, de los cuales solo 16,8 millones (un 0,75 %) fueron entrenados con LoRA, sobre un único GPU gratuito Kaggle T4. Mantiene la plantilla de chat y el formato de llamada a herramientas del modelo base Qwen3.5, por lo que es compatible con código que ya maneja el formato de Qwen3.5.

Su relevancia radica en que cubre un nicho poco atendido: el tool calling fiable en hindi e hinglish con un modelo pequeño desplegable en hardware modesto. Según la model card, mejora las tasas de llamada exacta del modelo base del 50,0 % al 72,7 % en hindi y del 78,0 % al 90,0 % en inglés, sin degradar el inglés al ganar rendimiento en hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | 2,23 mil millones (16,8 millones entrenados con LoRA, 0,75 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la longitud de entrenamiento fue de hasta 2.048 tokens por ejemplo) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (repositorio separado Henil1/Indraa-Agent-2B-GGUF); también safetensors en precisión completa |
| Idiomas soportados | Hindi (devanagari), hinglish (romanizado) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de Qwen/Qwen3.5-2B, un transformer de 2,23 mil millones de parámetros. El adaptador LoRA entrenó 16,8 millones de parámetros (0,75 % del total) en un único GPU Kaggle T4. Conserva la plantilla de chat y el formato de llamada a herramientas de Qwen3.5, lo que garantiza compatibilidad con el ecosistema existente.

Los datos de entrenamiento provienen de filas de tool calling de un solo turno del dataset Salesforce/xlam-function-calling-60k (licencia CC-BY-4.0). Las peticiones en hindi se generaron traduciendo automáticamente cada petición del usuario con ai4bharat/indictrans2-en-indic-dist-200M, y las peticiones en hinglish se generaron reescribiendo automáticamente cada petición a hinglish en alfabeto latino. La evaluación se realizó con filas reservadas del mismo dataset, separadas por API (ninguna función que responda a una fila de test aparece en el entrenamiento), usando las mismas 150 peticiones por idioma más 50 peticiones sin herramienta aplicable, con decodificación greedy y modo de razonamiento desactivado.

## Capacidades

- Generación de llamadas a herramientas y llamadas a funciones en el formato de Qwen3.5, con posibilidad de devolver varias llamadas en una misma respuesta.
- Detección de ausencia de herramienta adecuada: cuando ninguna herramienta encaja, responde en texto plano sin bloque de llamada.
- Comprensión de peticiones en hindi (devanagari), hinglish (romanizado) e inglés.
- Razonamiento multi-paso orientado a agentes mediante encadenamiento de llamadas a herramientas.
- Compatibilidad con la plantilla de chat de Qwen3.5 y con el parámetro de desactivación del modo de razonamiento (etiquetas think desactivadas en las evaluaciones).
- Capacidad de generación de texto conversacional heredada del modelo base.

## Casos de uso

- Atención al cliente en hindi e hinglish: el modelo puede interpretar peticiones escritas en devanagari o en hinglish romanizado y emitir llamadas a funciones como consultar el estado de un pedido o de un tren, integrándose en un backend que expone dichas funciones como herramientas.
- Asistentes de viaje para el mercado indio: la model card incluye un ejemplo de consulta del estado en directo de un tren de Indian Railways a partir del número de tren, un caso típico de tool calling en hindi o hinglish.
- Automatización de flujos de negocio con API: el modelo selecciona la función correcta (99,3 % en hindi, 100 % en hinglish e inglés según la model card) y genera los argumentos con el tipo correcto, lo que permite encadenar operaciones como reservas, consultas de saldo o envío de notificaciones.
- Agentes conversacionales multi-turno: al mantener la plantilla de chat de Qwen3.5, puede integrarse en bucles de agente que ejecutan la herramienta, devuelven el resultado y continúan la conversación.
- Despliegue en entornos con recursos limitados: con 2,23 mil millones de parámetros y versiones GGUF Q4_K_M y Q8_0, puede ejecutarse en GPU de consumo o incluso en CPU mediante llama.cpp u Ollama, útil para prototipos o servicios de borde.
- Filtrado de peticiones sin herramienta aplicable: con una tasa del 96 % en hindi y del 100 % en hinglish e inglés para rechazar llamadas cuando ninguna herramienta encaja, sirve para evitar ejecuciones erróneas en pipelines sensibles.
- Evaluación y desarrollo de asistentes multilingües para India: como modelo pequeño y de licencia Apache-2.0, es adecuado como base para experimentación en el ecosistema indic.

## Benchmarks y rendimiento

Resultados comparativos entre el modelo base Qwen3.5-2B y Indraa-Agent-2B, con las mismas peticiones, decodificación greedy y modo de razonamiento desactivado (datos de la model card):

| Idioma | Prueba | Qwen3.5-2B (base) | Indraa-Agent-2B |
|---|---|---|---|
| Hindi | llamada exacta | 50,0 % (75/150) | 72,7 % (109/150) |
| Hindi | nombre de herramienta correcto | 82,7 % (124/150) | 99,3 % (149/150) |
| Hindi | llamada bien formada | 86,0 % (129/150) | 100,0 % (150/150) |
| Hindi | sin llamada cuando no hay herramienta | 72,0 % (36/50) | 96,0 % (48/50) |
| Hinglish | llamada exacta | 78,7 % (118/150) | 86,7 % (130/150) |
| Hinglish | nombre de herramienta correcto | 96,0 % (144/150) | 100,0 % (150/150) |
| Hinglish | llamada bien formada | 96,0 % (144/150) | 100,0 % (150/150) |
| Hinglish | sin llamada cuando no hay herramienta | 54,0 % (27/50) | 100,0 % (50/50) |
| Inglés | llamada exacta | 78,0 % (117/150) | 90,0 % (135/150) |
| Inglés | nombre de herramienta correcto | 90,0 % (135/150) | 100,0 % (150/150) |
| Inglés | llamada bien formada | 90,0 % (135/150) | 100,0 % (150/150) |
| Inglés | sin llamada cuando no hay herramienta | 90,0 % (45/50) | 100,0 % (50/50) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los archivos GGUF no han sido evaluados todavía según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 2,23 mil millones de parámetros, las versiones GGUF Q4_K_M y Q8_0 permiten inferencia en GPU de consumo; el tamaño del repositorio safetensors es de 5,3 GB.
- GPU recomendadas: el modelo fue entrenado en un Kaggle T4, lo que indica que la inferencia es viable en GPU de gama media; no se especifican GPU recomendadas en la información disponible.
- Cabe en GPU de consumo: sí, en principio, mediante las cuantizaciones GGUF Q4_K_M y Q8_0; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: transformers (AutoProcessor y AutoModelForImageTextToText), llama.cpp (llama-server con --jinja) y Ollama (ollama run hf.co/Henil1/Indraa-Agent-2B-GGUF:Q4_K_M).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indraa-Agent-2B | 2,23 mil millones (LoRA de 16,8 M) | No disponible | Llamada exacta: 72,7 % hindi, 86,7 % hinglish, 90,0 % inglés | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-2B (base) | 2 mil millones (según nombre) | No disponible | Llamada exacta: 50,0 % hindi, 78,7 % hinglish, 78,0 % inglés | No disponible en la información proporcionada | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.5-2B y entrenarse con datos traducidos automáticamente, puede heredar sesgos del modelo base y errores de traducción.
- Riesgo de alucinación: el modelo está entrenado para no llamar a herramientas cuando ninguna encaja, pero la tasa de acierto en hindi es del 96 % (48/50), por lo que existe un 4 % de casos en los que podría emitir una llamada incorrecta.
- Limitaciones de contexto o idioma: la longitud de entrenamiento fue de hasta 2.048 tokens por ejemplo y la longitud de contexto máxima no está documentada; el soporte se limita a hindi, hinglish e inglés, sin datos sobre otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el dataset de entrenamiento Salesforce/xlam-function-calling-60k tiene licencia CC-BY-4.0, cuyos términos deben respetarse en la redistribución.
- Caveat para producción: los archivos GGUF no han sido evaluados; es necesario usar un runtime que aplique la plantilla de chat del modelo (--jinja en llama.cpp) para que las llamadas a herramientas se lean correctamente. Las evaluaciones se hicieron con decodificación greedy y modo de razonamiento desactivado, por lo que el rendimiento con muestreo o con razonamiento activado no está documentado.
- El modelo fue entrenado con datos de un solo turno; el comportamiento en conversaciones multi-turno largas no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/Henil1/Indraa-Agent-2B
- GGUF: https://huggingface.co/Henil1/Indraa-Agent-2B-GGUF
- Resultados de evaluación: https://huggingface.co/Henil1/Indraa-Agent-2B/blob/main/eval_results.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset de tool calling en hindi e hinglish: https://huggingface.co/datasets/Henil1/hindi-hinglish-tool-calling
- Modelo de traducción: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- Paper de referencia (arxiv:2406.18518): https://arxiv.org/abs/2406.18518
