# ali10x/ovoz-tts-v1

## Resumen

Ovoz TTS v1 es un modelo de síntesis de voz (text-to-speech) para uzbeko desarrollado por OvozAI y publicado por el usuario ali10x en Hugging Face. Se trata de un modelo muy compacto, de 4,5 millones de parámetros, con una única voz y una frecuencia de muestreo de salida de 24 kHz. Su principal propuesta de valor es la eficiencia: está pensado para ejecutarse en CPU o directamente en el navegador, sin necesidad de GPU.

El modelo se distribuye en formato ONNX (opset 17, 21 MB) junto con un front-end de texto en JavaScript (`uz-frontend.mjs`) que convierte texto uzbeko en latín o cirílico a tokens del modelo, incluyendo la expansión de números, fechas, horas y porcentajes a palabras. Según el autor, alcanza aproximadamente 68 veces la velocidad de tiempo real en un solo hilo de Apple M2 y unas 30 veces en Chrome mediante WebAssembly, con la primera frase disponible en unos 50 ms.

Es relevante porque cubre un idioma con pocos recursos en el ámbito TTS (uzbeko) con una licencia permisiva (Apache-2.0) y un despliegue extremadamente ligero, lo que facilita su integración en aplicaciones web, bots y dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; pesos en ONNX opset 17 y PyTorch) |
| Parametros totales | 4,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 tokens por frase |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32; no se documentan cuantizaciones) |
| Idiomas soportados | uzbeko (uz), en escritura latina y cirílica |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, 21 MB) y PyTorch (.pt, paso 45.000) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (no se especifica si es un transformer, un modelo acústico con vocoder separado u otra variante). Se sabe que el modelo consume tokens generados por un front-end de texto, junto con una marca de estrés (`stress`), un identificador de voz (`voice`), un factor de velocidad (`speed`), un desplazamiento de tono (`pitch_shift`, en log F0) y un rango de tono (`pitch_range`). Produce dos salidas: audio float32 a 24 kHz mono y `durations`, que indica la duración en frames (256 muestras cada uno) de cada token.

El front-end en JavaScript (`uz-frontend.mjs`) realiza la fonemización y normalización del texto uzbeko en latín o cirílico, expandiendo números, fechas, horas y porcentajes a palabras. Los pesos PyTorch corresponden al paso 45.000 de entrenamiento, pero no se documentan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor menciona que el vocoder tiene un carácter ligeramente sintético.

## Capacidades

- Síntesis de voz en uzbeko a 24 kHz mono, con una única voz.
- Procesamiento de texto en escritura latina y cirílica.
- Normalización de números, fechas, horas y porcentajes a palabras en el front-end.
- Control de velocidad de habla (`speed`, con 1 como valor normal).
- Control de tono mediante `pitch_shift` (en log F0; 0,058 equivale aproximadamente a un semitono) y `pitch_range`.
- Procesamiento frase a frase (hasta 512 tokens por frase) con función `splitSentences` para textos largos.
- Salida de duraciones por token (`durations`), útil para alineamiento temporal.
- Ejecución en CPU y en navegador mediante WebAssembly (onnxruntime-web) o en Node.js (onnxruntime-node).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de textos en aplicaciones web: el modelo puede ejecutarse en el navegador con WebAssembly y onnxruntime-web, sintetizando frases de hasta 512 tokens con una latencia de primera frase de unos 50 ms, lo que permite interfaces de lectura sin servidor.
- Bots de Telegram y asistentes conversacionales en uzbeko: OvozAI lo integra en un bot de Telegram; su tamaño de 21 MB en ONNX facilita desplegarlo en servidores modestos o funciones serverless sin GPU.
- Accesibilidad y lectores de pantalla: al correr en CPU a unas 68 veces tiempo real en un hilo de Apple M2, puede leer contenido dinámico en dispositivos de usuario final sin depender de servicios en la nube.
- Doblaje y generación de audio para vídeo: el control de velocidad y de tono (`speed`, `pitch_shift`, `pitch_range`) permite ajustar la locución a duraciones objetivo y a distintas voces derivadas de la voz base.
- Sistemas de anuncios y avisos por voz en kioscos o dispositivos embebidos: el modelo cabe en 21 MB y funciona sin GPU, lo que lo hace adecuado para hardware con recursos limitados.
- Generación de datasets de audio sintético en uzbeko: la salida de `durations` por token facilita la creación de alineamientos temporales para entrenar o evaluar otros sistemas de voz.
- Prototipado rápido de productos de voz para el mercado uzbeko: la licencia Apache-2.0 y la disponibilidad de un front-end en JavaScript reducen el trabajo de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de velocidad: aproximadamente 68 veces tiempo real en un hilo de Apple M2, unas 30 veces en Chrome con WebAssembly en un hilo, y unos 50 ms hasta la primera frase.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ONNX ocupa 21 MB y puede ejecutarse en CPU.
- GPU recomendadas: no aplica; el diseño está orientado a CPU y navegador.
- Cabe en cualquier equipo consumer, incluidos dispositivos embebidos y navegadores, dado su tamaño de 4,5 M de parámetros.
- Opciones de despliegue: onnxruntime-node (Node.js), onnxruntime-web (navegador, WebAssembly) y pesos PyTorch (.pt) para entornos Python.
- Latencia y throughput: primera frase en torno a 50 ms; aproximadamente 68 veces tiempo real en un hilo de Apple M2 y 30 veces en Chrome (WebAssembly, un hilo), según el autor.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia del mismo autor y ecosistema, existen los modelos de reconocimiento de voz uzbeko `ovoz-stt-v1-220m` y `ovoz-stt-v1-600m`, pero realizan la tarea inversa (speech-to-text) y no son directamente comparables en parámetros ni rendimiento.

## Limitaciones y advertencias

- El front-end falla con números de 13 o más dígitos, elimina el signo menos y lee "4.5" como dos frases.
- El vocoder tiene un carácter ligeramente sintético, según el propio autor.
- Una sola voz disponible; no se documenta clonación de voz ni voces múltiples.
- Procesa una frase a la vez (hasta 512 tokens); los textos largos deben dividirse con `splitSentences`.
- Solo soporta uzbeko; no se documentan otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación, aunque al ser un modelo TTS el riesgo principal es de pronunciación incorrecta en textos no cubiertos por el front-end.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo `LICENSE` del repositorio.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que puede indicar que los archivos no están subidos o que las métricas no se han actualizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ali10x/ovoz-tts-v1
- Demo en navegador: https://ovozai.uz/en/tts-v1
- Blog técnico: https://ovozai.uz/en/blog/ovoz-tts-v1
- Sitio de OvozAI: https://ovozai.uz/en
- Modelo STT relacionado: https://huggingface.co/ali10x/ovoz-stt-v1-220m
- Modelo STT relacionado: https://huggingface.co/ali10x/ovoz-stt-v1-600m
- onnxruntime-node: https://www.npmjs.com/package/onnxruntime-node
