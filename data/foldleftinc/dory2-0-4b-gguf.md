# foldleftinc/Dory2.0-4B-GGUF

## Resumen
Dory2.0-4B-GGUF es una recuantización comunitaria, realizada por foldleft, del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B de NVIDIA en formato BF16 GGUF (8,2 GB). El objetivo es reducir el peso en disco a 2,7 GB (Q4_K_M) y 3,4 GB (Q6_K) para facilitar su despliegue en equipos con VRAM limitada. Se distribuye bajo la licencia OpenMDW 1.1 del original y está etiquetado solo para inglés.

El modelo base cuenta con 4.116.202.816 parámetros según los metadatos del Hub y está orientado a generación de texto conversacional, con pipeline `text-generation` y capacidades de diálogo multirrondo. Los artefactos se generaron con `llama-quantize` del fork de llama.cpp que NVIDIA indica para Dory (commit `c7a2009584dce855eb7dece379010e89f1ceb521`) a partir del fichero BF16 oficial con SHA-256 `9cbc59e3100d768affe4372fb0cc5cbc2ed28c3e19529171aadd254f344ccd17`.

Es relevante porque permite ejecutar un modelo de 4B de NVIDIA en entornos de consumo o servidores modestos con llama.cpp y derivados (Ollama, LM Studio, etc.), manteniendo el tokenizador original sin cambios y publicando hashes para verificación reproducible. No es una publicación oficial de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles específicos del modelo base no disponibles) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2,7 GB) y Q6_K (3,4 GB); fuente BF16 GGUF (8,2 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF + tokenizer.json (17 MB) |

## Arquitectura y entrenamiento
Esta ficha corresponde a una recuantización, no a un entrenamiento desde cero. El modelo base es NVIDIA-Nemotron-Labs-Dory2.0-4B, publicado por NVIDIA como GGUF en BF16; foldleft lo convirtió a Q4_K_M y Q6_K mediante `llama-quantize` del fork `github.com/shan18/llama.cpp` (commit `c7a2009584dce855eb7dece379010e89f1ceb521`). Los comandos exactos están documentados en la model card para permitir reproducción bit a bit.

No se dispone de información sobre arquitectura interna (tipo de atención, número de capas, dimensiones), corpus de entrenamiento, número de tokens, composición del dataset ni técnicas de alineamiento (RLHF, DPO) del modelo original en la documentación proporcionada. El tokenizador incluido es el de NVIDIA sin modificar, el mismo fichero duplicado para cada cuantización.

## Capacidades
- Generación de texto en inglés con foco conversacional (`conversational` en las etiquetas del Hub).
- Diálogo multirrondo (inferido de la etiqueta `conversational`; alcance exacto no disponible).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo como API de texto.
- Ejecución local mediante GGUF y llama.cpp.
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso
- Asistentes conversacionales locales: el modelo puede servir como chatbot en inglés ejecutándose en un portátil o estación de trabajo con llama.cpp u Ollama, usando la cuantización Q4_K_M (2,7 GB).
- Despliegue en entornos con VRAM limitada: adecuado para GPUs consumer y servidores modestos donde el BF16 de 8,2 GB no cabe; Q6_K ofrece mayor fidelidad al original con 3,4 GB.
- Prototipado y evaluación de pipelines de texto: la disponibilidad de GGUF facilita integrar el modelo en pruebas de generación con herramientas como llama.cpp server, LM Studio u Ollama.
- Inferencia offline o en edge: al no depender de servicios externos, es útil en escenarios sin conexión o con restricciones de privacidad de datos.
- Retroalimentación de interfaces conversacionales: su etiqueta `conversational` lo hace candidato para bucles de chat multirrondo en aplicaciones web internas.
- Verificación y reproducibilidad en CI: los hashes SHA-256 publicados permiten comprobar la integridad de los ficheros descargados en pipelines automatizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: Q4_K_M requiere aproximadamente 3-3,5 GB considerando pesos (2,7 GB) más overhead de contexto y KV cache; Q6_K alrededor de 4-4,5 GB (3,4 GB de pesos más overhead).
- GPUs recomendadas: al no publicarse pruebas específicas, cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar la versión Q4_K_M; GPUs de 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100) ofrecen margen para contextos más largos.
- Consumer GPU: sí, cabe en GPUs consumer de gama media con 6-8 GB de VRAM en Q4_K_M; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (incluido el fork citado por NVIDIA), Ollama, LM Studio y servidores compatibles con GGUF; el tag `endpoints_compatible` facilita su exposición como API.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| foldleftinc/Dory2.0-4B-GGUF (Q4_K_M/Q6_K) | 4,12B | No disponible | GGUF | OpenMDW 1.1 | Comunitaria, 2,7/3,4 GB |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (BF16) | 4,12B | No disponible | GGUF | OpenMDW 1.1 | Oficial NVIDIA, 8,2 GB |
| Otras cuantizaciones GGUF de modelos 4B | No disponible | No disponible | GGUF | Varias | No se dispone de comparables verificados en la información |

No se dispone de datos de rendimiento ni de contexto para comparar en igualdad de condiciones con alternativas de 4B de la misma categoría.

## Limitaciones y advertencias
- No es una publicación oficial de NVIDIA; la fuente y los hashes están documentados, pero el soporte y la garantía dependen de la comunidad.
- Modelo solo en inglés (`en`); no se documenta soporte multilingüe.
- Longitud de contexto no disponible; conviene verificarla empíricamente antes de usarlo en tareas de contexto largo.
- Riesgo de alucinación y sesgos propios de un modelo base sin detalles públicos de alineamiento.
- Las cuantizaciones Q4_K_M y Q6_K introducen pérdida de calidad respecto al BF16; la magnitud de la degradación no está cuantificada en la documentación.
- Restricciones de la licencia OpenMDW 1.1: debe consultarse el fichero LICENSE incluido para condiciones de uso comercial y redistribución.
- Sin datos de benchmarks ni de rendimiento publicados que permitan validar su calidad frente a alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/foldleftinc/Dory2.0-4B-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Motor de cuantización: https://github.com/shan18/llama.cpp (commit `c7a2009584dce855eb7dece379010e89f1ceb521`)
- Licencia OpenMDW 1.1: fichero LICENSE incluido en el repositorio de Hugging Face
