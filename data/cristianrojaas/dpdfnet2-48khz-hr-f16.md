# CristianRojaas/dpdfnet2-48khz-hr-f16

## Resumen

dpdfnet2-48khz-hr-f16 es una conversión a formato safetensors en precisión de 16 bits de los pesos del modelo `dpdfnet2_48khz_hr` desarrollado por Ceva-IP, un sistema de mejora de voz (speech enhancement) y supresión de ruido de banda completa (fullband) que opera a 48 kHz. El modelo elimina el ruido de fondo de grabaciones de voz manteniendo la señal hablada, y está pensado para su integración en pipelines de audio en tiempo real o en procesado por lotes.

El repositorio, publicado por CristianRojaas, no contiene el grafo computacional sino únicamente los pesos en safetensors con nombres y formas compatibles con PyTorch, listos para ser cargados por código propio como el que usa el proyecto AI-Voice-InterConnector. El modelo base cuenta con 2.582.609 parámetros totales, lo que lo sitúa en la categoría de modelos ligeros aptos para ejecución en CPU o GPU de gama baja.

Su relevancia radica en que ofrece una alternativa de código abierto bajo licencia Apache-2.0 para limpieza de voz de alta fidelidad (48 kHz), un caso de uso creciente en telefonía VoIP, grabación de podcast, asistentes de voz y preprocesado para modelos de reconocimiento de habla. Al ser una obra derivada sin reentrenamiento, la fidelidad respecto al original de Ceva-IP es prácticamente total: la diferencia en el audio limpio queda más de 70 dB por debajo de la señal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red de mejora de voz de Ceva-IP; el repo solo contiene pesos) |
| Parametros totales | 2.582.609 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio; ventana y salto en metadatos del archivo) |
| Tipos de cuantizacion | F16 (63 tensores de matrices) y F32 (105 tensores de sesgos, normalizaciones y escalas) |
| Idiomas soportados | No disponibles (independiente del idioma; procesa señal de audio) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Frecuencia de muestreo | 48 kHz |
| Pipeline | audio-to-audio |
| Modelo base | Ceva-IP/DPDFNet |
| Tamano del repo | 0.0 GB (redondeado en el Hub) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original. Por los nombres de los tensores descritos en la model card (celdas recurrentes con orden de puertas `torch.nn.GRU`, convoluciones con normalización por lotes incorporada, normalizaciones ERB y espectrales, y un decodificador ERB), se trata de una red híbrida que combina procesado en dominio espectral (bandas ERB) con capas recurrentes y convolucionales, típica de los sistemas de mejora de voz. No se especifica si emplea atención, estado espacio-temporal u otras innovaciones.

No se dispone de datos sobre el corpus de entrenamiento, el número de tokens o horas de audio, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de audio). La conversión aquí publicada no reentrena ni modifica el modelo: solo cambia el formato (de ONNX a safetensors) y la precisión de las matrices densas, recurrentes y convolucionales a 16 bits, manteniendo en 32 bits los sesgos, normalizaciones y escalas por canal. Los nombres y formas siguen la convención de PyTorch, y las convoluciones ya incorporan su normalización por lotes como en el ONNX original. La conversión es reproducible bit a bit.

## Capacidades

- Supresión de ruido de fondo en grabaciones de voz a 48 kHz (banda completa).
- Mejora de voz (speech enhancement) en pipeline audio-to-audio.
- Procesado de señal independiente del idioma (opera sobre audio, no sobre texto).
- Ejecución con código propio cargando los pesos safetensors (proyecto AI-Voice-InterConnector).
- Compatible con conversión a ONNX Runtime, TensorFlow Lite o PyTorch usando el repositorio original de Ceva-IP.
- No dispone de soporte de tool calling, agentes, visión ni generación de texto: es un modelo exclusivamente de audio.

## Casos de uso

- Limpieza de grabaciones de podcast y locución: el modelo elimina ruido de fondo en audio a 48 kHz, frecuencia estándar de producción profesional, manteniendo la calidad de la voz para su publicación directa.
- Preprocesado para reconocimiento automático de habla (ASR): aplicar el modelo antes de un sistema ASR reduce el ruido ambiental y mejora la tasa de acierto en entornos ruidosos.
- Telefonía VoIP y videollamadas: al tener solo 2,58 millones de parámetros, puede ejecutarse en tiempo real en CPU o GPU modesta para limpiar la señal del micrófono antes de transmitirla.
- Asistentes de voz y altavoces inteligentes: integrado en el pipeline de captura, mejora la relación señal-ruido antes de la detección de palabra clave o del reconocimiento de comandos.
- Restauración de archivos de audio históricos o grabaciones de campo: elimina ruido estacionario (ventiladores, tráfico, zumbido) en material grabado a 48 kHz.
- Integración en aplicaciones de escritorio mediante AI-Voice-InterConnector: el repositorio está pensado para ser cargado directamente por ese proyecto con código propio, sin depender de ONNX Runtime.
- Procesado por lotes en servidores: al ser ligero, permite limpiar grandes volúmenes de audio en CPU sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica proporcionada es que, en dos grabaciones con ruido, la diferencia entre el audio limpio generado por esta conversión y el del modelo original con ONNX Runtime queda más de 70 dB por debajo de la señal, lo que indica una fidelidad prácticamente idéntica al original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB para los pesos (2,58 millones de parámetros en F16/F32), más el estado de las capas recurrentes y los buffers de audio; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos unos cientos de MB libres.
- Opciones de despliegue: carga directa de safetensors con código propio (como AI-Voice-InterConnector), conversión a ONNX Runtime, TensorFlow Lite o PyTorch usando el repositorio original de Ceva-IP. No se menciona soporte para vLLM, llama.cpp ni Ollama (no aplica a modelos de audio).
- Latencia y throughput estimados: no disponibles. Dependen de la implementación y del hardware; al ser un modelo de 2,58 M de parámetros, es esperable baja latencia en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| dpdfnet2-48khz-hr-f16 (este) | 2.582.609 | Audio 48 kHz | Apache-2.0 | Hugging Face (safetensors) |
| Ceva-IP/DPDFNet (original) | No disponible | Audio 48 kHz | Apache-2.0 | Hugging Face (ONNX) |
| Otros modelos de speech enhancement de código abierto | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa disponible es con el modelo original de Ceva-IP, del que este repositorio es una conversión de formato y precisión sin cambios funcionales. No se dispone de información sobre alternativas comparables en la búsqueda proporcionada.

## Limitaciones y advertencias

- Solo contiene pesos, no el grafo computacional: no puede ejecutarse directamente con ONNX Runtime, TensorFlow Lite o PyTorch sin usar el repositorio original de Ceva-IP o código propio que reconstruya la red.
- Los nombres de los tensores siguen la convención de PyTorch y las celdas recurrentes ordenan las puertas como `torch.nn.GRU`; cualquier implementación debe respetar ese orden.
- No se han publicado benchmarks objetivos (PESQ, STOI, DNSMOS) en la información disponible, por lo que el rendimiento cuantitativo frente a otros sistemas no está documentado.
- Al ser una conversión a 16 bits de las matrices, existe un error de redondeo aunque la diferencia medida frente al original es inferior a -70 dB.
- No se especifican sesgos, idiomas ni dominios de entrenamiento; el modelo procesa señal de audio y no depende del idioma, pero su comportamiento en condiciones acústicas no vistas (ruido no estacionario, reverberación fuerte) no está documentado.
- Licencia Apache-2.0: permite uso comercial y modificación, pero debe mantenerse la atribución a Ceva-IP y el aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo redondeado a 0.0 GB; conviene verificar la integridad mediante el SHA-256 publicado.

## Enlaces

- Hugging Face: https://huggingface.co/CristianRojaas/dpdfnet2-48khz-hr-f16
- Modelo original: https://huggingface.co/Ceva-IP/DPDFNet
- Código del modelo original: https://github.com/ceva-ip/DPDFNet
- Artículo: https://arxiv.org/abs/2512.16420
- Proyecto consumidor: https://github.com/CristianRojas-SoftwareEngineer/AI-Voice-InterConnector
- Formato safetensors: https://github.com/huggingface/safetensors
