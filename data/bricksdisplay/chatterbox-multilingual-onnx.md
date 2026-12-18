# BricksDisplay/chatterbox-multilingual-ONNX

## Resumen

Chatterbox Multilingual ONNX es una exportación a formato ONNX del modelo de síntesis de voz (text-to-speech) Chatterbox Multilingual de Resemble AI, realizada por el usuario BricksDisplay. El modelo base es un TTS de código abierto con licencia MIT que soporta 23 idiomas de forma nativa y capacidad de clonación de voz zero-shot. La exportación a ONNX permite inferencia portable y rápida mediante ONNX Runtime en múltiples plataformas, sin depender de PyTorch.

El modelo se construye sobre un backbone tipo Llama de 0,5B parámetros y fue entrenado con 0,5 millones de horas de datos limpios. Destaca por ser el primer TTS open source en incorporar control de exageración emocional, una característica que permite ajustar la intensidad expresiva de la voz generada. La salida de audio se produce a 24 kHz y las muestras pueden llevar marca de agua opcional.

Este repositorio concreto (5,0 GB) contiene los pesos exportados a ONNX junto con scripts de conversión de voz y tokenización multilingüe, incluyendo soporte especial para chino y japonés mediante segmentadores adicionales (pkuseg y pykakasi). Es relevante para desarrolladores que necesitan un TTS multilingüe de calidad producción que funcione en entornos con ONNX Runtime, incluyendo despliegues en edge o entornos sin GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Llama de 0,5B parámetros con decodificación alignment-informed |
| Parametros totales | 0,5B (backbone Llama) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX exportado; el repo ocupa 5,0 GB) |
| Idiomas soportados | 23: ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, tr, zh |
| Licencia | MIT |
| Formato de pesos | ONNX (inferencia con ONNX Runtime) |
| Frecuencia de muestreo de salida | 24 kHz (S3GEN_SR = 24000) |
| Modelo base | ResembleAI/chatterbox |
| Libreria | chatterbox |
| Tamano del repositorio | 5,0 GB |

## Arquitectura y entrenamiento

El modelo emplea un backbone tipo Llama de 0,5B parámetros para la generación de tokens de habla, con una etapa de decodificación de audio (S3GEN) que sintetiza la forma de onda a 24 kHz. La inferencia está guiada por alineamiento (alignment-informed inference), lo que según el autor proporciona una estabilidad superior en la generación. El modelo fue entrenado con 0,5 millones de horas de datos limpios, aunque la composición detallada del dataset no está disponible en la información proporcionada.

La exportación a ONNX permite ejecutar el modelo con ONNX Runtime, con scripts de conversión de voz disponibles en el repositorio de GitHub del autor de la exportación. El modelo soporta control de exageración emocional (parámetro `exaggeration`), una innovación que permite ajustar la intensidad expresiva de la voz. Los parámetros por defecto recomendados son `exaggeration=0.5` y `cfg=0.5`; para habla expresiva o dramática se sugiere subir `exaggeration` a 0,7 o más, lo que tiende a acelerar el habla. La tokenización multilingüe requiere dependencias adicionales para chino (pkuseg) y japonés (pykakasi).

## Capacidades

- Síntesis de voz multilingüe en 23 idiomas de forma nativa, sin necesidad de ajuste por idioma.
- Clonación de voz zero-shot a partir de muestras de referencia.
- Control de exageración emocional para ajustar la expresividad e intensidad de la voz generada.
- Inferencia portable mediante ONNX Runtime en múltiples plataformas.
- Salida de audio a 24 kHz con marca de agua opcional.
- Script de conversión de voz incluido en el repositorio.
- Soporte de tokenización especializada para chino (Cangjie, pkuseg) y japonés (pykakasi).
- Procesador de penalización por repetición para evitar bucles en la generación de tokens de habla.
- Diseñado para uso en agentes de voz, vídeos, juegos y contenido multimedia.

## Casos de uso

- Atención al cliente con agentes de voz: el modelo puede generar respuestas habladas naturales en cualquiera de los 23 idiomas soportados, con control de expresividad para adaptar el tono según el contexto de la conversación.
- Doblaje y localización de contenido: al soportar 23 idiomas y clonación de voz zero-shot, permite generar pistas de audio en múltiples idiomas manteniendo características de la voz original a partir de una muestra.
- Generación de audiolibros y narración: el control de exageración emocional permite ajustar la expresividad para narración dramática (exaggeration ≥ 0,7) o neutra (0,5), con salida a 24 kHz adecuada para reproducción.
- Integración en agentes de IA conversacionales: la exportación ONNX permite desplegar el TTS en pipelines de agentes con ONNX Runtime, reduciendo dependencias y facilitando el despliegue en entornos con recursos limitados.
- Creación de contenido para video y juegos: la clonación de voz y el control emocional permiten generar voces de personajes con distintos registros expresivos sin necesidad de grabaciones adicionales.
- Sistemas de accesibilidad: conversión de texto a voz en 23 idiomas para lectores de pantalla o asistentes de accesibilidad, con inferencia portable en dispositivos edge mediante ONNX Runtime.
- Prototipado rápido de aplicaciones de voz: el repositorio incluye scripts de inferencia y conversión de voz listos para usar, lo que facilita la evaluación del modelo en entornos de desarrollo sin infraestructura GPU compleja.

## Benchmarks y rendimiento

Según la model card, Chatterbox ha sido comparado con sistemas propietarios como ElevenLabs y es preferido de forma consistente en evaluaciones lado a lado (side-by-side), con resultados publicados en Podos. Sin embargo, no se proporcionan cifras numéricas concretas de benchmarks (MOS, WER, etc.) en la información disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Comparativa side-by-side vs ElevenLabs | Preferido de forma consistente | Datos en Podos (sin cifras numéricas en la info disponible) |
| SoTA zero-shot English TTS | Declarado por el autor | Sin métricas numéricas disponibles |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 5,0 GB, lo que da una cota superior del espacio en disco necesario para los pesos ONNX.
- GPU recomendadas: no disponible. Al usar ONNX Runtime, el modelo puede ejecutarse en CPU o GPU según el proveedor de ejecución configurado (CUDA, DirectML, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el backbone de 0,5B parámetros sugiere que puede caber en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (versión 1.22.1 recomendada en el ejemplo de uso). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo TTS y no un LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Chatterbox Multilingual ONNX (este) | 0,5B (backbone Llama) | No disponible | 23 | MIT | ONNX | Exportación ONNX; control de exageración emocional; clonación zero-shot |
| ResembleAI/chatterbox (base) | 0,5B | No disponible | Inglés (base) | MIT | PyTorch/safetensors | Modelo original; la versión multilingüe amplía a 23 idiomas |
| ElevenLabs | No disponible (propietario) | No disponible | Múltiples | Propietaria | API | Sistema propietario; Chatterbox se declara preferido en side-by-side |
| onnx-community/chatterbox-multilingual-ONNX | 0,5B | No disponible | 23 | MIT | ONNX | Exportación ONNX alternativa de la comunidad; este repo usa su archivo Cangjie5_TC.json |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, pero al ser un modelo entrenado con 0,5M horas de datos, puede heredar sesgos de pronunciación, acento o calidad según el idioma.
- Riesgo de alucinación: en TTS, el riesgo se manifiesta como artefactos de audio, pronunciación incorrecta o inestabilidad en frases largas; el autor declara estabilidad superior gracias a la inferencia alignment-informed, pero no hay métricas objetivas.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el rendimiento por idioma puede variar y no se proporcionan métricas desglosadas por idioma. Chino y japonés requieren dependencias adicionales (pkuseg, pykakasi).
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin restricciones significativas. La marca de agua de salida es opcional.
- Caveats para producción: el repositorio tiene solo 24 descargas y 0 likes, lo que sugiere que es una exportación reciente o poco validada por la comunidad. La versión de ONNX Runtime recomendada es 1.22.1 y las dependencias están fijadas a versiones concretas (transformers 4.46.3, numpy 2.2.6, etc.), lo que puede complicar la integración en entornos con otras versiones. El parámetro `exaggeration` alto acelera el habla, lo que puede afectar la inteligibilidad. No se proporcionan datos de latencia ni throughput para planificación de capacidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BricksDisplay/chatterbox-multilingual-ONNX
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Demo samples: https://resemble-ai.github.io/chatterbox_demopage/
- Space de demo: https://huggingface.co/spaces/ResembleAI/Chatterbox
- Evaluación Podos: https://podonos.com/resembleai/chatterbox
- Scripts de exportación ONNX e inferencia: https://github.com/VladOS95-cyber/onnx_conversion_scripts/tree/main/chatterbox
- Exportación ONNX alternativa (archivo Cangjie5_TC.json): https://huggingface.co/onnx-community/chatterbox-multilingual-ONNX
- Web de Resemble AI: https://resemble.ai
