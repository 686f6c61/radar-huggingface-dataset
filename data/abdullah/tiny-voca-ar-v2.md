# abdullah/tiny-voca-ar-v2

## Resumen

tiny-voca-ar v0.2.1 es un modelo de síntesis de voz (text-to-speech) para árabe estándar moderno desarrollado por el usuario abdullah. Se trata de un port a este idioma del modelo tiny-voca de Muhammed Nazeem (Apache-2.0), del que reutiliza arquitectura y receta de entrenamiento. Con solo 4.537.867 parámetros, es un modelo extremadamente compacto pensado para inferencia ligera, incluso en navegador mediante ONNX Runtime Web.

El modelo fue entrenado desde cero, sin pesos preentrenados, durante 35.000 pasos sobre un corpus sintético de 10.828 clips (unas 20,06 horas) generados por el profesor VoxCPM2. La parte específica del árabe es nueva: un front end basado en reglas que convierte texto totalmente vocalizado (con tashkeel) en fonemas, además de un profesor y un cribado propios del idioma.

Su relevancia actual radica en que cubre un hueco poco atendido: TTS árabe de muy bajo coste computacional con salida a 24 kHz, dos voces sintéticas (`7001` y `7003`) y exportación ONNX optimizada. No obstante, el propio autor advierte de que no está autorizado para uso con clientes y de que ningún hablante nativo ha completado la revisión de calidad H4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (port de tiny-voca; detalles no especificados en la model card) |
| Parametros totales | 4.537.867 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos float32 y exportaciones ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | Árabe estándar moderno (ar), únicamente |
| Licencia | Apache-2.0 (ver NOTICE.md) |
| Formato de pesos | PyTorch (.pt, float32), ONNX (model.onnx, model-optimized.onnx, vocos.onnx) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es un port de tiny-voca con el mismo modelo y la misma receta de entrenamiento. El modelo se entrenó desde cero, sin pesos preentrenados, durante 35.000 pasos. El profesor VoxCPM2 generó 11.066 clips (aproximadamente 20,06 horas de voz sintética) que superaron todos los controles de cribado; de ellos, el modelo se entrenó con 10.828, mientras que el resto falló la alineación de fonemas o se reservó para validación.

La innovación principal es el front end específico para árabe: un sistema basado en reglas que transforma texto totalmente diacritizado en fonemas, incluyendo la expansión de dígitos, números de teléfono, fechas, identificadores de pedido e IBAN. El modelo lee los diacríticos tal como están escritos y rechaza texto sin tashkeel (error `needs_tashkeel`); esta versión no incluye diacritizador. Se ofrecen dos voces con ritmos distintos: `7001` es un narrador lento (unas 13 fonemas por segundo) y `7003` uno rápido (unas 17).

## Capacidades

- Síntesis de voz en árabe estándar moderno a 24 kHz mono.
- Dos voces sintéticas seleccionables (`7001` por defecto y `7003`); una voz no presente en el checkpoint se rechaza.
- Lectura de texto totalmente vocalizado con tashkeel; sin diacríticos el modelo rechaza la entrada.
- Expansión automática por el front end de dígitos, números de teléfono, fechas, identificadores de pedido e IBAN.
- Control de velocidad mediante el parámetro de velocidad (por defecto 1.0, que respeta el ritmo propio de cada voz).
- Exportación ONNX con variante optimizada (`model-optimized.onnx`) que produce el mismo audio con menor tiempo de inferencia.
- Post-filtro opcional de forma de onda (Vocos, 16,7 MB) para mejorar la calidad.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de textos vocalizados en aplicaciones de accesibilidad: el modelo convierte texto árabe con tashkeel en voz a 24 kHz con un coste computacional mínimo, adecuado para lectores de pantalla en dispositivos modestos.
- Anuncios y avisos telefónicos automatizados: la expansión integrada de números de teléfono, fechas e identificadores permite generar mensajes como confirmaciones de pedidos o avisos de cita sin preprocesar los datos.
- Inferencia en navegador: la exportación ONNX (incluida la optimizada para WASM de un solo hilo) permite ejecutar el TTS en el cliente sin servidor, útil en aplicaciones web de aprendizaje de árabe.
- Prototipado rápido de interfaces de voz: con 4,5 millones de parámetros y un paquete Python instalable, se puede integrar en demos y pruebas de concepto en minutos.
- Generación de material didáctico de árabe: las dos voces con ritmos distintos (13 y 17 fonemas por segundo) permiten producir ejercicios de escucha a diferentes velocidades.
- Sistemas embebidos y de bajo consumo: el tamaño reducido del checkpoint y las variantes ONNX lo hacen viable en CPU de un solo hilo, sin GPU.
- Síntesis por lotes de corpus de audio: el ahorro de tiempo de la variante optimizada (hasta un 51 % en CPU de 4 hilos en clips de 21 s) facilita la generación masiva de clips.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente mediciones de ahorro de tiempo de la variante ONNX optimizada frente a `onnx/model.onnx`, medidas en un portátil i7-11800H con ONNX Runtime 1.32.0 y, en Chrome, ONNX Runtime Web 1.20.1:

| Duración del clip | Navegador (WASM, 1 hilo) | CPU, 1 hilo | CPU, 4 hilos |
|---|---:|---:|---:|
| 5 s | 7 % | 16 % | 30 % |
| 10 s | 10 % | 25 % | 40 % |
| 21 s | 14 % | 34 % | 51 % |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint float32 ocupa una fracción pequeña de los 0,1 GB del repositorio completo, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; dada la escala del modelo, cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada y el cuello de botella será el front end y la decodificación de audio.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: PyTorch (checkpoint `tiny-voca-ar.pt`), ONNX Runtime (CPU y WASM en navegador), paquete Python `tiny_voca` con CLI `tiny-voca-speak` y API `load_model`/`speak_text`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo los porcentajes de mejora relativa de la variante optimizada recogidos en la tabla anterior.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos TTS árabes comparables, por lo que no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo no está autorizado para uso con clientes: la cuestión de los derechos de voz está abierta y ningún hablante nativo ha completado la revisión de la puerta H4.
- Requiere texto totalmente diacritizado; el texto sin tashkeel se rechaza (`needs_tashkeel`) y esta versión no incluye diacritizador, por lo que el texto debe vocalizarse y revisarse antes de la síntesis.
- Solo soporta árabe estándar moderno; no hay capacidades multilingües.
- Las voces son diseños sintéticos limitados a `7001` y `7003`; no se puede usar una voz que el checkpoint no contenga.
- El entrenamiento se realizó íntegramente sobre voz sintética generada por VoxCPM2, lo que puede introducir artefactos o sesgos propios del profesor.
- No se documentan evaluaciones de naturalidad, inteligibilidad ni MOS con hablantes nativos.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir pronunciaciones incorrectas en palabras fuera del inventario de fonemas o con diacritización errónea.
- Licencia Apache-2.0 para el código y los pesos, con avisos de upstream y del profesor recogidos en NOTICE.md; conviene revisarlos antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah/tiny-voca-ar-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/abdullah/tiny-voca-ar-v2-r3
- Repositorio original tiny-voca: https://github.com/n4ze3m/tiny-voca
- Modelo profesor VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Muestras de audio: https://huggingface.co/abdullah/tiny-voca-ar-v2/resolve/main/samples/7001-short.wav (y resto de archivos en `samples/`)
