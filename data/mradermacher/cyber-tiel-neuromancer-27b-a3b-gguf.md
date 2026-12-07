# mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-GGUF

## Resumen

Cyber-Tiel-Neuromancer-27B-A3B-GGUF es la version cuantizada en formato GGUF del modelo Cyber-Tiel-Neuromancer-27B-A3B, publicado por ManniX-ITA y convertido por mradermacher. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de tipo Qwen3.5, con 26.213.016.704 parametros totales (aproximadamente 27B) y un subconjunto activo de aproximadamente 3B (denominacion A3B), orientado a tareas de programacion agentica y ciberseguridad. El modelo ha sido sometido a un proceso de poda de expertos (expert pruning) y a un proceso de "abliteration" que elimina las capas de rechazo, dando lugar a una variante sin censura (uncensored).

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta Q8_0), lo que permite ejecutarlo en hardware de consumo con requisitos de VRAM moderados gracias a su arquitectura MoE de activacion dispersa. Ademas, incluye ficheros mmproj que anaden capacidad multimodal, lo que sugiere soporte de vision en el modelo base.

La licencia es MIT, lo que facilita su uso comercial y su integracion en pipelines de produccion. El modelo esta disponible para descarga en Hugging Face y ha acumulado 4.644 descargas desde su publicacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo Qwen3.5, con poda de expertos |
| Parametros totales | 26.213.016.704 (aprox. 27B) |
| Parametros activos | aprox. 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture of Experts de la familia Qwen3.5, con aproximadamente 27B parametros totales y unos 3B parametros activos por token, lo que reduce el coste computacional de inferencia en comparacion con un modelo denso del mismo tamano. El modelo ha sido sometido a un proceso de poda de expertos (expert pruning), que reduce el numero de expertos del modelo original, y a un proceso de abliteration que elimina las capas de rechazo del modelo alineado, dando lugar a una variante sin censura.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO en la informacion proporcionada. Los tags indican que el modelo esta especializado en programacion agentica (agentic-coding) y ciberseguridad (cybersecurity), aunque no se detalla la metodologia de especializacion. La presencia de ficheros mmproj sugiere que el modelo base incorpora capacidades multimodales (vision).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y programacion agentica (agentic-coding): el modelo esta disenado para tareas de codigo multi-paso y uso de herramientas.
- Ciberseguridad: especializado en tareas de seguridad informatica segun los tags del modelo.
- Capacidad multimodal (vision) inferida por la presencia de ficheros mmproj en el repositorio.
- Modelo sin censura (abliterated/uncensored): no aplica capas de rechazo, lo que permite generar contenido que otros modelos alineados rechazarian.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, pero plausible dado el enfoque agentico.
- Soporte de agentes y razonamiento multi-paso: inferido del tag agentic-coding.
- Capacidades multilingues limitadas a ingles y chino segun la model card.

## Casos de uso

- Programacion agentica en produccion: el modelo puede integrarse en pipelines de CI/CD para generar, revisar y corregir codigo de forma autonoma, aprovechando su enfoque en agentic-coding y su bajo coste de inferencia (3B parametros activos).
- Analisis de seguridad y pentesting asistido: dado su tag de ciberseguridad, puede emplearse para revisar configuraciones, analizar vulnerabilidades en codigo y generar informes de seguridad, aunque sin las capas de rechazo del modelo alineado.
- Asistente de desarrollo en local: con cuantizaciones Q4_K_M (16,2 GB) puede ejecutarse en GPUs de consumo de 24 GB, ofreciendo un asistente de codigo privado sin dependencia de la nube.
- Generacion de codigo en entornos restringidos: la licencia MIT permite su integracion en productos comerciales sin restricciones de uso.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin capas de rechazo y comparar con el modelo base alineado.
- Procesamiento multimodal en local: los ficheros mmproj permiten anadir capacidad de vision para tareas de descripcion de imagenes o analisis de capturas de pantalla, si el runtime lo soporta.
- Atencion al cliente tecnica en ingles y chino: el modelo puede gestionar conversaciones multi-turno en estos dos idiomas, aunque la longitud de contexto no esta confirmada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: 10,0 GB
  - Q3_K_S: 11,6 GB
  - Q3_K_M: 12,8 GB
  - Q3_K_L: 13,8 GB
  - IQ4_XS: 14,5 GB
  - Q4_K_S: 15,2 GB
  - Q4_K_M: 16,2 GB
  - Q5_K_S: 18,3 GB
  - Q5_K_M: 18,8 GB
  - Q6_K: 21,7 GB
  - Q8_0: 28,0 GB
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones hasta Q6_K; A100 o H100 para Q8_0 y para mayor throughput; GPUs de 16 GB pueden ejecutar Q4_K_S o IQ4_XS con offloading parcial.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q4_K_S o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Cyber-Tiel-Neuromancer-27B-A3B | 27B | aprox. 3B | no disponible | MIT | GGUF, safetensors |
| Qwen3-30B-A3B | 30B | aprox. 3B | no disponible | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | aprox. 12,9B | 32K | Apache 2.0 | safetensors, GGUF |

La comparativa con Qwen3-30B-A3B es la mas directa por arquitectura y tamano de activacion, aunque no se dispone de datos de rendimiento comparativos en la informacion proporcionada. Mixtral 8x7B tiene mas parametros activos y mayor contexto confirmado, pero mayor coste de inferencia.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): no aplica capas de rechazo, por lo que puede generar contenido danino, ofensivo o inseguro sin filtros. No recomendado para aplicaciones orientadas al publico general sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no confirmada: no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- La poda de expertos puede degradar el rendimiento respecto al modelo original; no se dispone de comparativas.
- El proceso de abliteration puede afectar a la coherencia y utilidad general del modelo en tareas que requieren rechazo seguro.
- Aunque la licencia es MIT, el uso en produccion de un modelo sin censura requiere revision legal y de cumplimiento normativo.
- El repositorio ocupa 181,2 GB, lo que implica un coste de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
