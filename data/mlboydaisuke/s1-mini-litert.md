# mlboydaisuke/S1-mini-LiteRT

## Resumen

S1-mini es un modelo de 0,6.000 millones de parámetros derivado de Qwen3 y ajustado por Superwhisper para una única tarea: la normalización de transcripciones de voz. Recibe una transcripción automática en bruto y la reescribe como texto escrito limpio, eliminando muletillas, resolviendo autocorrecciones, aplicando puntuación y mayúsculas, y convirtiendo números, fechas, horas, divisas y direcciones de correo habladas a su forma escrita.

Esta ficha corresponde a la conversión a LiteRT-LM (`.litertlm`) realizada por el usuario mlboydaisuke, pensada para inferencia en dispositivo (móvil y edge) con el runtime LiteRT-LM de Google. El bundle incluido es una única variante en int8 dinámico de 688 MB, que reproduce bit a bit la salida greedy del checkpoint original en fp32 según las comprobaciones del autor.

Su relevancia actual radica en que cubre un paso de post-procesado habitualmente problemático en aplicaciones de dictado y transcripción, con un contrato de entrada muy estricto (línea de control con tres ejes y transcripción) y con la plantilla de sistema incrustada en el chat template, lo que simplifica la integración. No es un modelo conversacional: si se le pregunta algo, normalizará la pregunta en lugar de responderla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3) |
| Parametros totales | 0,6B (aprox. 600 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el autor recomienda entradas de unas 1.000 tokens y trocear transcripciones más largas |
| Tipos de cuantizacion | Solo int8 dinámico en capas lineales y embedding (`dynamic_wi8_afp32`). Se probó un build int4 blockwise-32 y se descartó |
| Idiomas soportados | Inglés únicamente |
| Licencia | s1-mini-license (declarada como `other`), con cláusula de atribución del nombre |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo único `S1-mini_int8.litertlm` de 688 MB |
| Biblioteca | litert-lm |
| Pipeline | text-generation |
| Tamaño del repositorio | 1,4 GB |
| Modelo base | superwhisper/s1-mini (relación: quantized) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3 con 0,6B de parámetros, orientado exclusivamente a normalización de texto procedente de reconocimiento automático del habla. La model card no detalla el volumen de tokens, la composición del dataset ni si hubo fases de RLHF o DPO; esa información está marcada como no disponible.

El aspecto técnico más destacable del paquete no es la arquitectura, sino el contrato de inferencia. El prompt de sistema obligatorio está incrustado en el chat template del bundle, de modo que la aplicación solo envía una línea de control con tres ejes independientes y la transcripción en bruto:

`[Styling: <casual|semi-casual|semi-formal|formal>] [Structure: <prose|lists>] [Context: <general|email>]`

El autor indica que todas las combinaciones de esos valores se entrenaron y que valores fuera de esos conjuntos provocan salidas alucinadas o corruptas. La decodificación greedy es el comportamiento entrenado (`do_sample: false` en el `generation_config.json` original), y cuando la entrada es solo muletillas la salida correcta es una cadena vacía.

La cuantización a int8 responde a una medición, no a una preferencia: el build int4 blockwise-32 descartado perdía comas antes de «and», eliminaba marcadores discursivos como «hmm» y decodificaba más lento que int8 al mismo tamaño y en el mismo hardware. El proceso de conversión se validó comparando cadenas exactas entre el bundle y el checkpoint en fp32 con la misma plantilla renderizada: 10 de 10 casos idénticos en CPU y GPU en macOS, y 12 de 12 en el CPU de un Pixel 8a frente a la salida del bundle en macOS.

## Capacidades

- Normalización de transcripciones ASR: eliminación de muletillas, resolución de arranques en falso y autocorrecciones al valor final que pretendía el hablante.
- Puntuación y mayúsculas (truecasing) sobre texto hablado.
- Renderizado escrito de números, fechas, horas, divisas y direcciones de correo electrónico.
- Control de registro mediante el eje `Styling`: casual, semi-casual, semi-formal y formal.
- Control de estructura mediante el eje `Structure`: prosa o listas con viñetas Markdown cuando el contenido es genuinamente enumerable.
- Control de contexto mediante el eje `Context`: general o email, este último con disposición de saludo, cuerpo y despedida.
- Salida vacía correcta ante entradas compuestas únicamente por muletillas.
- No dispone de tool calling, ni soporte de agentes, ni razonamiento multi-paso, ni visión, ni audio. No es un modelo de chat.

## Casos de uso

- Dictado en aplicaciones móviles: el modelo convierte la salida en bruto de un motor ASR en texto publicable dentro del propio dispositivo, con la latencia y el consumo de memoria de un bundle int8 de 688 MB, evitando enviar audio o transcripciones a la nube.
- Redacción asistida de correos por voz: con `Context: email` y `Styling: semi-formal`, una transcripción larga y desordenada se convierte en un correo con saludo, cuerpo y despedida, listo para revisión del usuario.
- Actas y notas de reunión: con `Structure: lists` el modelo agrupa en viñetas Markdown el contenido enumerable, de modo que las notas dictadas quedan estructuradas sin post-procesado adicional.
- Normalización de fechas, horas e importes en formularios dictados: la conversión de formas habladas a escritas reduce errores en campos de fecha, hora y moneda antes de validar el formulario.
- Limpieza de transcripciones corporativas para análisis posterior: eliminar muletillas y resolver autocorrecciones mejora la calidad de corpus de texto destinados a búsqueda, indexación o entrenamiento de otros modelos.
- Integración en pipelines de accesibilidad: subtitulado y dictado para usuarios con movilidad reducida, con la normalización ejecutándose localmente y sin dependencia de conectividad.
- Post-procesado de salida de motores ASR de terceros: cualquier sistema que ya produzca transcripciones en bruto en inglés puede añadir esta etapa como filtro final antes de mostrar el texto al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la información disponible. Sí se publican mediciones de rendimiento de inferencia y de fidelidad de la conversión.

Rendimiento en Apple M4 Max con `litert-lm benchmark` (litert-lm 0.16.0, `-p 256 -d 256 --runs 3 --cache no`):

| Backend | Prefill (256) | Decode | TTFT | Init |
|---|---|---|---|---|
| GPU (Metal) | 3673 tok/s | 144,6 tok/s | 0,077 s | 2,8 s |
| CPU | 427 tok/s | 33,3 tok/s | 0,63 s | 6,4 s |

Rendimiento en iPhone 17 Pro con un prompt de 180 tokens en arranque en frío (medido con el dispositivo en estado térmico «serious», por lo que son cotas inferiores):

| Backend | Prefill | Decode | TTFT | Memoria pico |
|---|---|---|---|---|
| GPU (Metal) | 768-801 tok/s | 32,0 tok/s | 0,31 s | 1,7 GB |
| CPU | 281 tok/s | 15,5 tok/s | 0,74 s | 1,4 GB |

Fidelidad en Pixel 8a (Tensor G3): 12 de 12 salidas idénticas byte a byte en CPU (XNNPACK) frente a la salida del bundle en macOS; 9 de 12 en GPU (OpenCL, delegación completa de los 1247 nodos de decodificación). De las tres diferencias en GPU, dos son empates inocuos («Hm,» frente a «Hmm,», y prosa donde la referencia eligió viñetas, la misma elección que hace el modelo en bf16 con PyTorch) y una es un fallo real: en el ejemplo denso en números se pierde el separador de fecha y «…due on March 3rd, 2026.» se convierte en «…due on March 32026.» de forma determinista en ejecuciones repetidas.

## Requisitos de hardware

- VRAM/RAM para inferencia: el único archivo disponible pesa 688 MB; en iPhone 17 Pro la memoria pico medida es de 1,7 GB con GPU (Metal) y 1,4 GB con CPU.
- GPU recomendadas: el autor publica cifras en Apple M4 Max (Metal) e iPhone 17 Pro (Metal), y pruebas en Pixel 8a con Tensor G3 (OpenCL). No se publican mediciones en A100, H100 ni tarjetas de consumo RTX.
- Cabe holgadamente en móviles de gama alta y en cualquier GPU de consumo; el caso de uso declarado es on-device y no requiere GPU dedicada.
- Opciones de despliegue: runtime LiteRT-LM (CLI `litert-lm run` y `litert-lm benchmark`, y el kit v0.16.0 con `litert_lm_advanced_main` para Android). No se ofrecen pesos GGUF ni safetensors en este repositorio, por lo que llama.cpp, Ollama, vLLM o TGI no son aplicables a este bundle sin una conversión adicional.
- Latencia y throughput: en Pixel 8a, motor CPU y GPU con `litert_lm_advanced_main` sobre prompt de 254 tokens; en iPhone 17 Pro, TTFT de 0,31 s en GPU y 0,74 s en CPU; en M4 Max, TTFT de 0,077 s en GPU y 0,63 s en CPU. El tiempo de inicialización en M4 Max es 2,8 s en GPU y 6,4 s en CPU (la cifra que imprime la CLI cuenta la creación del motor dos veces, según el issue LiteRT-LM #4057).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S1-mini LiteRT (esta ficha) | 0,6B | No disponible (uso recomendado ~1.000 tokens) | Normalización de transcripciones ASR en inglés | s1-mini-license | Bundle `.litertlm` int8 en Hugging Face y LiteRT-LM en GitHub |
| superwhisper/s1-mini (checkpoint original) | 0,6B | No disponible | Normalización de transcripciones ASR en inglés | s1-mini-license | Peso de referencia en Hugging Face |
| Qwen3 0,6B base | 0,6B | No disponible en esta información | Generación de texto general | No disponible en esta información | Peso público de Qwen |

El modelo comparable más directo es el checkpoint original `superwhisper/s1-mini`, del que este bundle es una cuantización int8 con paridad declarada frente a la salida greedy en fp32. No se dispone de datos comparativos de rendimiento frente a otros normalizadores de ASR en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: ante una pregunta, normalizará la pregunta en lugar de responderla. Integrarlo como asistente general produce resultados erróneos.
- Soporte exclusivo de inglés; no hay capacidades multilingües.
- Las entradas deben mantenerse alrededor de 1.000 tokens; las transcripciones más largas deben trocearse, ya que la longitud máxima de contexto no está documentada.
- Los valores de la línea de control fuera de los conjuntos previstos están fuera de contrato y provocan salidas alucinadas o corruptas.
- El propio checkpoint original diverge de la tabla de ejemplos de su model card: conserva marcadores discursivos («Hmm,», «So») que la tabla esperada elimina. Esta conversión reproduce el checkpoint, no la model card.
- En GPU del Pixel 8a se pierde un separador de fecha en un ejemplo denso en números, de forma determinista; el autor recomienda usar el backend CPU en ese dispositivo cuando la exactitud importe.
- La licencia exige mantener la identificación del modelo como «S1-mini» de «Superwhisper» en cualquier trabajo derivado; conviene revisar el texto completo de la licencia antes de un uso comercial.
- Riesgo de alucinación en la normalización: el modelo puede introducir contenido no presente en la transcripción si la entrada se sale del contrato, y puede elegir estructura en viñetas donde la referencia preferiría prosa.
- Decodificación greedy como comportamiento entrenado; si la aplicación expone muestreo, debe configurarse top-k 1 o temperatura 0.
- Si la entrada contiene solo muletillas, la salida esperada es la cadena vacía; los consumidores deben manejar ese caso sin tratarlo como error.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/S1-mini-LiteRT
- Modelo base: https://huggingface.co/superwhisper/s1-mini
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue LiteRT-LM #4057 (doble conteo del tiempo de inicialización): https://github.com/google-ai-edge/LiteRT-LM/issues/4057
