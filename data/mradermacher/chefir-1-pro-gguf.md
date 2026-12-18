# mradermacher/chefir-1-pro-GGUF

## Resumen

chefir-1-pro-GGUF es la colección de cuantizaciones en formato GGUF publicada por mradermacher a partir del modelo base vnillix/chefir-1-pro, un modelo conversacional afinado mediante LoRA sobre una arquitectura de la familia Qwen (etiquetada como qwen3_5 en los metadatos). El repositorio ofrece versiones estáticas en múltiples niveles de compresión, desde Q2_K hasta f16, además de suplementos multimodales mmproj, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama.

El modelo está orientado a generación de texto conversacional y declara soporte para 33 idiomas, entre ellos inglés, ruso, chino, coreano, japonés, árabe, francés, alemán, español, portugués, hindi, bengalí y la práctica totalidad de las lenguas europeas. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos.

Su relevancia radica en que combina un modelo base de la familia Qwen con un ajuste LoRA sobre el dataset BredDialogs, y lo pone a disposición en cuantizaciones ligeras (1,1-2,2 GB en Q2 a Q8) que caben en GPU de consumo y en equipos con poca VRAM. El tamaño del repositorio completo es de 19,7 GB, pero cada fichero individual es manejable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (etiqueta qwen3_5), con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento del repositorio no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, además de mmproj Q8_0 y f16 |
| Idiomas soportados | 33 idiomas: en, ru, zh, ko, ja, ar, fr, de, es, bg, cs, da, el, et, fi, ga, hr, hu, is, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, uk, hi, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas), con suplementos mmproj para multimodal |

## Arquitectura y entrenamiento

El modelo base vnillix/chefir-1-pro se construye sobre una arquitectura de la familia Qwen (la etiqueta qwen3_5 sugiere una variante de Qwen 3.5), ajustada mediante LoRA sobre el dataset vnillix/BredDialogs, un corpus orientado a diálogo conversacional. El repositorio de cuantizaciones no documenta el número exacto de parámetros, la longitud de contexto nativa ni el volumen de tokens de entrenamiento; tampoco se especifica si hubo fases de RLHF o DPO.

La innovación práctica de esta publicación no está en el entrenamiento sino en la distribución: mradermacher genera cuantizaciones estáticas en todos los niveles habituales de GGUF, incluyendo variantes IQ (IQ4_XS) y suplementos multimodales mmproj en Q8_0 y f16. No hay cuantizaciones ponderadas con imatrix disponibles en el momento de la publicación, según indica la propia model card. La etiqueta lora en los metadatos confirma que el ajuste se realizó con Low-Rank Adaptation y se fusionó en los pesos finales.

## Capacidades

- Generación de texto conversacional multi-turno, con etiqueta conversational en los metadatos.
- Capacidad multimodal: la presencia de ficheros mmproj (Q8_0 y f16) indica soporte de entrada de imagen en el modelo base, aunque la model card no detalla la arquitectura de visión.
- Soporte multilingüe amplio: 33 idiomas declarados, incluyendo español, catalán no listado pero sí gaélico, islandés, búlgaro, hindi y bengalí.
- Compatibilidad con endpoints text-generation-inference (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional multilingüe en local: con cuantizaciones Q4_K_M de 1,4 GB, el modelo puede ejecutarse en portátiles con GPU integrada o en CPU y atender conversaciones en cualquiera de los 33 idiomas declarados, útil para prototipos de atención al cliente en mercados europeos.
- Chatbot de soporte en entornos sin conexión: al distribuirse en GGUF, puede desplegarse con llama.cpp u Ollama en equipos sin acceso a internet, adecuado para entornos industriales o sanitarios con requisitos de privacidad.
- Generación de texto en aplicaciones de escritorio: la versión Q8_0 (2,2 GB) ofrece la mejor calidad dentro de un presupuesto de memoria reducido, integrable en aplicaciones Electron o nativas mediante bindings de llama.cpp.
- Procesamiento de documentos con imagen: los suplementos mmproj permiten alimentar imágenes al modelo junto con texto, habilitando tareas de descripción o extracción de información en pipelines locales.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 niveles de cuantización, lo que permite medir el impacto de la compresión en perplejidad y calidad conversacional para calibrar despliegues en producción.
- Fine-tuning posterior sobre el modelo cuantizado: aunque el fine-tuning completo requiere los pesos f16, las variantes GGUF sirven para validar prompts y flujos antes de invertir en entrenamiento sobre el modelo original.
- Despliegue en servidores con TGI: la etiqueta endpoints_compatible indica que el modelo base puede servirse con Text Generation Inference si se dispone de los pesos originales en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,1 GB (Q2_K) y 4,0 GB (f16) solo para los pesos, más overhead de contexto (habitualmente 0,5-2 GB adicionales según longitud de secuencia).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para versiones f16 y contextos largos.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 (2,2 GB); f16 (4,0 GB) cabe en GTX 1660 Super, RTX 3050 o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y TGI si se usan los pesos originales del modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| chefir-1-pro-GGUF | No disponible | No disponible | Apache 2.0 | GGUF | 33 idiomas, multimodal vía mmproj, 12 cuantizaciones |
| Qwen 2.5 (7B) GGUF | 7,6B | 128K | Apache 2.0 | GGUF | Referencia de la familia Qwen, ampliamente cuantizado |
| Llama 3.2 3B GGUF | 3,2B | 128K | Llama 3.2 Community | GGUF | Multilingüe, sin multimodal en la variante 3B |
| Gemma 2 2B GGUF | 2,6B | 8K | Gemma Terms | GGUF | Contexto más corto, licencia más restrictiva |

La comparación con Qwen 2.5 es la más directa por familia arquitectónica, pero no se dispone de datos de parámetros ni de benchmarks del modelo chefir que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a modelos de referencia.
- El número de parámetros no está verificado; el tamaño del repositorio (19,7 GB) incluye todas las cuantizaciones y no permite inferir el tamaño del modelo base.
- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones específicas de idioma más allá de la lista de 33 lenguas.
- No hay cuantizaciones ponderadas con imatrix disponibles; las cuantizaciones estáticas de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de forma notable.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base vnillix/chefir-1-pro debe verificarse por separado para confirmar que no impone restricciones adicionales.
- El ajuste LoRA sobre un dataset conversacional (BredDialogs) puede sesgar el estilo de respuesta hacia el dominio del corpus de entrenamiento.
- La etiqueta qwen3_5 no corresponde a una versión oficial publicada por Alibaba; conviene verificar la arquitectura real antes de asumir compatibilidad con herramientas específicas de Qwen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/chefir-1-pro-GGUF
- Modelo base: https://huggingface.co/vnillix/chefir-1-pro
- Dataset de entrenamiento: https://huggingface.co/datasets/vnillix/BredDialogs
- Página de descargas del cuantizador: https://hf.tst.eu/model#chefir-1-pro-GGUF
- FAQ de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
