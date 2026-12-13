# Hebrish/Sabich-GGUF

## Resumen

Sabich-GGUF es la versión cuantizada en formato GGUF del modelo Hebrish/Sabich, un sistema de reconocimiento automático del habla (ASR) especializado en code-switching entre hebreo e inglés. Lo desarrolla el usuario Hebrish y se distribuye bajo licencia CC BY-NC 4.0 con acceso restringido en Hugging Face. El modelo base cuenta con aproximadamente 618 millones de parámetros y está pensado para transcripción de audio en contextos bilingües donde los hablantes alternan entre hebreo e inglés dentro de una misma conversación.

La relevancia de este modelo radica en su enfoque específico sobre el fenómeno del code-switching, poco cubierto por los sistemas ASR multilingües convencionales, que suelen degradarse cuando el hablante cambia de idioma a mitad de frase. El formato GGUF y la integración con transcribe.cpp lo orientan a despliegue local eficiente en CPU y GPU de consumo, aunque la licencia no comercial limita su uso en productos comerciales.

La información pública disponible sobre este modelo es limitada: no se han publicado detalles sobre el dataset de entrenamiento, la composición de datos ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), segun tags del repositorio |
| Parametros totales | 617.869.958 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | ingles (en), hebreo (he) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | GGUF (modelo base en formato original no disponible) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura TDT (Token-and-Duration Transducer), una variante de los transductores de reconocimiento del habla que predice conjuntamente tokens de texto y duraciones, lo que permite un alineamiento más eficiente y emisiones no autorregresivas. Los tags del repositorio mencionan también "parakeet", lo que sugiere relación con la familia de modelos ASR Parakeet de NVIDIA, aunque no se confirma en la información disponible.

No se dispone de datos sobre el número de horas de audio utilizadas, la composición del dataset, el proceso de entrenamiento ni si se aplicaron técnicas de ajuste fino supervisado o preferencias. Tampoco se detalla si el entrenamiento incluyó aumentación de datos específica para code-switching.

## Capacidades

- Transcripción automática de voz a texto en hebreo e inglés.
- Manejo de code-switching intra-frase entre hebreo e inglés.
- Salida de transcripciones con marcas temporales propias de la arquitectura TDT (alineamiento token-duración).
- Ejecución local mediante transcribe.cpp en formato GGUF.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades de visión, audio generativo ni modo thinking.
- Capacidades multilingües limitadas a los dos idiomas indicados (en, he).

## Casos de uso

- Transcripción de reuniones bilingües hebreo-inglés: el modelo puede procesar conversaciones donde los participantes alternan idiomas, algo frecuente en entornos tecnológicos israelíes, generando actas o resúmenes posteriores.
- Subtitulado de contenido audiovisual: para vídeos, pódcasts o clases donde se mezclan hebreo e inglés, el modelo produce transcripciones con alineamiento temporal útil para generar subtítulos.
- Atención al cliente en centros de soporte israelíes: transcripción de llamadas donde el agente y el cliente alternan entre hebreo e inglés para su posterior análisis de calidad o cumplimiento.
- Investigación lingüística sobre code-switching: corpus de estudio para analizar patrones de alternancia de código en habla real, gracias a la transcripción automática de grabaciones.
- Documentación clínica o legal bilingüe: transcripción de entrevistas o declaraciones donde el hablante usa ambos idiomas, con despliegue local para preservar la confidencialidad de los datos.
- Prototipado en investigación ASR: al ser un modelo pequeño (~618 M de parámetros) en GGUF, sirve como base para experimentos académicos de transcripción bilingüe en hardware modesto.
- Accesibilidad: generación de transcripciones en vivo para personas con discapacidad auditiva en contextos donde se habla hebreo e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~618 M de parámetros, en cuantización de 8 bits el modelo ocuparía aproximadamente 0,6-0,7 GB; en 4 bits, en torno a 0,35-0,4 GB. Estas cifras son estimaciones basadas en el número de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs actuales e incluso en sistemas integrados.
- Opciones de despliegue: transcribe.cpp (según tags), y potencialmente otros runners compatibles con GGUF si soportan la arquitectura TDT; llama.cpp y Ollama no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles. El tamaño reducido y la naturaleza no autorregresiva de los transductores TDT sugieren baja latencia, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Hebrish/Sabich-GGUF | ~618 M | en, he | no disponible | CC BY-NC 4.0 | GGUF |
| Whisper large-v3 | ~1.550 M | multilingue (99) | 30 s de audio | MIT | safetensors, GGUF, etc. |
| NVIDIA Parakeet TDT 0.6B | ~600 M | en (principalmente) | no disponible | CC BY 4.0 | NeMo, safetensors |

La comparación con Whisper large-v3 es relevante por su cobertura multilingüe amplia, aunque Whisper no está especializado en code-switching hebreo-inglés. La comparación con Parakeet TDT 0.6B se basa en el tamaño similar y la posible relación arquitectónica indicada por los tags, si bien Parakeet se orienta principalmente al inglés. No se dispone de datos de rendimiento comparativo para Sabich.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorización expresa del titular.
- Acceso restringido en Hugging Face: requiere aceptar condiciones antes de descargar los pesos.
- Solo cubre hebreo e inglés; no es un modelo multilingüe general.
- No se han publicado evaluaciones de sesgo, robustez ante ruido ni tasas de error (WER) en la información disponible.
- Riesgo de alucinación inherente a los sistemas ASR: posibles transcripciones incorrectas en audio con ruido, acentos marcados o solapamiento de hablantes.
- Sin documentación sobre el dataset de entrenamiento, lo que dificulta evaluar sesgos demográficos o dialectales.
- El soporte de la arquitectura TDT en herramientas de inferencia es más limitado que el de arquitecturas transformer estándar; conviene verificar la compatibilidad con transcribe.cpp antes de integrarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/Hebrish/Sabich-GGUF
- Modelo base: https://huggingface.co/Hebrish/Sabich
- DOI asociado: https://doi.org/10.57967/hf/11102
