# AliAvd/qwen3-asr-persian-elderly

## Resumen

Qwen3-ASR Persian Elderly es un ajuste fino del modelo de reconocimiento automático de voz Qwen3-ASR-1.7B de Alibaba Qwen, especializado en persa (farsi) con énfasis en habla de personas mayores. Lo desarrolla Ali Alvandi como proyecto de grado supervisado por Hossein Sameti, y se publica bajo licencia Apache 2.0. El modelo aborda un problema concreto: los sistemas ASR genéricos degradan su precisión con hablantes de edad avanzada por cambios acústicos (presbifonía, articulación reducida) y por condiciones de grabación ruidosas.

El repositorio contiene únicamente los artefactos de inferencia, sin estado de optimizador ni checkpoints de entrenamiento intermedios. Con 2.038.052.480 parámetros reales en safetensors y un tamaño de repositorio de 8,2 GB, se distribuye en formato transformers y está etiquetado como compatible con endpoints. Su relevancia actual radica en cubrir un nicho poco atendido: ASR para población mayor en un idioma de recursos medios como el persa, con robustez acústica declarada frente a ruido y perturbaciones de señal.

El modelo reporta un WER agregado de 0,14 y un CER de 0,6 según la model card, aunque el propio autor advierte que los resultados dependen de la normalización y de la composición exacta del conjunto de test, y que el código de evaluación se publicará por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo base Qwen/Qwen3-ASR-1.7B); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un sistema ASR de la familia Qwen3, y se ajusta mediante fine-tuning supervisado para reconocimiento de voz en persa. La model card no detalla la arquitectura interna del backbone (tipo de encoder acústico, mecanismo de atención o decodificador), por lo que ese dato no está disponible. El repositorio publica solo artefactos de inferencia, sin optimizer ni estado de continuación de entrenamiento.

Los datos de entrenamiento combinan una mezcla de voz persa pública y rastreada, con recursos específicos de habla de personas mayores: Common Voice Persian, datos derivados de Ganjoor, datos derivados de Filimo, grabaciones locales de habla persa de personas mayores y datos multilingües de habla de personas mayores. El pipeline incluye normalización de audio y aumentación probabilística con inyección de ruido, perturbación de velocidad, degradación de señal e inserción de pausas. No se especifica el número de horas de audio ni de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR).

## Capacidades

- Reconocimiento automático de voz en persa (transcripción de audio a texto).
- Robustez declarada frente a cambios acústicos y ruido ambiental, gracias a la aumentación con inyección de ruido y degradación de señal.
- Manejo de habla de personas mayores, incluyendo articulación reducida y variaciones de ritmo (inserción de pausas en el entrenamiento).
- Adaptación a distintos dispositivos de grabación y condiciones de dominio, según la model card.
- Integración con el ecosistema transformers mediante pipeline `automatic-speech-recognition`.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes, visión, audio de entrada más allá de ASR, modo thinking o capacidades multilingües adicionales: no disponible.

## Casos de uso

- Transcripción de entrevistas clínicas con pacientes mayores: el ajuste específico sobre habla de personas mayores reduce sustituciones y omisiones en consultas geriátricas donde la articulación puede estar reducida.
- Subtitulado de archivos audiovisuales persas: útil para contenido derivado de plataformas como Filimo, uno de los dominios presentes en el entrenamiento, en tareas de postproducción y accesibilidad.
- Digitalización de archivos orales y patrimonio cultural: transcripción de grabaciones de poesía y literatura persa (Ganjoor) para corpus de investigación lingüística.
- Sistemas de atención telefónica para personas mayores: transcripción de llamadas con ruido de línea y habla pausada, alimentando motores de intención posteriores.
- Investigación en ASR y lingüística computacional: punto de partida para experimentos de adaptación de dominio y evaluación de robustez acústica en persa.
- Prototipado de asistentes de voz domésticos en persa: integración vía transformers para comandos y dictado en aplicaciones de accesibilidad.
- Generación de corpus etiquetados: uso del modelo para preanotar audio persa y acelerar la creación de datasets supervisados, con revisión humana posterior.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| WER (agregado) | 0,14 |
| CER (agregado) | 0,6 |

No se han publicado resultados desglosados por subconjunto, comparaciones con modelos alternativos ni código de evaluación en la información disponible. El autor indica que los resultados dependen de la normalización y de la composición exacta del test, y que las comparaciones se publicarán por separado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 4 GB solo para pesos (2,04 mil millones de parámetros), más overhead de activaciones y del encoder de audio; presupuesto práctico de 6-8 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2-3 GB de pesos; en 4 bits, en torno a 1,2-1,5 GB, aunque no se distribuyen variantes cuantizadas oficiales.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o L4 para inferencia de baja latencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y RTX 4090; en tarjetas de 8 GB el margen es ajustado en fp16.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura ASR en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR Persian Elderly | 2,04 B | no disponible | fa | Apache 2.0 | Ajuste específico para habla de mayores; WER 0,14 / CER 0,6 reportados |
| Qwen/Qwen3-ASR-1.7B (base) | ~1,7 B (nominal) | no disponible | multilingüe | no disponible en esta ficha | Modelo base sin ajuste específico a persa ni a habla de mayores |
| Alternativas ASR persa (p. ej. Whisper fine-tuneado) | variable | no disponible | fa | variable | No se dispone de datos comparativos en la información proporcionada |

La comparación cuantitativa con alternativas no está disponible: el autor no publica comparaciones ni código de evaluación en esta versión del repositorio.

## Limitaciones y advertencias

- El rendimiento puede variar según acento, dispositivo de grabación, condiciones de ruido, edad y dominio; el ajuste está orientado a persa y a habla de personas mayores.
- Las salidas pueden contener omisiones o sustituciones; no deben tratarse como transcripciones autoritativas en entornos críticos de seguridad (sanitario, legal, emergencias).
- El CER reportado (0,6) es elevado en términos absolutos y sugiere una tasa de error a nivel de carácter considerable; conviene validar con datos propios antes de producción.
- No se documentan sesgos específicos, pero la mezcla de datos (Common Voice, Ganjoor, Filimo, grabaciones locales) puede introducir sesgo de dominio y de registro lingüístico.
- Riesgo de alucinación inherente a modelos generativos de ASR: posibles sustituciones plausibles no presentes en el audio.
- Solo se declara soporte de persa; el comportamiento en otros idiomas no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-1.7B debe verificarse por separado en su repositorio original.
- Repositorio con 37 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado y sin revisión por pares publicada.
- No se publican detalles de arquitectura, contexto máximo de audio ni recetas de evaluación reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AliAvd/qwen3-asr-persian-elderly
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de Qwen en GitHub: no disponible en la información proporcionada
- Paper o blog técnico del ajuste: no disponible
- Demo o Space: no disponible
- Código de evaluación: no disponible (el autor indica que se publicará por separado)
