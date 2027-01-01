# COSTRCorporation/gemma-4-12B-it-qat-q4_0-gguf

## Resumen

Gemma 4 12B es un modelo de lenguaje de Google DeepMind en su variante instruct (it) y cuantizada con QAT en formato q4_0, distribuido como archivo GGUF. Se trata de una copia sin modificar publicada por COSTR Corporation para garantizar la reproducibilidad de la versión exacta del archivo que consume su software, según indica la propia model card. El modelo base sin cuantizar es google/gemma-4-12B-it-qat-q4_0-unquantized, y la cuantización QAT (Quantization-Aware Training) se realizó dentro del flujo de DeepMind, no por el redistribuidor.

El modelo cuenta con 11.907.350.576 parámetros totales según los metadatos del Hub y un repositorio de 7,0 GB en formato GGUF, lo que lo sitúa en la franja de modelos de 12B optimizados para inferencia en GPU de consumo. Resuelve tareas de generación de texto conversacional en inglés, y su relevancia reside en que combina el tamaño manejable de un 12B con la precisión de una cuantización QAT a 4 bits, pensada para reducir pérdidas de calidad frente a cuantizaciones posteriores al entrenamiento.

La ficha se centra en los datos disponibles en Hugging Face; no se han publicado en la información proporcionada detalles sobre arquitectura interna, longitud de contexto, dataset de entrenamiento o resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT q4_0 (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `gemma-4-12b-it-qat-q4_0.gguf`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, mecanismos de atención, etc.), ni el número de tokens de entrenamiento, la composición del dataset o si hubo etapas de RLHF o DPO. Lo único documentado es que se trata de una variante instruct (it) de Gemma 4 de 12B y que la cuantización q4_0 se aplicó mediante QAT (Quantization-Aware Training), es decir, durante el propio proceso de entrenamiento de la cuantización, lo que normalmente reduce la degradación de calidad respecto a una cuantización a posteriori.

La copia publicada por COSTR Corporation es idéntica al archivo original de `google/gemma-4-12B-it-qat-q4_0-gguf` (commit 29d097773436b69ff9feafd636ab4cf873786537), con SHA-256 `93567e57a8fe10b23569b9d9ec38cd005deedf71e29477c421a4b83f418a538b`. No hay modificaciones ni reentrenamiento por parte del redistribuidor.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modelo de tipo instruct, orientado a seguir instrucciones y mantener diálogos multi-turno.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- El soporte multilingüe no está detallado: el campo de idiomas figura como no disponible.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede ejecutarse en equipos con GPU de consumo gracias a su cuantización q4_0 y su tamaño de 12B, sirviendo como chatbot offline para aplicaciones de escritorio.
- Integración en software de terceros con reproducibilidad garantizada: COSTR Corporation publica esta copia para que su software obtenga siempre el mismo archivo (mismo SHA-256), lo que facilita despliegues deterministas y auditorías de versión.
- Generación de texto en pipelines de backend: al ser compatible con endpoints y disponer de formato GGUF, puede servirse con motores como llama.cpp u Ollama en entornos con recursos limitados.
- Prototipado de aplicaciones de chat: la variante instruct permite construir demos conversacionales sin necesidad de infraestructura de GPU de datacenter.
- Evaluación comparativa de cuantizaciones: al tratarse de un QAT q4_0 oficial, es útil como referencia para medir la pérdida de calidad frente al modelo sin cuantizar (`google/gemma-4-12B-it-qat-q4_0-unquantized`).
- Despliegue en estaciones de trabajo de desarrollo: con 7,0 GB de pesos en disco, cabe en portátiles y workstations con GPU de 8-12 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB con la cuantización q4_0 de 4 bits (los pesos ocupan 7,0 GB) más overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para la cuantización q4_0; para el modelo sin cuantizar (12B en precisión completa) se necesitarían del orden de 24 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en GPUs de 8 GB puede requerir reducir la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF; el tag `endpoints_compatible` indica compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| COSTRCorporation/gemma-4-12B-it-qat-q4_0-gguf | 11,9B | no disponible | Apache 2.0 | GGUF q4_0 | Hugging Face (copia) |
| google/gemma-4-12B-it-qat-q4_0-gguf | 11,9B | no disponible | Apache 2.0 | GGUF q4_0 | Hugging Face (original) |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 11,9B | no disponible | Apache 2.0 | no disponible | Hugging Face |

La única diferencia documentada entre la copia de COSTR Corporation y el original de Google es el repositorio de publicación; el archivo GGUF y su hash son idénticos. No se dispone de datos de rendimiento para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo solo lee y escribe texto; no se documentan capacidades multimodales.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de alucinaciones; deben asumirse los riesgos habituales de un modelo generativo de 12B.
- El campo de idiomas soportados figura como no disponible, por lo que no se garantiza un rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Google y las políticas de uso de Gemma.
- La model card aclara que Google DeepMind no respalda a COSTR Corporation; para soporte, documentación completa de límites y citación debe consultarse el repositorio original de Google.
- Es una copia de terceros: para producción conviene verificar el SHA-256 y considerar usar el repositorio oficial si no se necesita la garantía de inmutabilidad de COSTR.

## Enlaces

- Hugging Face: https://huggingface.co/COSTRCorporation/gemma-4-12B-it-qat-q4_0-gguf
- Modelo original: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/29d097773436b69ff9feafd636ab4cf873786537
- Modelo base sin cuantizar: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Página de Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
