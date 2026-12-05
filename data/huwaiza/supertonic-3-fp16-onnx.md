# huwaiza/supertonic-3-fp16-onnx

## Resumen

Supertonic 3 fp16 ONNX es una compilación en media precisión (fp16) del modelo de síntesis de voz Supertonic 3, publicada por el usuario huwaiza para ejecutar text-to-speech directamente en el navegador mediante ONNX Runtime Web con aceleración WebGPU. El modelo original procede de Supertone Inc. (repositorio supertone-oss-archive/supertonic-3, archivado el 9 de septiembre de 2026) y esta build reduce el peso de descarga de 398 MB a 201 MB sin cambios apreciables de calidad según las pruebas del autor.

El problema que resuelve es práctico: el paquete upstream en fp32 es demasiado pesado para pedir a un visitante de una web que lo descargue antes de escuchar un párrafo. Esta versión se preparó para timbrereads.com, un lector de texto offline, y permite que la inferencia ocurra íntegramente en el equipo del usuario, sin subir el texto a ningún servidor. La arquitectura subyacente es un pipeline TTS de cuatro componentes ONNX (text encoder, duration predictor, vector estimator y vocoder).

La relevancia actual radica en que demuestra un despliegue TTS realista en cliente (navegador de escritorio y móvil de gama alta) con latencias de 24,7× tiempo real en un MacBook M3 Pro y 12,0× en un iPhone 17. No se dispone de información sobre el número de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neural en ONNX con cuatro submodelos: text_encoder, duration_predictor, vector_estimator y vocoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (todos los submodelos salvo duration_predictor en fp32); se intento int8 y se descarto |
| Idiomas soportados | no disponible |
| Licencia | BigScience Open RAIL-M (heredada del modelo base); el codigo de ejemplo de Supertonic es MIT |
| Formato de pesos | ONNX (fp16 en la mayoria de grafos, entradas y salidas en float32) |
| Tamano del repositorio | 0,2 GB (201,2 MB en pesos) |
| Libreria | onnx, onnxruntime-web 1.31.1 |
| Backend de ejecucion | WebGPU en navegador |

## Arquitectura y entrenamiento

El modelo es un sistema TTS por etapas materializado en cuatro grafos ONNX independientes. El text_encoder transforma el texto de entrada en representaciones; el duration_predictor estima la duración de cada segmento; el vector_estimator genera el campo vectorial acústico (probablemente mediante un esquema de muestreo iterativo, dado que la model card menciona "pasos" y "sampling steps"); y el vocoder convierte la representación acústica en audio. Los pesos se distribuyen así: vector_estimator 128,4 MB, vocoder 50,7 MB, text_encoder 18,4 MB y duration_predictor 3,7 MB en fp16.

La innovación técnica documentada no está en el entrenamiento (no se aportan datos sobre tokens, composición del dataset ni si hubo RLHF/DPO) sino en el proceso de conversión a fp16. Un `convert_float_to_float16` directo produce un grafo que no carga, porque los nodos `Cast` originales siguen emitiendo float32 donde el grafo convertido espera float16; la solución aplicada consiste en redirigir únicamente los casts del grafo original a FLOAT16, manteniendo en float32 los casts de frontera que añade el conversor para `keep_io_types`. También se documenta que el duration_predictor no se convirtió: un intento en int8 produjo 3,29 s de audio donde fp32 generaba 7,65 s (43 % de la duración correcta), con audio ininteligible que no se recuperaba aumentando pasos de muestreo.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto plano, con salida de audio.
- Ejecución local en navegador mediante ONNX Runtime Web y WebGPU, sin envío de datos a servidores.
- Inferencia en escritorio (Chrome 157 sobre macOS) y en móvil de gama alta (Safari 27 sobre iPhone 17).
- Control del número de pasos de muestreo (la medición de referencia usa 8 pasos).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento.
- No se documentan capacidades multilingües ni lista de idiomas soportados.
- No se documenta clonación de voz, control de emociones ni SSML.

## Casos de uso

- Lector de texto offline en web: es exactamente el escenario para el que se creó (timbrereads.com/read-aloud). El modelo se descarga una vez (201 MB) y luego lee el texto pegado por el usuario sin subirlo a ningún servidor, lo que encaja con requisitos de privacidad.
- Accesibilidad en páginas públicas: integrar un botón "escuchar este artículo" que descargue el paquete fp16 y sintetice el contenido en el propio navegador, evitando costes de servidor TTS y latencia de red por petición.
- Aplicaciones de lectura de documentos largos: con 24,7× tiempo real en un M3 Pro, 5.000 palabras se sintetizan en unos 7 segundos de margen sin cortes, adecuado para lectura por lotes de artículos o informes.
- Demos y prototipos sin backend: al ser un artefacto ONNX autocontenido de 201 MB, se puede servir desde un CDN estático y probar TTS en una aplicación web sin infraestructura de inferencia.
- Herramientas educativas o de aprendizaje de idiomas en cliente: la síntesis local permite reproducir vocabulario o frases sin conexión tras la primera descarga, útil en entornos con conectividad limitada.
- Procesamiento por privacidad en sectores sensibles: al no salir el texto del dispositivo, encaja en flujos donde el contenido (sanitario, legal, personal) no puede enviarse a APIs externas de TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aplican a un modelo TTS). Los únicos datos medidos son de rendimiento en navegador, con ONNX Runtime Web 1.31.1, WebGPU y 8 pasos:

| Dispositivo | Carga | Velocidad en caliente | 5.000 palabras |
|---|---|---|---|
| MacBook (M3 Pro), Chrome 157 | 88 s | 24,7× tiempo real | sin cortes, 7,0 s de margen |
| iPhone 17, Safari 27 | 88 s | 12,0× tiempo real | no disponible |
| Android de gama de entrada (Snapdragon 685) | nunca completó la descarga, en ninguna precisión | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete completo son 201,2 MB, por lo que la huella de memoria es reducida y probablemente inferior a 1 GB durante la inferencia.
- GPU recomendadas: Apple Silicon (M3 Pro validado), GPU integradas o dedicadas compatibles con WebGPU en escritorio; iPhone 17 validado. No se documentan pruebas con A100, H100 ni RTX 4090.
- GPU de consumo: sí cabe en hardware de consumo; el caso validado es un MacBook con M3 Pro y un iPhone 17. Un Android de gama de entrada (Snapdragon 685) no completó la descarga.
- Opciones de despliegue: ONNX Runtime Web con WebGPU en navegador; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: 24,7× tiempo real en M3 Pro y 12,0× en iPhone 17; tiempo de carga inicial de 88 s en ambos dispositivos validados.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es interna, entre la build fp32 upstream y esta build fp16:

| Version | vector_estimator | vocoder | text_encoder | duration_predictor | Total |
|---|---|---|---|---|---|
| fp32 upstream | 256,5 MB | 101,4 MB | 36,4 MB | 3,7 MB | 398,1 MB |
| fp16 (esta build) | 128,4 MB | 50,7 MB | 18,4 MB | 3,7 MB (fp32) | 201,2 MB |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser TTS, los riesgos típicos incluyen sesgos de acento, género y prosodia, pero no hay datos al respecto.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o audio ininteligible: se documenta que la cuantización int8 del duration_predictor destruye la salida (43 % de la duración correcta), por lo que no debe reintentarse esa conversión sin validación.
- La build no funciona en Android de gama de entrada (Snapdragon 685): la descarga no llegó a completarse en las pruebas.
- Licencia Open RAIL-M: permite uso comercial y redistribución, pero impone condiciones; en particular, las restricciones de uso del Attachment A deben trasladarse a los usuarios finales como términos exigibles. El código de ejemplo de Supertonic es MIT y los pesos Open RAIL-M; una auditoría automática que lea un solo LICENSE por archivo se equivocará.
- El repositorio upstream fue archivado el 9 de septiembre de 2026, por lo que no cabe esperar actualizaciones del modelo base.
- No se documentan idiomas soportados ni comportamiento multilingüe; no debe asumirse cobertura más allá de lo que se pruebe.
- El tiempo de carga inicial de 88 s es alto para una primera visita y debe gestionarse con indicadores de progreso y caché del navegador.
- El modelo está pensado para navegador con WebGPU; en entornos sin WebGPU el rendimiento y la compatibilidad no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huwaiza/supertonic-3-fp16-onnx
- Modelo base: https://huggingface.co/supertone-oss-archive/supertonic-3
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Demo en vivo: https://timbrereads.com/read-aloud
- Sitio del proyecto: https://timbrereads.com
