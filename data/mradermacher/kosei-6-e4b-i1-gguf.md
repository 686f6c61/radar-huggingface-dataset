# mradermacher/Kosei-6-E4B-i1-GGUF

## Resumen

Kosei-6-E4B-i1-GGUF es la colección de cuantizaciones GGUF con calibración imatrix del modelo Kosei-6-E4B, publicada por mradermacher (nethype GmbH) a partir de los pesos originales de K-Ai-Official. Kosei-6-E4B es un modelo de lenguaje multimodal (texto e imagen) etiquetado en su model card como perteneciente a la familia "gemma4", afinado mediante QLoRA sobre el dataset Kosei-6-SFT y entrenado para conversación multilingüe (indonesio, inglés y japonés) y uso de herramientas. El repo ofrece variantes desde i1-Q2_K (4,5 GB) hasta cuantizaciones de mayor precisión, además del fichero imatrix para generar cuantizaciones propias.

La relevancia práctica de esta publicación es que permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama, sin necesidad de GPUs de centro de datos. El modelo base se distribuye bajo licencia Apache 2.0, y la cuantización conserva esa licencia. El tamaño total del repositorio (61,2 GB) refleja el conjunto completo de variantes GGUF, no un único fichero de pesos.

No se dispone de información pública en la ficha sobre la longitud de contexto, el número de parámetros activos ni el esquema de mezcla de expertos del modelo base, por lo que esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), etiquetado "gemma4" en la model card; detalles internos no disponibles |
| Parámetros totales | no disponible (el recuento de parámetros de la ficha de Hugging Face no está verificado) |
| Parámetros activos | no disponible (no se confirma arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con imatrix (i1): Q2_K, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XS, IQ3_XXS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_XS, small-IQ4_NL, Q4_0, Q4_1, IQ2_M, IQ2_XS, IQ2_XXS, IQ2_S, IQ1_M, IQ1_S |
| Idiomas soportados | indonesio (id), inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); los pesos originales del modelo base están en safetensors en el repo de K-Ai-Official |

## Arquitectura y entrenamiento

La model card del cuantizador describe Kosei-6-E4B como un modelo de la familia "gemma4" afinado con QLoRA (adaptación de bajo rango cuantizada) sobre el dataset Kosei-6-SFT de K-Ai-Official, con soporte multimodal (visión) y entrenamiento orientado a conversación, tool use y multilingüismo en indonesio, inglés y japonés. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO.

Las cuantizaciones publicadas en este repositorio son cuantizaciones ponderadas con imatrix (método i1), generadas por mradermacher sobre el modelo base convertido a formato HF/GGUF. La cuantización imatrix utiliza estadísticas de activación (importance matrix) para asignar precisiones no uniformes a los tensores, lo que mejora la calidad respecto a cuantizaciones estándar del mismo tamaño; el fichero imatrix se incluye en el repo para que otros puedan reproducir cuantizaciones propias. Los ficheros mmproj necesarios para la visión están en el repositorio estático hermano (Kosei-6-E4B-GGUF), no en este.

## Capacidades

- Generación de texto conversacional multilingüe en indonesio, inglés y japonés.
- Soporte multimodal de visión (el cuantizador indica explícitamente que es un modelo de visión; requiere ficheros mmproj del repo estático).
- Uso de herramientas (tool use), según las etiquetas del modelo y su dataset de SFT.
- Capacidad de conversación multi-turno (etiqueta "conversational").
- No se ha confirmado en la información disponible soporte de agentes multi-paso, modo de razonamiento extendido, audio u otras modalidades.

## Casos de uso

- Asistente conversacional en indonesio o japonés con despliegue local: el modelo cubre los tres idiomas soportados y, con la cuantización Q4_K_M o Q4_K_S (5-6 GB), puede ejecutarse en una GPU de consumo para atender chats de usuarios locales sin enviar datos a la nube.
- Atención al cliente con flujos de herramienta: gracias a su entrenamiento en tool use, se puede conectar a APIs de pedidos o consultas de catálogo mediante function calling y gestionar turnos conversacionales con estado.
- Análisis de documentos con imagen en local: el componente de visión permite describir capturas, facturas o formularios en entornos on-premise donde no se permite enviar imágenes a servicios externos, usando los ficheros mmproj del repo estático.
- Enrutamiento y clasificación multilingüe de tickets: el modelo puede etiquetar entradas en id/en/ja, clasificar intención y extraer campos antes de pasarlos a un sistema de gestión.
- Prototipado de asistentes con pocos recursos: el fichero imatrix permite generar cuantizaciones ajustadas (por ejemplo IQ3_XXS o Q3_K_S en torno a 3-4 GB) para portátiles con GPU de 4-6 GB.
- Integración en herramientas de desarrollo con llama.cpp u Ollama: las variantes GGUF permiten servir el modelo mediante una API compatible con OpenAI y validar cargas concurrentes antes de escalar a una infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaños de fichero observados: i1-Q2_K (4,5 GB), i1-IQ3_M (4,8 GB) e i1-Q4_K_S (5,3 GB); el resto de variantes no tiene tamaño publicado en la información disponible. El conjunto del repo suma 61,2 GB.
- VRAM estimada: para una cuantización de 4,5-5,3 GB, aproximadamente 6-8 GB de VRAM con overhead de contexto; las variantes de mayor precisión y los ficheros mmproj de visión consumirán más.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para las variantes Q4_K_S/Q4_K_M; RTX 4070/4080/4090 o GPUs de centro de datos (L40S, A100, H100) para variantes de mayor precisión o contextos largos.
- Cabe en GPU de consumo: sí, al menos con las variantes Q2_K, IQ3_M y Q4_K_S; no se han confirmado requisitos exactos del modelo base.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio u otros front-ends GGUF; el repo incluye el fichero imatrix para crear cuantizaciones propias.
- Throughput y latencia: no disponible (no publicados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kosei-6-E4B (este repo, i1-GGUF) | no disponible | no disponible | id, en, ja | Apache 2.0 | GGUF con imatrix | Multimodal y tool use |
| Kosei-6-E4B-GGUF (estático, mradermacher) | no disponible | no disponible | id, en, ja | Apache 2.0 | GGUF estándar + mmproj | Mismo modelo sin imatrix; contiene ficheros de visión |
| K-Ai-Official/Kosei-6-E4B (modelo base) | no disponible | no disponible | id, en, ja | Apache 2.0 | safetensors | Pesos originales |
| K-Ai-Official/Kosei-6-SFT (dataset) | — | — | — | no disponible | — | Dataset de afinado QLoRA |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (multimodales pequeños multilingües con foco en id/en/ja).

## Limitaciones y advertencias

- La información del modelo base es escasa: no se conoce el tamaño real ni la ventana de contexto, por lo que no se deben asumir capacidades de contexto largo.
- Las cuantizaciones de baja precisión (Q2_K, IQ1, IQ2) degradan notablemente la calidad; la propia model card recomienda IQ3_XXS sobre Q2_K y Q4_K_S como punto óptimo tamaño/velocidad/calidad.
- Las cuantizaciones de la familia i1 dependen del imatrix incluido; reutilizarlo con otros modelos no es válido.
- Riesgo de alucinación habitual en modelos afinados con SFT sin datos publicados de RLHF/DPO; no hay métricas que lo acoten.
- Cobertura lingüística limitada a id, en y ja: el rendimiento en castellano no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del dataset de entrenamiento (Kosei-6-SFT) por si imponen condiciones adicionales.
- Para usar la visión es necesario descargar los ficheros mmproj del repositorio estático hermano, no presentes en este.
- El repositorio tiene 0 descargas y fue creado el 25 de diciembre de 2026, por lo que la validación comunitaria de estas cuantizaciones es muy reciente o inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Kosei-6-E4B-i1-GGUF
- Repositorio estático de cuantizaciones: https://huggingface.co/mradermacher/Kosei-6-E4B-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/Kosei-6-E4B
- Dataset de SFT: https://huggingface.co/datasets/K-Ai-Official/Kosei-6-SFT
- Página de resumen y descargas del cuantizador: https://hf.tst.eu/model#Kosei-6-E4B-i1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
