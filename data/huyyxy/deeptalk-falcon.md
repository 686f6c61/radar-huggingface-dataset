# huyyxy/DeepTalk-Falcon

## Resumen

DeepTalk-Falcon es una conversión a ONNX del modelo Falcon Small para extracción de hablante objetivo con información audiovisual (AV-TSE, audio-visual target speaker extraction). El modelo original fue desarrollado por JusperLee y colaboradores (Sang, Li, Li, Huang y Hu) y presentado en NeurIPS 2026 con el título "Efficient Streaming Audio-Visual Target Speaker Extraction for Real-World Acoustic Scenes". Esta variante concreta, publicada por el usuario huyyxy, empaqueta los pesos en dos grafos ONNX listos para ejecutarse con onnxruntime.

El problema que resuelve es el de aislar la voz de una persona concreta dentro de una grabación de vídeo con múltiples hablantes solapados. Para ello combina la información visual de la zona bucal del objetivo (50 fotogramas de 88 × 88 píxeles en escala de grises) con el espectrograma del audio mezclado, de modo que el modelo aprende a correlacionar los movimientos de labios con la fuente sonora correspondiente y estima el espectro de la voz objetivo.

Su relevancia práctica radica en que permite montar un pipeline de extracción de voz por hablante en local, sin GPU dedicada ni dependencias pesadas, procesando ventanas de 2 segundos de audio y vídeo sincronizados. El repositorio incluye además los recursos de detección y seguimiento facial InspireFace (paquete Pikachu) necesarios para localizar al objetivo en el vídeo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal audiovisual para extracción de hablante objetivo (AV-TSE); codificador visual + separador de espectro. Arquitectura interna detallada no disponible |
| Parámetros totales | No disponible (variante "Falcon Small") |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa ventanas de 2 segundos de audio-vídeo sincronizado |
| Tipos de cuantización | Pesos exportados a ONNX (cuantización específica no disponible) |
| Idiomas soportados | No disponible (el modelo opera sobre señal de audio, no sobre texto) |
| Licencia | Apache 2.0 (pesos Falcon); InspireFace/Pikachu sujeto a términos de terceros |
| Formato de pesos | ONNX (`falcon_visual.onnx`, `falcon_separator.onnx`) + paquete InspireFace `Pikachu` |

## Arquitectura y entrenamiento

El modelo es una red de extracción de hablante objetivo audiovisual (AV-TSE) que se ejecuta en dos etapas encadenadas. La primera, `falcon_visual.onnx`, toma 50 fotogramas de 88 × 88 píxeles en escala de grises correspondientes a la región bucal del hablante objetivo y los codifica en un vector de características visuales. La segunda, `falcon_separator.onnx`, combina ese vector visual con el espectrograma del audio mezclado para estimar el espectro de la voz del hablante seleccionado. La transformada de Fourier de corto tiempo (STFT) y su inversa las gestiona la aplicación anfitriona, no los grafos ONNX.

Según la cita del autor, el trabajo original se presentó en NeurIPS 2026 bajo el título "Efficient Streaming Audio-Visual Target Speaker Extraction for Real-World Acoustic Scenes", lo que indica un diseño orientado a streaming y a escenas acústicas reales. No se dispone de información sobre el número de tokens o horas de entrenamiento, la composición del conjunto de datos, ni sobre si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables en un modelo de separación de audio). Tampoco se detallan innovaciones concretas como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de la voz de un hablante objetivo a partir de vídeo con audio sincronizado, usando la información visual de los labios como pista de selección.
- Procesamiento en ventanas de 2 segundos de audio-vídeo sincronizado por inferencia.
- Localización y seguimiento del rostro objetivo mediante el paquete InspireFace (Pikachu), que permite seleccionar al hablante por su cara.
- Exportación de la pista de audio resultante a 16 kHz, mono, PCM16, con la misma duración que el vídeo original y silencio en los tramos en que el objetivo no aparece.
- Ejecución en navegador para escucha en tiempo real con auriculares y ejecución offline en Python para exportar pistas WAV.
- No es un modelo de generación de texto, razonamiento, código ni matemáticas; no soporta tool calling ni agentes.
- Capacidades multilingües no aplicables (opera sobre señal de audio, no sobre texto).

## Casos de uso

- Extracción de la voz de un entrevistado en grabaciones de entrevistas: el modelo aísla la pista del hablante seleccionado por su rostro, lo que permite obtener un WAV limpio y alineado temporalmente con el vídeo original para su posterior edición o transcripción.
- Limpieza de audio en reuniones y videoconferencias grabadas: seleccionando al ponente por su cara, se obtiene una pista mono de 16 kHz con silencios en los tramos en que no habla, facilitando la generación de actas o subtítulos por hablante.
- Producción de podcast y vídeo multitudinario: cuando varios invitados hablan a la vez, el modelo separa la voz de cada uno para mezclarla o editarla de forma independiente.
- Accesibilidad y subtitulado: al aislar la voz de un hablante concreto se mejora la relación señal-ruido antes de pasarla a un sistema de reconocimiento automático del habla, reduciendo errores de transcripción en entornos ruidosos.
- Análisis forense o de archivo audiovisual: extraer la voz de una persona concreta en material grabado para su revisión, siempre que se cuente con autorización para procesar el contenido.
- Demostración interactiva en navegador: el proyecto incluye una experiencia web para escuchar en tiempo real la voz extraída de un vídeo, útil para validar la calidad del pipeline antes de integrarlo en producción.
- Integración en pipelines de postproducción: la salida ONNX puede ejecutarse con onnxruntime en un servidor sin GPU, encajando en flujos automatizados de procesamiento por lotes de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 0,1 GB, por lo que los dos grafos ONNX y el paquete InspireFace son ligeros y caben con holgura en memoria.
- VRAM estimada: no disponible de forma explícita; por el tamaño del repositorio y el diseño de streaming, la inferencia es viable en CPU con onnxruntime.
- GPU recomendadas: no se especifican; el proyecto está pensado para ejecutarse con onnxruntime, lo que permite CPU, GPU consumer (por ejemplo RTX 3060 o superiores) o aceleradores compatibles con ONNX Runtime.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte ONNX Runtime; no se detallan requisitos mínimos.
- Opciones de despliegue: onnxruntime (Python y navegador), más el SDK InspireFace para la parte de detección y seguimiento facial. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepTalk-Falcon (esta variante) | AV-TSE en ONNX | No disponible (Falcon Small) | Ventanas de 2 s de audio-vídeo | Apache 2.0 (pesos Falcon) | Hugging Face + GitHub |
| JusperLee/Falcon (original) | AV-TSE | No disponible | No disponible | Apache 2.0 | Hugging Face |
| DeepTalk-ASD | Detección de hablante activo (ASD) | No disponible | No disponible | No disponible | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría. La única comparación cualitativa posible es con el modelo base JusperLee/Falcon, del que esta variante es una conversión a ONNX, y con DeepTalk-ASD, que resuelve la tarea relacionada pero distinta de identificar quién habla en cada momento en lugar de extraer su voz.

## Limitaciones y advertencias

- Los perfiles de cara, las oclusiones, la desincronización entre audio y vídeo o los errores de seguimiento facial pueden provocar fugas de voz o contaminación con otros hablantes.
- Cuando varios hablantes hablan simultáneamente, se recomienda contrastar el resultado con el vídeo original antes de darlo por válido.
- Cada inferencia procesa únicamente 2 segundos de audio-vídeo sincronizado; no se puede seleccionar al hablante objetivo introduciendo solo audio.
- La aplicación anfitriona debe encargarse de la STFT y su inversa; llamar directamente al separador requiere convertir la salida a forma de onda.
- El modelo no genera texto ni realiza tareas de razonamiento, código o matemáticas; no debe emplearse para esos fines.
- La licencia Apache 2.0 cubre los pesos Falcon, pero el uso o redistribución de los recursos InspireFace (paquete Pikachu) está sujeto a términos de terceros que deben revisarse por separado.
- Solo debe procesarse audio y vídeo para el que se cuente con autorización.
- No se dispone de información sobre sesgos, idiomas soportados ni rendimiento medido en benchmarks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información sobre validación independiente de esta conversión ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/huyyxy/DeepTalk-Falcon
- Repositorio GitHub: https://github.com/huyyxy/DeepTalk-Falcon
- Demostración en navegador: https://huyyxy.github.io/DeepTalk-Falcon/
- Guía de uso offline en Python: https://github.com/huyyxy/DeepTalk-Falcon/blob/main/docs/offline.zh-CN.md
- Registro de conversión y validación ONNX: https://github.com/huyyxy/DeepTalk-Falcon/blob/main/docs/onnx-validation.zh-CN.md
- Pesos v0.0.1: https://huggingface.co/huyyxy/DeepTalk-Falcon/tree/main/v0.0.1
- Modelo base JusperLee/Falcon: https://huggingface.co/JusperLee/Falcon
- Repositorio Falcon original: https://github.com/JusperLee/Falcon
- Licencia Falcon: https://huggingface.co/huyyxy/DeepTalk-Falcon/blob/main/v0.0.1/LICENSE-Falcon
- Avisos de terceros (InspireFace): https://github.com/huyyxy/DeepTalk-Falcon/blob/main/web/notices/SOURCES.txt
- Manifiesto de pesos y SHA-256: https://github.com/huyyxy/DeepTalk-Falcon/blob/main/weights/manifest.json
- InspireFace SDK: https://github.com/HyperInspire/InspireFace
- DeepTalk-ASD: https://huggingface.co/huyyxy/DeepTalk-ASD
