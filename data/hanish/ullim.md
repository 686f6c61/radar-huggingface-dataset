# Hanish/ullim

## Resumen

Ullim es un modelo de síntesis de voz (text-to-speech) derivado mediante fine-tuning de kyutai/pocket-tts, publicado por el usuario Hanish en Hugging Face. Está especializado en voz clonada en coreano e inglés, con un enfoque claro hacia la inferencia en dispositivo (on-device) y en CPU, gracias a su reducido tamaño de aproximadamente 109,5 millones de parámetros y a un repositorio de solo 0,4 GB. El modelo se distribuye en formato safetensors y utiliza la librería pocket-tts para su ejecución.

El modelo parte de la arquitectura de kyutai/pocket-tts, un sistema TTS ligero pensado para streaming y despliegue local, y ha sido ajustado con datasets específicos de habla coreana e inglesa: seastar105/emilia-yodas-ko-filtered-pocket-tts y nvidia/hifitts-2. Esto lo sitúa como una alternativa práctica para aplicaciones que necesitan generar voz de calidad aceptable sin depender de GPU dedicadas ni de servicios en la nube.

Es relevante ahora porque los modelos TTS pequeños y ejecutables en CPU están cobrando protagonismo en asistentes locales, aplicaciones de accesibilidad y sistemas embebidos, donde la latencia y la privacidad importan más que la fidelidad absoluta de la voz. No obstante, el acceso está restringido (gated) y el modelo cuenta con cero descargas y cero likes en el momento de redactar esta ficha, lo que indica que es un lanzamiento muy reciente y sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de kyutai/pocket-tts (TTS ligero orientado a streaming y on-device); detalles internos no disponibles |
| Parametros totales | 109.502.146 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura concreta no está detallada en la información disponible. El modelo es un fine-tuning de kyutai/pocket-tts, un sistema de text-to-speech diseñado para ejecución en dispositivo y en CPU, con soporte de streaming y clonación de voz. Ullim hereda esa base y la ajusta para coreano e inglés mediante dos datasets: seastar105/emilia-yodas-ko-filtered-pocket-tts (habla coreana filtrada, derivada de Emilia/YODAS) y nvidia/hifitts-2 (corpus de habla inglesa de alta calidad de NVIDIA).

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores. Tampoco se detallan innovaciones técnicas específicas más allá de las que aporta la base pocket-tts (streaming y orientación a CPU). El modelo referencia el paper arXiv:2509.06926, que presumiblemente documenta la arquitectura o metodología de la familia pocket-tts, aunque su contenido no se ha incluido en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) en coreano e inglés.
- Clonación de voz, según los tags del modelo.
- Generación en streaming, adecuada para respuestas de voz de baja latencia.
- Inferencia en dispositivo y en CPU, sin necesidad de GPU.
- Ejecución mediante la librería pocket-tts.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modos de razonamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz locales en coreano e inglés: el modelo puede generar respuestas habladas directamente en el dispositivo del usuario, sin enviar texto a servicios en la nube, lo que mejora la privacidad y reduce la latencia gracias a su tamaño reducido.
- Aplicaciones de accesibilidad: lectura en voz alta de textos para personas con discapacidad visual, ejecutable en portátiles modestos o incluso en CPU, lo que democratiza el acceso frente a soluciones que exigen GPU.
- Sistemas embebidos y dispositivos de borde: su huella de 0,4 GB y ~110 M de parámetros permiten integrarlo en dispositivos con recursos limitados, como altavoces inteligentes o terminales de atención en tienda.
- Generación de contenido multimedia: creación de locuciones en coreano e inglés para vídeos, pódcast o audiolibros, con clonación de voz para mantener una identidad sonora consistente.
- Prototipado rápido de interfaces conversacionales: desarrolladores que necesitan un TTS funcional en local para probar flujos de voz sin coste de API ni configuración de infraestructura.
- Localización de productos para mercados coreano e inglés: conversión de textos de interfaz o documentación a voz en ambos idiomas con un único modelo, simplificando el pipeline de localización.
- Investigación en TTS y clonación de voz: al ser un fine-tuning abierto (con acceso gated) sobre pocket-tts, sirve como punto de partida para experimentos de adaptación a nuevos idiomas o estilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~110 M de parámetros, la inferencia en FP32 requiere aproximadamente 0,4-0,5 GB de memoria; en FP16 o cuantizaciones de 8 bits, alrededor de 0,2-0,3 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como GTX 1650, RTX 3060 o superiores funcionan sin problema. El modelo está diseñado para CPU, por lo que la GPU es opcional.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPUs.
- Opciones de despliegue: la librería oficial es pocket-tts; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje y no a TTS de esta familia.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño orientado a streaming sugiere latencias bajas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Ullim (Hanish/ullim) | ~109,5 M | ko, en | CC-BY-4.0 | TTS on-device y CPU, clonación de voz | Gated en Hugging Face |
| kyutai/pocket-tts | No disponible | No disponible | No disponible en la información | TTS ligero base del que deriva Ullim | Público en Hugging Face |
| Modelos TTS comerciales en la nube (p. ej. servicios de síntesis de voz) | No aplica | Muchos | Propietaria | TTS de alta fidelidad vía API | Requiere cuenta y pago por uso |

La comparación con alternativas concretas de la misma categoría (TTS ligero open source) no está disponible en la información proporcionada. Ullim se distingue de la base pocket-tts por su especialización en coreano e inglés y por los datasets de ajuste empleados.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados o en entornos corporativos con políticas estrictas de descarga.
- Sin validación comunitaria: cero descargas y cero likes en el momento de la ficha; no hay evidencia pública de calidad, estabilidad ni evaluación independiente.
- Idiomas limitados a coreano e inglés; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinación acústica y artefactos: como todo modelo TTS, puede generar pronunciaciones incorrectas, entonación antinatural o ruidos, especialmente en textos fuera de dominio o con nombres propios.
- Sesgos potenciales: los datasets de entrenamiento (Emilia/YODAS filtrado y HiFiTTS-2) pueden introducir sesgos de género, acento o estilo; no se documenta ningún análisis al respecto.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de la licencia del modelo base kyutai/pocket-tts, que no se detallan en la información disponible.
- Clonación de voz: implica riesgos éticos y legales (suplantación de identidad, deepfakes de audio); es responsabilidad del usuario obtener consentimiento y cumplir la normativa aplicable.
- Falta de documentación técnica: no se publican detalles de arquitectura, contexto, cuantizaciones ni benchmarks, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanish/ullim
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Dataset coreano: https://huggingface.co/datasets/seastar105/emilia-yodas-ko-filtered-pocket-tts
- Dataset inglés: https://huggingface.co/datasets/nvidia/hifitts-2
- Paper de referencia: https://arxiv.org/abs/2509.06926
