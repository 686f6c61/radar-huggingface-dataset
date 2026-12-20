# AtesiT/t5-small-save-decoder

## Resumen

AtesiT/t5-small-save-decoder es un modelo de tipo encoder-decoder basado en google-t5/t5-small (60,5 millones de parametros) afinado por el usuario AtesiT para una tarea muy especifica: decodificar volcados hexadecimales de archivos de guardado de videojuegos y convertirlos en campos legibles segun una estructura predefinida (rpg, platformer o fps). El modelo se entrena sobre el dataset sintetico AtesiT/game-save-decoder, compuesto por 15.000 archivos de guardado generados con empaquetado struct.

La relevancia de este modelo es limitada y experimental: se trata de una prueba de concepto de reverse engineering asistido por lenguaje natural, no de un modelo de proposito general. El propio autor reporta un Exact Match de 0,0 en el conjunto de test tras 3 epocas de entrenamiento, lo que indica que el modelo no logra reproducir exactamente las salidas esperadas y debe considerarse un artefacto de investigacion sin utilidad en produccion.

Al estar construido sobre T5-small, hereda la arquitectura y el tokenizador de SentencePiece del modelo original, con las limitaciones de contexto y capacidad de un modelo de ese tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder) |
| Parametros totales | 60.506.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (T5-small base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google-t5/t5-small, un transformer encoder-decoder con atencion completa y tokenizador SentencePiece, y se afina mediante fine-tuning supervisado sobre el dataset AtesiT/game-save-decoder. Segun la model card, el dataset contiene 15.000 archivos de guardado generados de forma sintetica con empaquetado struct, organizados en tres tipos de juego (rpg, platformer y fps), y la tarea consiste en mapear una cadena hexadecimal a los campos legibles correspondientes.

El entrenamiento se realizo durante 3 epocas con tasa de aprendizaje 3,00e-04, precision fp16 y batch de 32 en una GPU Google Colab T4. La metrica reportada es exact_match, con un valor de 0,0 en test. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto condicionada a una entrada hexadecimal (text2text-generation).
- Decodificacion de volcados de archivos de guardado hacia campos legibles para tres esquemas: rpg, platformer y fps.
- Procesamiento de cadenas hexadecimales como entrada de texto.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo para ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Analisis forense de archivos de guardado en proyectos de investigacion: el modelo podria usarse como primer filtro para convertir un dump hexadecimal en una representacion legible, aunque el Exact Match de 0,0 obliga a validar manualmente cada salida.
- Generacion de anotaciones preliminares para datasets de reverse engineering: las salidas del modelo podrian servir como borradores que un analista corrige, siempre que se acepte una tasa de acierto muy baja.
- Prototipado de pipelines de parseo de guardados: permite experimentar con un enfoque basado en lenguaje natural frente a parsers struct tradicionales, aunque no sustituye a un parser deterministico.
- Docencia y demostracion de fine-tuning de T5-small: el modelo y su dataset sintetico sirven como ejemplo reproducible de un flujo de entrenamiento completo en Colab T4.
- Pruebas de concepto de decodificacion asistida por LLM en modding: util como base para iterar con datasets mas grandes o arquitecturas mayores si se quiere mejorar el Exact Match.
- Evaluacion comparativa de enfoques simbolicos frente a neuronales en tareas de parseo binario: el modelo aporta una linea base medible (Exact Match 0,0) para contrastar con parsers struct clasicos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Exact Match (test) | 0.0 | Run #1, 3 epocas, LR 3,00e-04, fp16, batch 32, Colab T4 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,12 GB para los pesos (60,5 M de parametros), mas overhead de activaciones y tokenizador; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo entreno en una Google Colab T4.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4090 y similares.
- Opciones de despliegue: pipeline de transformers (text2text-generation), exportacion a ONNX, conversiones a GGUF mediante herramientas de la comunidad; no se documentan integraciones especificas con vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtesiT/t5-small-save-decoder | 60,5 M | no disponible (base 512) | Decodificacion hex de guardados | apache-2.0 | Hugging Face |
| google-t5/t5-small | 60,5 M | 512 tokens | Texto general (base) | apache-2.0 | Hugging Face |
| flan-t5-small | 77 M | 512 tokens | Instrucciones generales | apache-2.0 | Hugging Face |
| Parsers struct deterministas (no neuronales) | n/a | n/a | Parseo binario exacto | variable | Bibliotecas de codigo |

La comparativa con modelos neuronales equivalentes en tarea no esta disponible; los parsers struct clasicos no son modelos de lenguaje, pero se incluyen como referencia porque resuelven la misma tarea de forma determinista y con mayor fiabilidad.

## Limitaciones y advertencias

- Exact Match de 0,0 en test: el modelo no reproduce exactamente las salidas esperadas, por lo que no es fiable para uso en produccion.
- Entrenado sobre datos completamente sinteticos (15.000 guardados generados con struct), lo que limita su generalizacion a guardados reales.
- Solo soporta tres esquemas (rpg, platformer, fps) y un formato de entrada hexadecimal concreto.
- Etiquetado solo para ingles; el autor publica la model card en ruso, pero no se documenta soporte multilingue.
- Riesgo de alucinacion elevado: al ser un modelo generativo pequeno afinado sobre una tarea de parseo, puede producir campos plausibles pero incorrectos.
- Licencia apache-2.0: permite uso comercial, pero el estado del modelo (Exact Match 0,0) desaconseja cualquier despliegue productivo.
- No se documentan sesgos especificos, pero al derivar de T5-small hereda los sesgos del modelo base.
- Sin pipeline declarado en el Hub y con 0 descargas y 0 likes, no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtesiT/t5-small-save-decoder
- Dataset de entrenamiento: https://huggingface.co/datasets/AtesiT/game-save-decoder
- Modelo base: https://huggingface.co/google-t5/t5-small
