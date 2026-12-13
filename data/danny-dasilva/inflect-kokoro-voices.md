# Danny-Dasilva/inflect-kokoro-voices

## Resumen

Inflect Kokoro Voices es una colección de modelos de síntesis de voz (text-to-speech) obtenidos mediante fine-tuning del modelo base Inflect-Micro-v2, publicado por el usuario Danny-Dasilva en Hugging Face. Cada voz se distribuye en una carpeta autocontenida de aproximadamente 73 MB que incluye tanto un checkpoint de PyTorch (`model.pth`) como exportaciones ONNX (`duration.onnx` y `decode.onnx`), de modo que una misma carpeta sirve para ambos runtimes de inferencia. Todas las voces generan audio mono a 24 kHz.

El modelo se apoya en una arquitectura de tipo VITS, según indican las etiquetas del repositorio, y está orientado a síntesis de voz en inglés con acentos estadounidenses. La colección se presenta como un "voice pack" pensado para despliegue en el borde (edge AI), con datos de entrenamiento sintéticos y una receta de reentrenamiento v2 que incorpora recorte de límites en los datos de entrenamiento y un filtro antialias de Nyquist en el script de inferencia.

La relevancia de esta ficha es limitada pero concreta: se trata de un conjunto de voces ligeras, con licencia Apache 2.0 y exportaciones ONNX listas para producción, lo que facilita su integración en aplicaciones de lectura por voz, asistentes y pipelines de audio sin depender de infraestructura GPU pesada. No obstante, el repositorio no publica métricas de calidad objetivas ni detalles completos de arquitectura, por lo que su evaluación debe basarse en pruebas directas de las muestras disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (según etiquetas del repositorio); no se detalla la topología interna |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos PyTorch y exportaciones ONNX sin indicar cuantización |
| Idiomas soportados | inglés (en), con voces de inglés estadounidense |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pth`) y ONNX (`onnx/duration.onnx`, `onnx/decode.onnx`) |
| Frecuencia de muestreo | 24 kHz, mono |
| Tamano por voz | ~73 MB por carpeta autocontenida |
| Tamano del repositorio | 4.0 GB |
| Modelo base | owensong/Inflect-Micro-v2 (fine-tuning) |
| Pipeline | text-to-speech |
| Fecha de creación | 2026-08-04 |
| Última actualización | 2026-10-20 |

## Arquitectura y entrenamiento

La model card identifica el modelo como una implementación de VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura end-to-end que combina un encoder de texto, un predictor de duraciones y un decoder generativo que produce la forma de onda directamente. La presencia de dos exportaciones ONNX separadas (`duration.onnx` y `decode.onnx`) sugiere que el pipeline se ha dividido en dos etapas: predicción de duraciones fonéticas y decodificación acústica, lo que permite ejecutar cada componente de forma independiente en entornos de inferencia ligeros.

Respecto al entrenamiento, la model card indica que las voces han sido reentrenadas con la "receta v2", que incorpora datos de entrenamiento con límites recortados (boundary-trimmed) y un filtro antialias de Nyquist aplicado en `inference.py`. También se etiqueta el repositorio con `synthetic-data`, lo que indica que el material de entrenamiento incluye datos sintéticos. No se especifica el número de tokens, horas de audio, composición del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo TTS. Las voces restantes (las no reentrenadas con v2) se describen como "legacy" y están pendientes de reentrenamiento incremental.

## Capacidades

- Síntesis de voz en inglés estadounidense a partir de texto, con salida mono a 24 kHz.
- Múltiples voces femeninas preentrenadas: `af_alloy`, `af_aoede`, `af_bella`, `af_heart`, `af_jessica`, `af_kore`, `af_nicole` (voz suave), `af_nova` y `af_river`, entre otras.
- Ejecución en dos runtimes: PyTorch (checkpoint `.pth`) y ONNX Runtime (exportaciones `duration.onnx` y `decode.onnx`).
- Diseño orientado a edge AI: cada voz ocupa ~73 MB, lo que permite empaquetarla en aplicaciones de escritorio o móviles.
- Generación de audio con filtro antialias de Nyquist en la inferencia v2, orientado a reducir artefactos de alta frecuencia.
- No se documentan capacidades de clonación de voz, control de emoción, multilingüismo, tool calling ni razonamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Lectura por voz de artículos y documentos: el modelo puede convertir texto plano en audio a 24 kHz con una voz concreta, adecuado para aplicaciones de accesibilidad y lectores de pantalla que necesitan un modelo ligero y embebible.
- Asistentes de voz en dispositivos de borde: con ~73 MB por voz y exportaciones ONNX, se puede integrar en aplicaciones móviles o de escritorio que sinteticen respuestas sin conexión a la nube.
- Audiolibros y contenido narrado: la disponibilidad de varias voces femeninas permite alternar narradores o generar contenido de audio de forma automatizada en pipelines de publicación.
- Sistemas de anuncios y notificaciones: la inferencia ONNX permite generar avisos cortos en tiempo real dentro de aplicaciones de mensajería o domótica.
- Pruebas de integración continua de pipelines de audio: al ser un modelo pequeño y con licencia Apache 2.0, sirve como componente de referencia para validar cadenas TTS en CI/CD.
- Prototipado de interfaces conversacionales: útil para equipos que necesitan una voz sintética rápida de integrar antes de decidir por un proveedor comercial, gracias a su licencia permisiva y a los pesos en formato abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de cada voz (~73 MB) y la naturaleza de la arquitectura VITS, la inferencia cabe holgadamente en GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier GPU moderna; también es viable la inferencia en CPU mediante ONNX Runtime.
- Opciones de despliegue: PyTorch (checkpoint `model.pth`) y ONNX Runtime (exportaciones `duration.onnx` y `decode.onnx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles; no se publican mediciones de tiempo real ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Tamaño | Notas |
|---|---|---|---|---|---|---|
| Inflect Kokoro Voices | TTS VITS (fine-tune) | en | Apache 2.0 | PyTorch + ONNX | ~73 MB por voz | Colección de voces; sin benchmarks publicados |
| Kokoro (hexgrad/Kokoro-82M) | TTS | en y otros | Apache 2.0 | PyTorch + ONNX | ~82 M parámetros | Referencia de la familia "kokoro"; ampliamente usado en edge AI |
| Piper (rhasspy/piper) | TTS VITS | múltiples | MIT | ONNX | variable por voz | Orientado a dispositivos de bajo consumo |
| Coqui TTS (XTTS) | TTS | multilingüe | MPL 2.0 / Coqui CPML | PyTorch | cientos de MB | Clonación de voz y multilingüismo |

Nota: la comparación se basa en características generales de modelos de la misma categoría; no se dispone de datos de rendimiento comparables publicados para Inflect Kokoro Voices.

## Limitaciones y advertencias

- Solo soporta inglés (etiqueta `en`), con voces de acento estadounidense; no hay soporte multilingüe documentado.
- No se publican métricas objetivas de calidad (MOS, WER, RTF) ni comparativas con otros modelos, lo que dificulta evaluar su calidad sin escuchar las muestras.
- El entrenamiento incluye datos sintéticos (`synthetic-data`), lo que puede introducir artefactos o sesgos acústicos no documentados.
- Algunas voces siguen siendo "legacy" y están pendientes de reentrenamiento con la receta v2; su calidad puede diferir de las voces actualizadas.
- Riesgo de alucinación acústica: como todo modelo TTS, puede producir pronunciaciones incorrectas o artefactos en textos con nombres propios, siglas o puntuación atípica.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documenta el origen completo de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- No se documentan limitaciones de contexto porque no es un modelo de lenguaje; la longitud de texto procesable depende del pipeline de inferencia, no del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Danny-Dasilva/inflect-kokoro-voices
- Modelo base: https://huggingface.co/owensong/Inflect-Micro-v2
- Muestras de audio: https://huggingface.co/Danny-Dasilva/inflect-kokoro-voices/resolve/main/samples/af_alloy.wav (y equivalentes para cada voz)
- Pesos PyTorch de ejemplo: https://huggingface.co/Danny-Dasilva/inflect-kokoro-voices/resolve/main/af_alloy/model.pth
- Exportaciones ONNX de ejemplo: https://huggingface.co/Danny-Dasilva/inflect-kokoro-voices/resolve/main/af_alloy/onnx/duration.onnx y https://huggingface.co/Danny-Dasilva/inflect-kokoro-voices/resolve/main/af_alloy/onnx/decode.onnx
- No se han encontrado papers, blogs ni repositorios adicionales en la información proporcionada.
