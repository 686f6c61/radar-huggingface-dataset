# desert-ant-labs/voz

## Resumen

Voz es un modelo de reconocimiento automático del habla (ASR) desarrollado por Desert Ant Labs, diseñado para transcripción en dispositivo con marcas de tiempo a nivel de palabra en 25 idiomas. El modelo se distribuye a través de la librería `litert` y está optimizado para ejecutarse en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador, con especial énfasis en el Apple Neural Engine mediante Core ML.

La propuesta de valor principal es la privacidad y el rendimiento: el audio nunca abandona el dispositivo, y en plataformas Apple el modelo transcribe 10 minutos de audio en aproximadamente un segundo, con el codificador ejecutándose en el Neural Engine y el decodificador en la CPU. El repositorio ocupa 4,8 GB y la versión de pesos actual es v0.7.0.

El modelo no incluye detección automática de idioma; el autor recomienda usar su modelo complementario Ear para identificar el idioma antes de la transcripción. La licencia es propietaria de código disponible (`desert-ant-labs-source-available`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador para ASR (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (mencionado para el codificador en Android) |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | desert-ant-labs-source-available (propietaria, código disponible) |
| Formato de pesos | Core ML (Apple), Ant Kernels (Android, Linux, Windows, WebAssembly); tamano del repo 4,8 GB |

## Arquitectura y entrenamiento

La información disponible describe un modelo de tipo codificador-decodificador para reconocimiento automático del habla, con marcas de tiempo a nivel de palabra con resolución de 80 ms. En plataformas Apple el codificador se ejecuta en el Neural Engine mediante Core ML y el decodificador en la CPU. En Android, Linux y Windows el modelo se ejecuta sobre los Ant Kernels, kernels propios del autor para el espectrograma mel, el codificador int8 y el decodificador. En navegador se ejecuta en WebAssembly.

No se han publicado detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens de audio procesados ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documenta ninguna innovación técnica concreta más allá de la integración con el Neural Engine y los kernels propios. El modelo descarga únicamente los ficheros del runtime correspondiente al dispositivo: 399 MB para los Ant Kernels.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos.
- Marcas de tiempo a nivel de palabra con resolución de 80 ms.
- Ejecución completamente en dispositivo, sin envío de audio a servidores.
- Soporte de vocabulario personalizado para nombres propios y jerga (en Swift y Kotlin; no disponible en JavaScript).
- Transcripción en tiempo real mediante `LiveConfiguration`.
- Cancelación de transcripciones en curso (en Kotlin, mediante cancelación de corrutina).
- Descarga anticipada del modelo y caché de programas Core ML.
- Ejecución en iOS, macOS, tvOS, visionOS, Android, Linux, Windows y navegador.
- En Windows, ejecución en GPU de Intel Arc 140V y AMD Radeon 820M, o en CPU en el resto.
- No incluye detección automática de idioma; requiere un paso previo con el modelo Ear.

## Casos de uso

- Transcripción de reuniones en dispositivo: el modelo genera actas con marcas de tiempo por palabra, útil para identificar quién dijo qué y para sincronizar con grabaciones. La resolución de 80 ms permite alinear el texto con el audio con precisión suficiente para revisión posterior.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de palabra permiten generar subtítulos SRT o VTT con sincronización fina, sin depender de servicios en la nube y sin exponer contenido confidencial.
- Dictado y notas de voz en aplicaciones móviles: al ejecutarse en el Neural Engine en iOS y macOS, permite transcripción casi instantánea (10 minutos en aproximadamente un segundo) sin conexión a red, adecuado para apps de productividad.
- Atención al cliente con grabaciones sensibles: al no salir el audio del dispositivo, cumple requisitos de privacidad en sectores como salud, banca o legal, donde el envío a la nube no es aceptable.
- Búsqueda y análisis de archivos de audio: la transcripción con timestamps permite indexar grabaciones largas y localizar fragmentos por palabra clave, con el vocabulario personalizado para nombres de participantes o términos técnicos.
- Accesibilidad en aplicaciones: transcripción en tiempo real para personas con discapacidad auditiva, con soporte multilingüe en 25 idiomas europeos y ejecución local que evita latencia de red.
- Procesamiento por lotes en servidores Linux: los Ant Kernels permiten integrar el modelo en pipelines de transcripción masiva en Linux, con la ventaja de no requerir GPU dedicada en todos los casos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es que en plataformas Apple el modelo transcribe 10 minutos de audio en aproximadamente un segundo (factor de tiempo real aproximado de 600x), con el codificador en el Neural Engine y el decodificador en la CPU. En Android, el autor advierte que los factores de tiempo real son muy inferiores a los del Neural Engine.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo se ejecuta en dispositivo con cuantización int8 en el codificador; el tamaño del runtime de Ant Kernels es de 399 MB.
- GPU recomendadas: Apple Neural Engine (plataformas Apple); GPU Intel Arc 140V y AMD Radeon 820M en Windows; CPU en el resto de máquinas Windows.
- Compatibilidad con GPU de consumo: sí, en Apple Silicon y en las GPU integradas mencionadas para Windows; no se documenta soporte para GPU NVIDIA o AMD dedicadas.
- Opciones de despliegue: SDK propio de Desert Ant Labs para Swift, Kotlin y JavaScript; Core ML en Apple; Ant Kernels en Android, Linux, Windows y WebAssembly en navegador. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Apple, 10 minutos de audio en aproximadamente un segundo; en Android, factores de tiempo real muy inferiores según el autor. No se proporcionan cifras concretas para Android, Linux, Windows ni navegador.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parámetros que permitan una comparativa cuantitativa rigurosa con alternativas como Whisper (OpenAI) o modelos ASR de código abierto. La información disponible solo permite comparar cualitativamente:

| Aspecto | Voz | Alternativas ASR de código abierto |
|---|---|---|
| Ejecución en dispositivo | Sí, con Core ML y Ant Kernels | Variable; Whisper requiere conversión a GGUF/ONNX |
| Idiomas | 25 europeos | Whisper cubre más idiomas |
| Marcas de tiempo por palabra | Sí, resolución 80 ms | Whisper ofrece timestamps por segmento, no por palabra de forma nativa |
| Licencia | Propietaria de código disponible | MIT en Whisper |
| Detección de idioma | No incluida (requiere Ear) | Whisper la incluye |
| Plataformas soportadas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador | Depende del runtime |

Los datos de parámetros y rendimiento de las alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia propietaria de código disponible (`desert-ant-labs-source-available`): es necesario revisar los términos en https://license.desertant.com/ antes de cualquier uso comercial.
- No incluye detección automática de idioma; el autor recomienda usar Ear como paso previo, lo que añade una dependencia.
- El vocabulario personalizado no está disponible en JavaScript.
- En Android y Windows, el rendimiento es sustancialmente inferior al de Apple según el propio autor.
- Si los Ant Kernels no pueden ejecutarse en el dispositivo, el modelo se marca como no soportado en lugar de recurrir a otro runtime.
- No se han publicado detalles sobre sesgos, datos de entrenamiento ni evaluación de alucinaciones; el riesgo de errores en nombres propios y términos técnicos debe mitigarse con el vocabulario personalizado.
- La primera transcripción en Apple puede tardar decenas de segundos adicionales mientras Core ML prepara el codificador para el Neural Engine.
- No se documentan parámetros totales ni arquitectura interna detallada, lo que dificulta estimar requisitos de memoria o evaluar la calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/voz
- Pesos v0.7.0: https://huggingface.co/desert-ant-labs/voz/tree/v0.7.0
- Licencia: https://license.desertant.com/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de Ear (detección de idioma): https://desertant.com/docs/ear/
