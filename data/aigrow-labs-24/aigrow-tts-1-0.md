# aigrow-labs-24/aigrow-tts-1.0

## Resumen
aigrow-tts-1.0 es un modelo de síntesis de voz (text-to-speech, TTS) en indonesio desarrollado por aigrow-labs-24 y publicado en Hugging Face con licencia MIT. Emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo extremo a extremo que convierte texto en ondas de audio en una sola fase, y cuenta con aproximadamente 36,28 millones de parámetros y un tamaño de repositorio de 0,1 GB. El modelo está etiquetado como orientado a CPU, con entre 5 y 6 veces tiempo real en ese escenario, lo cuantiza y almacena en formato safetensors, e integra la pipeline nativa `text-to-speech` de los `transformers` de Hugging Face.

Su relevancia radica en su perfil ligero y su licencia permisiva (MIT), que permiten desplegar síntesis de voz en indonesio en dispositivos domésticos, entornos de borde o servidores sin GPU sin incurrir en costes de licencia, algo poco frecuente en modelos de voz. Al publicarse en diciembre de 2026 con cero descargas y cero likes, se trata de un modelo muy reciente y prácticamente sin adopción todavía, por lo que los datos disponibles sobre su calidad objetiva son limitados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | 36.284.016 (~36,3 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (es un modelo TTS; el contexto aplicable es la longitud de la frase de texto a sintetizar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura VITS, un sistema de síntesis neuronal extremo a extremo basado en inferencia variacional combinada con etiquetas adversariales, que integra en un único modelo el codificador de texto, el codificador acústico (normalmente basado en flujos normalizadores), un alineador monotónico y un decodificador neuronal vocoder de alta calidad. Las tarjetas del repositorio indican su uso directo con `VitsModel` y `VitsTokenizer` de la librería `transformers`, lo que sugiere que la implementación es la estándar de Hugging Face para VITS.

No se dispone de información sobre el conjunto de entrenamiento, su volumen en horas de audio, el locutor o locutores utilizados, ni si hubo etapas de ajuste con preferencias humanas o técnicas como decodificación especulativa o atención lineal. Tampoco consta información sobre el muestreo de salida (`sampling_rate`) más allá de que se lee dinámicamente desde `model.config.sampling_rate` en el código de ejemplo. La model card solo aclara que es ligero y que corre a 5-6 veces tiempo real en CPU, extremo que apunta a que su coste computacional es bajo comparado con modelos TTS de mayor tamaño.

## Capacidades
- Síntesis de voz a partir de texto en indonesio, con salida en forma de onda de audio.
- Conversión desde `VitsTokenizer` a `VitsModel`, generando audio muestreado según `config.sampling_rate`.
- Ejecución en CPU con rendimiento de 5 a 6 veces tiempo real según la model card.
- Formato de pesos `safetensors`, compatible con la infraestructura estándar de `transformers`.
- Modelo pequeño (~36,3 M parámetros), adecuado para entornos con recursos limitados.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada (ASR), control de estilo de voz o capacidad de etiquetas think.
- Multilingüismo: limitado al indonesio según el campo `language: id`.

## Casos de uso
- **Síntesis de voz en servidores sin GPU**: dado que la model card declara 5-6 veces tiempo real en CPU, puede desplegarse en servidores de bajo coste para generar avisos de voz o mensajes personalizados a partir de texto.
- **Lectores de pantalla y accesibilidad en indonesio**: el modelo puede generar audiolibros o lectura de pantalla de textos en indonesio para aplicaciones de accesibilidad, con un coste de inferencia reducido que permite procesar largas colas por lotes.
- **Integración con la pipeline estándar de Hugging Face**: el uso directo con `VitsModel` y `VitsTokenizer` permite incorporar TTS en servicios Python existentes que ya usan `transformers` sin nuevas dependencias o adaptadores complejos.
- **Locuciones para contenido digital**: creación de narraciones a partir de guiones de video, podcasts o tutoriales escritos en indonesio, generando audio por lotes en local.
- **Sistemas de avisos en dispositivos de borde**: por su tamaño de ~36 M de parámetros y formato safetensors, puede embarcarse en cajas de borde o alimentarse desde entornos de bajo presupuesto para avisos dinámicos en indonesio.
- **Prototipado de interfaces de voz**: desarrolladores que quieran validar un flujo de texto a voz en indonesio en fase de prototipo pueden usar `aigrow-tts-1.0` como base antes de escalar a modelos comerciales o más grandes.
- **Fabricación sintética de audio de apoyo**: generación de audios de prueba en indonesio para pipelines de datos o evaluación de sistemas ASR (siempre que la licencia MIT no lo restrinja, lo que no ocurre).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica cuantitativa publicada es el rendimiento declarado en CPU: 5-6 veces tiempo real, sin que se especifique el hardware ni la configuración para medirlo.

## Requisitos de hardware
- **VRAM estimada**: no disponible de forma explícita. Por el tamaño de 36,3 M de parámetros (unos 150 MB en fp32, ~75 MB en fp16, ~40 MB en int8), el modelo es claramente apto para ejecución en CPU y en GPU de gama baja; las cifras exactas no están publicadas.
- **GPU recomendadas**: no disponible. Dado el tamaño, cabría en cualquier GPU NVIDIA doméstica o profesional de forma holgada, pero no hay datos oficiales.
- **Consumer GPU**: no disponible explícitamente; por tamaño de parámetros es esperable que funcione en cualquier GPU de consumo, incluidas las integradas en portátiles, aunque no hay validación publicada.
- **Despliegue**: la model card muestra uso directo con `transformers` (PyTorch); no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- **Latencia y throughput**: según la model card, 5-6 veces tiempo real en CPU; sin datos de latencia absoluta ni de throughput en GPU.

## Comparativa con modelos similares
No se ha proporcionado comparativa ni modelos de referencia en la información disponible; no se dispone de benchmarks comparativos para situar `aigrow-tts-1.0` frente a alternativas TTS en indonesio o multilingües.

## Limitaciones y advertencias
- **Idioma restringido**: el campo de idioma es únicamente `id` (indonesio); no hay soporte declarado para otros idiomas.
- **Riesgo de alucinación y errores de pronunciación**: al ser un TTS neuronal, puede generar audio incorrecto o artefactos ante textos fuera de su dominio de entrenamiento, aunque no hay estudio publicado sobre esto.
- **Ausencia de benchmarks y de métricas subjetivas (MOS)**: no hay datos públicos sobre inteligencia del audio, naturalidad ni comparativas con voces humanas.
- **Locutor y prosodia no especificados**: no consta si el modelo es una única voz o multivoz ni qué control se tiene sobre la prosodia.
- **Licencia MIT**: permite uso comercial sin restricciones, pero conviene verificar la procedencia del conjunto de entrenamiento de audio y cualquier derecho de imagen o voz asociado a los datos originales, información no disponible.
- **Adopción nula**: cero descargas y cero likes en el momento del registro; uso en producción sin validación propia sería arriesgado.
- **Discrepancia en la ruta del modelo**: la model card menciona `pujiimr/aigrow-tts-1.0`, mientras que el ID del Hub es `aigrow-labs-24/aigrow-tts-1.0`; conviene verificar la ruta correcta antes de desplegar.
- **Falta de documentación sobre entrenamiento**: no hay detalles del dataset, número de horas, ni de qué preprocesado se aplicó.

## Enlaces
- Hugging Face: https://huggingface.co/aigrow-labs-24/aigrow-tts-1.0
- Repositorio o demo: no disponible
- Paper: no disponible
- Blog: no disponible
- Otros enlaces: no disponible
