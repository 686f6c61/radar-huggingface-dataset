# nchapman/Ternary-Bonsai-2-4B-warp34

## Resumen

Ternary-Bonsai-2-4B-warp34 es una requantizacion en formato ternario de 5 trits (1,75 bits por peso) del modelo multimodal prism-ml/Ternary-Bonsai-2-4B-mlx-2bit, desarrollado originalmente por PrismML. La publica el usuario nchapman bajo licencia Apache 2.0 y esta pensada para ejecutarse en el motor de inferencia warp34, que el mismo autor mantiene. El modelo toma como entrada imagen y texto y genera texto, y hereda del modelo base una arquitectura Qwen3.5 con tronco linguistico puramente ternario (W1.58) y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

El interes practico esta en el peso: el repo ocupa 1,3 GB y la inferencia declarada consume 1,23 GiB de VRAM, lo que permite servir un modelo multimodal de 2.436.965.888 parametros en cualquier GPU de 4 GB o mas. Frente al empaquetado de 2 bits del modelo base, el repack de 5 trits reduce el tamano un 16 % y, segun el autor, corre mas rapido en los kernels CUDA de warp34.

Se trata de un artefacto de cuantizacion, no de un modelo entrenado desde cero: la calidad final depende del modelo base de PrismML, y el autor afirma paridad bit a bit (repack sin perdida, PTQ1_0) con el tronco ternario original, ademas de un codificador visual calibrado en W4A16-HGPTQ. No hay resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3.5 (tronco linguistico ternario W1.58, vision tower y cabeza MTP), con rotacion Hadamard H_512 y signos preplegados |
| Parametros totales | 2.436.965.888 (~2,44 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario puro de 5 trits (1,75 bpw, empaquetado base-3), escalas de grupo en FP16, vision tower 4 bits W4A16-HGPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, compatible con compressed-tensors y con el motor warp34) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 con un tronco linguistico puramente ternario: los pesos se restringen a valores ternarios (W1.58) y se almacenan con empaquetado base-3 de 5 trits, es decir, 1,75 bits por peso. El repack de nchapman aplica una rotacion Hadamard H_512 con los signos preplegados, incluye los embeddings y la lm_head tambien en 5 trits, y mantiene el codificador visual en 4 bits con calibracion HGPTQ (W4A16) junto con la cabeza MTP nativa.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica documentada es doble: por un lado, la cuantizacion ternaria post-entrenamiento (PTQ1_0) que el autor describe como lossless respecto al tronco de PrismML; por otro, la cabeza de prediccion multi-token (MTP) integrada para decodificacion especulativa, que acelera la generacion al proponer varios tokens por paso.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Comprension de imagen y texto combinados (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre capturas o documentos.
- Decodificacion especulativa mediante la cabeza MTP nativa incluida en el paquete.
- Ejecucion en GPU de gama baja gracias al formato de 1,75 bpw.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual en local para equipos con GPU modesta: con 1,23 GiB de VRAM, el modelo puede desplegarse en portatiles con GPU de 4 GB para responder preguntas sobre capturas de pantalla, diagramas o fotos sin enviar datos a la nube.
- Clasificacion y extraccion de datos de documentos escaneados: el codificador visual en 4 bits permite procesar facturas o formularios y devolver campos estructurados como texto, con el coste de memoria de un modelo de menos de 3 GB.
- Prototipado rapido de aplicaciones multimodales: al cargarse con transformers y safetensors, sirve para validar pipelines de image-text-to-text antes de migrar a un modelo mayor.
- Despliegue en entornos con memoria unificada o embebidos: el empaquetado de 5 trits y el motor warp34 estan pensados para GPUs de 4 GB o mas, lo que habilita demos en hardware de bajo consumo.
- Generacion aumentada por recuperacion con contexto visual: util para responder sobre imagenes de manuales tecnicos o graficos dentro de un asistente de soporte interno.
- Investigacion en cuantizacion ternaria: el repo incluye el formato exacto (weight_5trit, escalas FP16 por grupo) y referencias al laboratorio warp34-quant-lab, lo que lo convierte en banco de pruebas para estudiar el impacto de 1,75 bpw en tareas multimodales.
- Servicio de inferencia de bajo coste: con `warp34 serve` se levanta un endpoint compatible con el ecosistema de transformers para tareas de vision-lenguaje de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,23 GiB segun el autor; 1,32 GB en disco (1,3 GB de repo).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, segun la model card; el motor warp34 esta optimizado con kernels CUDA propios.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o superiores; no se especifican modelos concretos (RTX 4090, A100, H100) en la informacion disponible.
- Opciones de despliegue: motor warp34 (`warp34 serve`), libreria transformers con safetensors y compatibilidad con compressed-tensors; soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles; el autor afirma que el formato de 5 trits corre mas rapido que el de 2 bits en los kernels de warp34, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-4B-warp34 | ~2,44 mil millones | no disponible | 5 trits (1,75 bpw) | Apache 2.0 | Hugging Face, motor warp34 |
| prism-ml/Ternary-Bonsai-2-4B-mlx-2bit (modelo base) | ~2,44 mil millones (estimado) | no disponible | 2 bits (MLX) | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-2-2B-warp34 (misma serie) | no disponible | no disponible | 5 trits (0,66 GiB) | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-2-9B-warp34 (misma serie) | no disponible | no disponible | 5 trits (2,20 GiB) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- Es un artefacto de cuantizacion: la calidad, los sesgos y las alucinaciones heredan del modelo base de PrismML, y la cuantizacion ternaria puede degradar tareas de precision como matematicas o codigo.
- No hay benchmarks publicados que verifiquen la paridad de calidad con el modelo original; la afirmacion de repack "lossless" se refiere a la representacion de pesos, no al comportamiento en tareas.
- La ventana de contexto no esta documentada, lo que impide planificar cargas con entradas largas.
- Los idiomas soportados no estan declarados; no se puede garantizar un rendimiento aceptable en castellano.
- El rendimiento optimo depende del motor warp34, mantenido por el mismo autor del repack; fuera de el, la decodificacion de los pesos de 5 trits puede no estar soportada por herramientas estandar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos originales de PrismML.
- Modelo con muy poca traccion (49 descargas, 0 likes en el momento de la consulta): no hay validacion independiente de su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/Ternary-Bonsai-2-4B-warp34
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Motor warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
- Variante 2B: https://huggingface.co/nchapman/Ternary-Bonsai-2-2B-warp34
- Variante 9B: https://huggingface.co/nchapman/Ternary-Bonsai-2-9B-warp34
- Variante 27B: https://huggingface.co/nchapman/Ternary-Bonsai-2.5-27B-warp34
