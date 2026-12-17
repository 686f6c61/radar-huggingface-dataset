# mradermacher/YamshadowInex12_Experiment28Meliodas-GGUF

## Resumen

YamshadowInex12_Experiment28Meliodas-GGUF es la version cuantizada en formato GGUF de un modelo de lenguaje de tipo merge, publicado por el usuario mradermacher a partir del modelo base MaziyarPanahi/YamshadowInex12_Experiment28Meliodas. Se trata de un modelo de aproximadamente 7.241 millones de parametros (7,24 B) orientado a generacion de texto en ingles, con arquitectura transformer de la familia de modelos de ~7B y licencia Apache 2.0.

El modelo original es el resultado de una fusion (merge) de modelos, una practica habitual en la comunidad open source para combinar capacidades de distintos checkpoints sin necesidad de reentrenar desde cero. La aportacion de mradermacher consiste en ofrecer versiones cuantizadas estaticas en GGUF (desde Q2_K hasta f16) para facilitar su despliegue en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF.

Su relevancia radica en que permite ejecutar un modelo de 7B en GPU de consumo (incluso en tarjetas con 8-12 GB de VRAM usando cuantizaciones Q4 o Q5) con una licencia permisiva Apache 2.0. No obstante, la informacion disponible sobre el modelo es muy limitada: no hay datos publicados sobre contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia de ~7B; detalles especificos no disponibles) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en Safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un merge (fusion de pesos) de otros modelos, etiquetado con el tag `merge`. No se especifican los modelos origen de la fusion, la arquitectura exacta (numero de capas, dimensiones, mecanismo de atencion) ni el proceso de entrenamiento. El numero de parametros (7,24 B) es consistente con la familia de modelos transformer de ~7B ampliamente utilizada en la comunidad (como la familia Llama/Mistral), pero no hay confirmacion explicita en la informacion proporcionada.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La contribucion de mradermacher se limita a la cuantizacion estatica del modelo base a formato GGUF, con versiones desde Q2_K (2,8 GB) hasta f16 (14,6 GB). No hay cuantizaciones ponderadas/imatrix disponibles segun la model card.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado exclusivamente para el idioma ingles (`language: en`).
- Razonamiento y generacion de codigo: no hay documentacion especifica, pero es esperable en un modelo de ~7B de la familia transformer; no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con text-generation-inference: si, segun los tags del repositorio.

## Casos de uso

- Prototipado y experimentacion local: el modelo puede ejecutarse en equipos de consumo gracias a las cuantizaciones GGUF (Q4_K_M de 4,5 GB), lo que permite probar rapidamente un modelo de 7B en portatiles o estaciones con GPU modesta.
- Generacion de texto en ingles en entornos con recursos limitados: adecuado para tareas de redaccion, resumen o generacion creativa en ingles donde no se requiera un modelo de gran escala.
- Despliegue en llama.cpp u Ollama: las cuantizaciones estaticas permiten integrar el modelo en pipelines locales sin necesidad de infraestructura cloud.
- Evaluacion comparativa de merges comunitarios: util para investigadores que quieran comparar el comportamiento de este merge frente a otros modelos de ~7B con la misma licencia.
- Integracion en aplicaciones de chat o asistencia en ingles: con la cuantizacion Q5_K_M o Q6_K se obtiene buena calidad manteniendo un tamano manejable (5,2-6,0 GB).
- Base para fine-tuning o experimentacion adicional: al estar bajo licencia Apache 2.0, puede servir como punto de partida para ajustes especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K (2,8 GB): ~3-4 GB de VRAM.
  - Q4_K_M (4,5 GB): ~5-6 GB de VRAM.
  - Q5_K_M (5,2 GB): ~6-7 GB de VRAM.
  - Q6_K (6,0 GB): ~7-8 GB de VRAM.
  - Q8_0 (7,8 GB): ~9-10 GB de VRAM.
  - f16 (14,6 GB): ~15-16 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 (para f16 o cargas concurrentes).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_M o Q5_K_M; en tarjetas de 6 GB con Q3_K_L o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun tags), y cualquier motor compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YamshadowInex12_Experiment28Meliodas-GGUF | 7,24 B | no disponible | Apache 2.0 | GGUF | Merge comunitario, solo ingles |
| Mistral-7B-Instruct (referencia) | 7,24 B | 32K (segun version) | Apache 2.0 | Safetensors/GGUF | Modelo ampliamente documentado |
| Llama-3.1-8B (referencia) | 8 B | 128K | Llama 3.1 Community | Safetensors/GGUF | Mayor contexto y benchmarks publicados |

Nota: la comparativa con Mistral-7B y Llama-3.1-8B se ofrece como referencia de categoria (modelos de ~7-8B), pero no hay datos de rendimiento de este merge para comparar directamente. Los datos de los modelos de referencia no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un merge comunitario sin documentacion, no se han evaluado sesgos.
- Riesgo de alucinacion: no cuantificado; los modelos de ~7B sin alineacion documentada presentan riesgo de alucinacion en tareas factuales.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los modelos fusionados originales.
- Caveats para produccion: ausencia de benchmarks, de documentacion de entrenamiento y de datos de contexto hacen que el modelo no sea recomendable para produccion sin una evaluacion previa propia. No hay cuantizaciones imatrix/ponderadas disponibles, lo que puede afectar la calidad en cuantizaciones bajas (Q2_K, Q3_K).
- El modelo tiene muy pocas descargas (147) y 0 likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/YamshadowInex12_Experiment28Meliodas-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/YamshadowInex12_Experiment28Meliodas
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#YamshadowInex12_Experiment28Meliodas-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
