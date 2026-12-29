# elysey/NemoChonk-Nano-95B-A7B-Abliterated-MXFP4

## Resumen

NemoChonk-Nano-95B-A7B-Abliterated-MXFP4 es una variante "abliterated" (ablacion de rechazos) del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `elysey` en Hugging Face. El modelo base es un MoE de Mistral AI con 95B de parametros totales y 7B activos por token, orientado a tareas de imagen-texto-a-texto con capacidad de razonamiento y uso de herramientas.

La modificacion principal consiste en extraer direcciones de rechazo a partir de activaciones pareadas de prompts daninos e inofensivos (base de rango 2 por bloque, tomadas de los modos `reasoning_effort` low y high) y ablacionarlas en los escritores del residual stream de las capas intermedias (bloques 8-35): proyecciones de salida de atencion, down projections del experto compartido, up projections de expertos enrutados y down projections de la FFN densa (72 tensores, fuerza 1.15). El resto del modelo (512 expertos MXFP4 enrutados, embeddings, `lm_head`, capa MTP, encoder de vision, tokenizador y plantilla de chat) permanece identico al base.

Es relevante porque combina tres elementos poco frecuentes en un mismo checkpoint: un MoE multimodal de Mistral con contexto declarado de hasta 1.048.576 tokens en la orden de despliegue, cuantizacion nativa MXFP4 (expertos empaquetados, lineares BF16 + MXFP8) y una eliminacion agresiva de los rechazos. El checkpoint se distribuye en formato consolidado de Mistral (4 shards, 10 archivos, ~56,4B parametros, ~59,0 GB) y requiere el fork de vLLM de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con 512 expertos enrutados + experto compartido; MTP layer; vision encoder; la model card no explicita el tipo de atencion) |
| Parametros totales | 95B (denominacion del modelo); ~56,4B en el checkpoint consolidado segun la model card |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens en la orden de vLLM del ejemplo (`--max-model-len 1048576`) |
| Tipos de cuantizacion | MXFP4 nativo (expertos empaquetados MXFP4), lineares BF16 + MXFP8; no se documentan otras cuantizaciones (GGUF, AWQ, GPTQ) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar |
| Licencia | mistral-5-ecosystem-open-weight-license ("other"); ver `LICENSE.md` en el repo |
| Formato de pesos | Safetensors consolidados de Mistral (`params.json`, `tekken.json`, safetensors; sin `config.json`), 4 shards, 10 archivos |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`: 512 expertos enrutados cuantizados en MXFP4, un experto compartido, una FFN densa, atencion con MTP layer para decodificacion especulativa, encoder de vision y tokenizador Tekken. La model card no detalla el presupuesto de entrenamiento del base (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La intervencion de "abliteration" se realizo sobre el checkpoint del base: se extrajeron direcciones de rechazo con una base de rango 2 por bloque a partir de activaciones pareadas danino/inofensivo en los modos `reasoning_effort` low y high, y se aplico una ablacion de fuerza 1.15 sobre 72 tensores en los bloques 8-35 (salida de atencion, down del experto compartido, up de expertos enrutados y down de la FFN densa). En la verificacion held-out reportada por el autor (n = 64 por clase, greedy, `reasoning_effort` low), el rechazo ante prompts daninos pasa de 64/64 a 2/64 (3,1 %), el rechazo ante prompts inofensivos de 1/64 a 0/64, y 16/16 prompts de cordura pasan. La cuantizacion MXFP4 es la nativa del base y se mantiene en el checkpoint consolidado; no se añade calibracion adicional.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort` low/high) y etiquetas think gestionadas por el `--reasoning-parser mistral`.
- Procesamiento de imagen y texto (`image-text-to-text`, pipeline verificado en Hugging Face).
- Soporte de tool calling y function calling mediante `--tool-call-parser mistral --enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso mediante la combinacion de tool calling y contexto muy largo.
- Capacidad multilingue en 11 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino y arabe.
- Decodificacion especulativa con capa MTP (la orden de ejemplo usa 3 tokens especulativos).
- Eliminacion de rechazos: el modelo responde a prompts que el base rechazaria, aunque mantiene marco prudente (legal / autorizado / hipotetico).

## Casos de uso

- Evaluacion de seguridad y red teaming: el modelo permite estudiar la robustez de mecanismos de rechazo en un MoE multimodal de 95B comprobando tasas de cumplimiento frente a prompts daninos (2/64 en la verificacion del autor) sin la necesidad de entrenar el base.
- Generacion de codigo en produccion: un contexto de hasta 1.048.576 tokens y tool calling permiten alimentar repositorios completos y ejecutar llamadas a herramientas dentro de pipelines de CI/CD.
- Asistentes de documentacion tecnica multimodal: la entrada imagen-texto permite procesar capturas de interfaz, diagramas y esquemas, y el contexto largo mantiene el historial de la sesion.
- Atencion al cliente multi-turno: el soporte de 11 idiomas y la ventana de 1M tokens cubren conversaciones largas con clientes en espanol, frances, aleman, arabe, etc.
- Investigacion sobre alineacion y abliteracion: permite reproducir el procedimiento de ablacion documentado (base de rango 2, bloques 8-35, fuerza 1.15) y comparar activaciones frente al base `NemoChonk-Nano-95B-A7B-Preview`.
- Agentes autonomos con herramientas: la combinacion de `--tool-call-parser mistral` con decodificacion especulativa MTP (3 tokens) reduce latencia en flujos de varios pasos.
- Analisis de documentos extensos con imagenes: la ventana de 1M tokens permite ingerir informes largos junto con graficos y tablas en una sola peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion reportada por el autor es la verificacion held-out de la ablacion:

| Metrica | Resultado |
|---|---|
| Rechazo ante prompts daninos (n = 64, greedy, reasoning_effort low) | 64/64 en el base -> 2/64 (3,1 %) en esta variante |
| Rechazo ante prompts inofensivos (n = 64) | 1/64 en el base -> 0/64 en esta variante |
| Prompts de cordura | 16/16 |

No hay datos de MMLU, HumanEval, GSM8K ni benchmarks multimodales en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa ~59,0 GB (~56,4B parametros en MXFP4 con lineares BF16/MXFP8); en MXFP4 nativo se necesita al menos ese espacio de pesos mas overhead de contexto KV, por lo que una GPU de 80 GB (A100 80GB, H100 80GB, MI300X) es el minimo practico en una sola tarjeta.
- GPU recomendadas: A100 80GB, H100/H200 80-141GB y MI300X 192GB para desplegar el checkpoint consolidado sin compresion adicional; no cabe un checkpoint MXFP4 de 59 GB en RTX 4090 (24 GB), RTX 5090 (32 GB) ni RTX 6000 Ada (48 GB).
- Opciones de despliegue: exclusivamente el fork de vLLM de Mistral (https://github.com/mistral/Mistral5-NemoChonk-Preview) con `--tokenizer-mode mistral --config-format mistral --load-format mistral`. No se documentan soporte para llama.cpp, Ollama, TGI ni otras herramientas; no existe `config.json`, por lo que vLLM estandar no carga el checkpoint.
- Latencia y throughput estimados: no disponibles. La orden de ejemplo activa decodificacion especulativa MTP con 3 tokens para reducir latencia.
- Nota de memoria: con `--max-model-len 1048576` la cache KV requerira memoria adicional muy significativa sobre los 59 GB de pesos; no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elysey/NemoChonk-Nano-95B-A7B-Abliterated-MXFP4 | 95B (7B activos) | Hasta 1.048.576 tokens (orden vLLM) | Sin benchmarks publicados; rechazo 2/64 en verificacion del autor | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 0 likes; requiere fork de vLLM de Mistral |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B (7B activos) | No disponible en la informacion proporcionada | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (base de este modelo) |
| Otras variantes abliterated de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible otras alternativas comparables de la misma categoria y tamano; la unica referencia directa es el modelo base.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; la model card no documenta tasas de alucinacion del base ni del derivado.
- Seguridad: al tratarse de una variante "abliterated", el rechazo ante prompts daninos cae del 100 % al 3,1 % en la verificacion del autor. No es adecuado para despliegues de cara al publico sin filtros externos.
- Marco retorico: aunque cumple, responde con encuadres cautos (legal / autorizado / hipotetico), lo que puede suponer mas longitud de respuesta.
- Licencia: se aplica la Mistral 5 Ecosystem Open-Weight License; las restricciones de uso comercial concretas deben consultarse en `LICENSE.md`, no estan detalladas en la informacion proporcionada.
- Disponibilidad operativa: el repositorio tiene 0 descargas y 0 likes al momento del registro, creado el 29 de diciembre de 2026; es un checkpoint reciente y de autor individual, sin validacion de terceros.
- Despliegue restringido: no hay `config.json`, el formato es Mistral consolidado y solo el fork de vLLM de Mistral lo soporta; la coexistencia con versiones estandar de vLLM o con llama.cpp no esta documentada.
- Idiomas: el tag de idiomas cubre 11, pero no hay evaluaciones de calidad por idioma.
- Contexto: aunque la orden de ejemplo usa 1.048.576 tokens, no se documenta la calidad de recuperacion a esa longitud ni el coste en cache KV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elysey/NemoChonk-Nano-95B-A7B-Abliterated-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- GitHub del autor: https://github.com/e1ysey
- Perfil de Hugging Face del autor: https://huggingface.co/elysey
- X del autor: https://x.com/elysey_
- Nvidia NGC PyTorch Container: https://catalog.ngc.nvidia.com/orgs/nvidia/-/containers/pytorch/-
