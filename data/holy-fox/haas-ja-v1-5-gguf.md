# Holy-fox/haas-ja-v1.5-GGUF

## Resumen

Holy-fox/haas-ja-v1.5-GGUF es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) en japonés Haas-ja-v1.5, desarrollado originalmente por Third Intelligence. El modelo base está etiquetado en el Hub con 616.193.696 parámetros de pesos completos y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta publicación radica en que ofrece los pesos en GGUF, un formato pensado para inferencia eficiente en CPU y GPU de consumo mediante runtimes como llama.cpp u Ollama, lo que facilita desplegar ASR en japonés fuera de infraestructura de datacenter. La información pública disponible es muy limitada: la model card del autor solo documenta la fuente del modelo base, el comando de descarga con Hugging Face CLI y el requisito de entrada de audio mono a 16 kHz; no se detallan arquitectura interna, datos de entrenamiento ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 616.193.696 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene ficheros GGUF; no se especifican los niveles) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la documentación disponible. El pipeline declarado es `automatic-speech-recognition` y el modelo base es `third-intelligence/Haas-ja-v1.5`, pero no se especifica si se trata de un transformer de codificador (tipo Whisper o similar), un modelo híbrido u otra familia. Tampoco hay datos sobre el número de tokens o horas de audio empleados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La única información técnica operativa que aporta la model card es que la entrada debe ser audio mono muestreado a 16 kHz. El repositorio ocupa 5,7 GB, un tamaño coherente con la distribución de múltiples ficheros GGUF de distintos niveles de cuantización para un modelo de unos 616 millones de parámetros.

## Capacidades

- Reconocimiento automático del habla en japonés a partir de audio mono de 16 kHz.
- Inferencia en formato GGUF, orientada a ejecución con runtimes ligeros (llama.cpp y compatibles).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo ASR, no un modelo generativo de texto).
- Capacidades multilingües: limitadas al japonés según la etiqueta de idioma del Hub.
- Capacidades especiales (modo thinking, visión, audio adicional): no disponible.

## Casos de uso

- Transcripción de reuniones y llamadas en japonés: el modelo recibe audio mono a 16 kHz y devuelve texto, por lo que puede integrarse en un pipeline de grabación y post-procesado para generar actas o resúmenes.
- Subtitulado de vídeo en japonés: al ejecutarse en formato GGUF sobre hardware modesto, permite generar subtítulos en flujos de edición locales sin depender de servicios en la nube.
- Atención al cliente con transcripción de llamadas: se puede desplegar en el backend para convertir grabaciones de soporte en japonés en texto indexable y auditable.
- Dictado por voz en aplicaciones de escritorio: con llama.cpp u Ollama en un equipo de consumo, el modelo puede servir como motor de dictado local en japonés sin enviar audio a terceros.
- Procesado por lotes de archivos de audio: el formato GGUF y la licencia Apache 2.0 permiten ejecutar transcripciones masivas en servidores propios, por ejemplo para archivos de podcast o grabaciones de investigación.
- Sistemas de accesibilidad: transcripción en tiempo casi real de audio japonés para personas con discapacidad auditiva, desplegando el modelo en un equipo local con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un modelo de 616 millones de parámetros en GGUF ocupa del orden de 0,4 GB en cuantización de 4 bits y alrededor de 1,2 GB en FP16, aunque el nivel de cuantización de cada fichero del repo no está documentado.
- GPU recomendadas: no disponible. Por el tamaño del modelo, es esperable que funcione en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: previsiblemente sí (RTX 3060, RTX 4060, RTX 4090 y similares) por el reducido número de parámetros, aunque no está verificado en la documentación.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF (Ollama, entre otros). No se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de ASR en japonés (como Whisper o modelos ASR específicos para japonés). La información disponible solo permite comparar aspectos formales:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Holy-fox/haas-ja-v1.5-GGUF | 616.193.696 | no disponible | Apache 2.0 | GGUF |
| third-intelligence/Haas-ja-v1.5 (base) | no disponible | no disponible | Apache 2.0 (según este repo) | no disponible |
| Alternativas ASR en japonés | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no evaluado en la información disponible; en modelos ASR este riesgo se manifiesta como transcripciones inventadas en audio ruidoso o silencioso, pero no hay datos específicos para este modelo.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente para japonés; no se garantiza funcionamiento en otros idiomas. La longitud máxima de audio procesable no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; conviene verificar que la licencia del modelo base coincida.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia pública de validación; el nivel de cuantización de cada fichero GGUF no está documentado, lo que dificulta estimar la pérdida de precisión frente al modelo base. Se recomienda evaluar el modelo en un conjunto de audio propio antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Holy-fox/haas-ja-v1.5-GGUF
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
