# AndrPixel/gemma-4-12B-it-qat-q4_0-GGUF-mirror

## Resumen

Este repositorio no es un modelo original, sino un espejo no oficial (mirror) del archivo `gemma-4-12b-it-qat-q4_0.gguf` publicado por Google en `google/gemma-4-12B-it-qat-q4_0-gguf`, en la revisión `29d097773436b69ff9feafd636ab4cf873786537`. El autor del espejo, AndrPixel, indica que la copia es byte a byte idéntica al original y que el SHA-256 del archivo coincide (`93567e57a8fe10b23569b9d9ec38cd005deedf71e29477c421a4b83f418a538b`). El propósito declarado es servir de apoyo a las pruebas de una aplicación llamada "Мой сервер с ИИ" (mi servidor con IA), no distribuir una variante nueva del modelo.

El modelo subyacente es Gemma 4 12B en su variante instruct (`it`), cuantizada con QAT (Quantization-Aware Training) a 4 bits en formato q4_0 y empaquetada en GGUF. Según los metadatos del repositorio, el modelo tiene 11.907.350.576 parámetros (aproximadamente 11,9 mil millones) y el repositorio ocupa 7,0 GB. La licencia declarada en este espejo es Apache 2.0, remitiendo al archivo `LICENSE` del repositorio original.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantización QAT de un modelo de la familia Gemma 4, útil para despliegue en entornos con recursos limitados; por otro, advierte de que se trata de un espejo de terceros, sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta), por lo que la fuente de confianza debe ser siempre el repositorio oficial de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un espejo GGUF; no incluye documentación de arquitectura) |
| Parámetros totales | 11.907.350.576 (≈11,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q4_0 (cuantización de 4 bits, generada mediante QAT según el nombre del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (según metadatos del espejo; se remite al LICENSE del original) |
| Formato de pesos | GGUF (archivo `gemma-4-12b-it-qat-q4_0.gguf`) |

## Arquitectura y entrenamiento

No hay información en la documentación proporcionada sobre la arquitectura interna del modelo subyacente (tipo de transformer, atención, capas, etc.). El nombre del modelo base indica que se trata de una variante instruct de Gemma 4 de 12B parámetros sometida a Quantization-Aware Training (QAT) y cuantizada a 4 bits en formato q4_0. La QAT implica que el modelo fue entrenado teniendo en cuenta la cuantización, lo que normalmente reduce la pérdida de calidad respecto a una cuantización post-entrenamiento (PTQ) equivalente.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Toda esa información debería consultarse en la model card del repositorio oficial de Google, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto conversacional: el sufijo `it` del modelo base indica una variante ajustada para instrucciones y diálogo.
- Cuantización QAT a 4 bits: pensada para inferencia eficiente en memoria con pérdida de calidad controlada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el artefacto puede servirse mediante infraestructura de inferencia compatible con GGUF.
- Capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada; deben verificarse en la documentación oficial de Gemma 4 12B.

## Casos de uso

- Despliegue local en equipos con VRAM limitada: al estar cuantizado a 4 bits y ocupar 7,0 GB en disco, el modelo puede cargarse en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama, algo inviable con los pesos en precisión completa.
- Pruebas de aplicaciones de servidor de IA: el autor declara que el espejo sirve para testear la aplicación "Мой сервер с ИИ", por lo que es adecuado como artefacto de prueba en pipelines de integración de servidores de inferencia.
- Prototipado de asistentes conversacionales: la variante instruct permite construir chatbots multi-turno en local sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de q4_0 con QAT frente a otras cuantizaciones del mismo modelo base.
- Entornos aislados o sin conectividad: al ser un archivo GGUF autónomo, puede copiarse a máquinas sin acceso a Internet para inferencia offline.
- Verificación de integridad y procedencia: el SHA-256 documentado permite comprobar que el archivo coincide con el original de Google, útil en auditorías de cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB para los pesos q4_0, más overhead de contexto KV; en la práctica, entre 8 y 10 GB según longitud de contexto y backend.
- GPU recomendadas: RTX 3090/4090 (24 GB), RTX 4070 Ti Super (16 GB), A100/H100 para despliegues concurrentes; cualquier GPU con al menos 8-12 GB de VRAM puede ejecutar el modelo con contexto moderado.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070), con posibles limitaciones de contexto en las configuraciones de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en plataformas de endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este espejo (Gemma 4 12B it QAT q4_0) | ≈11,9 mil millones | no disponible | q4_0 (QAT) | Apache 2.0 (según espejo) | GGUF, 7,0 GB |
| google/gemma-4-12B-it-qat-q4_0-gguf (original) | ≈11,9 mil millones | no disponible | q4_0 (QAT) | Apache 2.0 | GGUF, repositorio oficial |
| Otras cuantizaciones del mismo modelo base | ≈11,9 mil millones | no disponible | q4_0, q5, q8, etc. | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparado con otras familias de modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor no es el desarrollador del modelo ni el titular de derechos; la fuente de confianza es el repositorio de Google.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de señales de uso o verificación por terceros.
- La licencia Apache 2.0 se declara en el espejo remitiendo al LICENSE del original; conviene verificar los términos exactos en el repositorio oficial antes de uso comercial.
- La cuantización q4_0 puede degradar la calidad respecto a los pesos originales, aunque la QAT mitiga parte de esa pérdida; no se han publicado métricas que cuantifiquen esa degradación.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben asumirse los habituales de los modelos de lenguaje de su clase.
- Idiomas soportados y longitud de contexto no disponibles: no debe asumirse un rendimiento multilingüe o de contexto largo sin verificar la documentación oficial.
- El repositorio contiene únicamente el archivo GGUF y metadatos; no incluye tokenizador, configuración ni documentación técnica adicional más allá de lo indicado.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AndrPixel/gemma-4-12B-it-qat-q4_0-GGUF-mirror
- Repositorio original: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
- Revisión del original referenciada: `29d097773436b69ff9feafd636ab4cf873786537`
- SHA-256 del archivo: `93567e57a8fe10b23569b9d9ec38cd005deedf71e29477c421a4b83f418a538b`
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
