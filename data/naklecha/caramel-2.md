# naklecha/caramel-2

## Resumen

Caramel-2 es un modelo de síntesis de voz (text-to-speech) de 1.100 millones de parámetros desarrollado por naklecha. Su propuesta principal es ofrecer audio con entonación humana natural —incluyendo risas, vacilaciones, tartamudeos y pausas controlables— ejecutándose de forma completamente offline en equipos con Apple Silicon. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones.

El modelo integra dos voces en inglés (femenina y masculina) y seis tonos de expresión (normal, thinking, happy, excited, serious y shout), además de marcas de control para pausas y streaming de audio desde Python. Está empaquetado en formato MLX y safetensors, con un tamaño de repositorio de 2,4 GB, lo que lo hace viable en portátiles MacBook con unos 4 GB de espacio libre en disco.

Su relevancia reside en que combina una calidad de voz que el autor describe como estado del arte con una huella de recursos muy reducida y ejecución local sin dependencia de la nube. La contrapartida es que solo ha sido probado en macOS con Apple Silicon y únicamente soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de síntesis de voz; pesos en safetensors con vocoder y voces separados) |
| Parámetros totales | 1.100.845.632 (aproximadamente 1,1 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); archivos `model.safetensors`, `vocoder.safetensors`, `voices.safetensors` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un sistema text-to-speech de 1,1 B de parámetros con pesos en safetensors y ejecución mediante la librería MLX de Apple. El repositorio incluye tres conjuntos de pesos diferenciados: el modelo principal, un vocoder y un archivo de voces. No se especifican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

El autor indica que el modelo fue construido íntegramente en la plataforma Cloudy y que el código de referencia está en un repositorio de GitHub. Entre las características técnicas destacables están el soporte de streaming de audio desde Python (con una latencia de primer sonido de aproximadamente 0,2 segundos en un M3 Pro), la generación de múltiples tomas por línea mediante semillas distintas (por defecto cuatro, seleccionando la más limpia) y la salida en WAV a 48 kHz. No se documenta el uso de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de voz en inglés con dos voces integradas: `caramel-2-female` y `caramel-2-male`.
- Seis tonos de expresión controlables: normal, thinking, happy, excited, serious y shout.
- Marcas de pausa en el texto (`<p:200>`, `<p:500>`, `<p:900>`) como sugerencias de duración variable.
- Producción de vacilaciones y tartamudeos cuando el texto los incluye (por ejemplo, "um," o "I... I think so").
- Risas y respiraciones generadas de forma espontánea según el contexto de la frase, sin etiqueta específica.
- Múltiples tomas de una misma línea mediante el parámetro `--seed` y selección automática de la mejor con `--best-of`.
- Streaming de audio desde Python para reproducir mientras se genera el resto.
- Interfaz web local para introducir texto, elegir voz y tono y escuchar el resultado.
- Salida en archivos WAV a 48 kHz y funcionamiento completamente offline.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Audiolibros y cuentos infantiles: el modelo permite generar narraciones con pausas naturales, cambios de tono y hasta dos voces para diálogos, ejecutándose localmente en un MacBook sin coste por inferencia.
- Podcasts y audio de ficción: combinando las voces femenina y masculina con los seis tonos se pueden producir conversaciones entre personajes, con vacilaciones y risas que aportan realismo.
- Voces para aplicaciones y videojuegos: la licencia Apache 2.0 permite integrar el modelo en productos comerciales, generando líneas de diálogo en tiempo de desarrollo o incluso en tiempo de ejecución con streaming.
- Atención al cliente y avisos automatizados: para mensajes en inglés con tono controlado (serious o normal), el modelo genera locuciones claras y offline, útil en entornos con requisitos de privacidad.
- Accesibilidad y lectura de texto: la interfaz web local permite convertir texto en audio para usuarios con discapacidad visual o para escuchar documentos en un Mac sin conexión.
- Prototipado rápido de contenido de audio: gracias a la generación de múltiples tomas por línea y a la selección automática de la mejor, se puede iterar sobre guiones sin salir del equipo local.
- Doblaje o locución de material educativo: el control de pausas y tono facilita adaptar la cadencia a vídeos explicativos o tutoriales en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma que el modelo es "el estado del arte actual en producción de audio con sonido humano", pero no se aportan métricas objetivas (MOS, WER, comparativas con otros sistemas TTS) en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo ocupa aproximadamente 2,4 GB en disco y requiere unos 4 GB de espacio libre.
- GPU recomendadas: Apple Silicon (MacBook y otros Mac con chip de Apple). El autor indica que no se ha probado en NVIDIA GPU, aunque sugiere que podría portarse usando `mlx[cuda]` o reescribiendo las partes MLX en PyTorch.
- Cabe en hardware de consumo: sí, en equipos Mac con Apple Silicon; no hay datos de consumo en GPU de consumo tipo RTX.
- Opciones de despliegue: MLX (librería nativa de Apple), script `caramel.py` con CLI, `CaramelEngine` desde Python para cargar el modelo una sola vez, y una interfaz web local (`web.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en un M3 Pro, el primer sonido tarda aproximadamente 0,2 segundos con streaming. Con `--best-of 1` la generación es aproximadamente el doble de rápida que con el valor por defecto de cuatro tomas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de text-to-speech.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Solo ha sido probado en macOS con Apple Silicon; el funcionamiento en Linux, Windows o GPU NVIDIA no está verificado.
- No se documentan sesgos conocidos ni evaluación de alucinaciones o errores de pronunciación, aunque el autor advierte que los textos largos producen más errores y recomienda líneas de una a tres frases.
- Las marcas de pausa son sugerencias: la duración exacta varía.
- Las risas y respiraciones no se controlan mediante etiquetas; aparecen cuando el modelo lo considera adecuado.
- No hay información sobre cuantizaciones disponibles ni sobre el contexto máximo de entrada.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones de atribución.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy incipiente y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/naklecha/caramel-2
- Repositorio de código: https://github.com/naklecha/caramel-2
- Demos de audio (16 clips): https://cloudy.so/caramel
- Plataforma de construcción: https://cloudy.so
