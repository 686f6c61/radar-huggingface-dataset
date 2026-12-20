# ezhani/Muse-Glimmer-1.5-30B-Q3-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Q3-GGUF es una cuantización GGUF en formato UD-Q3_K_XL del modelo base Muse-Glimmer-1.5-30B, publicado por el usuario ezhani en Hugging Face. Se trata de una copia sin modificar del archivo `Muse-Glimmer-1.5-30B-UD-Q3_K_XL.gguf` generado por Unsloth, distribuida únicamente con el fichero del modelo de lenguaje (sin proyector de visión) para su uso en local con Ollama o llama.cpp.

El modelo base, Muse-Glimmer-1.5-30B, procede del repositorio meta-models/Muse-Glimmer-1.5-30B y cuenta con aproximadamente 27.850 millones de parámetros en pesos completos. La cuantización Q3 reduce el peso del repositorio a 14,1 GB, lo que facilita su despliegue en equipos con VRAM limitada. El modelo está etiquetado como conversacional y con soporte para coreano.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~28B parámetros en hardware de consumo mediante cuantización agresiva a 3 bits, manteniendo la licencia Apache-2.0 del modelo original. No obstante, la información pública disponible sobre el modelo base es muy escasa, por lo que muchos parámetros técnicos figuran como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 27.854.794.240 (~27,85B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF UD-Q3_K_XL (3 bits, método imatrix) |
| Idiomas soportados | Coreano (etiqueta `korean`); resto no disponible |
| Licencia | Apache-2.0 (sujeta además a la Muse Glimmer Usage Policy) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B en la documentación proporcionada. Se desconoce si emplea transformer denso, Mixture of Experts, SSM o una arquitectura híbrida, así como el número de capas, dimensiones de atención o mecanismos de atención lineal. Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares.

La única información técnica concreta es que la cuantización GGUF UD-Q3_K_XL fue producida por Unsloth utilizando el método imatrix, que calibra los pesos cuantizados con estadísticas de activaciones para reducir la pérdida de calidad a 3 bits. El archivo distribuido por ezhani es una copia sin modificaciones de esa cuantización y excluye el proyector de visión del modelo original, por lo que la versión disponible es solo de texto.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Soporte de coreano como idioma etiquetado; el resto de idiomas no está documentado.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidad multimodal: el modelo base parece incluir un proyector de visión, pero esta cuantización concreta lo excluye, por lo que no soporta entrada de imágenes.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Resumen local de documentos en coreano: el modelo puede ejecutarse con Ollama o llama.cpp en equipos de consumo gracias a su cuantización Q3 de 14,1 GB, lo que permite resumir textos sin enviar datos a servicios en la nube.
- Asistente conversacional en local para entornos con requisitos de privacidad: al ser un GGUF compatible con llama.cpp y Ollama, puede desplegarse en estaciones de trabajo sin conexión a internet.
- Prototipado de aplicaciones en coreano: útil para desarrolladores que necesitan un modelo conversacional con soporte de coreano y quieren evitar costes de API durante la fase de desarrollo.
- Evaluación de cuantizaciones Q3: sirve como referencia para medir la degradación de calidad de un modelo de ~28B al comprimirlo a 3 bits frente a cuantizaciones Q4 o Q5.
- Integración en pipelines de inferencia con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante servidores compatibles con la API de Hugging Face endpoints.
- Experimentación académica con modelos de ~28B en hardware limitado: permite estudiar el comportamiento de modelos grandes bajo restricciones de VRAM en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 14,1 GB, por lo que se necesitan aproximadamente 15-16 GB de VRAM para cargar el modelo completo con overhead de contexto; con contexto corto podría caber en GPUs de 16 GB.
- GPU recomendadas: RTX 4080/4090 (16-24 GB), A100 40 GB, H100 80 GB para mayor margen de contexto y throughput.
- Cabe en GPU de consumo: sí, en GPUs con al menos 16 GB de VRAM (RTX 4080, RTX 4090, RTX 3090); en GPUs de 12 GB requeriría descarga parcial a RAM del sistema.
- Opciones de despliegue: Ollama, llama.cpp, y servidores compatibles con endpoints de Hugging Face; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Q3-GGUF (este) | ~27,85B | no disponible | GGUF Q3_K_XL | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | ~27,85B | no disponible | safetensors (presumible) | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-GGUF (Unsloth) | ~27,85B | no disponible | GGUF (varias cuantizaciones) | Apache-2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores con características equivalentes en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits (Q3_K_XL) introduce degradación de calidad respecto al modelo base en precisión completa; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Esta copia excluye el proyector de visión, por lo que no puede procesar imágenes aunque el modelo base sí lo permita.
- El modelo está etiquetado únicamente para coreano; el rendimiento en castellano u otros idiomas no está documentado y podría ser deficiente.
- El uso está sujeto no solo a la licencia Apache-2.0 sino también a la Muse Glimmer Usage Policy, cuyos términos no se detallan en la información disponible.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no cuenta con validación comunitaria.
- Al ser una copia de terceros (ezhani) de una cuantización de Unsloth, la trazabilidad de la integridad del archivo depende de la confianza en esos intermediarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ezhani/Muse-Glimmer-1.5-30B-Q3-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización original de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
