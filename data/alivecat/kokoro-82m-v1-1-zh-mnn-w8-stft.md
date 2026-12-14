# alivecat/kokoro-82m-v1.1-zh-mnn-w8-stft

## Resumen

Kokoro-82m-v1.1-zh-mnn-w8-stft es una conversión comunitaria del modelo de síntesis de voz Kokoro 82M v1.1 zh al formato MNN, cuantizada a 8 bits (W8) y con las dos capas de base de la transformada inversa de STFT mantenidas en coma flotante (FP32) para preservar la reconstrucción de la onda. Lo publica el usuario alivecat y deriva del export ONNX de csukuangfj sobre el modelo original hexgrad/Kokoro-82M-v1.1-zh.

El modelo resuelve el problema de ejecutar TTS de calidad en dispositivos con recursos limitados: al estar en MNN con pesos embebidos y cuantización W8, el grafo ocupa una fracción del tamaño del original, lo que lo hace apto para inferencia on-device en móviles y sistemas embebidos. El interés técnico está en la decisión de mantener en FP32 solo las capas de reconstrucción de forma de onda, un compromiso entre compresión y fidelidad de audio.

Con 82 millones de parámetros, soporte para chino e inglés y licencia Apache 2.0, es una opción práctica para integrar TTS multilingüe en aplicaciones locales sin depender de servicios en la nube. El repositorio ocupa aproximadamente 0,1 GB e incluye el grafo `model.mnn` junto con `conversion.json` con los ajustes y digests SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (TTS neuronal, basada en StyleTTS2 con decoder iSTFTNet); conversión a grafo MNN |
| Parametros totales | 82 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | W8 (8 bits) en el grueso del grafo; FP32 en las dos capas base de la STFT inversa |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (`model.mnn` con pesos embebidos) + `conversion.json` |
| Tamano del repositorio | ~0,1 GB |
| Salida | onda de audio con tensor de rango tres |
| Modelo base | hexgrad/Kokoro-82M-v1.1-zh |

## Arquitectura y entrenamiento

El modelo original Kokoro sigue una arquitectura de TTS neuronal inspirada en StyleTTS2, con un decoder del tipo iSTFTNet que genera la forma de onda directamente mediante una transformada inversa de STFT. La conversión aquí publicada no reentrena el modelo: parte del export ONNX de csukuangfj y lo transforma a un grafo MNN cuantizado a 8 bits. La innovación concreta de esta ficha es que las dos capas de base de la STFT inversa se mantienen en FP32, ya que cuantizarlas degradaba la reconstrucción de la onda; el resto de pesos va en W8.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o ajuste fino en esta conversión, más allá de que el modelo base es la variante v1.1 zh de Kokoro. El autor incluye los ajustes de conversión y los digests SHA-256 en `conversion.json` para permitir verificar la reproducibilidad del proceso. El grafo tiene los pesos embebidos, de modo que no requiere un fichero de pesos externo.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en chino e inglés.
- Generación de onda de audio directamente desde el grafo, con salida de tensor de rango tres.
- Ejecución on-device gracias a la cuantización W8 y al formato MNN.
- Preservación de la fidelidad de reconstrucción de onda mediante capas iSTFT en FP32.
- Integración con adaptadores Kokoro compatibles con grafos MNN de estilo ONNX.
- No incluye frontend de texto ni banco de voces: estos recursos se distribuyen por separado.

## Casos de uso

- Lectura por voz en aplicaciones móviles: el grafo MNN cuantizado permite sintetizar texto en el propio dispositivo sin conexión, reduciendo latencia y coste de servidor.
- Asistentes de voz embebidos: integrado en un adaptador Kokoro compatible, puede generar respuestas habladas en chino e inglés dentro de un asistente local.
- Accesibilidad: conversión de texto a audio para lectores de pantalla o aplicaciones de apoyo a personas con discapacidad visual, con despliegue local.
- Sistemas de navegación o anuncios por voz: generación de avisos cortos en tiempo real en dispositivos con recursos limitados.
- Prototipado de interfaces conversacionales: permite probar flujos de TTS multilingüe sin depender de APIs externas, al ser Apache 2.0.
- Educación y aprendizaje de idiomas: síntesis de frases en chino e inglés para aplicaciones de práctica de pronunciación en local.
- Integración en pipelines de IoT: al caber en ~0,1 GB y ejecutarse en MNN, puede desplegarse en hardware embebido con memoria reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al tratarse de un modelo de 82 M de parámetros en W8 con capas iSTFT en FP32, el grafo completo ocupa del orden de decenas de megabytes; el repositorio completo es de ~0,1 GB.
- GPU recomendadas: no requiere GPU dedicada; está pensado para CPU y aceleradores móviles mediante MNN. Puede ejecutarse en GPUs consumer (RTX 4090, etc.) si el runtime MNN lo soporta, pero no es su objetivo.
- Cabe en GPU consumer: sí, con margen amplio, aunque el caso de uso principal es on-device en CPU.
- Opciones de despliegue: runtime MNN con un adaptador Kokoro compatible; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| alivecat/kokoro-82m-v1.1-zh-mnn-w8-stft | 82 M | zh, en | MNN W8 + FP32 iSTFT | Apache 2.0 | Conversión on-device con capas iSTFT en FP32 |
| hexgrad/Kokoro-82M-v1.1-zh | 82 M | zh, en | PyTorch/safetensors (modelo base) | Apache 2.0 | Modelo original sin cuantizar |
| csukuangfj/kokoro-multi-lang-v1_1 | 82 M | multilingüe | ONNX | Apache 2.0 | Export ONNX del que deriva esta conversión |
| KindBrave/kokoro-multi-lang-v1_1-MNN-Custom | 82 M | multilingüe | MNN | Apache 2.0 | Snapshot de frontend compatible citado por el autor |

## Limitaciones y advertencias

- El modelo no incluye frontend de texto ni banco de voces; hay que aportar diccionarios, recursos de fonemización y voice bank del snapshot compatible, con sus propias licencias.
- Requiere un adaptador Kokoro que soporte el grafo MNN de estilo ONNX y la salida de onda de rango tres; no es un modelo autónomo listo para usar.
- La cuantización W8 puede introducir degradaciones menores en la calidad de audio frente al modelo original, aunque las capas iSTFT en FP32 mitigan el problema en la reconstrucción.
- Solo cubre chino e inglés; no hay soporte de otros idiomas en esta variante.
- Riesgo de alucinación y sesgos: no se han documentado para esta conversión; al ser un modelo TTS, los riesgos se centran en pronunciación incorrecta o artefactos de audio.
- Uso comercial permitido por la licencia Apache 2.0, pero deben respetarse las licencias de los recursos de frontend y voces distribuidos por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alivecat/kokoro-82m-v1.1-zh-mnn-w8-stft
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Export ONNX de referencia: https://huggingface.co/csukuangfj/kokoro-multi-lang-v1_1/tree/423bfb9ccd6a66115a76602a9630ffea265ae176
- Snapshot de frontend compatible: https://huggingface.co/KindBrave/kokoro-multi-lang-v1_1-MNN-Custom/tree/8902386456c12c2c325d14eeb122e257be627966
