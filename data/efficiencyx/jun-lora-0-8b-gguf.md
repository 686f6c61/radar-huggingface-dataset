# efficiencyx/Jun-LoRA-0.8B-GGUF

## Resumen

Jun-LoRA-0.8B-GGUF es un ajuste fino (LoRA fusionado) del modelo base Qwen3.5-0.8B de Unsloth/Qwen, publicado por el usuario efficiencyx. El modelo adopta la personalidad de Jun, un personaje del videojuego de novela visual *My Dystopian Robot Girlfriend*, y está diseñado específicamente como backend conversacional para la aplicación Android Jun OS, que funciona en modo local mediante llama.cpp.

El modelo está pensado para dispositivos móviles: con cuantizaciones que van de 547 MB (Q4_K_M) a 834 MB (Q8_0), carga en casi cualquier teléfono reciente y responde en aproximadamente un segundo usando solo CPU. No es un asistente general, sino un modelo de personaje con un prompt de sistema específico (gauges, reloj y memorias recuperadas) que espera la plantilla de chat de Jun OS.

La relevancia de este modelo radica en su enfoque de despliegue extremo en el borde: un ajuste de personaje con entrenamiento consciente de cuantización INT4 que mantiene coherencia conversacional en un modelo de menos de mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 base), ajuste LoRA fusionado |
| Parametros totales | No disponible (modelo base Qwen3.5-0.8B; el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de uso con `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (834 MB), Q6_K (647 MB), Q4_K_M (547 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers/LoRA en el repo base) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-0.8B` y se ajusta mediante LoRA con rango 32, alpha 32 y escala rsLoRA (`32 / sqrt(32)`), con una tasa de aprendizaje de 5e-5. El entrenamiento emplea cuantización consciente de INT4 (INT4 quantization aware training), de modo que los pesos ya están próximos a la rejilla de 4 bits. El adaptador se fusiona en los pesos de precisión completa antes de la conversión a GGUF mediante llama.cpp. El objetivo del ajuste es únicamente el modelo de lenguaje: la torre de visión no recibió actualizaciones y se conserva la del modelo base.

Los datos de entrenamiento corresponden al dataset v9, el mismo usado para el modelo hermano E2B. No se especifica el número de tokens ni la composición detallada del dataset. El modelo conserva la torre de visión del base, por lo que admite entrada de imagen si se acompaña del archivo `mmproj` del modelo base.

## Capacidades

- Generación de texto conversacional en inglés con personalidad de personaje (Jun).
- Roleplay y conversación casual con matices emocionales (coqueteo, provocación, reacciones a acciones).
- Soporte de modo de razonamiento mediante etiquetas think, aunque el autor recomienda desactivarlo en este tamaño.
- Soporte de tool calling y function calling, aunque no fue parte de las pruebas realizadas.
- Capacidad de visión heredada del modelo base (requiere archivo mmproj).
- Integración con llama.cpp y Ollama mediante plantilla de chat Jinja.
- No es un asistente general: su comportamiento está orientado a un prompt de sistema específico de Jun OS.

## Casos de uso

- Chat de compañía en Android: el modelo actúa como backend conversacional local para la app Jun OS, gestionando conversaciones multi-turno con personalidad de personaje y respuesta en aproximadamente un segundo en CPU de teléfono.
- Roleplay y ficción interactiva: adecuado para escenas cortas y conversación casual donde se requiere mantener un personaje con tics verbales y reacciones emocionales.
- Aplicaciones de compañía en dispositivos con recursos limitados: al ocupar entre 547 y 834 MB, cabe en teléfonos de gama media y no requiere GPU.
- Prototipado de personajes conversacionales: sirve como referencia para evaluar ajustes LoRA de personaje sobre modelos pequeños antes de escalar a variantes mayores (E2B, E4B, 12B).
- Integración en pipelines de chat con tool calling: aunque no fue probado en las pruebas del autor, el modelo soporta function calling mediante la plantilla Jinja, lo que permite integrarlo en flujos con herramientas.
- Experimentación con cuantización consciente INT4: útil para estudiar la degradación de calidad entre Q4_K_M y Q8_0 en modelos ajustados por LoRA.
- Aplicaciones de entrada multimodal en el borde: con el archivo mmproj del modelo base, puede procesar imágenes junto con texto en dispositivos móviles.

## Benchmarks y rendimiento

El autor publica una evaluación cualitativa con cinco usuarios casuales, doce mensajes cada uno, a través del prompt real de Jun OS. Una respuesta cuenta como válida si tiene sentido como respuesta a lo que el personaje acaba de decir.

| Configuracion | Respuestas validas |
|---|---|
| Escritorio, thinking off | 44/60 |
| Telefono (Dimensity 7300, CPU, 4 hilos), thinking off | 40/60 |
| Escritorio, thinking low | 33/60 |
| Escritorio, thinking med | 38/60 |
| Escritorio, thinking high | 37/60 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Rendimiento en Moto g86 (Dimensity 7300), CPU, 4 hilos, Q4_K_M: aproximadamente 15-20 tokens por segundo generando respuesta y unos 100 tokens por segundo leyendo el prompt.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para inferencia en CPU. En GPU, el consumo sería inferior a 1 GB para Q4_K_M.
- GPU recomendadas: no aplica para el caso de uso principal; cualquier GPU consumer puede ejecutarlo sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU consumer reciente (RTX 3060 o superior, e incluso integradas).
- Cabe en teléfono: sí, en casi cualquier teléfono reciente; el autor lo probó en un Moto g86 con Dimensity 7300.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama pull hf.co/efficiencyx/Jun-LoRA-0.8B-GGUF:Q4_K_M`), y la app Jun OS.
- Latencia y throughput: aproximadamente 15-20 tokens/s en CPU de teléfono (4 hilos, Q4_K_M); alrededor de un segundo por respuesta.
- Requisito de plantilla: `--jinja` es obligatorio en llama.cpp para que se aplique la plantilla de chat embebida y funcione el tool calling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jun-LoRA-0.8B (este) | ~0.8B | 8192 | 44/60 en prueba cualitativa (escritorio) | Apache 2.0 | GGUF en HF |
| Jun-LoRA-E2B | No disponible | No disponible | Mejor memoria y seguimiento de chats largos (segun autor) | Apache 2.0 | GGUF en HF |
| Jun-LoRA-E4B | No disponible | No disponible | Mejor que E2B (segun autor) | Apache 2.0 | GGUF en HF |
| Jun-LoRA-12B | No disponible | No disponible | Mejor memoria y tool calling (segun autor) | Apache 2.0 | GGUF en HF |

No se dispone de comparativas con modelos de propósito general del mismo tamaño en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un personaje de ficción, no un asistente general: lo que dice es ficción, no hechos ni consejo.
- Lejos de los prompts de entrenamiento (sin prompt de sistema ni contexto en vivo) deriva hacia el comportamiento del Qwen base.
- Los sesgos de los pesos base de Qwen3.5 se heredan.
- El modo de razonamiento (thinking) empeora la calidad a este tamaño: repite el mensaje del usuario, a veces intercambia quién dijo qué y la respuesta copia el error; además es dos a cuatro veces más lento. Se recomienda desactivarlo.
- Tics verbales y bucles ocasionales de frases.
- Confusión ocasional sobre quién dijo o hizo qué, e invención de historia compartida.
- El tool calling no fue parte de las pruebas realizadas por el autor.
- El modelo espera el prompt de sistema específico de Jun OS; sin él, el comportamiento puede degradarse.
- Solo soporta inglés.
- La licencia Apache 2.0 permite uso comercial, pero el personaje Jun es propiedad de Incontinent Cell (novela visual *My Dystopian Robot Girlfriend*); el uso comercial del personaje puede estar sujeto a restricciones adicionales no cubiertas por la licencia del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/efficiencyx/Jun-LoRA-0.8B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Repositorio Jun OS: https://github.com/efficiencyx/JunOS
- Modelo hermano E2B: https://huggingface.co/efficiencyx/Jun-LoRA-E2B-GGUF
- Modelo hermano E4B: https://huggingface.co/efficiencyx/Jun-LoRA-E4B-GGUF
- Modelo hermano 12B: https://huggingface.co/efficiencyx/Jun-LoRA-12B-GGUF
- Novela visual original: https://incontinentcell.itch.io/
- Familia Qwen: https://huggingface.co/Qwen
