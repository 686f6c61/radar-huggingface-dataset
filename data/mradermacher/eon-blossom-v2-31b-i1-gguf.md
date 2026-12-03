# mradermacher/Eon-Blossom-V2-31B-i1-GGUF

## Resumen

Eon-Blossom-V2-31B-i1-GGUF es una colección de cuantizaciones GGUF del modelo Eon-Blossom-V2-31B, publicada por el usuario mradermacher. El modelo original lo desarrolla Cyclone-Labs y está orientado a roleplay y narración de historias (storytelling), según las etiquetas de la model card. Se trata de un merge generado con mergekit, no de un modelo entrenado desde cero, y cuenta con 30.697.345.596 parámetros totales (aproximadamente 30,7 mil millones).

El repositorio que nos ocupa no contiene los pesos originales en precisión completa, sino un conjunto de 24 cuantizaciones GGUF (tanto estáticas como "i1" con imatrix) que abarcan desde 7,3 GB en IQ1_S hasta 25,3 GB en Q6_K. Esto lo convierte en una opción práctica para desplegar el modelo en hardware de consumo mediante llama.cpp u Ollama, algo imposible con los pesos en fp16.

La relevancia de esta ficha radica en que permite evaluar rápidamente si el modelo encaja en un caso de uso de generación creativa conversacional en inglés, con licencia Apache 2.0 y compatibilidad con endpoints. No obstante, la información pública disponible sobre el modelo base es muy limitada: no se detallan la arquitectura interna, los datos de entrenamiento ni los benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base descrito como merge con mergekit; sin detalle de arquitectura interna) |
| Parámetros totales | 30.697.345.596 (~30,7 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (además de fichero imatrix) |
| Idiomas soportados | inglés (según la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix; también existe repositorio de cuantizaciones estáticas) |

## Arquitectura y entrenamiento

El modelo base Cyclone-Labs/Eon-Blossom-V2-31B se describe en las etiquetas como un merge realizado con mergekit, lo que implica que se construyó combinando los pesos de otros modelos mediante alguna técnica de fusión (no especificada). No se dispone de información sobre la arquitectura subyacente (transformer denso, MoE, híbrido, etc.), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La model card del repositorio de cuantizaciones no aporta detalles técnicos adicionales sobre el entrenamiento. El proceso de cuantización sí está documentado: se generaron cuantizaciones "i1" con un fichero imatrix (importance matrix) de 0,1 GB, lo que típicamente mejora la calidad de las cuantizaciones de baja precisión respecto a las estáticas equivalentes. La model card menciona además que se trata de un modelo de visión, con ficheros mmproj (si existen) alojados en el repositorio estático, aunque no se confirma que este repositorio i1 incluya proyección multimodal.

## Capacidades

- Generación de texto conversacional orientada a roleplay y storytelling, según las etiquetas del modelo.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en plataformas de inferencia.
- Idiomas: inglés (único idioma declarado).
- Visión: la model card indica que es un modelo de visión y remite a los ficheros mmproj del repositorio estático; no se confirma la disponibilidad de mmproj en este repositorio i1.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking", audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Roleplay conversacional: el modelo está etiquetado explícitamente para roleplay, por lo que puede emplearse en aplicaciones de personajes virtuales o chatbots de entretenimiento con personalidad consistente a lo largo de conversaciones multi-turno.
- Narración interactiva de historias: gracias a su orientación a storytelling, encaja en herramientas de escritura asistida o ficción interactiva donde el usuario dirige la trama y el modelo continúa el relato.
- Prototipado local en hardware de consumo: las cuantizaciones de 7-12 GB (IQ1-IQ2) permiten ejecutar el modelo en GPU con 8-12 GB de VRAM mediante llama.cpp, útil para pruebas de concepto sin infraestructura dedicada.
- Despliegue en servidores con una sola GPU: las cuantizaciones Q4_K_M (18,8 GB) o Q5_K_M (21,9 GB) caben en GPUs de 24 GB como la RTX 4090, lo que permite servir el modelo en producción con una latencia razonable.
- Generación creativa en pipelines de contenido: para equipos que produzcan ficción, guiones o contenido narrativo en inglés, el modelo puede integrarse en flujos de generación por lotes mediante la API compatible con OpenAI que ofrecen servidores como llama.cpp o vLLM.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantización, lo que lo hace útil para experimentar con el compromiso calidad/tamaño en tareas creativas y determinar la cuantización mínima aceptable para un caso concreto.
- Experimentación con modelos merge: investigadores interesados en el efecto de las fusiones de modelos pueden usar este modelo como caso de estudio, comparando su comportamiento con los modelos de origen (no identificados en la información disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización, más overhead de contexto y KV cache):
  - IQ1_S: ~7,3 GB; IQ1_M: ~7,8 GB; IQ2_XXS: ~8,8 GB; IQ2_XS: ~9,6 GB; IQ2_S: ~10,3 GB; IQ2_M: ~11,0 GB.
  - Q2_K: ~12,0 GB; IQ3_XXS: ~12,2 GB; IQ3_XS: ~13,2 GB; IQ3_S: ~13,9 GB; IQ3_M: ~14,5 GB.
  - Q3_K_M: ~15,4 GB; Q3_K_L: ~16,7 GB; IQ4_XS: ~16,8 GB; Q4_K_S: ~17,9 GB; Q4_K_M: ~18,8 GB; Q4_1: ~19,6 GB.
  - Q5_K_S: ~21,4 GB; Q5_K_M: ~21,9 GB; Q6_K: ~25,3 GB.
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 4090 (24 GB) o A100/H100; para cuantizaciones IQ1-IQ2, GPUs de 8-12 GB como RTX 3060/4060 Ti (12 GB) o RTX 3080 (10 GB).
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones IQ1-IQ3 caben en GPUs de 8-16 GB; Q4_K_M y Q5_K_M caben en una RTX 4090 de 24 GB; Q6_K requiere 24 GB o más y deja poco margen para contexto.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre los modelos de origen del merge ni de benchmarks que permitan una comparación cuantitativa fiable. Se indica "no disponible" para los campos de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Eon-Blossom-V2-31B (i1-GGUF) | ~30,7 B | no disponible | Apache 2.0 | GGUF | Roleplay/storytelling, merge con mergekit |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas concretas en la información proporcionada |

## Limitaciones y advertencias

- La información pública sobre el modelo base es muy escasa: no se conocen arquitectura, datos de entrenamiento, contexto máximo ni benchmarks, lo que dificulta una evaluación rigurosa antes de usarlo en producción.
- El modelo está declarado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Al ser un merge orientado a roleplay, puede presentar sesgos de estilo narrativo y una tendencia a la fabulación coherente con ese propósito; el riesgo de alucinación en tareas factuales es elevado y no está medido.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan la calidad de forma notable; la propia model card advierte de que IQ1_S es "para los desesperados" y Q2_K_S es de "muy baja calidad".
- La licencia Apache 2.0 permite uso comercial, pero al ser un merge cuyas fuentes no se detallan, conviene verificar las licencias de los modelos de origen antes de un despliegue comercial.
- La model card indica que es un modelo de visión, pero los ficheros mmproj no están en este repositorio; quien necesite multimodalidad debe acudir al repositorio estático.
- No hay garantías de soporte ni mantenimiento por parte del autor de las cuantizaciones ni del autor del modelo base.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Eon-Blossom-V2-31B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Eon-Blossom-V2-31B-GGUF
- Modelo base: https://huggingface.co/Cyclone-Labs/Eon-Blossom-V2-31B
- Página de descargas del autor: https://hf.tst.eu/model#Eon-Blossom-V2-31B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
