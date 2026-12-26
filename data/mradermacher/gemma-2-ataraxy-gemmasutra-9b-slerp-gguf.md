# mradermacher/Gemma-2-Ataraxy-Gemmasutra-9B-slerp-GGUF

## Resumen

Gemma-2-Ataraxy-Gemmasutra-9B-slerp-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo fusionado recoilme/Gemma-2-Ataraxy-Gemmasutra-9B-slerp, un merge de tipo SLERP (interpolacion esferica lineal) construido sobre la familia Gemma 2 de 9B parametros de Google. El paquete ofrece 12 variantes de cuantizacion que abarcan desde Q2_K (3,9 GB) hasta f16 (18,6 GB), pensadas para ejecucion local con llama.cpp y sus derivados.

El modelo resuelve el problema de desplegar un modelo conversacional de 9B en hardware de consumo sin necesidad de GPUs de datacenter: las cuantizaciones de 4 y 5 bits reducen el peso a entre 5,3 y 6,7 GB, lo que permite inferencia en tarjetas con 8 GB de VRAM o incluso en CPU con memoria RAM suficiente. Es relevante ahora porque los merges comunitarios de Gemma 2 proliferan como alternativa a los modelos oficiales, y disponer de cuantizaciones GGUF bien etiquetadas facilita su evaluacion rapida en entornos de desarrollo.

El modelo base declara 9.241.705.984 parametros (9,24B) y esta orientado a conversacion en ingles, con licencia Apache 2.0. No se dispone de informacion sobre longitud de contexto, datos de entrenamiento ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Gemma 2; merge SLERP de modelos Gemma 2 9B) |
| Parametros totales | 9.241.705.984 (9,24B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors segun libreria transformers |

## Arquitectura y entrenamiento

El modelo es un merge de tipo SLERP (spherical linear interpolation) entre modelos derivados de Gemma 2 9B, publicado por el usuario recoilme bajo el nombre Gemma-2-Ataraxy-Gemmasutra-9B-slerp. La interpolacion SLERP combina los tensores de pesos de dos o mas modelos padre siguiendo una trayectoria esferica, lo que suele preservar mejor las capacidades de ambos extremos que una media lineal simple. Al tratarse de un merge, no hay entrenamiento adicional con datos nuevos: las capacidades provienen integramente de los modelos originales que lo componen.

La arquitectura subyacente es la de Gemma 2, un transformer denso con atencion por ventanas deslizantes y alternancia de capas locales y globales, aunque la model card proporcionada no detalla configuracion de capas, dimensiones ni mecanismos de atencion especificos. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo fases de RLHF o DPO. La unica informacion tecnica adicional es que las cuantizaciones son estaticas (convert_type: hf, quantize_version 2) y que existe una version alternativa con cuantizaciones ponderadas por imatrix en el repositorio mradermacher/Gemma-2-Ataraxy-Gemmasutra-9B-slerp-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (el pipeline declarado en los tags es conversational).
- Conversaciones multi-turno, segun la naturaleza del modelo base y los tags de la ficha.
- Razonamiento y generacion de codigo: capacidades esperables de Gemma 2 9B, aunque no verificadas en la documentacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la documentacion.

## Casos de uso

- Prototipado conversacional local: cargar la cuantizacion Q4_K_M (5,9 GB) con llama.cpp para validar respuestas de un chatbot en ingles antes de invertir en infraestructura GPU. La cuantizacion Q4_K_M esta marcada como "fast, recommended" por el autor.
- Evaluacion comparativa de merges: usar estas cuantizaciones para medir el impacto de la interpolacion SLERP frente a los modelos Gemma 2 originales en tareas de generacion de texto, con un coste de almacenamiento de solo 6,7 GB (Q5_K_M).
- Asistente de documentacion tecnica en ingles: desplegar en una estacion de trabajo con 8 GB de VRAM usando Q5_K_S (6,6 GB) para tareas de redaccion y resumen de fichas.
- Generacion de codigo en entornos sin conexion: ejecutar Q8_0 (9,9 GB) en GPUs con 12-16 GB para completar fragmentos de codigo en un IDE local sin enviar prompts a servicios externos.
- Experimentacion en CPU: la variante Q2_K (3,9 GB) permite probar el modelo en portatiles sin GPU dedicada, a costa de una calidad reducida.
- Fine-tuning de bajo coste en borde: emplear Q3_K_S (4,4 GB) como modelo de referencia en dispositivos con memoria limitada para tareas de clasificacion o respuestas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia al respecto es una grafica comparativa de perplejidad entre tipos de cuantizacion enlazada en la model card (https://www.nethype.de/huggingface_embed/quantpplgraph.png), pero no contiene valores numericos en la documentacion.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~4 GB con Q2_K hasta ~19 GB con f16, pasando por ~6 GB con Q4_K_M y ~10 GB con Q8_0.
- GPU recomendadas: una RTX 4090 (24 GB) ejecuta f16 y Q8_0 sin problemas; una RTX 3060/3070 (8-12 GB) es suficiente para Q4_K_M y Q5_K_S; tarjetas con 16 GB como la RTX 4060 Ti 16 GB permiten Q6_K y Q8_0 con margen.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones de 2 a 6 bits caben en tarjetas de 8 GB o menos.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y cualquier runtime compatible con GGUF; la ficha tambien indica endpoints_compatible.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del tamaño de cuantizacion elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-2-Ataraxy-Gemmasutra-9B-slerp-GGUF | 9,24B | No disponible | Apache 2.0 | GGUF | Merge SLERP comunitario |
| Gemma-2-Ataraxy-Gemmasutra-9B-slerp-i1-GGUF | 9,24B | No disponible | Apache 2.0 | GGUF | Mismo modelo base, cuantizaciones imatrix/ponderadas |
| Gemma 2 9B original (Google) | ~9,2B | 8K (segun documentacion oficial de Gemma 2; no verificado en esta ficha) | Gemma Terms of Use | Safetensors, GGUF | Modelo oficial; licencia distinta |
| Otros merges Gemma 2 9B (p. ej. variantes de la comunidad) | ~9,2B | No disponible | Variable | GGUF | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un merge de modelos Gemma 2, hereda los sesgos de los modelos originales, no evaluados en esta documentacion.
- Riesgo de alucinacion: no evaluado; los merges SLERP pueden degradar la coherencia respecto a los modelos padre si la interpolacion no es equilibrada.
- Limitacion de idioma: el modelo declara exclusivamente ingles (language: en); no se garantiza buen rendimiento en castellano u otros idiomas.
- Restricciones de licencia: la ficha declara Apache 2.0, pero el modelo base es un derivado de Gemma 2; conviene revisar la compatibilidad de las condiciones de uso de Gemma con un uso comercial, ya que la model card no detalla como se resolvio esta cuestion en el merge.
- Caveat para produccion: al tratarse de un merge comunitario sin benchmarks publicados, no hay garantias de rendimiento medibles frente al modelo oficial; se recomienda evaluar las cuantizaciones Q2_K y Q3_K con cautela por su calidad reducida, señalada por el propio autor en la columna "Notes".
- Los archivos GGUF de gran tamano (f16, 18,6 GB) pueden requerir concatenacion de partes si el autor los dividio, segun las instrucciones habituales referenciadas en la model card.

## Enlaces

- Hugging Face (cuantizaciones estaticas): https://huggingface.co/mradermacher/Gemma-2-Ataraxy-Gemmasutra-9B-slerp-GGUF
- Modelo base: https://huggingface.co/recoilme/Gemma-2-Ataraxy-Gemmasutra-9B-slerp
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Gemma-2-Ataraxy-Gemmasutra-9B-slerp-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Gemma-2-Ataraxy-Gemmasutra-9B-slerp-GGUF
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Nethype GmbH (empresa del autor): https://www.nethype.de/
