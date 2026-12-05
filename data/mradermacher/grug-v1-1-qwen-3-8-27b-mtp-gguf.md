# mradermacher/grug-v1.1-qwen-3.8-27b-mtp-GGUF

## Resumen

grug-v1.1-qwen-3.8-27b-mtp es un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por ProCreations, distribuido en este repositorio como cuantizaciones GGUF estáticas por mradermacher. El modelo se construye sobre una base Qwen (la nomenclatura "qwen-3.8" sugiere una variante de la familia Qwen) y está orientado a eficiencia de tokens, uso agéntico y decodificación especulativa mediante el sufijo "mtp" (multi-token prediction). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo declara soporte únicamente para inglés y se etiqueta como conversacional y compatible con endpoints. La relevancia de esta ficha radica en que el repositorio de mradermacher ofrece un conjunto completo de cuantizaciones GGUF (desde Q2_K hasta Q8_0, además de un suplemento multimodal mmproj), lo que facilita su despliegue en hardware de consumo y en entornos de inferencia local como llama.cpp u Ollama.

La información pública disponible es limitada: no se detallan la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks. Esta ficha recoge exclusivamente los datos verificables del repositorio y de la model card, indicando de forma explícita los campos no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen; detalles de la variante no disponibles) |
| Parámetros totales | 27.320.697.856 (aproximadamente 27,3 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Los tags del repositorio indican "grug", "mtp", "speculative-decoding", "token-efficient" y "agentic", lo que sugiere que el modelo fue ajustado para reducir el consumo de tokens en tareas agénticas y para aprovechar decodificación especulativa mediante predicción multi-token (MTP). La presencia de un suplemento multimodal mmproj en las cuantizaciones indica que el modelo base incorpora capacidades de visión, aunque la model card no lo detalla.

El repositorio es una recopilación de cuantizaciones estáticas generadas por mradermacher a partir de ProCreations/grug-v1.1-qwen-3.8-27b-mtp. Se indica que existen cuantizaciones ponderadas/imatrix en un repositorio separado (grug-v1.1-qwen-3.8-27b-mtp-i1-GGUF). No se dispone de información sobre innovaciones técnicas adicionales como atención lineal o decodificación especulativa implementada en el propio modelo más allá de la etiqueta MTP.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y uso agéntico, según los tags "agentic" y "conversational".
- Eficiencia de tokens, orientada a reducir el coste por tarea en pipelines agénticos.
- Decodificación especulativa mediante predicción multi-token (MTP).
- Capacidades multimodales (visión) inferidas por la presencia del suplemento mmproj en las cuantizaciones; no confirmadas en la model card.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo language.

## Casos de uso

- Asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno gracias a su naturaleza conversacional y a su tamaño de 27 B, adecuado para respuestas coherentes en entornos de atención al cliente.
- Pipelines agénticos con control de coste: la orientación "token-efficient" y "agentic" permite integrar el modelo en flujos de múltiples pasos donde el consumo de tokens es crítico, como automatización de tareas de soporte técnico.
- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M (16,9 GB) y Q4_K_S (15,9 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM, como la RTX 4090, mediante llama.cpp u Ollama.
- Despliegue en servidores con cuantización Q8_0 (29,1 GB): adecuado para entornos de producción que requieren la máxima calidad dentro de las cuantizaciones GGUF, con GPUs de 40 GB o superiores.
- Procesamiento de documentos con componente visual: el suplemento mmproj permite, si el modelo base lo soporta, tareas de comprensión de imágenes junto con texto, útil en extracción de información de capturas o formularios.
- Evaluación de decodificación especulativa: el tag MTP permite experimentar con técnicas de aceleración de inferencia en entornos de investigación, comparando latencia frente a modelos sin predicción multi-token.
- Prototipado rápido en inglés: la licencia Apache 2.0 y la disponibilidad de cuantizaciones ligeras (Q2_K, 11 GB) facilitan pruebas en estaciones de trabajo sin GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: 11,0 GB.
  - Q3_K_S: 12,4 GB; Q3_K_M: 13,6 GB; Q3_K_L: 14,7 GB.
  - IQ4_XS: 15,5 GB; Q4_K_S: 15,9 GB; Q4_K_M: 16,9 GB.
  - Q5_K_S: 19,1 GB; Q5_K_M: 19,6 GB.
  - Q6_K: 22,5 GB.
  - Q8_0: 29,1 GB.
  - Suplemento multimodal: mmproj-Q8_0 (0,7 GB) o mmproj-f16 (1,0 GB).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4 y Q5; A100 40 GB o H100 para Q8_0; GPUs con 16 GB o menos pueden usar Q2_K o Q3_K_S con posibles descargas a RAM.
- Cabe en GPU de consumo: sí, en RTX 4090 (Q4_K_M, Q5_K_M), RTX 3090 (Q4_K_M) y GPUs de 16 GB con cuantizaciones Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers (library_name: transformers).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma categoría (27 B, orientados a agentes y eficiencia de tokens) en la información proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo entrenado principalmente en inglés, puede presentar sesgos culturales y lingüísticos propios de ese dominio.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir información incorrecta, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto e idioma: el modelo solo declara soporte para inglés; la longitud de contexto no está documentada, lo que impide garantizar conversaciones de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de incluir el aviso de licencia y atribución.
- Caveats para producción: la model card no documenta el entrenamiento, los benchmarks ni el contexto, por lo que se recomienda validar el comportamiento en el dominio objetivo antes de desplegarlo. Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) pueden degradar la calidad de forma notable.
- El repositorio es una cuantización de terceros; la responsabilidad sobre el modelo original recae en ProCreations.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/grug-v1.1-qwen-3.8-27b-mtp-GGUF
- Modelo base: https://huggingface.co/ProCreations/grug-v1.1-qwen-3.8-27b-mtp
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/grug-v1.1-qwen-3.8-27b-mtp-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#grug-v1.1-qwen-3.8-27b-mtp-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
