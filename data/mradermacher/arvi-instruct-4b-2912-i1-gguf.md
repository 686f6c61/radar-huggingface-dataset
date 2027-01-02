# mradermacher/Arvi-Instruct-4B-2912-i1-GGUF

## Resumen

Arvi-Instruct-4B-2912 es un modelo de lenguaje conversacional de 4.022.468.096 parámetros desarrollado originalmente por metanthropic, publicado bajo licencia Apache 2.0. Esta ficha documenta la variante cuantizada en GGUF que ofrece mradermacher, con cuantizaciones ponderadas por imatrix (etiquetadas i1) que abarcan desde IQ1_S hasta Q6_K. El modelo base está orientado a generación de texto en inglés y a uso conversacional.

La relevancia de esta ficha radica en que las cuantizaciones imatrix permiten ejecutar un modelo de 4B parámetros en hardware de consumo: la versión Q4_K_M ocupa 2,6 GB y la Q4_K_S, 2,5 GB, lo que facilita la inferencia local en GPUs y CPU sin necesidad de infraestructura dedicada. Con más de 2.500 descargas en Hugging Face desde su publicación el 30 de diciembre de 2026, la variante GGUF está pensada para herramientas compatibles con llama.cpp, como Ollama o LM Studio.

El modelo base está etiquetado como conversacional y de text-generation-inference, con idioma inglés en la model card. No se dispone de información sobre arquitectura concreta, longitud de contexto ni detalles de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix/i1) |
| Idiomas soportados | inglés (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización i1/imatrix de mradermacher) |
| Tamaño del repositorio | 48,0 GB (incluye todas las cuantizaciones) |
| Modelo base | metanthropic/Arvi-Instruct-4B-2912 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base en la documentación disponible. Los metadatos de Hugging Face registran 4.022.468.096 parámetros y el modelo usa la librería transformers, pero no se especifica si se trata de un transformer denso, un modelo de mezcla de expertos ni si emplea mecanismos de atención lineal o híbridos.

Respecto al entrenamiento, la model card no incluye detalles sobre volumen de datos, composición del dataset ni métodos de ajuste como RLHF o DPO. La variante GGUF documentada es una cuantización de mradermacher generada con imatrix (etiqueta i1), disponible también en versión estática en un repositorio separado.

## Capacidades

- Generación de texto conversacional en inglés.
- Compatible con text-generation-inference (según los tags del repositorio).
- Inferencia local mediante formatos GGUF en herramientas compatibles con llama.cpp.
- No se documentan capacidades de razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Chat local en hardware de consumo: la cuantización Q4_K_S (2,5 GB) permite ejecutar el modelo en una GPU con 4-6 GB de VRAM o incluso en CPU, adecuado para asistentes conversacionales personales con Ollama o LM Studio.
- Prototipado de aplicaciones conversacionales: el formato GGUF y la compatibilidad con text-generation-inference facilitan levantar una API de chat en entornos de desarrollo sin GPUs de alto rendimiento.
- Despliegue en dispositivos con memoria limitada: las cuantizaciones IQ2_M e IQ3_M (1,6-2,1 GB) permiten ejecutar el modelo en equipos con 2-4 GB de memoria, útil para pruebas de concepto o entornos embebidos.
- Generación de texto de bajo coste en producción: el tamaño reducido de las cuantizaciones (2,5-3,0 GB) permite servir múltiples instancias del modelo en una sola GPU de consumo, reduciendo costes de inferencia.
- Evaluación comparativa de cuantizaciones: el rango completo de cuantizaciones (desde IQ1_S hasta Q6_K) permite estudiar la curva rendimiento-calidad del modelo base en proyectos de investigación sobre cuantización.
- Experimentación académica: investigadores que necesitan un modelo conversacional de 4B con licencia Apache 2.0 pueden usar las cuantizaciones como referencia en experimentos sin requerir permisos especiales ni clústeres de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (solo pesos, sin overhead de contexto): IQ1_S/IQ1_M ≈ 1,2 GB; IQ2_XS/IQ2_S/IQ2_M ≈ 1,5-1,6 GB; IQ3_M ≈ 2,1 GB; Q4_K_S ≈ 2,5 GB; Q4_K_M ≈ 2,6 GB; Q5_K_M ≈ 3,0 GB; Q6_K ≈ 3,4 GB.
- Cabe en GPUs de consumo: cualquier GPU con 6 GB o más (RTX 3060, RTX 4060, RTX 2070) puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M con margen para el contexto; GPUs con 4 GB (GTX 1650, RTX 3050) admiten cuantizaciones IQ3_M o Q3_K_L.
- GPU recomendadas de gama alta: A100, H100, RTX 4090 y similares ejecutarían la cuantización Q6_K con amplio margen y permitirían mayor contexto y concurrencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros frontends compatibles con GGUF; text-generation-inference según los tags del repositorio.
- Latencia y throughput: no disponibles en la documentación; dependerán de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Arvi-Instruct-4B-2912 (i1-GGUF) | 4.022.468.096 | no disponible | Apache 2.0 | GGUF (i1) | Modelo base: metanthropic/Arvi-Instruct-4B-2912 |
| Arvi-Instruct-4B-2912 (GGUF estático) | 4.022.468.096 | no disponible | Apache 2.0 | GGUF estático | Repositorio separado de mradermacher |
| Alternativas de ~4B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre benchmarks ni datos comparativos con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; el uso en castellano u otros idiomas no está garantizado.
- Arquitectura y contexto desconocidos: la falta de documentación sobre la arquitectura, la ventana de contexto y el entrenamiento dificulta evaluar idoneidad para tareas de razonamiento o código.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para el modelo base.
- Cuantizaciones de baja precisión: las variantes IQ1_S, IQ1_M y Q2_K_S tienen calidad degradada según el propio autor (comentarios como "for the desperate" o "very low quality"); para producción se recomienda Q4_K_M o superior.
- Sesgos: no se documentan evaluaciones de sesgo o seguridad del modelo base.
- Dependencia del modelo base: las capacidades finales de esta cuantización dependen enteramente de metanthropic/Arvi-Instruct-4B-2912, cuya documentación no está detallada aquí.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la documentación del modelo base para condiciones adicionales.

## Enlaces

- Hugging Face (cuantización i1-GGUF): https://huggingface.co/mradermacher/Arvi-Instruct-4B-2912-i1-GGUF
- Cuantizaciones estáticas GGUF: https://huggingface.co/mradermacher/Arvi-Instruct-4B-2912-GGUF
- Modelo base: https://huggingface.co/metanthropic/Arvi-Instruct-4B-2912
- Licencia del modelo base: https://huggingface.co/metanthropic/arvi-instruct-4b-2912/blob/main/LICENSE
- Página de descarga de mradermacher: https://hf.tst.eu/model#Arvi-Instruct-4B-2912-i1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
