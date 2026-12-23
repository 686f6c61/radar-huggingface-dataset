# mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Catalyst-Qwen4-35B-A3B-abliterated-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Catalyst-Qwen4-35B-A3B-abliterated, publicado por el usuario mradermacher a partir del modelo base de Kahlzarg. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) derivado de la familia Qwen4, con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del identificador. El modelo ha sido sometido a un proceso de "abliteration", una tecnica de edicion de pesos que elimina las direcciones de rechazo en el espacio de activaciones para reducir los filtros de seguridad del modelo original.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas (desde Q2_K hasta Q8_0, ademas de ficheros mmproj para componentes multimodales) que permiten ejecutar un modelo MoE de gran tamano en hardware de consumo mediante llama.cpp y derivados. El modelo esta etiquetado para casos de uso de ciberseguridad y contenido no apto para todas las audiencias, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 413 GB y los pesos completos en el Hub suman 56.376.690.560 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun el identificador |
| Parametros activos | A3B (aproximadamente 3.000 millones, segun el identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts propia de la familia Qwen4, con un total de 56.376.690.560 parametros en los metadatos del Hub y una designacion nominal de 35B con 3B activos por token. El identificador incluye el sufijo "abliterated", lo que indica que se han aplicado tecnicas de edicion de pesos para suprimir la direccion de rechazo aprendida durante el ajuste de alineamiento. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original.

Esta publicacion concreta es una derivacion de cuantizacion: mradermacher ha generado cuantizaciones estaticas (static quants) a partir del modelo base de Kahlzarg, sin informacion adicional sobre el proceso de entrenamiento del modelo subyacente. Los ficheros mmproj (Q8_0 y f16) indican que el modelo base incorpora componentes multimodales, probablemente vision, aunque la model card no detalla su naturaleza. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte para conversaciones multi-turno.
- Razonamiento y generacion de codigo, segun la categoria de modelo Qwen4 MoE.
- Capacidades multimodales: la presencia de ficheros mmproj sugiere soporte de entrada visual, aunque no se detalla en la model card.
- Modelo "abliterated" y "uncensored": los filtros de rechazo han sido reducidos, lo que permite respuestas sin las restricciones tipicas de alineamiento.
- Etiquetado para casos de uso de ciberseguridad (tag `cybersecurity`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Idiomas: unicamente ingles (`en`).

## Casos de uso

- Investigacion en seguridad de IA: el modelo abliterated permite estudiar el comportamiento de modelos sin filtros de rechazo, analizando como la edicion de pesos afecta a la utilidad y a los sesgos residuales en tareas de evaluacion de alineamiento.
- Analisis de ciberseguridad y pentesting asistido: el tag `cybersecurity` sugiere uso en generacion de informes tecnicos, explicacion de vulnerabilidades y redaccion de scripts de analisis, aprovechando la ausencia de rechazos en dominios sensibles.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en GPUs con 48 GB de VRAM o en configuraciones multi-GPU, gracias a que solo se activan aproximadamente 3.000 millones de parametros por token.
- Generacion de texto en ingles para aplicaciones conversacionales: el modelo puede gestionar dialogos multi-turno en ingles con un coste computacional reducido por token gracias a su arquitectura MoE.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion (de Q2_K a Q8_0) que permiten medir el impacto de la cuantizacion en la perplejidad y la calidad de generacion, util para decidir el compromiso tamano-calidad en produccion.
- Experimentacion con modelos multimodales: los ficheros mmproj permiten probar entrada visual en llama.cpp, aunque la model card no detalla las capacidades exactas.
- Base para ajuste fino o destilacion: al estar bajo Apache 2.0 y en formato safetensors en el modelo base, puede servir como punto de partida para entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: para las cuantizaciones Q4 y superiores se requiere al menos una GPU con 48 GB de VRAM (A6000, L40S) o configuraciones multi-GPU; para Q2_K y Q3_K puede caber en una RTX 4090 de 24 GB solo con offloading parcial a CPU.
- Cabe en GPU de consumo: no de forma completa en una RTX 4090 (24 GB), pero si con offloading parcial o en configuraciones multi-GPU. En Apple Silicon con memoria unificada de 64 GB o superior es viable con cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponible. Al ser un MoE con aproximadamente 3.000 millones de parametros activos, el throughput por token deberia ser superior al de un modelo denso de 35B, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Catalyst-Qwen4-35B-A3B-abliterated-GGUF | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Abliterated, ingles, tag cybersecurity |
| Modelo base Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo modelo |
| Cuantizaciones imatrix de mradermacher (i1-GGUF) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Variante con cuantizacion ponderada/imatrix, supuestamente de mayor calidad |
| Otros modelos Qwen MoE de la familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- El proceso de abliteration reduce los filtros de seguridad, lo que incrementa el riesgo de generar contenido danino, ilegal o sesgado; el modelo esta etiquetado como `not-for-all-audiences`.
- Riesgo de alucinacion no cuantificado: no se han publicado benchmarks que midan la fiabilidad factual tras la edicion de pesos.
- Soporte unicamente de ingles; no se garantiza calidad en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterated en produccion puede implicar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3_K; la model card advierte que Q3_K_M es de "lower quality".
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- El repositorio ocupa 413 GB, lo que exige almacenamiento considerable si se descargan todas las cuantizaciones.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deben asumirse en produccion sin validacion previa.
- La fecha de creacion (2026-12-20) y el identificador "Qwen4" no permiten verificar la procedencia exacta del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Catalyst-Qwen4-35B-A3B-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
