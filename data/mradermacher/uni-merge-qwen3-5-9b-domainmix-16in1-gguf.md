# mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF es la version cuantizada en formato GGUF de Uni-Merge-Qwen3.5-9B-DomainMix-16in1, un modelo multimodal de 9.197.093.888 parametros (~9,2 mil millones) construido por inclusionAI mediante tecnicas de fusion de modelos (model merging) sobre la base de la familia Qwen 3.5. El autor de la cuantizacion es mradermacher, que publica pesos estaticos en una bateria amplia de niveles de cuantizacion (desde Q2_K hasta f16, ademas de los ficheros mmproj para la parte multimodal).

La relevancia de este artefacto es doble: por un lado, el modelo base combina capacidades de lenguaje, vision, OCR, agentes GUI, razonamiento espacial, codigo, matematicas y dominios especializados como medicina o comercio electronico, lo que lo convierte en un candidato polivalente; por otro, la disponibilidad de GGUF permite ejecutarlo con llama.cpp y derivados (Ollama, LM Studio) en hardware de consumo, algo impracticable con los pesos completos en safetensors.

El repositorio ocupa 85,6 GB en total e incluye variantes cuantizadas desde 4,1 GB (Q2_K) hasta 18,5 GB (f16), con ficheros multimodales adicionales de 0,7 GB (mmproj-Q8_0) y 1,0 GB (mmproj-f16). Su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen 3.5 (familia transformer, multimodal LLM/VLM); los detalles de capas y atencion no disponibles |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, IQ4_XS (mas versiones ponderadas en el repo i1-GGUF); mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos originales del modelo base no disponibles en este repositorio) |

## Arquitectura y entrenamiento

El modelo base Uni-Merge-Qwen3.5-9B-DomainMix-16in1 procede de inclusionAI y se ha obtenido mediante fusion de modelos (tags `merge`, `model-merging`, `uni-merge`, `unimerge`, `calibflow`) a partir de la arquitectura Qwen 3.5. El nombre indica una mezcla de 16 dominios/fuentes distintas, y los tags revelan que cubre tanto capacidades de LLM como de MLLM/VLM: razonamiento, codigo, matematicas, OCR, agentes GUI, razonamiento espacial, medicina/salud, IA encarnada (embodied AI), comercio electronico y traduccion. Se referencia una publicacion arXiv con identificador 2612.38977.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas mas alla de la metodologia de fusion y calibracion sugerida por los tags CalibFlow y Uni-Merge. El repositorio cuantizado en si no reentrena el modelo: solo convierte y cuantiza los tensores originales con la herramienta de mradermacher, en versiones estaticas (etiqueta `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`).

## Capacidades

- Generacion de texto y razonamiento de proposito general (tag `reasoning`).
- Generacion de codigo (tag `coding`).
- Matematicas (tag `math`).
- Vision por computador y procesamiento multimodal (tags `multimodal`, `mllm`, `vlm`), con ficheros mmproj especificos para el codificador visual.
- OCR (tag `ocr`).
- Agentes de interfaz grafica (tags `gui`, `gui-agent`).
- Razonamiento espacial (tag `spatial-reasoning`).
- Dominios especializados: medicina y salud (tags `medical`, `healthcare`), comercio electronico (tag `ecommerce`), IA encarnada (tag `embodied-ai`).
- Traduccion y capacidades multilingues (tags `translation`, `multilingual`, idiomas declarados: en, zh, multilingue).
- Naturaleza conversacional (`conversational`) y compatibilidad con endpoints.
- No se especifica de forma explicita el soporte de tool calling, function calling, agentes multi-paso ni modos especiales como thinking o audio; no disponibles.

## Casos de uso

- Atencion al cliente multilingue: el modelo declara soporte de ingles, chino y multilingue, ademas de naturaleza conversacional, por lo que puede desplegarse en chats de soporte que mezclen idiomas; la ventana de contexto exacta no esta documentada y debe validarse antes de usarlo en conversaciones largas.
- OCR y digitalizacion documental: combinando el modelo con el fichero mmproj-Q8_0 se puede procesar imagenes de documentos, tickets o formularios y devolver texto estructurado; adecuado porque el modelo declara explicitamente `ocr` y vision.
- Agentes GUI: por los tags `gui` y `gui-agent`, es apto para tareas como interpretar capturas de pantalla y proponer acciones sobre interfaces; suele encajar en automatizacion de escritorio o testing de UI.
- Asistencia sanitaria de segundo nivel (documentacion): los tags `medical` y `healthcare` sugieren uso en tareas administrativas o de resumen de informes; no debe usarse como diagnostico autonomo.
- Generacion de codigo asistida en local: con cuantizaciones Q4_K_M (5,9 GB) o Q5_K_M (de la variante i1) se puede correr en una GPU de consumo y usar como autocompletado en editores o como generador en pipelines CI/CD.
- Traduccion multilingue: el tag `translation` mas el soporte en/zh/multilingue lo hace util para traduccion de contenidos tecnicos o e-commerce.
- Razonamiento espacial y embodied AI: los tags correspondientes permiten experimentar en robotica o simulacion con consultas de percepcion y accion; requiere hardware con capacidad moderada.
- Comercio electronico: generacion de descripciones de producto, catalogos multilingues y clasificacion a partir de imagenes (vision + `ecommerce`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima para inferencia (estimando pesos + sobrecarga de cache KV): Q2_K (~4,1 GB) puede correr en GPU de 6-8 GB; Q3_K_S/K_M (~4,5-4,9 GB) en 8 GB; Q4_K_S/Q4_K_M (~5,6-5,9 GB) en 8-10 GB; Q5 (~6,6-7,7 GB) en 10-12 GB; Q8_0 (~9,9 GB) en 12-16 GB; f16 (~18,5 GB) en 24 GB o mas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080/4090 para cuantizaciones Q4 a Q8; A100 o H100 si se busca f16 y mayor concurrencia.
- Cabe en GPU de consumo: si; con Q4_K_M cabe en una RTX 3060 12 GB (holgado) o incluso en GPUs de 8 GB si se reduce el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (por formato GGUF) y servidores compatibles con endpoints; el modelo base puede servirse tambien con vLLM o TGI en formato safetensors (no incluido aqui).
- Latencia y throughput estimados: no disponibles; dependen de la cuantizacion y de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF | ~9,2 B | no disponible | Apache 2.0 | Fusion multimodal de 16 dominios sobre Qwen 3.5; GGUF listo para llama.cpp |
| Modelo base inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | ~9,2 B | no disponible | Apache 2.0 | Pesos safetensors originales |
| Qwen 3.5 9B (familia) | ~9 B | no disponible | dependiente de la version | Referencia de arquitectura sin la mezcla de dominios |
| Otras fusiones Uni-Merge | no disponible | no disponible | Apache 2.0 / segun modelo | Mismo metodo, distinto conjunto de dominios |

No se dispone de informacion sobre benchmarks comparativos ni sobre el resto de variantes de la familia, por lo que no se pueden realizar comparaciones de rendimiento cuantitativas.

## Limitaciones y advertencias

- Es una fusion de 16 dominios: la mezcla puede degradar tareas especificas frente al modelo original de cada dominio, aunque no hay benchmarks publicados para verificarlo.
- Riesgo de alucinacion presente como en cualquier LLM; en ambitos medicos (tags `medical`, `healthcare`) es imprescindible supervision humana.
- El modelo base es de inclusionAI, pero esta ficha corresponde a la version cuantizada de mradermacher; las cuantizaciones de baja precision (Q2, Q3) pueden introducir degradacion adicional.
- La cuantizacion es estatica, no ponderada; para mayor calidad existe el repositorio i1-GGUF con cuantizaciones ponderadas.
- No se especifica ventana de contexto, ni soporte oficial de tool calling/agentes; conviene validarlo en pruebas propias antes de produccion.
- Los idiomas declarados son ingles, chino y multilingue; el rendimiento en castellano no esta cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base inclusionAI por si hay restricciones adicionales no reflejadas aqui.
- El repositorio ocupa 85,6 GB por contener todas las variantes; descargar solo la cuantizacion deseada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante i1-GGUF (cuantizaciones ponderadas): https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Publicacion arXiv citada: 2612.38977
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia en README del autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Proveedor de infraestructura mencionado: https://www.nethype.de/
