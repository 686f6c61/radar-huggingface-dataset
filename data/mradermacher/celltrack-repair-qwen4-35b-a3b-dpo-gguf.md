# mradermacher/CellTrack-Repair-Qwen4-35B-A3B-DPO-GGUF

## Resumen

CellTrack-Repair-Qwen4-35B-A3B-DPO-GGUF es la version cuantizada en formato GGUF del modelo eternalaudrey/CellTrack-Repair-Qwen4-35B-A3B-DPO, un modelo especializado en microscopia y seguimiento celular (cell tracking) con enfoque agentico, entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base Qwen4-35B-A3B-DPO. La cuantizacion ha sido realizada por mradermacher, un autor habitual de cuantizaciones GGUF en el ecosistema Hugging Face.

El modelo esta disenado para tareas de analisis de imagenes de microscopia y reparacion de trayectorias de seguimiento celular, con capacidad agentica para razonamiento multi-paso. Segun los metadatos del Hub, el modelo tiene 56.376.690.560 parametros totales, aunque la nomenclatura "35B-A3B" sugiere una arquitectura Mixture of Experts (MoE) con aproximadamente 35 mil millones de parametros totales y 3 mil millones activos; esta discrepancia entre el nombre y los metadatos del Hub no se aclara en la informacion disponible.

La relevancia de este modelo radica en su especializacion en un dominio cientifico concreto (microscopia y seguimiento celular) y su publicacion bajo licencia Apache 2.0, lo que facilita su uso en investigacion y produccion. Ademas, la disponibilidad de cuantizaciones GGUF desde Q2_K hasta Q8_0 permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura MoE (inferida por la nomenclatura "A3B"; no confirmada en la informacion disponible) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la nomenclatura "35B-A3B" sugiere ~35B totales y ~3B activos, discrepancia no aclarada |
| Parametros activos | ~3B (inferido de "A3B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la nomenclatura "Qwen4-35B-A3B", que sugiere una arquitectura Mixture of Experts basada en la familia Qwen4, con aproximadamente 35 mil millones de parametros totales y 3 mil millones activos. El modelo ha sido sometido a un proceso de DPO (Direct Preference Optimization), segun indica el sufijo "DPO" en el nombre y los tags del repositorio. Tambien se menciona el uso del dataset eternalaudrey/CellTrack-Repair-Bench, lo que indica un entrenamiento orientado a tareas de evaluacion y reparacion de seguimiento celular.

La presencia de archivos mmproj (multi-modal supplement) en el repositorio GGUF indica que el modelo tiene capacidad multimodal, probablemente vision, necesaria para procesar imagenes de microscopia. El modelo esta etiquetado como "agentic", lo que sugiere entrenamiento para razonamiento multi-paso y uso de herramientas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con capacidades de razonamiento agentico y multi-paso.
- Procesamiento de imagenes de microscopia (capacidad multimodal inferida por la presencia de archivos mmproj y los tags "microscopy" y "cell-tracking").
- Seguimiento celular (cell tracking) y reparacion de trayectorias, segun el nombre del modelo y el dataset de entrenamiento.
- Razonamiento agentico con posible soporte de tool calling (tag "agentic"; no confirmado explicitamente).
- Capacidades conversacionales (tag "conversational").
- Entrenamiento mediante DPO para alineacion con preferencias.
- Soporte limitado a ingles (unico idioma listado).

## Casos de uso

- Analisis automatizado de imagenes de microscopia: el modelo puede procesar imagenes de microscopia y asistir en la identificacion y seguimiento de celulas, aprovechando su capacidad multimodal y su especializacion en el dominio.
- Reparacion de trayectorias de seguimiento celular: en pipelines de analisis de video de microscopia, el modelo puede corregir trayectorias rotas o inconsistentes generadas por algoritmos de tracking clasicos, usando su entrenamiento especifico en CellTrack-Repair-Bench.
- Asistente agentico para investigadores: el modelo puede actuar como agente que razona multi-paso sobre datos experimentales, sugiriendo hipotesis o pasos de analisis en flujos de trabajo de biologia celular.
- Procesamiento por lotes en servidores de investigacion: con cuantizaciones Q4_K_M (36,7 GB) o Q5_K_M (41,6 GB), puede desplegarse en GPUs de servidor como A100 o H100 para analizar grandes volumenes de imagenes de microscopia.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q2_K (25,7 GB) o Q3_K_S (27,9 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta con suficiente VRAM, facilitando su uso en laboratorios sin infraestructura de servidor.
- Integracion en pipelines de analisis reproducibles: al estar bajo licencia Apache 2.0 y en formato GGUF, puede integrarse en herramientas como llama.cpp u Ollama dentro de flujos de analisis cientifico reproducibles.
- Evaluacion comparativa de algoritmos de tracking: el modelo puede usarse como referencia o componente de evaluacion en benchmarks de seguimiento celular, dado su entrenamiento sobre CellTrack-Repair-Bench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos de archivo del repositorio): Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,6 GB; Q3_K_L ~31,0 GB; IQ4_XS ~31,8 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_S ~40,8 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. A estos hay que sumar el mmproj (~0,7-1,0 GB) y el overhead de contexto KV cache.
- GPU recomendadas: para cuantizaciones Q4_K_M y superiores, GPUs de servidor como A100 (40/80 GB) o H100 (80 GB). Para cuantizaciones Q2_K a Q3_K, GPUs de consumo de gama alta con 24-32 GB de VRAM (por ejemplo, RTX 4090 con 24 GB podria quedarse justa para Q2_K; se recomienda verificar).
- Cabe en consumer GPU: parcialmente, solo con cuantizaciones muy agresivas (Q2_K, Q3_K_S) y GPUs con 24 GB o mas; el modelo base completo y cuantizaciones superiores requieren hardware de servidor.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede desplegarse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (modelos especializados en microscopia y seguimiento celular con arquitectura MoE y cuantizacion GGUF) en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CellTrack-Repair-Qwen4-35B-A3B-DPO-GGUF | 56.376.690.560 (metadatos Hub) | no disponible | apache-2.0 | Hugging Face (GGUF) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de lenguaje, existe riesgo de generar contenido plausible pero incorrecto, especialmente en dominios cientificos especializados.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia Apache 2.0, permisiva para uso comercial, pero se recomienda verificar los terminos del modelo base eternalaudrey/CellTrack-Repair-Qwen4-35B-A3B-DPO.
- Discrepancia entre la nomenclatura "35B-A3B" y los parametros totales reportados por el Hub (56.376.690.560): no aclarada en la informacion disponible; conviene verificar antes de planificar requisitos de hardware.
- El modelo es una cuantizacion GGUF de terceros (mradermacher), no el modelo original; la calidad puede variar segun el tipo de cuantizacion (las cuantizaciones Q2_K y Q3_K_M estan marcadas como de menor calidad en la model card).
- No se dispone de informacion sobre el rendimiento real en tareas de microscopia ni sobre validacion independiente.
- El repositorio ocupa 413,0 GB en total, lo que requiere planificacion de almacenamiento si se descargan todas las cuantizaciones.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/CellTrack-Repair-Qwen4-35B-A3B-DPO-GGUF
- Modelo base: https://huggingface.co/eternalaudrey/CellTrack-Repair-Qwen4-35B-A3B-DPO
- Dataset: https://huggingface.co/datasets/eternalaudrey/CellTrack-Repair-Bench
- Pagina de descarga del autor: https://hf.tst.eu/model#CellTrack-Repair-Qwen4-35B-A3B-DPO-GGUF
- Referencia a paper: arxiv:2612.30657 (mencionado en tags; no se proporciona URL directa)
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos (mradermacher): https://huggingface.co/mradermacher/model_requests
