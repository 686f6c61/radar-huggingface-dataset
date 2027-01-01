# iBinh/Hy-MT2-7B-GGUF

## Resumen
Hy-MT2-7B-GGUF es una redistribución en formato GGUF del modelo de traducción automática Hy-MT2-7B publicado por Tencent, subida por el usuario iBinh para su uso con un bot interno denominado FEIT Bot. El modelo base está orientado a traducción multilingüe y cubre 36 idiomas, entre ellos castellano, inglés, chino, francés, alemán, árabe, hindi, tailandés, vietnamita, coreano, japonés y lenguas minoritarias como el tibetano, kazajo, mongol y uigur.

El autor de esta réplica no ha entrenado ni cuantizado el modelo: los ficheros provienen de repositorios públicos de Hugging Face. Los pesos completos del modelo base suman 7.504.568.320 parámetros (aproximadamente 7,5 mil millones) y el repositorio GGUF ocupa 4,6 GB, lo que sugiere cuantizaciones de 4 a 5 bits efectivos.

Su relevancia radica en que permite desplegar un traductor de 7,5B parámetros en hardware de consumo mediante llama.cpp u Ollama, con licencia Apache-2.0 y soporte de 36 idiomas, algo poco habitual en modelos de traducción dedicados de este tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy-MT2-7B; no se detalla transformer, MoE ni híbrida) |
| Parametros totales | 7.504.568.320 (aprox. 7,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (etiqueta `imatrix`); niveles concretos de cuantización no especificados en la información disponible |
| Idiomas soportados | 36: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 4,6 GB); el modelo base se distribuye en formato transformers/safetensors según la librería declarada |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura interna del modelo base tencent/Hy-MT2-7B en la información proporcionada: no se especifica si emplea un transformer denso, una arquitectura MoE o un diseño híbrido, ni el número de capas, cabezas de atención o dimensión de los embeddings. Tampoco se documenta la longitud de contexto máxima.

Respecto al entrenamiento, la información disponible no indica el volumen de tokens utilizados, la composición del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La única innovación técnica documentada en esta réplica es el uso de cuantización GGUF con matriz de importancia (imatrix), una técnica que calibra los niveles de cuantización por capa para reducir la pérdida de calidad en modelos pequeños. El autor de la réplica declara explícitamente que no ha entrenado ni cuantizado el modelo: los ficheros proceden de repositorios públicos.

## Capacidades
- Traducción automática entre 36 idiomas, incluyendo pares poco frecuentes como castellano-tibetano, inglés-kazajo o chino-uigur.
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Soporte de cuantización GGUF para ejecución local con llama.cpp, Ollama y servidores compatibles.
- Capacidad multilingüe amplia con cobertura de lenguas de Asia oriental, meridional, sudoriental, Oriente Medio, Europa del Este y África del Norte.
- No se documentan capacidades de visión, audio, tool calling, razonamiento multi-paso ni modo de pensamiento en la información disponible.

## Casos de uso
- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede traducir ficheros Markdown o cadenas de recursos entre los 36 idiomas soportados, integrándose como paso de un flujo automatizado gracias al formato GGUF y a la compatibilidad con servidores de inferencia estándar.
- Localización de interfaces de usuario: con 36 idiomas de cobertura, incluidos castellano, catalán no disponible pero sí lenguas como hindi, tailandés o vietnamita, se puede usar para generar cadenas de localización en aplicaciones móviles o web.
- Atención al cliente multilingüe: el modelo puede traducir mensajes entrantes de usuarios en tiempo real hacia el idioma del operador y viceversa, con la etiqueta `conversational` indicando soporte de diálogo multi-turno (longitud de contexto no especificada).
- Traducción de contenido editorial y noticias: adecuado para traducir artículos entre pares como inglés-castellano, chino-inglés o árabe-francés en un entorno autoalojado sin enviar datos a APIs externas.
- Procesamiento de documentación legal o médica sensible: al ejecutarse en local con pesos GGUF, permite traducir documentos confidenciales sin salida de datos a terceros, algo relevante para cumplimiento normativo.
- Subtitulado y transcripción multilingüe: combinado con un modelo de reconocimiento de voz, puede traducir transcripciones entre los idiomas soportados para generar subtítulos en varios idiomas.
- Investigación en traducción automática de bajos recursos: al cubrir lenguas como tibetano, mongol o uigur con licencia Apache-2.0, sirve como punto de partida para experimentos de fine-tuning en lenguas minoritarias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio GGUF ocupa 4,6 GB, por lo que una cuantización de 4 a 5 bits requiere aproximadamente 5-6 GB de VRAM o memoria unificada, incluyendo overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. Cualquier GPU con 8 GB o más de VRAM puede ejecutar cuantizaciones Q4.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090). En Apple Silicon con 8-16 GB de memoria unificada también es viable.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints de Hugging Face (etiqueta `endpoints_compatible`). El modelo base puede desplegarse con vLLM o TGI si se usan los pesos en formato transformers/safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Hy-MT2-7B-GGUF (iBinh) | 7,5B | no disponible | 36 | Apache-2.0 | GGUF | Réplica no oficial del base de Tencent |
| tencent/Hy-MT2-7B | 7,5B | no disponible | 36 | Apache-2.0 | transformers/safetensors | Modelo original; requiere más VRAM sin cuantizar |
| Alternativas de traducción de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La única comparación directa posible es con el modelo base tencent/Hy-MT2-7B, del que esta réplica GGUF deriva y con el que comparte arquitectura, parámetros y licencia; la diferencia es el formato de pesos y la reducción de tamaño (4,6 GB frente al tamaño completo en safetensors).

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo de traducción multilingüe, es previsible que herede sesgos de los corpus de entrenamiento del modelo base, pero no hay datos confirmados.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas de traducción, los modelos pueden omitir o inventar contenido cuando el texto fuente es ambiguo o muy largo.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada, lo que impide garantizar el rendimiento en documentos largos. Aunque se cubren 36 idiomas, no se documenta la calidad relativa entre pares, y algunos (tibetano, mongol, uigur) probablemente cuentan con menos datos que los mayoritarios.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación con atribución; sin embargo, al ser una réplica no oficial, el usuario debe verificar la procedencia de los ficheros GGUF antes de usarlos en producción.
- Caveat de producción: el autor declara que no ha entrenado ni cuantizado el modelo y que los ficheros proceden de repositorios públicos; no hay garantía de verificación de integridad ni de que la cuantización con imatrix haya sido validada con métricas de calidad. El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción.
- La model card está redactada en vietnamita y es mínima; no incluye instrucciones de uso, configuración de prompts ni parámetros de generación recomendados.

## Enlaces
- Repositorio GGUF: https://huggingface.co/iBinh/Hy-MT2-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT2-7B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
