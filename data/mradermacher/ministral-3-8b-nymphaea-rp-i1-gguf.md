# mradermacher/Ministral-3-8B-Nymphaea-RP-i1-GGUF

## Resumen

Ministral-3-8B-Nymphaea-RP-i1-GGUF es un conjunto de cuantizaciones GGUF, generadas por mradermacher con método imatrix (i1), del modelo Ministral-3-8B-Nymphaea-RP, publicado por el usuario 0xA50C1A1. El modelo de origen es un ajuste fino orientado a roleplay, escritura creativa y conversación sin filtros de contenido ("uncensored") sobre una base Ministral de 8B parámetros, lo que sitúa el modelo en el rango de ~8.490 millones de parámetros según los metadatos del Hub.

Su relevancia práctica reside en la distribución: mradermacher ofrece 26 cuantizaciones distintas (desde IQ1_S de 2,2 GB hasta Q6_K de 7,1 GB) más el fichero imatrix, lo que permite ejecutar un modelo de 8B en portátiles con 8 GB de RAM o VRAM hasta estaciones de trabajo con GPU dedicada, usando llama.cpp, Ollama o cualquier runtime compatible con GGUF. Todos los ficheros se publican bajo licencia Apache 2.0.

El modelo está orientado exclusivamente al inglés y a tareas conversacionales y creativas; no está pensado para razonamiento matemático, código ni uso como asistente general de producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Ministral 3 8B; detalles específicos no disponibles) |
| Parametros totales | 8.489.553.920 (~8,49 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

La ficha disponible no documenta la arquitectura interna del modelo de origen más allá de la referencia a la familia Ministral 3 de 8B parámetros. Los metadatos del proceso de cuantización indican `convert_type: hf`, `output_tensor_quantised: 1` y `quantize_version: 2`, lo que confirma que las cuantizaciones se generaron a partir de pesos en formato Hugging Face con Tensor Quants de segunda versión e imatrix como referencia de calibración.

El modelo base fue ajustado (tags `trl`, `roleplay`, `creative-writing`, `uncensored`) para conversación de rol y escritura creativa, presumiblemente mediante técnicas de fine-tuning supervisado y/o RL con TRL, aunque no se especifican volúmenes de datos, número de tokens de entrenamiento, composición del dataset ni si hubo etapas de DPO/RLHF. No se documenta ninguna innovación técnica adicional más allá del propio proceso de cuantización imatrix, que usa la matriz de importancia (imatrix) generada por llama.cpp para reducir la pérdida de calidad en cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional en inglés, con foco en diálogo multi-turno y personajes.
- Escritura creativa: narrativa, ficción, roleplay y continuación de historias.
- Modo "uncensored": el ajuste elimina o reduce filtros de contenido, lo que permite respuestas sin las restricciones típicas de modelos alineados.
- Soporte de chat conversacional (tag `conversational`).
- Compatibilidad con endpoints tipo OpenAI (`endpoints_compatible`), lo que facilita su integración en clientes que hablan la API de OpenAI.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni matemáticas avanzadas.
- Capacidades multilingües: únicamente inglés declarado.

## Casos de uso

- Roleplay y juegos de texto: el ajuste específico en `roleplay` y `creative-writing` permite mantener personajes consistentes en conversaciones largas; las cuantizaciones Q4_K_M o Q5_K_M ofrecen el mejor equilibrio calidad/tamaño para este uso.
- Escritura creativa asistida en local: para autores que quieren generar borradores de ficción sin depender de APIs externas ni de filtros editoriales, usando la cuantización Q6_K (7,1 GB) en un equipo con 16 GB de RAM.
- Chatbots de personaje en aplicaciones de escritorio: la compatibilidad `endpoints_compatible` permite conectarlo como backend de clientes tipo OpenAI, con la cuantización IQ4_XS (4,8 GB) como opción ligera.
- Investigación sobre modelos "uncensored": útil para estudiar diferencias de comportamiento entre modelos alineados y no alineados, comparando respuestas del mismo prompt en distintos modelos.
- Despliegue en dispositivos con recursos limitados: las variantes IQ1/IQ2 (2,2–3,2 GB) permiten ejecutar el modelo en portátiles con 4–8 GB de RAM mediante llama.cpp, sacrificando calidad.
- Generación de contenido narrativo en pipelines por lotes: para generar grandes volúmenes de texto creativo en local con llama.cpp o Ollama, donde la licencia Apache 2.0 simplifica el uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 2,2 GB (IQ1_S) y 7,1 GB (Q6_K) solo para los pesos; añadir ~1–2 GB de overhead para contexto KV y runtime. Las cuantizaciones recomendadas Q4_K_M (5,3 GB) y Q5_K_M (6,2 GB) requieren ~7–8 GB de VRAM/RAM efectiva.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 o superiores para cuantizaciones Q4–Q6 con contexto amplio; A100/H100 solo si se necesita alto throughput o batched serving, aunque el tamaño del modelo no lo justifica frente a alternativas mayores.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más con Q4_K_M o inferiores; en GPUs de 6 GB con IQ3_M o IQ4_XS; en equipos sin GPU dedicada, mediante llama.cpp en CPU con 8–16 GB de RAM.
- Opciones de despliegue: llama.cpp (referencia directa de la model card), Ollama (importando el GGUF), KoboldCpp/LM Studio para roleplay, y servidores compatibles con la API de OpenAI. vLLM y TGI no consumen GGUF de forma nativa, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; dependen de hardware, cuantización y longitud de contexto. Como referencia cualitativa, Q4_0 y Q4_K_M figuran en la model card como "fast", mientras que Q6_K se describe como "practically like static Q6_K" en calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-8B-Nymphaea-RP-i1-GGUF | ~8,49 B | No disponible | Apache 2.0 | GGUF (i1) | Cuantizaciones imatrix; ajuste roleplay/uncensored en inglés |
| Ministral-3-8B-Nymphaea-RP (base) | ~8,49 B | No disponible | Apache 2.0 | transformers/safetensors | Modelo de origen; requiere GPU y framework HF |
| Ministral-3-8B-Nymphaea-RP-GGUF | ~8,49 B | No disponible | Apache 2.0 | GGUF (estáticas) | Cuantizaciones estáticas del mismo autor; alternativa a las i1 |
| Familia Mistral/Ministral de 7–8B | 7–8 B | No disponible | Apache 2.0 | safetensors/GGUF | Base sobre la que se ajusta este modelo; disponibilidad de cuantizaciones por terceros |

La comparación con modelos de terceros de la misma categoría (otros GGUF de 8B para roleplay) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" implica un riesgo elevado de generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones orientadas al público general sin filtros adicionales.
- Riesgo de alucinación: como modelo de 8B, la precisión factual en tareas de conocimiento es limitada; no debe usarse como fuente de información verificada.
- Idiomas: solo inglés; cualquier prompt en otro idioma puede degradar la calidad de forma notable.
- Longitud de contexto no documentada; no se garantiza el comportamiento en conversaciones muy largas, especialmente con cuantizaciones agresivas (IQ1/IQ2).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantía sobre el contenido generado ni sobre posibles problemas derivados del ajuste "uncensored"; revisar las condiciones de la licencia Apache 2.0 y las políticas de uso de cualquier plataforma donde se despliegue.
- Las cuantizaciones IQ1 y Q2 pierden calidad de forma apreciable (la propia model card las etiqueta como "for the desperate" o "lower quality"); para producción se recomiendan Q4_K_M o superiores.
- El modelo no está pensado para razonamiento matemático, código ni tool calling; su uso principal es conversacional.
- La model card original no documenta el proceso de entrenamiento ni datos de calibración del imatrix; la reproducibilidad de los resultados es limitada.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Ministral-3-8B-Nymphaea-RP-i1-GGUF
- Modelo base: https://huggingface.co/0xA50C1A1/Ministral-3-8B-Nymphaea-RP
- Cuantizaciones estáticas alternativas: https://huggingface.co/mradermacher/Ministral-3-8B-Nymphaea-RP-GGUF
- Página de resumen de mradermacher: https://hf.tst.eu/model#Ministral-3-8B-Nymphaea-RP-i1-GGUF
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones por ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
