# doktorsiapa/tinyvoca-ms-f2m2

## Resumen

tinyvoca-ms-f2m2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por el usuario de Hugging Face doktorsiapa. Se trata de un fine-tune de dos voces del modelo tiny-voca, ramificado desde `doktorsiapa/tinyvoca-ms-husein-m2` en el paso 100000 y entrenado hasta el paso 135000, orientado a voz de informativos y política en malayo. El modelo genera audio a 24000 Hz a partir de texto malayo procesado con el frontend fonético eSpeak NG (versión 103), con un vocabulario de 84 símbolos.

El modelo se distribuye en dos formatos: checkpoints de inferencia en PyTorch (`inference_best.pt` en el paso 103000 e `inference_last.pt` en el paso 135000) y un modelo ONNX exportado (opset 17, `external_noise=False`) pensado para ejecución en navegador. El repositorio ocupa aproximadamente 0,1 GB, y el checkpoint con mejor mel predicho de validación (0,502992) es el del paso 103000 entre los conservados en disco.

Su relevancia es limitada pero concreta: cubre síntesis de voz malaya con dos voces diferenciadas y una ruta de despliegue ligera (ONNX en navegador) con control explícito de parámetros prosódicos (velocidad, tono y rango de tono). Ahora bien, la licencia del modelo upstream (`mesolitica/Malaysian-TTS`) no está declarada explícitamente y las voces son sintéticas o clonadas, por lo que el propio autor recomienda mantener el repositorio en privado hasta revisar la licencia y el consentimiento de las voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (arquitectura TTS acústica; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (TTS por secuencia de texto, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malayo (`ms`) |
| Licencia | other (fine-tune de `mesolitica/Malaysian-TTS`, sin licencia upstream declarada) |
| Formato de pesos | PyTorch (`.pt`, `inference_best.pt` e `inference_last.pt`) y ONNX (`onnx/model.onnx`, opset 17) |

Datos adicionales del modelo card: frecuencia de muestreo de 24000 Hz, vocabulario de 84 símbolos con frontend eSpeak NG malayo v103, dos voces (`F2` Shafiqah Idayu, índice 0; `M2` Husein, índice 1), entradas ONNX `tokens, stress, voice, speed, pitch_shift, pitch_range` y salidas ONNX `audio, durations`.

## Arquitectura y entrenamiento

El modelo pertenece a la familia tiny-voca, una arquitectura de síntesis de voz acústica que produce audio a 24 kHz y además devuelve duraciones (`durations`) junto con la señal de audio, lo que permite controlar la alineación temporal en la generación. La entrada se tokeniza con el frontend fonético eSpeak NG para malayo (versión 103) en un vocabulario de 84 símbolos, e incluye campos de estrés (`stress`), selección de voz (`voice`) y control prosódico (`speed`, `pitch_shift`, `pitch_range`).

El entrenamiento parte del checkpoint del paso 100000 de `doktorsiapa/tinyvoca-ms-husein-m2` y se prolonga hasta el paso 135000 sobre voz de informativos y política en malayo con dos voces. El card indica que el entrenamiento alcanzó el objetivo (`last_step 135000 / target_steps 135000`, `Complete training reached target: True`). El mejor checkpoint según mel predicho de validación es el del paso 103000, con un valor de 0,502992 entre los checkpoints conservados en disco; el checkpoint final es el del paso 135000. No se especifican en la información disponible el número de tokens de audio, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El card incluye huellas (fingerprints) de frontend, configuración y componente acústico para verificar la reproducibilidad del pipeline de exportación.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo a 24000 Hz.
- Dos voces diferenciadas seleccionables por índice: `F2` (Shafiqah Idayu, índice 0) y `M2` (Husein, índice 1).
- Control prosódico explícito mediante los parámetros `speed`, `pitch_shift` y `pitch_range`.
- Salida de duraciones (`durations`) junto al audio, útil para alineación temporal y postprocesado.
- Ejecución en navegador mediante el modelo ONNX exportado (opset 17, `external_noise=False`).
- Inferencia en PyTorch con los checkpoints `inference_best.pt` (paso 103000) e `inference_last.pt` (paso 135000).
- Soporte de marcas de estrés (`stress`) en la entrada fonética.
- No se documentan capacidades de clonación de voz en inferencia, tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Locución de boletines informativos en malayo: el modelo está ajustado específicamente a voz de informativos y política en malayo, con dos voces (femenina y masculina) que permiten alternar narrador y co-narrador en un mismo boletín generado por lotes.
- Lectura automática de titulares y artículos en una web de noticias malaya: la ruta ONNX permite generar el audio en el navegador del lector sin enviar el texto a un servidor, reduciendo coste de infraestructura y latencia de red.
- Prototipado de asistentes de voz en malayo: con los parámetros `speed`, `pitch_shift` y `pitch_range` se puede ajustar el estilo de locución y validar la naturalidad antes de invertir en un modelo mayor.
- Generación de avisos institucionales o contenido de divulgación política: las dos voces permiten producir mensajes diferenciados por hablante a partir de texto plano con el frontend eSpeak NG.
- Investigación en TTS de bajo recurso para malayo: el repositorio incluye `training_config.json`, `metrics.jsonl`, `export_summary.json` y muestras `samples/*.wav`, lo que facilita reproducir el fine-tune y comparar curvas de validación.
- Evaluación de despliegue ligero en el navegador: el modelo ONNX de 0,1 GB de repositorio sirve para medir tiempos de carga, consumo de memoria y calidad percibida en un cliente web antes de decidir un despliegue en servidor.
- Generación de audiolibros o pódcast de nicho en malayo: la salida de `durations` permite sincronizar subtítulos o resaltado de texto con el audio generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad es el mel predicho de validación del mejor checkpoint en disco: 0,502992 en el paso 103000. No hay cifras de MOS, WER, RTF ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,1 GB, pero no se declara el número de parámetros ni el pico de memoria).
- GPU recomendadas: no disponible; no se especifican modelos de GPU en la información proporcionada.
- Ejecución en GPU de consumo: no disponible; el tamaño del repositorio (0,1 GB) sugiere que el modelo es pequeño, pero no hay confirmación de requisitos en tarjetas como RTX 4090 o similares.
- Despliegue: inferencia en PyTorch con los checkpoints `.pt` y ejecución en navegador con ONNX Runtime (`onnx/model.onnx`, opset 17, `external_noise=False`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no son el runtime típico de un modelo TTS.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el card indica que el modelo se debe mantener privado hasta revisar la licencia upstream y el consentimiento de las voces, lo que condiciona cualquier puesta en producción.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Voces | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| tinyvoca-ms-f2m2 | TTS acústico (tiny-voca) | malayo (`ms`) | 2 (F2, M2) | PyTorch + ONNX | other (upstream sin licencia declarada) | 24 kHz, eSpeak NG v103, 84 símbolos |
| doktorsiapa/tinyvoca-ms-husein-m2 | TTS acústico (tiny-voca) | malayo (`ms`) | no disponible | no disponible | no disponible | Modelo padre del que se ramifica en el paso 100000 |
| mesolitica/Malaysian-TTS | TTS | malayo (`ms`) | no disponible | no disponible | sin licencia explícita declarada | Modelo base upstream del fine-tune |

No se dispone de datos de benchmarks ni de parámetros para establecer comparaciones de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Licencia: el modelo se publica como `other` y es un fine-tune de `mesolitica/Malaysian-TTS`, que no tenía licencia explícita declarada upstream. El autor recomienda mantener el repositorio en privado hasta revisar la licencia del modelo base, por lo que el uso comercial no está garantizado.
- Derechos de voz: las voces son sintéticas o clonadas; el propio card exige revisar el consentimiento de los hablantes antes de cualquier uso público.
- Idioma: solo malayo (`ms`); no hay soporte declarado para otros idiomas ni para mezcla de idiomas.
- Riesgo de alucinación acústica: no hay evaluación publicada de errores de pronunciación ni de fidelidad al texto, más allá del mel de validación (0,502992 en el paso 103000).
- Longitud de entrada: no se documenta el límite de texto por inferencia ni el comportamiento en secuencias largas.
- Sesgos: el ajuste se centra en voz de informativos y política en malayo, por lo que el estilo puede no generalizar a registros coloquiales, técnicos u otras variantes dialectales.
- Estado del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ofrece documentación de uso, dependencias ni script de inferencia en la información disponible; la integración requiere trabajo adicional por parte del usuario.
- Trazabilidad: el card incluye huellas de frontend, configuración y componente acústico; cualquier cambio en el frontend eSpeak NG (versión 103) o en la tokenización invalidaría la correspondencia con los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doktorsiapa/tinyvoca-ms-f2m2
- Modelo padre citado en el card: `doktorsiapa/tinyvoca-ms-husein-m2` (sin URL directa en la información disponible)
- Modelo base upstream citado en el card: `mesolitica/Malaysian-TTS` (sin URL directa en la información disponible)
- Frontend fonético: eSpeak NG, versión 103 (sin URL en la información disponible)
- No se proporcionan papers, blogs, repositorios de código ni demos adicionales en la información disponible.
