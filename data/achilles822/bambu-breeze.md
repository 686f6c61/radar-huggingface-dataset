# Achilles822/bambu-breeze

## Resumen

Bambu Breeze es un modelo de síntesis de voz (text-to-speech) de pesos abiertos con 82 millones de parámetros, ajustado finamente a partir de Kokoro-82M (hexgrad) por el autor Achilles822. Su objetivo principal es la lectura natural de vietnamita con tonos completos, incluyendo la normalización de números, fechas, unidades, monedas y fórmulas, y la lectura de palabras y frases en inglés insertadas en texto vietnamita. Su reducido tamaño permite inferencia más rápida que el tiempo real en CPU.

El modelo se publica bajo licencia Apache 2.0 y ofrece tres variantes de despliegue: pesos completos en PyTorch (762,5 MB), pesos en fp16 con safetensors (163,6 MB) y una versión ONNX que no requiere PyTorch (23,1 MB para el encoder BERT y 302,1 MB para el sintetizador). Aunque está orientado al vietnamita, la model card declara soporte para otros idiomas (inglés, chino, japonés, español, francés, italiano, portugués e hindi) mediante distintos front-ends de fonemización. La salida es audio mono a 24 kHz.

El modelo es relevante porque demuestra que un TTS de calidad razonable para una lengua de recursos medios como el vietnamita puede entrenarse con un presupuesto reducido (350 horas de GPU A100 80 GB, unos 400 USD) y desplegarse en hardware muy modesto, incluyendo CPU sin PyTorch, lo que facilita su integración en aplicaciones locales y servidores compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural basado en Kokoro-82M (encoder BERT + sintetizador); detalles internos no disponibles |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa texto por frases) |
| Tipos de cuantizacion | fp32 (pesos completos .pth), fp16 (safetensors), ONNX (CPU) |
| Idiomas soportados | vietnamita (principal), ingles, chino, japones, espanol, frances, italiano, portugues, hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth, .safetensors, .onnx; voces en .npy |

## Arquitectura y entrenamiento

Bambu Breeze se basa en Kokoro-82M, un modelo TTS de 82 millones de parámetros. La canalización de inferencia consta de un normalizador de texto vietnamita (que expande números, fechas, unidades, monedas, abreviaturas, fórmulas químicas y matemáticas), un módulo G2P (sea-g2p para vietnamita, con tokens de tono; espeak-ng para español, francés, italiano, portugués e hindi; módulos específicos para chino y japonés) que convierte el texto a IPA, un encoder tipo BERT y un sintetizador neuronal que genera audio a 24 kHz. Cada voz utiliza un vector de estilo fijo.

El entrenamiento se realizó en dos versiones: v1.0 (publicada el 15 de diciembre de 2026) se entrenó con datos de voz sintética y v1.1 (17 de diciembre de 2026) se ajustó finamente desde v1.0. El coste declarado de v1.0 fue de 350 horas de GPU A100 80 GB, aproximadamente 400 USD a una tarifa media de 1,14 USD/hora. No se especifican en la información disponible el número de tokens de texto ni la composición detallada del conjunto de datos, ni si se emplearon técnicas de RLHF o DPO. La model card cita los artículos arXiv 2306.07691 y 2203.02395, pero no se describe en detalle su papel en el entrenamiento.

## Capacidades

- Síntesis de voz en vietnamita con tonos completos, incluyendo lectura de números, fechas, unidades, monedas, abreviaturas y fórmulas químicas y matemáticas.
- Lectura de palabras y frases en inglés dentro de texto vietnamita.
- Soporte multilingüe adicional para inglés, chino, japonés, español, francés, italiano, portugués e hindi mediante front-ends de fonemización específicos.
- Múltiples voces predefinidas (por ejemplo, `vi_nam1_bac`, `vi_nu2_bac`), cada una con un vector de estilo fijo.
- Procesamiento por lotes de frases en una sola pasada de GPU (`speak` acepta una lista de frases).
- División automática de texto largo en frases mediante `split_sentences` en `code/text_tools.py`.
- Inferencia en CPU sin PyTorch mediante la variante ONNX.
- Servidor compatible con la API de OpenAI (endpoint `/v1` de audio speech) para integrarse con aplicaciones existentes.
- Modo `--fast` en el servidor OpenAI-compatible para atender a más llamantes (tiempo de arranque aproximado de 3 minutos).
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura de noticias y artículos en vietnamita: el modelo expande números, porcentajes, fechas y monedas, y lee en voz natural frases largas divididas automáticamente en segmentos, lo que permite generar audio de boletines o resúmenes informativos con calidad consistente y sin necesidad de GPU.
- Asistentes de voz locales en dispositivos embebidos: la variante ONNX (unos 325 MB en total) se ejecuta en CPU sin PyTorch con 4 hilos, adecuada para aplicaciones de escritorio, Raspberry Pi o servidores sin GPU donde el TTS debe funcionar más rápido que el tiempo real.
- Integración con aplicaciones existentes basadas en la API de OpenAI: el servidor `openai_server.py` expone un endpoint compatible, de modo que aplicaciones que ya consumen voces de OpenAI solo necesitan cambiar `base_url` para usar Bambu Breeze, con streaming oración por oración y uso compartido de GPU entre llamantes.
- Localización de contenido en varios idiomas: además del vietnamita, el modelo puede leer texto en español, francés, italiano, portugués e hindi usando espeak-ng, y en chino y japonés con módulos específicos, lo que permite generar pistas de audio para contenidos traducidos con un solo motor.
- Generación de audio para aprendizaje de idiomas: la lectura cuidada de vietnamita con tonos y la mezcla de palabras en inglés resulta útil para materiales de práctica de pronunciación y comprensión auditiva, por ejemplo en aplicaciones de vocabulario con frases de ejemplo.
- Accesibilidad y lectura de documentos: con el normalizador de texto que maneja fórmulas, unidades y abreviaturas, el modelo puede convertir documentos técnicos, científicos o administrativos en audio para usuarios con discapacidad visual o para escucha en movilidad.
- Síntesis de voz para prototipos y demos: con tres versiones de pesos (fp32, fp16 y ONNX) y un script de servidor listo para usar, un equipo puede montar una demo web o un pipeline de generación de audio en pocas horas y con presupuesto mínimo.
- Generación de clips de audio en lote: la función `speak` procesa una lista de frases en una sola pasada, lo que encaja en pipelines de creación de contenido donde se generan cientos de fragmentos de audio a partir de guiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación (`Evaluation (v1.0)`) y muestras de audio, pero no se proporcionan cifras de métricas objetivas (MOS, WER ni comparativas numéricas) en la información suministrada. La única cifra de coste computacional disponible es la del entrenamiento de v1.0: 350 horas de GPU A100 80 GB, aproximadamente 400 USD.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño de 82 millones de parámetros. Los pesos fp16 ocupan unos 164 MB; los pesos completos en fp32, unos 762 MB. A ello se suma el estado de activación y los búferes de audio, que en la práctica permiten ejecutar el modelo en GPUs de gama baja.
- GPU recomendadas: cualquier NVIDIA con soporte de PyTorch; el modelo se entrenó en A100 80 GB, pero para inferencia resultan suficientes GPUs de consumo como RTX 3060, RTX 4060 o superiores. No se especifican requisitos mínimos concretos en la información disponible.
- Compatibilidad con GPU de consumo: sí, cabe con holgura en cualquier GPU de consumo moderna con al menos 1-2 GB de VRAM libre para la variante fp16.
- Ejecución en CPU: la variante ONNX no requiere PyTorch y se ejecuta con `onnxruntime` con un número configurable de hilos (el ejemplo usa 4). La model card afirma que el modelo puede ejecutarse más rápido que el tiempo real en CPU.
- Opciones de despliegue: PyTorch (pesos .pth o safetensors), ONNX Runtime, servidor compatible con OpenAI (`code/openai_server.py` con FastAPI y Uvicorn; requiere ffmpeg para formatos mp3, opus, aac y flac), y `--fast` para mayor concurrencia con tiempo de arranque de unos 3 minutos. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no se proporcionan cifras concretas. Se indica que en GPU `speak` lee una lista de frases en una sola pasada y que en CPU la ejecución es más rápida que el tiempo real; el modo `--fast` del servidor permite atender a más llamantes compartiendo GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Bambu Breeze (Achilles822) | 82 M | no disponible | 9 (vietnamita principal) | Apache 2.0 | Hugging Face, GitHub, Space demo, Colab | Ajuste fino de Kokoro-82M; variantes PyTorch, fp16 y ONNX; servidor OpenAI-compatible |
| Kokoro-82M (hexgrad) | 82 M | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base del que deriva Bambu Breeze |
| Otros TTS de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información suministrada de datos comparativos de benchmarks ni de especificaciones de modelos alternativos más allá de la relación con el modelo base Kokoro-82M. La comparativa con terceros modelos del mismo rango (por ejemplo, otros TTS de 80-100 millones de parámetros) no está disponible.

## Limitaciones y advertencias

- El modelo está orientado principalmente al vietnamita; el resto de idiomas (inglés, chino, japonés, español, francés, italiano, portugués e hindi) dependen de front-ends de fonemización externos (sea-g2p, espeak-ng, módulos específicos) y su calidad no está cuantificada en la información disponible.
- No se han publicado métricas objetivas de evaluación (MOS, WER ni comparativas), por lo que no es posible verificar cuantitativamente la calidad del audio frente a alternativas.
- El entrenamiento de v1.0 se realizó con voz sintética; la model card no detalla posibles sesgos de voz, acento, género ni cobertura de dialectos del vietnamita.
- Riesgo de alucinación o de pronunciación incorrecta en textos atípicos (nombres propios extranjeros, siglas poco frecuentes, jerga) no cuantificado.
- Cada voz utiliza un vector de estilo fijo, lo que limita la variabilidad prosódica y la expresividad por voz.
- La longitud del texto se procesa por frases; aunque existe `split_sentences`, el comportamiento en textos muy largos sin puntuación no está descrito.
- Si bien la licencia declarada es Apache 2.0, la model card no detalla condiciones adicionales del modelo base Kokoro-82M; conviene verificar la licencia del modelo base antes de uso comercial.
- Las dependencias externas (sea-g2p, espeak-ng, cn2an, pypinyin, pyopenjtalk-plus) pueden condicionar el despliegue en entornos restringidos.
- Los datos descriptivos de la ficha provienen de la model card del autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Achilles822/bambu-breeze
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Achilles822/bambu-demo
- Repositorio en GitHub: https://github.com/Biubiu82/bambu-breeze
- Notebook de Colab: https://colab.research.google.com/github/Biubiu82/bambu-breeze/blob/main/bambu_breeze.ipynb
- Muestra de audio: https://huggingface.co/Achilles822/bambu-breeze/resolve/main/samples/HEARME.wav
- Pesos completos: https://huggingface.co/Achilles822/bambu-breeze/resolve/main/weights/bambu.pth?download=true
- Pesos fp16: https://huggingface.co/Achilles822/bambu-breeze/resolve/main/weights/bambu-breeze-v1-fp16.safetensors?download=true
- ONNX encoder: https://huggingface.co/Achilles822/bambu-breeze/resolve/main/onnx/bambu_bert.onnx?download=true
- ONNX sintetizador: https://huggingface.co/Achilles822/bambu-breeze/resolve/main/onnx/bambu_synth.onnx?download=true
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- sea-g2p en PyPI: https://pypi.org/project/sea-g2p/
- Artículos citados en la model card: arXiv 2306.07691 y arXiv 2203.02395
