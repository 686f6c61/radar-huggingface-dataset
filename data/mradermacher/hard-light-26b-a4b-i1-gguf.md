# mradermacher/Hard-Light-26B-A4B-i1-GGUF

## Resumen

Hard-Light-26B-A4B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Sorihon/Hard-Light-26B-A4B, un modelo de lenguaje de aproximadamente 26.000 millones de parametros totales (25.971.339.550 segun los metadatos del Hub). El sufijo A4B sugiere una arquitectura de mezcla de expertos (MoE) con unos 4.000 millones de parametros activos por token, aunque la model card no lo confirma explicitamente. El modelo base es a su vez el resultado de una fusion (merge) realizada con mergekit, segun las etiquetas del repositorio.

El repositorio no contiene los pesos originales en safetensors, sino exclusivamente cuantizaciones en formato GGUF optimizadas mediante matrices de importancia (imatrix), pensadas para su ejecucion en llama.cpp y derivados. El autor indica que el modelo base es un modelo de vision, por lo que los ficheros mmproj (proyector multimodal) se alojan en el repositorio estatico complementario.

La relevancia de esta publicacion es practica: permite ejecutar un modelo fusionado de ~26B en hardware de consumo mediante cuantizaciones de 1 a 6 bits, aunque la informacion disponible sobre el modelo base es muy limitada (sin licencia declarada, sin benchmarks y sin model card detallada del autor original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas mergekit/merge; sufijo A4B sugiere MoE con ~4B activos, no confirmado) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | No disponible (presuntamente ~4B por el sufijo A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Sorihon/Hard-Light-26B-A4B. Las etiquetas del repositorio indican que fue creado mediante mergekit, es decir, es una fusion de pesos de otros modelos, no un entrenamiento desde cero. El sufijo A4B y el recuento de 25.971.339.550 parametros totales apuntan a una arquitectura de mezcla de expertos con aproximadamente 4.000 millones de parametros activos, pero no hay confirmacion en la documentacion disponible.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card del repositorio cuantizado se limita a describir el proceso de cuantizacion con imatrix (weighted/imatrix quants) y a remitir al repositorio estatico para los ficheros mmproj del componente de vision.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Capacidades de vision: el autor indica que el modelo base es un modelo de vision; los ficheros mmproj se distribuyen en el repositorio estatico.
- Razonamiento y generacion de codigo: no confirmado por la documentacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de ~26B en GPU con 16-24 GB de VRAM o en CPU con RAM suficiente, usando llama.cpp u Ollama, lo que facilita prototipado sin infraestructura de datacenter.
- Procesamiento de imagenes en local: al tratarse de un modelo de vision con mmproj disponible, puede emplearse para descripcion de imagenes, extraccion de texto o preguntas visuales en entornos sin conexion.
- Evaluacion comparativa de fusiones: util para investigadores que quieran medir el efecto de cuantizaciones imatrix sobre modelos creados con mergekit, comparando perplejidad entre tipos de quant.
- Despliegue en servidores con VRAM limitada: las variantes IQ2/IQ3 permiten servir el modelo en GPUs de 8-12 GB, sacrificando calidad para escenarios de baja latencia o alto throughput.
- Chat y asistencia en ingles: uso general de generacion de texto en aplicaciones de conversacion en ingles, siempre que se valide la calidad del modelo fusionado.
- Integracion en pipelines de CI con llama.cpp: el formato GGUF es compatible con bindings de Python, Rust y C++, lo que permite incorporarlo a pruebas automatizadas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para IQ1/IQ2, 4-6 GB para IQ3, 6-9 GB para Q4_K_M/IQ4_XS, 10-12 GB para Q5/Q6, segun el tamano de los ficheros GGUF (el repositorio completo ocupa 10,9 GB).
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones de 4-6 bits con contexto amplio; RTX 3060/4060 (8-12 GB) para Q3/IQ3; A100/H100 solo si se requiere contexto muy largo o batch grande.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones IQ3 o inferiores; para Q4_K_M se recomienda 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No es compatible directamente con vLLM ni TGI en formato GGUF sin conversion.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del numero de parametros activos (presuntamente ~4B, lo que favorece el throughput si se confirma la arquitectura MoE).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hard-Light-26B-A4B-i1-GGUF | ~26B (presuntos ~4B activos) | No disponible | No disponible | GGUF | Fusion mergekit, cuantizacion imatrix, vision |
| Sorihon/Hard-Light-26B-A4B | ~26B | No disponible | No disponible | safetensors | Modelo base sin cuantizar |
| mradermacher/Hard-Light-26B-A4B-GGUF | ~26B | No disponible | No disponible | GGUF | Cuantizaciones estaticas y mmproj |

No se dispone de informacion suficiente para comparar con alternativas de otros autores de la misma categoria (mismo tamano o misma tarea).

## Limitaciones y advertencias

- La licencia no esta declarada: no se puede asumir uso comercial sin verificar con el autor del modelo base (Sorihon).
- El modelo base es una fusion con mergekit; la calidad y coherencia de las fusiones depende de los modelos de origen, que no se detallan.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- No hay benchmarks publicados: el rendimiento real es desconocido y debe validarse antes de usar en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos de alineacion o mitigacion.
- Las cuantizaciones de baja precision (IQ1, IQ2) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en la comunidad.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Hard-Light-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Hard-Light-26B-A4B
- Cuantizaciones estaticas y mmproj: https://huggingface.co/mradermacher/Hard-Light-26B-A4B-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Hard-Light-26B-A4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
