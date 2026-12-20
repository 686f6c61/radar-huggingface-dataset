# MoMarzouk/Wartilho-Student-V4

## Resumen

Wartilho-Student-V4 es un modelo de reconocimiento automático del habla (ASR) en streaming especializado en recitación del Corán con tajweed, desarrollado por MoMarzouk. El modelo está diseñado para funcionar en dispositivos móviles y entornos edge, y se distribuye en formato ONNX con pesos cerrados bajo una licencia propietaria (`wartilho-proprietary-closed-weights`). Su acceso está restringido en Hugging Face y requiere aceptar las condiciones del autor.

La propuesta técnica se apoya en destilación de conocimiento (*knowledge distillation*) para comprimir un modelo mayor en un "estudiante" apto para inferencia en el borde, con foco exclusivo en árabe y en la corrección de la recitación coránica según las reglas de tajweed. El repositorio ocupa 24,8 GB, lo que sugiere artefactos de entrenamiento o múltiples variantes exportadas, aunque no se detallan los pesos concretos.

Es relevante porque los modelos ASR generalistas en árabe no suelen cubrir de forma fiable las reglas finas de tajweed (madd, ghunna, qalqalah, idgham), y este modelo apunta a ese nicho con despliegue móvil y en streaming, un caso de uso con demanda real en aplicaciones educativas y de recitación asistida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (ASR en streaming; se infiere encoder-decoder o CTC, sin confirmar) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato ONNX; cuantizaciones concretas no especificadas) |
| Idiomas soportados | árabe (`ar`) |
| Licencia | `wartilho-proprietary-closed-weights` (propietaria, pesos cerrados) |
| Formato de pesos | ONNX |
| Tarea | automatic-speech-recognition (streaming) |
| Acceso | restringido (gated) en Hugging Face |
| Tamaño del repositorio | 24,8 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Las etiquetas indican que se trata de un sistema ASR en streaming orientado a edge y móvil, exportado a ONNX, y que el entrenamiento emplea destilación de conocimiento desde un modelo profesor hacia este modelo estudiante. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en ASR).

El foco declarado en tajweed implica que el corpus de entrenamiento probablemente incluye recitaciones etiquetadas con reglas de pronunciación coránica, pero no se aportan cifras ni detalles del proceso. Tampoco se documentan innovaciones técnicas concretas más allá de la propia destilación y la orientación a streaming.

## Capacidades

- Reconocimiento automático del habla en árabe con foco en recitación coránica.
- Evaluación implícita de reglas de tajweed (el modelo está especializado en este dominio, aunque no se detalla qué reglas cubre exactamente).
- Inferencia en streaming, apta para audio continuo con baja latencia.
- Despliegue en dispositivos móviles y edge mediante formato ONNX.
- Modelo destilado, pensado para reducir el coste computacional frente a un profesor de mayor tamaño.
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.
- Capacidad multilingüe: limitada al árabe según la metadata.

## Casos de uso

- Aplicaciones de recitación asistida: el modelo transcribe en streaming la recitación del usuario y permite comparar con el texto coránico esperado para señalar errores de pronunciación o de tajweed en tiempo real.
- Corrección de tajweed en educación: integrado en una app de aprendizaje, detecta desviaciones en reglas como madd o ghunna y ofrece retroalimentación inmediata al estudiante.
- Evaluación automatizada en academias: permite puntuar recitaciones de alumnos de forma objetiva y escalable, reduciendo la carga de revisión manual de profesores.
- Transcripción de sermones y clases coránicas: genera texto alineado con la recitación para archivo, búsqueda o subtitulado de contenido religioso en árabe.
- Funcionamiento offline en móvil: al estar en ONNX y orientado a edge, puede ejecutarse sin conexión en aplicaciones de mezquitas o entornos con conectividad limitada.
- Control por voz en apps islámicas: comandos o navegación por voz en aplicaciones de lectura del Corán, aprovechando el reconocimiento en árabe y el modo streaming.
- Investigación en ASR de dominio específico: sirve como referencia o punto de partida para estudiar destilación aplicada a reconocimiento de habla con vocabulario y pronunciación especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (24,8 GB) no equivale necesariamente al de los pesos en ejecución, ya que puede incluir artefactos de entrenamiento o múltiples exportaciones.
- GPU recomendadas: no disponibles. El objetivo declarado es móvil y edge, por lo que se espera ejecución en CPU/NPU/GPU integrada más que en GPUs de datacenter.
- Compatibilidad con GPU de consumo: plausible dada la orientación edge y el formato ONNX, pero no confirmada con cifras.
- Opciones de despliegue: ONNX Runtime (incluyendo variantes móviles como ONNX Runtime Mobile); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparación cuantitativa no es posible. Como referencia cualitativa de la categoría ASR en árabe:

| Modelo | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wartilho-Student-V4 | ASR streaming, tajweed, edge/ONNX | Árabe | Propietaria, pesos cerrados | Gated en HF |
| Whisper (OpenAI) | ASR generalista multilingüe | ~99 idiomas | MIT (variantes abiertas) | Abierto |
| MMS / wav2vec2 (Meta) | ASR multilingüe | Múltiples | Abierta (según variante) | Abierto |

Las alternativas abiertas cubren árabe de forma general pero no están especializadas en tajweed ni optimizadas específicamente para streaming en móvil; a cambio, ofrecen licencias permisivas y pesos públicos. No hay datos para comparar precisión ni latencia.

## Limitaciones y advertencias

- Licencia propietaria de pesos cerrados: el uso comercial, la redistribución y la modificación están sujetos a las condiciones del autor, que deben revisarse antes de integrar el modelo en producción.
- Acceso restringido (gated): es necesario solicitar y aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de despliegues.
- Idioma único (árabe): no apto para transcripción multilingüe.
- Dominio muy específico (recitación coránica con tajweed): el rendimiento fuera de ese dominio (árabe conversacional, otros dialectos, ruido de fondo) no está documentado y probablemente sea inferior.
- Riesgo de alucinación en ASR: como todo modelo de reconocimiento, puede producir transcripciones plausibles pero incorrectas, especialmente con audio ruidoso o recitadores atípicos; en contextos religiosos esto es especialmente sensible.
- Sesgos: no se documentan sesgos conocidos, pero el corpus de entrenamiento (probablemente recitadores concretos) puede introducir sesgo hacia estilos y voces específicas.
- Sin benchmarks públicos: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta la evaluación previa a la adopción.
- Tamaño del repositorio elevado (24,8 GB) sin desglose de artefactos: conviene inspeccionar el contenido antes de asumir requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/MoMarzouk/Wartilho-Student-V4
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
