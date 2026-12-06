# clickup/deepfilternet3-onnx

## Resumen

DeepFilterNet 3 es un modelo de mejora de voz (speech enhancement) en tiempo real desarrollado por Hendrik Schröter y colaboradores, publicado originalmente en Interspeech 2023 bajo el título "DeepFilterNet: Perceptually Motivated Real-Time Speech Enhancement". Este repositorio concreto, `clickup/deepfilternet3-onnx`, es una exportación ONNX del modelo oficial copiada byte a byte desde el repositorio `Rikorose/DeepFilterNet` en su commit v0.5.6, publicada por ClickUp para su uso en el plugin de mejora de voz de Scene Studio, donde libDF compilado a WebAssembly consume los ficheros.

El modelo resuelve el problema de la supresión de ruido y la mejora de voz en audio mono a 48 kHz, operando en saltos de 480 muestras (hops) con una latencia de salida de 1.440 muestras que el llamador debe descartar. No es un modelo de lenguaje ni un transformer generativo: es un modelo de audio-to-audio especializado en filtrado de ruido, con una arquitectura de dos etapas (un encoder ERB y un decoder de filtro profundo) propia de DeepFilterNet.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue (los pesos ONNX empaquetados en un tar.gz de 7.983.136 bytes) más que de un modelo entrenado por ClickUp. El repositorio no incluye información sobre parámetros, dataset de entrenamiento ni benchmarks propios; toda la documentación técnica remite al paper y al repositorio original de DeepFilterNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepFilterNet (encoder ERB + decoder de filtro profundo), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio por tramas; hops de 480 muestras a 48 kHz) |
| Tipos de cuantizacion | no disponible (los ficheros ONNX se distribuyen sin cuantizar en el archivo tar.gz) |
| Idiomas soportados | no aplica (procesamiento de audio, independiente del idioma) |
| Licencia | MIT o Apache-2.0, a eleccion del usuario (segun DeepFilterNet original) |
| Formato de pesos | ONNX (enc.onnx, erb_dec.onnx, df_dec.onnx, config.ini dentro de `DeepFilterNet3_onnx.tar.gz`) |

## Arquitectura y entrenamiento

DeepFilterNet 3 emplea una arquitectura de dos etapas: una primera etapa basada en un encoder de banco de filtros ERB (equivalent rectangular bandwidth) que opera sobre el espectro de la señal, y una segunda etapa de filtro profundo (deep filter) que refina la señal en el dominio temporal. Esta combinación está motivada perceptualmente y está diseñada para funcionar en tiempo real con un coste computacional bajo, lo que la hace apta para despliegue en dispositivos y en el navegador vía WebAssembly.

El repositorio no proporciona detalles sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre si se empleó RLHF o DPO (no aplica a un modelo de audio). La model card remite al paper de Interspeech 2023 para la descripción técnica completa. Los parámetros de inferencia documentados son: atenuación sin límite, umbrales de −15, 35 y 35 dB, y máscara del filtro profundo reducida por su máximo. La salida llega 1.440 muestras tarde, que el llamador debe descartar.

## Capacidades

- Supresión de ruido y mejora de voz en audio mono a 48 kHz.
- Procesamiento en tiempo real por tramas de 480 muestras (hops), apto para streaming.
- Funcionamiento independiente del idioma (procesa señal de audio, no texto).
- Exportación ONNX que permite su ejecución en entornos con runtime ONNX, incluido WebAssembly mediante libDF.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio generativo.
- No se documentan capacidades multilingües porque no aplican.

## Casos de uso

- Mejora de voz en el navegador: el plugin `@time-loop/scene-studio-plugin-enhance-voice` de ClickUp carga los ficheros ONNX mediante libDF compilado a WebAssembly, de modo que la supresión de ruido se ejecuta en el cliente sin enviar el audio a un servidor.
- Llamadas y videoconferencias en tiempo real: los hops de 480 muestras a 48 kHz permiten procesar el audio con latencia de trama baja, adecuada para limpiar la señal del micrófono antes de codificarla.
- Preprocesado para sistemas de reconocimiento automático de voz (ASR): al reducir el ruido de fondo antes de la transcripción, se mejora la relación señal-ruido que recibe el motor ASR.
- Grabación y postproducción de pódcast: limpieza de ruido ambiental en grabaciones mono a 48 kHz antes de la mezcla final.
- Aplicaciones de accesibilidad: mejora de la señal de micrófono en herramientas de dictado o comunicación asistida que corren en el dispositivo.
- Despliegue en dispositivos con recursos limitados: el tamaño compacto del archivo (7,98 MB) y la naturaleza ONNX permiten integrarlo en apps de escritorio o móviles con runtime ONNX, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (PESQ, STOI, SI-SDR) ni comparaciones numéricas; solo remite al paper de Interspeech 2023 para la evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamaño del artefacto (7,98 MB) y la naturaleza de la arquitectura, el modelo está pensado para ejecución en CPU.
- GPU recomendadas: no disponible; el caso de uso documentado es WebAssembly en el navegador, sin GPU.
- Compatibilidad con GPU de consumo: no se documenta, pero el diseño de DeepFilterNet está orientado a tiempo real en dispositivos de bajos recursos.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), libDF compilado a WebAssembly, y el binario `deep-filter -D` del repositorio original.
- Latencia y throughput estimados: la salida llega 1.440 muestras tarde a 48 kHz (aproximadamente 30 ms de retardo de salida que el llamador descarta); no se documentan cifras de throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de mejora de voz (por ejemplo, RNNoise, Demucs o variantes de DeepFilterNet) que permitan una comparación numérica fiable de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo entrenado por ClickUp: los pesos se copian byte a byte del repositorio original en el commit v0.5.6 y no se actualizan; una nueva exportación implicaría un nuevo nombre de fichero.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento, y no debe evaluarse con benchmarks de LLM.
- Solo procesa audio mono a 48 kHz en hops de 480 muestras; usarlo con otras frecuencias o canales requiere remuestreo o adaptación externa.
- La salida está retrasada 1.440 muestras, que el llamador debe descartar; ignorar este detalle produce artefactos o desalineación.
- La licencia del repositorio figura como MIT, pero la model card aclara que DeepFilterNet original es MIT o Apache-2.0 a elección del usuario; conviene verificar los ficheros `LICENSE-MIT` y `LICENSE-APACHE` del repositorio original antes de uso comercial.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque no aplican a un modelo de audio; sí puede degradarse en condiciones de ruido no representadas en su entrenamiento, extremo no cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB reportado por la plataforma, lo que sugiere que la carga puede estar incompleta o recién publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/clickup/deepfilternet3-onnx
- Repositorio original de DeepFilterNet: https://github.com/Rikorose/DeepFilterNet
- Commit de origen (v0.5.6): https://github.com/Rikorose/DeepFilterNet/commit/978576aa8400552a4ce9730838c635aa30db5e61
- Paper: H. Schröter, T. Rosenkranz, A. N. Escalante-B. y A. Maier, "DeepFilterNet: Perceptually Motivated Real-Time Speech Enhancement", Interspeech 2023
- ClickUp: https://clickup.com/
