# empiriolabsai/canora-russian

## Resumen

Canora Russian es un modelo de síntesis de voz (text-to-speech) en ruso desarrollado por EmpirioLabs, publicado bajo licencia Apache 2.0. Se trata de un ajuste fino (finetune) del conocido Kokoro-82M de hexgrad, por lo que hereda su arquitectura compacta de 82 millones de parámetros y su velocidad de inferencia. El modelo incorpora una única voz femenina llamada `vera` y está diseñado específicamente para leer correctamente números, fechas, horas y precios tal y como los pronuncia un hablante nativo de ruso.

La relevancia del modelo reside en su relación entre calidad y tamaño: con solo 82 millones de parámetros y un fichero ONNX int8 de 115 MB, consigue una tasa de error de palabra (WER) del 3,05% y una puntuación de naturalidad UTMOS de 4,12 en la evaluación interna del autor, superando en naturalidad a todas las voces Piper probadas y a las voces rusas de Kokoro-ru. Además, se integra directamente con el paquete estándar `kokoro` de Python y ofrece pesos ONNX en precisión completa, media precisión e int8 para ONNX Runtime y transformers.js.

El modelo está orientado a un único idioma (ruso) y a una única voz, lo que lo convierte en una opción especializada para despliegues ligeros de TTS en ruso, tanto en servidor como en navegador o dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (finetune de hexgrad/Kokoro-82M) |
| Parametros totales | 82 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (recomendado ~500 fonemas por llamada) |
| Tipos de cuantizacion | ONNX full precision, ONNX half precision, ONNX int8 |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), ONNX (.onnx), voces en .pt |

## Arquitectura y entrenamiento

Canora Russian es un ajuste fino del modelo Kokoro-82M, un modelo TTS de arquitectura compacta basado en StyleTTS 2 (el tag `style_text_to_speech_2` aparece en los metadatos del repositorio). El modelo trabaja a nivel de fonemas: el texto se convierte primero a fonemas rusos mediante un módulo `g2p_ru.py` incluido en el repositorio, que utiliza RUAccent (licencia MIT) para colocar la tonicidad y la letra ё. La síntesis se realiza con una voz empaquetada (`voices/vera.pt`) y una frecuencia de muestreo de 24 kHz.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no los especifica. La innovación principal es el tratamiento específico de números, fechas, horas y precios para que se lean como lo haría un hablante nativo, junto con la inclusión de pesos ONNX en tres precisiones para facilitar el despliegue multiplataforma.

## Capacidades

- Síntesis de voz en ruso con una única voz femenina (`vera`).
- Lectura correcta de números, fechas, horas y precios según la convención oral rusa.
- Salida de audio a 24 kHz.
- Inferencia mediante el paquete estándar `kokoro` de Python.
- Exportación ONNX para ONNX Runtime y transformers.js (ejecución en navegador).
- Cuantización int8 para despliegues con recursos limitados.
- Módulo de conversión texto a fonema con colocación de tonicidad mediante RUAccent.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Lectura de noticias y artículos en ruso: el modelo convierte texto en audio de forma rápida (3,6x tiempo real en PyTorch) y maneja correctamente cifras y fechas habituales en prensa.
- Asistentes de voz para atención al cliente en ruso: al ser un modelo pequeño (115 MB en int8) puede desplegarse en servidores modestos para generar respuestas habladas con baja latencia.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que necesiten una voz rusa natural y ligera, ejecutable incluso en el navegador mediante transformers.js.
- Anuncios y avisos en transporte público: la lectura precisa de horas y números de andén o ruta (por ejemplo, "14:35, quinto andén") encaja con sistemas de megafonía automatizada.
- Audiolibros y contenido educativo: generación de narraciones en ruso con una voz consistente, dividiendo el texto en fragmentos de unos 500 fonemas.
- Prototipado rápido de aplicaciones de voz: al cargarse con el paquete `kokoro` estándar, permite integrar TTS ruso en pocas líneas de código sin infraestructura pesada.
- Sistemas embebidos o de borde: el tamaño reducido y la versión int8 permiten ejecutar síntesis en dispositivos con poca memoria.

## Benchmarks y rendimiento

Evaluación interna de EmpirioLabs (23-11-2026) sobre 200 frases rusas no vistas, transcritas con `openai/whisper-large-v3`:

| Sistema | WER | UTMOS |
|---|---:|---:|
| Canora Russian `vera` | 3,05% | 4,12 |
| `zaakirio/kokoro-ru` `dima` | 2,84% | 3,75 |
| `zaakirio/kokoro-ru` `sveta` | 2,90% | 3,81 |
| Piper `ru_RU-irina-medium` | 3,93% | 3,70 |
| Piper `ru_RU-dmitri-medium` | 6,10% | 2,89 |
| Piper `ru_RU-ruslan-medium` | 6,57% | 3,01 |
| Piper `ru_RU-denis-medium` | 7,60% | 3,09 |

La versión int8 ONNX obtiene 3,41% WER y UTMOS 3,12 en las mismas frases. La identificación de idioma con Whisper large-v3 da una probabilidad media de ruso de 0,99 para `vera`.

Velocidad medida en 4 hilos de un AMD EPYC 7713 (segundos de audio por segundo de cómputo): PyTorch 3,6x tiempo real, ONNX precisión completa 3,9x, ONNX int8 4,6x.

## Requisitos de hardware

- VRAM estimada: el modelo es muy pequeño; en PyTorch ocupa del orden de unos cientos de MB, y la versión ONNX int8 pesa 115 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria libre, y también en CPU.
- Opciones de despliegue: paquete `kokoro` de Python con PyTorch, ONNX Runtime (full, half e int8) y transformers.js para navegador.
- Latencia y throughput: 3,6x tiempo real en PyTorch, 3,9x en ONNX full y 4,6x en ONNX int8 sobre 4 hilos de AMD EPYC 7713; el rendimiento depende del procesador y del número de hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER (ru) | UTMOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Canora Russian `vera` | 82 M | Ruso | 3,05% | 4,12 | Apache 2.0 | Hugging Face |
| zaakirio/kokoro-ru `dima` | 82 M (Kokoro) | Ruso | 2,84% | 3,75 | no disponible en la información | Hugging Face |
| zaakirio/kokoro-ru `sveta` | 82 M (Kokoro) | Ruso | 2,90% | 3,81 | no disponible en la información | Hugging Face |
| Piper `ru_RU-irina-medium` | no disponible | Ruso | 3,93% | 3,70 | no disponible en la información | Hugging Face / Piper |

## Limitaciones y advertencias

- Una sola voz (`vera`, femenina); no permite cambiar de hablante.
- Solo soporta ruso; no es multilingüe.
- El WER es ligeramente superior al de las voces `dima` y `sveta` de kokoro-ru (3,05% frente a 2,84% y 2,90%), aunque la naturalidad (UTMOS) es superior.
- La cuantización int8 degrada la calidad: 3,41% WER y UTMOS 3,12 frente a 3,05% y 4,12 en precisión completa.
- Se recomienda limitar cada llamada a unos 500 fonemas y dividir textos largos en frases para evitar degradación.
- El módulo de texto a fonema descarga modelos de RUAccent (~690 MB) en el primer uso, lo que añade dependencia externa.
- Riesgo de errores en la lectura de números o abreviaturas poco habituales no cubiertas por el módulo G2P.
- No se han publicado datos sobre sesgos demográficos o acústicos del modelo.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las licencias de las dependencias (RUAccent es MIT) y de los modelos base utilizados en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/canora-russian
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo comparable kokoro-ru: https://huggingface.co/zaakirio/kokoro-ru
- Web de EmpirioLabs: https://empiriolabs.ai
- Plataforma de EmpirioLabs: https://platform.empiriolabs.ai
- Repositorio de RUAccent: https://github.com/Den4ikAI/ruaccent
- Discord de EmpirioLabs: https://discord.gg/bM52azW4ZD
