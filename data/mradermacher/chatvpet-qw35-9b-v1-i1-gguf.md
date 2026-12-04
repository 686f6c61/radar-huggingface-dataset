# mradermacher/ChatVPet-qw35-9B-v1-i1-GGUF

## Resumen

ChatVPet-qw35-9B-v1-i1-GGUF es la versión cuantizada en formato GGUF del modelo ChatVPet-qw35-9B-v1, un modelo de lenguaje conversacional de aproximadamente 9.197 millones de parámetros (9,2 B) desarrollado originalmente por LorisYounger y cuantizado por mradermacher. El modelo está construido sobre la familia Qwen 3.5 (según la etiqueta `qwen3_5`) y está especializado en diálogo conversacional orientado a personajes virtuales (vpet), lo que sugiere un ajuste fino para interacción con entidades virtuales o mascotas digitales.

La relevancia de esta ficha radica en que ofrece cuantizaciones imatrix (i1) de alta calidad del modelo original, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF. El repositorio incluye un amplio abanico de cuantizaciones desde Q2_K hasta Q6_K, con tamaños que van de 4,1 GB a 7,7 GB, lo que facilita el despliegue en GPUs con VRAM limitada.

El modelo está publicado bajo licencia Apache 2.0, lo que permite uso comercial, y está etiquetado como modelo de visión (con archivos mmproj disponibles en el repositorio estático). Su idioma principal es el chino (zh), lo que limita su utilidad para otros idiomas sin un ajuste adicional. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, según etiqueta `qwen3_5`); detalles específicos no disponibles |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); cuantizaciones estáticas en repositorio separado |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 81,9 GB (incluye todas las cuantizaciones) |
| Cuantizacion mas pequena | i1-Q2_K: 4,1 GB |
| Cuantizacion mas grande | i1-Q6_K: 7,7 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5`, que indica que deriva de la familia Qwen 3.5. Se trata, por tanto, de un transformer de aproximadamente 9,2 B de parámetros. No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones técnicas. El modelo está etiquetado como `conversational` y `vpet`, lo que sugiere un ajuste fino orientado a diálogo con personajes virtuales, probablemente mediante instrucciones o preferencias, aunque no se confirma el uso de RLHF o DPO.

En cuanto al entrenamiento, no se dispone de datos sobre el número de tokens, la composición del dataset ni las técnicas de alineación empleadas. La model card original del modelo base (LorisYounger/ChatVPet-qw35-9B-v1) no está incluida en la información proporcionada, por lo que estos detalles se marcan como no disponibles. La cuantización imatrix (i1) realizada por mradermacher utiliza un archivo imatrix para mejorar la calidad de las cuantizaciones de baja precisión, lo que es una innovación destacable en el proceso de compresión, no en el entrenamiento.

## Capacidades

- Generación de texto conversacional en chino, orientada a diálogo multi-turno con personajes virtuales (vpet).
- Capacidades de visión: el modelo está etiquetado como modelo de visión, con archivos mmproj (proyector multimodal) disponibles en el repositorio estático. Esto permite procesar imágenes junto con texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al chino (zh) según la etiqueta de idioma; no se indica soporte para otros idiomas.
- Capacidades especiales: no se mencionan modos de pensamiento (thinking mode), audio ni otras capacidades adicionales.

## Casos de uso

- **Asistentes virtuales de personajes (vpet)**: el modelo está específicamente ajustado para interpretar personajes virtuales en conversaciones multi-turno. Se usaría en aplicaciones de mascotas digitales o compañeros virtuales donde el modelo mantiene una personalidad coherente a lo largo de la interacción, gracias a su ajuste conversacional.
- **Atención al cliente en chino**: dado su enfoque conversacional y su soporte de chino, puede desplegarse en sistemas de atención al cliente para gestionar consultas multi-turno. Su tamaño de 9,2 B permite ejecutarlo en servidores con una sola GPU tras cuantización a Q4_K_M (5,9 GB).
- **Generación de diálogos para videojuegos**: los desarrolladores de videojuegos con personajes no jugadores (NPC) pueden integrar el modelo cuantizado en Q4_K_S (5,6 GB) para generar respuestas dinámicas en chino, ejecutándolo localmente en estaciones de trabajo con GPUs de consumo.
- **Procesamiento de documentos con imágenes**: al ser un modelo de visión (con mmproj), puede emplearse para tareas de comprensión de imágenes combinadas con texto, como describir capturas de pantalla o extraer información de documentos escaneados, siempre que el contenido esté en chino.
- **Prototipado rápido en local**: gracias a las cuantizaciones GGUF y su compatibilidad con llama.cpp y Ollama, investigadores pueden probar el modelo en un portátil con GPU de 8 GB VRAM usando i1-Q4_K_S o i1-IQ4_XS, sin necesidad de infraestructura en la nube.
- **Investigación en interacción humano-personaje virtual**: el modelo sirve como base para estudiar cómo los modelos de lenguaje mantienen la coherencia de personaje en conversaciones largas, especialmente en el dominio del chino, y para experimentar con ajustes finos adicionales sobre la versión cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende de la cuantización. Para i1-Q4_K_M (5,9 GB) se recomiendan al menos 8 GB de VRAM; para i1-Q6_K (7,7 GB) se necesitan unos 10 GB. Las cuantizaciones más pequeñas como i1-Q2_K (4,1 GB) pueden ejecutarse con 6 GB de VRAM.
- **GPU recomendadas**: para cuantizaciones Q4_K_M o superiores, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB son adecuadas. Para despliegues en servidor, una A100 de 40 GB o H100 permiten ejecutar la cuantización más grande con holgura y mayor throughput.
- **¿Cabe en GPU de consumo?**: sí. Las cuantizaciones i1-Q4_K_S (5,6 GB) e i1-IQ4_XS (5,5 GB) caben en GPUs de 8 GB como la RTX 3070 o RTX 4060. La i1-Q6_K (7,7 GB) requiere una GPU de 10-12 GB como la RTX 3080 de 10 GB o RTX 3060 de 12 GB.
- **Opciones de despliegue**: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, se puede usar transformers con cuantización en 8 o 4 bits. No se menciona soporte para vLLM o TGI en la información disponible.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (conversacional especializado en vpet y en chino) dentro de la información proporcionada. Se puede comparar a nivel de tamaño con otros modelos de ~9 B, pero no se tienen datos de rendimiento para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ChatVPet-qw35-9B-v1-i1-GGUF | 9,2 B | no disponible | Apache 2.0 | GGUF | Especializado en chino y vpet, con visión |
| Alternativas de ~9 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

## Limitaciones y advertencias

- **Idioma**: el modelo está entrenado principalmente para chino (zh). Su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente sin un ajuste adicional.
- **Sesgos conocidos**: no se dispone de información sobre sesgos específicos, pero al ser un modelo conversacional entrenado con datos de internet, es probable que herede sesgos presentes en los datos de entrenamiento.
- **Riesgo de alucinación**: como todo modelo de lenguaje, puede generar información falsa o inventada, especialmente en dominios especializados. No se han publicado evaluaciones de fidelidad.
- **Limitaciones de contexto**: no se ha especificado la longitud de contexto, lo que impide evaluar su idoneidad para tareas que requieran ventanas largas.
- **Restricciones de licencia**: la licencia Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de copyright y la licencia. No obstante, el modelo base podría tener restricciones adicionales no reflejadas en la información disponible.
- **Caveats para producción**: la falta de benchmarks y de documentación sobre el entrenamiento dificulta la evaluación de su calidad en producción. Se recomienda realizar pruebas exhaustivas antes de desplegarlo en entornos críticos. Además, al ser una cuantización, puede haber una ligera pérdida de calidad respecto al modelo original en safetensors.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/ChatVPet-qw35-9B-v1-i1-GGUF
- Modelo base: https://huggingface.co/LorisYounger/ChatVPet-qw35-9B-v1
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/ChatVPet-qw35-9B-v1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#ChatVPet-qw35-9B-v1-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
