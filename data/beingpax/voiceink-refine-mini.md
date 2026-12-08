# beingpax/VoiceInk-Refine-Mini

## Resumen

VoiceInk Refine Mini es un modelo de lenguaje compacto especializado en la limpieza de transcripciones de voz a texto. Lo desarrolla beingpax como componente del ecosistema VoiceInk, una aplicación de dictado para macOS. El modelo resuelve un problema muy concreto: las transcripciones automáticas de voz contienen muletillas, repeticiones, correcciones habladas sin aplicar y formatos numéricos inconsistentes; este modelo recibe ese texto crudo y devuelve únicamente el texto limpio, preservando el idioma y las palabras del hablante.

Técnicamente es un fine-tune de Qwen3.5-0.8B con 752.393.024 parámetros totales, distribuido en dos formatos: una versión MLX de 4 bits (cuantización afín con tamaño de grupo 64, 0,42 GB) pensada para inferencia en dispositivo, y una versión de 16 bits en bfloat16 con pesos fusionados (1,7 GB) para recuantización o reentrenamiento. La versión actual, publicada el 1 de diciembre de 2026, amplía el soporte a inglés, francés, alemán, español y polaco, frente a la primera release de octubre de 2026 que era solo en inglés.

Su relevancia radica en el enfoque: en lugar de usar un modelo grande de propósito general para postprocesar dictados, ofrece una alternativa de menos de 1.000 millones de parámetros que cabe en un Mac con Apple Silicon y se ejecuta localmente. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afín con grupo de 64 (MLX); bfloat16 (16 bits) |
| Idiomas soportados | Inglés, francés, alemán, español, polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (4 bits) y safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only denso de la familia Qwen, y se ha ajustado mediante fine-tuning supervisado para la tarea de limpieza de transcripciones. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

La innovación principal no reside en la arquitectura, sino en la especialización: el modelo aprende a eliminar muletillas propias de cada idioma ("euh" en francés, "ähm" en alemán, "este" en español, "yyy" en polaco), a aplicar correcciones habladas del tipo "el martes, no, el jueves", a interpretar puntuación dictada oralmente ("coma", "punto y aparte", "virgule", "Komma") y a formatear importes, fechas, horas e identificadores según las convenciones de cada lengua. Además, respeta nombres deletreados y conserva el registro y las palabras del hablante. El prompt de sistema debe ser exacto y se recomienda desactivar el modo de razonamiento (etiquetas think) y usar temperatura 0,3.

## Capacidades

- Limpieza de transcripciones: elimina muletillas, repeticiones accidentales y frases abandonadas en los cinco idiomas soportados.
- Aplicación de correcciones habladas: resuelve autocorrecciones del tipo "el martes, no, el jueves" o sus equivalentes en francés, alemán, español y polaco.
- Puntuación y maquetación dictadas: convierte indicaciones orales ("coma", "punto y aparte", "virgule", "nowa linia") en signos y saltos reales.
- Formateo numérico localizado: escribe importes ("1 250 €", "2.400 €"), fechas ("23 de junio") y horas ("14:45") según la convención de cada idioma.
- Formateo de listas, correos electrónicos y citas, con las comillas y convenciones propias de cada lengua.
- Resolución de nombres deletreados: usa la forma escrita cuando el hablante deletrea un nombre.
- Conservación del idioma y del registro: devuelve solo el texto limpio, sin añadir contenido nuevo.
- No soporta tool calling, function calling, agentes, visión ni audio; es exclusivamente texto a texto.

## Casos de uso

- Dictado en macOS con VoiceInk: el modelo es la pieza de postprocesado que la aplicación descarga para convertir la salida cruda del reconocimiento de voz en texto publicable, ejecutándose en local sobre Apple Silicon.
- Transcripción de reuniones y notas de voz: limpia el texto generado por un motor ASR antes de archivarlo o enviarlo por correo, eliminando titubeos y aplicando la puntuación dictada.
- Atención al cliente con agentes humanos: convierte notas de voz de operadores en mensajes formateados con importes y fechas correctos, reduciendo el trabajo manual de corrección.
- Documentación clínica o legal dictada: aplica correcciones habladas y formatea identificadores y fechas, siempre que se revise el resultado por el riesgo en cifras grandes.
- Localización multilingüe de subtítulos: limpia transcripciones en inglés, francés, alemán, español o polaco manteniendo el idioma original, útil en pipelines de subtitulado.
- Automatización de correos dictados: formatea listas, citas y direcciones de correo con las convenciones de cada idioma antes de insertar el texto en un cliente de correo.
- Prototipado de asistentes de voz en local: al ser un modelo de 0,42 GB en 4 bits, permite iterar en un portátil sin depender de APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la versión de 4 bits ocupa 0,42 GB de pesos; la de 16 bits, 1,7 GB. El consumo real de memoria es algo superior por el contexto y el runtime.
- Hardware objetivo: Apple Silicon Mac (requisito explícito de la model card) con un runtime MLX que soporte Qwen3.5.
- GPU consumer: cabe holgadamente en cualquier Mac con Apple Silicon; no se documenta soporte para GPU NVIDIA en la información disponible.
- Despliegue: `mlx_lm` con `load` y `generate`; la versión de 16 bits en safetensors puede cargarse en otros runtimes, pero no se detallan cuáles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceInk Refine Mini | 752 M | No disponible | 5 | Apache 2.0 | Hugging Face, MLX y safetensors |
| Qwen3.5-0.8B (base) | ~0,8 B | No disponible | No disponible | No disponible en la información | Hugging Face |
| Modelos ASR genéricos (Whisper y similares) | Variable | Variable | Amplio | Variable | Amplia |

La comparación con alternativas de la misma categoría (limpieza de transcripciones) no está disponible en la información proporcionada; la referencia más directa es el modelo base Qwen3.5-0.8B, del que hereda arquitectura y tamaño.

## Limitaciones y advertencias

- Solo texto: no acepta audio ni puede recuperar palabras que falten en la transcripción original.
- Cobertura limitada a cinco idiomas; el polaco es el más débil según el autor.
- Riesgo de error en números grandes hablados ("quince mil", "hundertachtzig"); conviene verificar importes, fechas y nombres contra la transcripción original.
- En inglés tiende a convertir números pequeños en dígitos ("twenty minutes" pasa a "20 minutes").
- Puede fallar en casos límite de formato: nombres deletreados, negaciones, autocorrecciones, límites de comillas y maquetación de listas.
- No debe usarse para responder preguntas, resumir ni reescribir el mensaje del hablante.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-0.8B conviene revisar también las condiciones del modelo base y conservar los avisos de licencia.
- El prompt de sistema debe usarse de forma literal y con razonamiento desactivado; desviarse de esa configuración puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beingpax/VoiceInk-Refine-Mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
