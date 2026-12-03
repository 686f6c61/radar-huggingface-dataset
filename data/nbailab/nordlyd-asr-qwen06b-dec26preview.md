# NbAiLab/nordlyd-asr-qwen06B-dec26preview

## Resumen

Nordlyd ASR Qwen 0.6B (dec26preview) es un modelo de reconocimiento automático del habla (ASR) desarrollado por el grupo de investigación NbAiLab (Nasjonalbiblioteket, la Biblioteca Nacional de Noruega). Se trata de un ajuste fino del modelo base NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer, que a su vez parte de la familia Qwen3. El modelo está especializado en la transcripción de audio en noruego bokmål (nb), noruego nynorsk (nn) e inglés (en), con capacidad declarada de code-switching entre estos idiomas.

La relevancia de este modelo radica en su enfoque en un idioma de recursos limitados como el noruego, cubriendo además sus dos estándares escritos oficiales, algo poco habitual en modelos ASR multilingües comerciales. Con 782 millones de parámetros totales y un tamaño de repositorio de 1,6 GB, está diseñado para ser desplegado con requisitos de cómputo moderados, lo que facilita su integración en aplicaciones de transcripción en producción y en entornos con recursos limitados.

El modelo se distribuye bajo licencia Apache 2.0, pero el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. La versión "dec26preview" indica que se trata de una vista previa publicada en diciembre de 2026, por lo que debe considerarse un artefacto en evolución y no una versión estable final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento de voz), ajustada desde NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/otros no confirmadas) |
| Idiomas soportados | nb (noruego bokmål), nn (noruego nynorsk), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-ASR, un transformer orientado a reconocimiento automático del habla que procesa audio y genera transcripciones textuales. Parte del checkpoint NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer, que incorpora un tokenizador personalizado adaptado al noruego y al inglés. El ajuste fino se ha realizado con la técnica GRPO (Group Relative Policy Optimization), según las etiquetas del repositorio, lo que sugiere un entrenamiento con refuerzo orientado a mejorar la calidad de las transcripciones más allá del ajuste supervisado clásico.

El modelo está etiquetado explícitamente con la capacidad de code-switching, es decir, el cambio de idioma dentro de una misma emisión de audio, un fenómeno frecuente en contextos bilingües noruego-inglés. No se dispone en la información proporcionada de datos sobre el volumen de horas de audio empleadas, la composición exacta del dataset de entrenamiento ni detalles sobre el proceso de alineación o preferencias. El nombre "nordlyd" sugiere su pertenencia a un proyecto más amplio de NbAiLab orientado a recursos lingüísticos nórdicos.

## Capacidades

- Reconocimiento automático del habla (ASR) para noruego bokmål, noruego nynorsk e inglés.
- Transcripción con soporte de code-switching entre noruego e inglés dentro de una misma intervención.
- Procesamiento de audio de entrada y generación de texto mediante la pipeline automatic-speech-recognition de transformers.
- Integración con la librería transformers y pesos en safetensors, lo que facilita su carga y despliegue estándar.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para despliegue como servicio de inferencia.
- Modelo etiquetado con region:eu, lo que indica su orientación a despliegues en la Unión Europea.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción de reuniones y actas institucionales en noruego: el modelo puede convertir grabaciones de reuniones en texto, cubriendo tanto bokmål como nynorsk, lo que resulta adecuado para organismos públicos noruegos que deben atender ambos estándares escritos.
- Subtitulado automático de contenido audiovisual: con 0,6B de parámetros y pesos de 1,6 GB, es viable generar subtítulos para vídeo en noruego e inglés con requisitos de hardware moderados, integrándose en pipelines de postproducción.
- Atención al cliente en centros de contacto nórdicos: permite transcribir llamadas en noruego con presencia de términos en inglés (code-switching), facilitando el análisis de calidad y la generación de resúmenes posteriores.
- Archivística y digitalización de patrimonio sonoro: la Biblioteca Nacional de Noruega (NbAiLab) y entidades similares pueden emplear el modelo para transcribir archivos de audio históricos y facilitar su búsqueda textual.
- Investigación lingüística y corpus orales: el soporte simultáneo de nb y nn permite construir corpus anotados que distingan entre los dos estándares del noruego, útil para estudios sociolingüísticos y para el entrenamiento de otros modelos.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones y contenido hablado para personas con discapacidad auditiva en entornos noruegos e ingleses, con despliegue en servidores europeos gracias a la etiqueta region:eu.
- Asistentes de voz para mercados nórdicos: integración del modelo como componente ASR en asistentes que necesiten comprender órdenes en noruego con préstamos del inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp16/bf16): en torno a 1,6 GB solo para los pesos, con overhead adicional para activaciones y buffers de audio; se estima un rango práctico de 2 a 4 GB de VRAM.
- En cuantización de 8 bits, la huella de pesos se reduciría aproximadamente a la mitad (en torno a 0,8 GB), aunque no se confirman cuantizaciones oficiales en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes. El modelo cabe en GPU de consumo.
- Despliegue: compatible con transformers (pipeline automatic-speech-recognition); la etiqueta endpoints_compatible sugiere soporte en plataformas de inferencia gestionada. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para esta arquitectura ASR en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; con 0,6B de parámetros se espera una latencia baja, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| NbAiLab/nordlyd-asr-qwen06B-dec26preview | 782 M | nb, nn, en | Apache 2.0 | Restringido (gated) | Especializado en noruego con code-switching |
| NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer (modelo base) | ~0,6 B | no disponible | no disponible | no disponible | Base del ajuste; sin especialización Nordlyd |
| Whisper (variantes de OpenAI) | 39 M - 1,55 B | multilingue (incluye noruego) | MIT (variantes abiertas) | Abierto | Referencia ASR multilingue; no se dispone de comparación de rendimiento directa en la información |
| Modelos ASR nórdicos de NB-Whisper | no disponible | noruego y otros | no disponible | no disponible | Alternativa de NbAiLab para ASR; sin datos comparativos disponibles |

No se dispone de datos de rendimiento comparativo verificables en la información proporcionada; la comparación se limita a parámetros, idiomas y licencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en CI/CD.
- Versión preview: la etiqueta "dec26preview" indica que es una vista previa; pueden existir errores, cambios incompatibles o retirada del artefacto.
- Cobertura limitada a tres idiomas (nb, nn, en); no se debe esperar buen rendimiento en otros idiomas nórdicos como sueco, danés, finés o islandés.
- Riesgo de alucinación en la transcripción: como todo modelo generativo, puede producir texto no presente en el audio, especialmente en segmentos con ruido o silencios.
- Sesgos potenciales derivados de los datos de entrenamiento (registros, acentos y dominios sobrerrepresentados), no documentados en la información disponible.
- No se documentan métricas de robustez ante ruido, acentos regionales o audio de baja calidad; conviene validar en el dominio de producción concreto.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado de Qwen3 conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se confirma soporte de cuantizaciones ni de motores de inferencia alternativos a transformers, lo que limita opciones de optimización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-asr-qwen06B-dec26preview
- Modelo base: https://huggingface.co/NbAiLab/Qwen3-ASR-0.6B-custom-tokenizer
- Organización NbAiLab: https://huggingface.co/NbAiLab
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
