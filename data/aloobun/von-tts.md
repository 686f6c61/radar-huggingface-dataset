# aloobun/VoN-TTS

## Resumen

VoN-TTS es un modelo de síntesis de voz (text-to-speech) en formato ONNX, destilado a partir de Kokoro-82M, el modelo TTS ligero de código abierto desarrollado por hexgrad. Lo publica el usuario aloobun como un experimento personal de TTS de bajo peso, entrenado con un conjunto de datos de voz sintética denominado VoN, inspirado en la narración del divulgador naturalista David Attenborough. El modelo se distribuye bajo licencia MIT y está pensado para proyectos personales que requieran generación de voz en inglés con una huella computacional mínima.

La relevancia del modelo radica en su formato: al ser una exportación ONNX con un tamaño de repositorio de 0,2 GB, puede ejecutarse mediante onnxruntime en entornos sin GPU dedicada, lo que lo hace atractivo para prototipos, aplicaciones de escritorio y despliegues en el borde. No obstante, el propio autor lo describe como un experimento inmaduro, con calidad irregular y sin garantías de producción.

El modelo solo soporta inglés y genera audio mono a 24 kHz en PCM de 16 bits. No se han publicado especificaciones detalladas de arquitectura, número de parámetros del estudiante ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (exportación ONNX destilada de Kokoro-82M) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (formato ONNX; el modelo base es una versión cuantizada de Kokoro-82M) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

VoN-TTS es un modelo estudiante destilado de Kokoro-82M y exportado a ONNX. Kokoro-82M es un modelo TTS de 82 millones de parámetros conocido por su arquitectura ligera y su integración con el sistema de fonemas misaki para inglés. La model card no detalla la arquitectura interna del estudiante, el número de capas, el mecanismo de atención ni la configuración del decodificador vocacional.

El entrenamiento se realizó con el dataset VoN (aloobun/VoN), compuesto por datos de voz sintética inspirados en la narración de David Attenborough. No se especifican el número de horas de audio, el proceso de destilación (si fue por destilación de conocimiento supervisada, destilación de logits o destilación de características), ni si hubo fases de ajuste fino adicionales. El autor menciona que planea construir un dataset mejor curado, lo que confirma que el corpus actual es limitado y experimental.

## Capacidades

- Generación de voz a partir de texto en inglés, con salida mono a 24 kHz y PCM de 16 bits.
- Clonación de voz orientada a un estilo concreto (narración inspirada en David Attenborough), aunque el autor no documenta un mecanismo explícito de voice cloning condicionado por referencia de audio.
- Ejecución en CPU mediante onnxruntime, sin necesidad de GPU.
- Integración en pipelines ligeros de TTS por su formato ONNX y su reducido tamaño (0,2 GB).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades de texto.
- No se documenta soporte multilingüe más allá del inglés.
- No se documentan modos especiales como thinking mode, visión o audio de entrada.

## Casos de uso

- Narración de contenido divulgativo en inglés: el modelo está entrenado con un estilo de narración naturalista, por lo que encaja en vídeos cortos, pódcast o audiolibros experimentales donde se busque un tono pausado y descriptivo. Su salida a 24 kHz es suficiente para publicación en web.
- Prototipado de aplicaciones TTS en el borde: al ejecutarse con onnxruntime y ocupar 0,2 GB, puede integrarse en aplicaciones de escritorio o dispositivos con recursos limitados para generar avisos de voz o lecturas de texto sin depender de la nube.
- Generación de voz para maquetas de videojuegos o animaciones: el modelo permite iterar rápidamente sobre guiones en inglés y obtener pistas de audio de demostración sin coste de API, aunque la calidad irregular exige revisión manual.
- Pruebas de accesibilidad en inglés: lectura de documentos o interfaces para usuarios con discapacidad visual en entornos donde no se dispone de GPU, usando onnxruntime en CPU.
- Investigación en destilación de modelos TTS: el modelo sirve como caso de estudio de un estudiante ONNX derivado de Kokoro-82M, útil para comparar calidad y latencia frente al modelo base en experimentos académicos.
- Generación de audio para asistentes conversacionales experimentales en inglés: puede emplearse como capa de síntesis en un pipeline de chatbot, siempre que se acepte la variabilidad de calidad y se añada una etapa de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,2 GB, es probable que quepa en memoria de CPU, pero no se documenta el consumo exacto.
- GPU recomendadas: no disponible. El modelo está diseñado para onnxruntime, que puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime.
- ¿Cabe en GPU de consumo? No se especifica; por tamaño de repositorio (0,2 GB) es plausible que quepa en cualquier GPU de consumo, pero no hay confirmación del autor.
- Opciones de despliegue: onnxruntime (librería declarada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| VoN-TTS | No disponible | No disponible | Inglés | MIT | ONNX | Hugging Face (aloobun/VoN-TTS) |
| Kokoro-82M (hexgrad) | 82 M | No aplica (TTS) | Inglés y otros | Apache 2.0 (según el modelo base) | PyTorch, ONNX | Hugging Face (hexgrad/Kokoro-82M) |
| Piper TTS | No disponible | No aplica (TTS) | Múltiples | MIT | ONNX | Repositorio de Rhasspy/Piper |

La comparación con Kokoro-82M es la más directa, ya que VoN-TTS es un estudiante destilado de él; sin embargo, no se dispone de datos de calidad objetiva (MOS, WER) para cuantificar la diferencia. Piper TTS se incluye como alternativa ONNX ligera, pero no se dispone de métricas comparables en la información proporcionada.

## Limitaciones y advertencias

- Calidad irregular: el propio autor advierte que a veces suena bien y otras parece que lee inglés por primera vez, especialmente con diptongos, debido a las limitaciones del sistema de fonemas misaki para inglés.
- Dataset limitado y sintético: el entrenamiento usa voz sintética del dataset VoN, no grabaciones reales de David Attenborough, lo que limita la fidelidad y la naturalidad.
- Riesgo de alucinación acústica: en TTS, esto se traduce en pronunciaciones incorrectas, omisiones o artefactos en palabras poco frecuentes; el autor lo documenta implícitamente al señalar errores con diptongos.
- Restricciones de uso: aunque la licencia es MIT, el autor prohíbe explícitamente usar la voz generada para suplantar a David Attenborough o engañar a terceros, y declara que no está afiliado ni autorizado por él. El usuario es responsable del uso del audio generado.
- Solo inglés: no hay soporte multilingüe documentado.
- Sin garantías de producción: el autor lo describe como un experimento para proyectos personales, no listo para narrar contenido extenso ni para uso comercial crítico.
- Sin datos de sesgos: no se documentan sesgos demográficos, acústicos o de otro tipo en la información disponible.
- Fecha de creación futura: el repositorio figura creado el 2026-12-06, lo que puede indicar un error de metadatos o una fecha de publicación programada; conviene verificar la disponibilidad real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aloobun/VoN-TTS
- Dataset VoN: https://huggingface.co/datasets/aloobun/VoN
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio misaki (fonemas para inglés): https://github.com/hexgrad/misaki
- Referencia a los fonemas ingleses de misaki: https://github.com/hexgrad/misaki/blob/fba1236595f2d2bf21d414ba6e57d25256afada3/EN_PHONES.md
- Vídeo de referencia citado en la model card: https://youtube.com/shorts/Kdu8LvM_EAI
