# HirCoir/neo-tts-studio

## Resumen

Neo TTS Studio es un proyecto de código abierto publicado por el usuario HirCoir en Hugging Face, orientado al entrenamiento y la inferencia de modelos de síntesis de voz (text-to-speech) basados en la arquitectura Piper/VITS. El repositorio integra componentes en PyTorch, C++ y LibTorch, con soporte explícito para CUDA y Linux, lo que sugiere un enfoque mixto entre entrenamiento en Python y despliegue optimizado en C++ para producción.

El proyecto se presenta como un "studio" más que como un modelo aislado: combina herramientas de entrenamiento de voces (voice-training) con el runtime de inferencia de Piper, el sistema de TTS ligero y rápido desarrollado originalmente para dispositivos de baja potencia. Con un tamaño de repositorio de 4,8 GB, es plausible que incluya checkpoints, voces preentrenadas o datasets de ejemplo, aunque la información pública disponible no detalla su composición interna.

Su relevancia radica en que Piper/VITS es una de las pocas familias de TTS open source con inferencia en tiempo real sobre CPU y GPU modestas, y este proyecto añade un flujo de entrenamiento de voces propio. La licencia MIT y el acceso restringido (gated) son los dos datos operativos más importantes para evaluar su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) sobre runtime Piper |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints), con runtime C++/LibTorch; no se especifica GGUF ni ONNX |
| Libreria | pytorch |
| Tamano del repositorio | 4,8 GB |
| Pipeline | text-to-speech |
| Plataformas | Linux, CUDA |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es VITS, un modelo end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional sobre representaciones acústicas, un decoder generativo basado en flujos normalizadores y un discriminador adversarial (GAN) para mejorar la calidad perceptual del audio. VITS se caracteriza por generar waveforms directamente desde texto sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el pipeline.

Piper es el runtime de inferencia que envuelve a VITS y lo optimiza para ejecución en CPU y GPU con modelos cuantizados o en fp32. El repositorio de Neo TTS Studio añade componentes de entrenamiento (trainer) en PyTorch y bindings en C++/LibTorch, lo que permite tanto reentrenar voces como desplegar la inferencia fuera de Python. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). Tampoco se documentan innovaciones técnicas específicas más allá de la integración Piper + trainer.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) mediante la arquitectura VITS.
- Entrenamiento de voces personalizadas (voice-training) mediante el trainer incluido.
- Inferencia optimizada en C++ con LibTorch, apta para despliegue fuera de Python.
- Soporte de aceleración por GPU con CUDA.
- Ejecución en Linux como plataforma principal.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documenta capacidad multilingüe ni cambio de idioma dinámico.
- No se documentan modos especiales como thinking, visión o audio de entrada.

## Casos de uso

- **Generación de audiolibros y narración**: el modelo puede sintetizar texto largo en voz de forma local, sin depender de APIs de terceros, lo que resulta adecuado para proyectos editoriales que requieren privacidad y control sobre la voz.
- **Asistentes de voz embebidos en dispositivos**: al ejecutarse sobre Piper con runtime C++/LibTorch, es viable integrarlo en dispositivos Linux de recursos limitados (Raspberry Pi, mini-PC) para asistentes offline.
- **Accesibilidad y lectura de pantalla**: conversión de texto a voz para personas con discapacidad visual, con la ventaja de que el modelo puede entrenarse con voces específicas y ajustarse a preferencias del usuario.
- **Locución para vídeo y contenido**: generación de pistas de voz para vídeos explicativos, tutoriales o podcasts, con la posibilidad de entrenar una voz propia mediante el trainer incluido.
- **Sistemas de atención telefónica automatizada**: integración en IVR o centralitas para mensajes pregrabados dinámicos, aprovechando la baja latencia de Piper en CPU.
- **Investigación en síntesis de voz**: uso del trainer para experimentar con datasets propios, comparar configuraciones de VITS y evaluar calidad perceptual con métricas MOS.
- **Prototipado de interfaces conversacionales**: generación rápida de respuestas habladas en prototipos de chatbots o agentes, sin coste por token de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los modelos Piper/VITS típicos suelen ejecutarse en CPU y en GPU con menos de 2 GB de VRAM, pero este dato no está confirmado para este repositorio.
- GPU recomendadas: no disponible; el repositorio declara soporte CUDA, por lo que cualquier GPU NVIDIA con CUDA compatible debería ser utilizable.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero Piper está diseñado para ejecutarse en hardware modesto, incluida CPU.
- Opciones de despliegue: runtime C++/LibTorch incluido; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neo TTS Studio (HirCoir) | VITS / Piper | no disponible | no aplica | MIT | Hugging Face (gated) |
| Piper (rhasspy) | VITS | no disponible | no aplica | MIT | GitHub / Hugging Face |
| Coqui TTS (XTTS) | VITS / GPT-based | no disponible | no aplica | MPL 2.0 / CPML | GitHub / Hugging Face |
| Bark (Suno) | Transformer autorregresivo | no disponible | no aplica | MIT | GitHub / Hugging Face |

La comparativa se limita a señalar que Neo TTS Studio se apoya en Piper/VITS, por lo que su rendimiento y huella de recursos serán cercanos a los de Piper, mientras que Coqui XTTS y Bark apuestan por modelos más pesados con mayor expresividad pero mayores requisitos de cómputo. No se dispone de datos de benchmarks para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- **Acceso restringido (gated)**: el repositorio requiere aceptar condiciones en Hugging Face antes de descargarlo, lo que puede bloquear pipelines automatizados.
- **Idiomas no documentados**: no se especifica qué idiomas soporta el modelo; en Piper/VITS el idioma depende de la voz entrenada, por lo que el soporte real será el de las voces incluidas.
- **Sin benchmarks publicados**: no hay métricas objetivas (MOS, WER, latencia) que permitan evaluar la calidad de la síntesis.
- **Documentación escasa**: el repositorio no detalla la composición de los 4,8 GB ni los checkpoints incluidos.
- **Riesgo de alucinación en TTS**: los modelos VITS pueden producir artefactos, prosodia incorrecta o pronunciaciones erróneas en texto fuera de dominio; conviene validar con muestras reales.
- **Sesgos de voz**: si las voces se entrenan con datasets limitados, pueden heredar sesgos de género, acento o edad; no se documenta la composición de los datos de entrenamiento.
- **Licencia MIT**: permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de producción.
- **Plataforma**: soporte declarado para Linux y CUDA; no se documenta compatibilidad con Windows ni macOS.
- **Madurez del proyecto**: 0 descargas y 0 likes en el momento de la consulta; se trata de un proyecto recién creado (noviembre de 2026) sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/HirCoir/neo-tts-studio
- Piper (runtime subyacente): https://github.com/rhasspy/piper
- VITS (paper original): https://arxiv.org/abs/2106.06103
