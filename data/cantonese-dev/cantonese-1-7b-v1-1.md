# cantonese-dev/cantonese-1.7b-v1.1

## Resumen

cantonese-1.7b-v1.1 es un modelo de síntesis de voz (text-to-speech) publicado por el colectivo cantonese-dev en Hugging Face. Con 1.928.677.440 parámetros en formato safetensors y un repositorio de 3,9 GB, está orientado específicamente a la generación de audio en cantonés, una lengua con escasa cobertura en los sistemas TTS comerciales y académicos. La versión 1.1 introduce un cambio de interfaz relevante: sustituye la selección de hablantes predefinidos mediante el parámetro `--speaker` por el diseño de voz mediante instrucciones (`--instruction`), y añade una función de clonación de voz.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones adicionales, un punto diferencial frente a muchos sistemas TTS de alta calidad que quedan limitados a investigación. La ficha de Hugging Face lo etiqueta con el pipeline `text-to-speech` y el idioma `cantonese`, aunque no se detallan en la información disponible la arquitectura interna, la longitud de contexto ni la composición del dataset de entrenamiento.

Su relevancia actual radica en dos factores: por un lado, cubre una lengua minoritaria con pocos recursos TTS abiertos; por otro, la incorporación de diseño de voz por instrucción y clonación lo alinea con las tendencias recientes en síntesis neuronal controlable. No obstante, la documentación publicada es muy escasa, por lo que muchos parámetros técnicos deben marcarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 1.928.677.440 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | cantonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la model card ni en los metadatos de Hugging Face. El pipeline declarado es `text-to-speech`, lo que implica un codificador de texto y un decodificador de audio, pero se desconoce si emplea un esquema de difusión, un modelo autorregresivo de tokens de audio, un flujo normalizador o una arquitectura híbrida. Tampoco se detalla el número de tokens de entrenamiento, la composición del corpus en cantonés ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

La información disponible solo permite afirmar dos innovaciones funcionales de la versión 1.1: el diseño de voz mediante el parámetro `--instruction`, que reemplaza la selección de hablantes codificados (`--speaker`), y la incorporación de clonación de voz. Estas capacidades sugieren un condicionamiento del decodificador de audio mediante embeddings de estilo o referencias de habla, pero los detalles técnicos concretos no están documentados.

## Capacidades

- Síntesis de voz en cantonés a partir de texto.
- Diseño de voz controlable mediante instrucciones (`--instruction`), lo que permite especificar características del habla en lugar de elegir entre hablantes fijos.
- Clonación de voz a partir de una referencia de audio.
- Generación de audio en formato estándar de TTS (se desconoce la frecuencia de muestreo exacta).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-step, ya que no es un modelo de lenguaje general.
- Capacidad multilingüe limitada al cantonés según los metadatos; no se confirma soporte de mandarín, inglés u otras lenguas.
- No se documentan modos de pensamiento, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Doblaje y localización de contenido al cantonés: el modelo puede generar pistas de voz para vídeos, audiolibros o material formativo dirigidos a audiencias de Hong Kong, Macao y comunidades cantonoparlantes, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Asistentes de voz para atención al cliente: integrado en un pipeline de IVR o chatbot, permite respuestas habladas en cantonés con una voz diseñada mediante instrucciones para ajustarse al tono de marca.
- Accesibilidad para personas con discapacidad visual: lectura de textos, noticias y documentos en cantonés con una voz natural, desplegable en entornos locales sin depender de servicios en la nube.
- Creación de contenido para redes sociales y pódcast: generación de narraciones en cantonés con clonación de la voz del creador a partir de una muestra de referencia.
- Preservación lingüística y educación: producción de material didáctico en cantonés para escuelas y cursos de lengua, con voces controlables por instrucción para adaptarse a distintos registros.
- Prototipado de interfaces conversacionales: al ser un modelo de 1,9 mil millones de parámetros y 3,9 GB en safetensors, puede ejecutarse en infraestructura moderada para pruebas de concepto de asistentes locales en cantonés.
- Investigación en TTS para lenguas de bajos recursos: sirve como base para experimentos de fine-tuning y evaluación de técnicas de diseño de voz en una lengua con pocos corpus abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 7,7 GB para los 1,93 mil millones de parámetros, más el overhead del decodificador de audio y del vocoder.
- VRAM estimada en fp16/bf16: aproximadamente 3,9 GB de pesos, con margen adicional para buffers de audio.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, en torno a 1 GB, aunque no se confirma que existan versiones cuantizadas publicadas.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual con baja latencia.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM en fp16, y en tarjetas de 4-6 GB con cuantización, siempre que el runtime lo permita.
- Opciones de despliegue: no se documentan en la model card; al usar safetensors, es compatible con frameworks de inferencia basados en PyTorch, pero no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cantonese-1.7b-v1.1 | 1,93 mil millones | no disponible | cantonés | Apache 2.0 | Hugging Face |
| Alternativas TTS multilingües abiertas (p. ej. XTTS-v2) | no disponible en la información proporcionada | no disponible | multilingüe | no disponible | no disponible |
| Alternativas TTS comerciales en cantonés | no disponible | no disponible | cantonés | propietaria | API de pago |

No se dispone de datos verificables en la información proporcionada para establecer una comparación cuantitativa con modelos de la misma categoría. La comparativa anterior solo refleja la existencia de alternativas genéricas y debe tratarse como orientativa, no como una evaluación de rendimiento.

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan arquitectura, dataset, contexto ni proceso de entrenamiento, lo que dificulta evaluar su calidad y reproducibilidad.
- Sesgos desconocidos: al no publicarse la composición del corpus, no puede evaluarse el sesgo de género, edad, acento o registro en las voces generadas.
- Riesgo de alucinación acústica: como todo modelo TTS, puede producir prosodia incorrecta, pronunciaciones erróneas o artefactos en textos con números, siglas o caracteres poco frecuentes.
- Limitación de idioma: solo se declara cantonés; no se confirma soporte de mandarín, inglés ni code-switching, frecuente en el habla real de Hong Kong.
- Clonación de voz: la función de clonación puede emplearse para suplantación de identidad; es responsabilidad del desplegador implementar consentimiento y controles.
- Licencia Apache 2.0: permite uso comercial, pero no exime del cumplimiento de normativas de protección de datos y derechos de imagen en la clonación de voces.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MOS, WER, similitud de hablante) que permita comparar con alternativas.
- Advertencia de producción: al no documentarse el vocoder ni el formato de salida, es necesario validar la integración con el pipeline de audio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cantonese-dev/cantonese-1.7b-v1.1
- DOI asociado: doi:10.57967/hf/11365
