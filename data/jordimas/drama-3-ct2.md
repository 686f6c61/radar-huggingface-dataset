# jordimas/drama-3-ct2

## Resumen

Drama 3 CT2 es la conversión a CTranslate2 del modelo de síntesis de voz Fish Audio Drama 3, publicada por el desarrollador jordimas. No se trata de un modelo nuevo entrenado desde cero, sino de un export optimizado para inferencia sobre CPU que preserva la política de cuantización original: los expertos en FP8 E4M3 con sus escalas por bloques se mantienen intactos, mientras que los pesos sensibles y el códec de audio completo se conservan en FP32. El resultado es un artefacto de aproximadamente 48,54 GB orientado a despliegues de text-to-speech sin GPU.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de portabilidad de un modelo TTS de gran tamaño a un runtime alternativo (CTranslate2) con verificación de compatibilidad acotada. Por otro, sirve de referencia sobre las dependencias no triviales que introduce este tipo de conversión: requiere una build específica de CTranslate2 con soporte Drama3, y las versiones probadas (4.8.4 y 4.8.5) no exponen el método `encode_reference` necesario para clonar voces a partir de una grabación.

La información pública disponible es limitada: la model card se centra en el proceso de conversión y validación, no en las capacidades del modelo base. Los datos sobre arquitectura interna, número de parámetros, contexto o idiomas no están detallados en la documentación proporcionada y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: fishaudio/drama-3; conversión a CTranslate2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 en expertos (con escalas por bloques), FP32 en pesos sensibles y códec; conversión declarada como `float32` que retiene la política `experts_fp8_sensitive_float32` |
| Idiomas soportados | no disponible (la validación incluye una frase en inglés y otra en catalán) |
| Licencia | fish-audio-community-license (license: other) |
| Formato de pesos | CTranslate2 (binario, formato 6, especificación de modelo revisión 1, layout versión 1) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Fish Audio Drama 3 en la documentación proporcionada. La model card de esta conversión menciona explícitamente la presencia de "expertos" en FP8 E4M3 con escalas por bloques, lo que sugiere una arquitectura de mezcla de expertos (MoE), aunque no se confirma el diseño completo ni el número de parámetros. Tampoco se documentan los datos de entrenamiento, el volumen de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable de este artefacto es el proceso de conversión y su política de precisión: se preservan los expertos en FP8 E4M3 con sus escalas originales, se mantienen en FP32 los pesos sensibles y el códec de audio completo, y se serializan 62.726 variables junto con 455 tensores de códec. La revisión actual añade 241 tensores nativos del codificador de referencia que faltaban en la revisión anterior, lo que incrementa el tamaño del archivo en unos 0,83 GB. La conversión se realizó directamente desde el checkpoint original (revisión `dd64a85cd82e9521f7202610ede97b367fc83946`) sin alterar el formato binario ni la versión de layout.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida en WAV PCM16 según las pruebas de validación.
- Generación condicionada por referencia: la model card confirma que se completó una generación con códigos de referencia pre-codificados.
- Codificación de referencias para clonación de voz mediante `encode_reference`, disponible únicamente en builds de CTranslate2 con capacidad de clonación (no en las builds 4.8.4 y 4.8.5 probadas).
- Soporte de ejecución en CPU con `device="cpu"` y `compute_type="default"`.
- Capacidades multilingües: no confirmadas de forma amplia; la validación cubre una frase en inglés y una en catalán.
- Tool calling, agentes, razonamiento multi-paso, visión o audio de entrada: no disponible / no aplicable a un modelo TTS.

## Casos de uso

- Síntesis de voz en servidores sin GPU: el artefacto está pensado para CTranslate2 en CPU, lo que permite desplegar TTS en infraestructura convencional sin aceleradores dedicados, a costa de un archivo de unos 48,54 GB en disco y tiempos de carga elevados.
- Clonación de voz a partir de grabaciones: usando una build de CTranslate2 con `encode_reference`, se puede codificar una muestra de audio mono a 44.100 Hz en float32 y construir un prompt de referencia con los códigos y la transcripción correspondiente.
- Generación condicionada por referencia en pipelines por lotes: útil para producir locuciones con una voz consistente en catálogos de audiolibros, cursos o contenido formativo, siempre que se pre-codifiquen las referencias una vez y se reutilicen.
- Prototipado e investigación en TTS sobre CPU: permite experimentar con un modelo de gran tamaño sin GPU, aunque la validación publicada es acotada y no garantiza calidad perceptual.
- Integración en herramientas de accesibilidad: lectura de texto a voz en aplicaciones de escritorio o servidores internos donde no se dispone de hardware especializado.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir el impacto de la política FP8/FP32 en CTranslate2 frente a otras implementaciones del modelo base.
- Localización de contenido a catalán: la validación incluye una frase en catalán con generación condicionada por referencia, lo que sugiere viabilidad para este idioma, aunque sin garantías de cobertura amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una comprobación de compatibilidad acotada en CPU: una frase TTS en inglés y una frase condicionada por referencia en catalán, ambas finalizadas con EOS y con cero errores de palabra en transcripción automática. El autor indica explícitamente que no se trata de una afirmación sobre similitud de voz, calidad perceptual ni validación en CUDA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto está orientado a CPU.
- Espacio en disco: aproximadamente 48,54 GB para el archivo del modelo; el repositorio completo ocupa 96,3 GB.
- GPU recomendadas: no disponibles; no se ha validado CUDA según la model card.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: CTranslate2 con soporte Drama3 (builds probadas 4.8.4 y 4.8.5 para TTS ordinario; build de desarrollo con clonación para `encode_reference`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles. La model card advierte que los pesos adicionales del codificador de referencia pueden aumentar el uso de memoria y el tiempo de carga incluso si el runtime no utiliza el codificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jordimas/drama-3-ct2 | no disponible | no disponible | fish-audio-community-license | CTranslate2 | Conversión CPU del modelo base; ~48,54 GB |
| fishaudio/drama-3 | no disponible | no disponible | fish-audio-community-license | no disponible | Modelo base original del que deriva esta conversión |
| Otros modelos TTS open source de gran tamano | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La validación publicada es acotada: una frase en inglés y una en catalán, en CPU, sin evaluación de calidad perceptual ni de similitud de voz.
- No hay validación en CUDA documentada; el rendimiento y la corrección en GPU no están confirmados.
- Las builds probadas de CTranslate2 (4.8.4 y 4.8.5) no exponen `encode_reference`, por lo que la clonación directa desde una grabación requiere una build específica con esa capacidad.
- El modelo requiere una build de CTranslate2 con soporte Drama3; no funciona con instalaciones estándar.
- El tamaño del archivo (~48,54 GB) y del repositorio (96,3 GB) implica requisitos de almacenamiento y tiempos de carga considerables.
- No se debe recuantizar la base a INT8 al reproducir las comprobaciones del autor; hacerlo altera la política de precisión documentada.
- La licencia fish-audio-community-license es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE y el Notice antes de un despliegue en producción.
- Riesgo de sesgos y alucinaciones: no documentado en la información disponible, pero aplicable a cualquier sistema TTS en cuanto a fidelidad de pronunciación y contenido generado.
- Cobertura de idiomas no confirmada más allá de los dos idiomas de la validación.
- El número de descargas (26) y de likes (0) indica una adopción muy limitada, con escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordimas/drama-3-ct2
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Build de CTranslate2 con soporte Drama3: https://github.com/jordimas/CTranslate2
- Archivo de validación: https://huggingface.co/jordimas/drama-3-ct2/blob/main/validation.json
- Licencia: https://huggingface.co/jordimas/drama-3-ct2/blob/main/LICENSE
- Aviso legal: https://huggingface.co/jordimas/drama-3-ct2/blob/main/Notice
