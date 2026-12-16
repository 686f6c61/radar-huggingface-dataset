# lcas21/otel-nano-moe-53m-safety-v2

## Resumen

OTel-Nano-MoE-53M (safety SFT v2) es un checkpoint de investigación de un modelo de lenguaje de tipo mezcla de expertos (MoE) disperso, con 53 millones de parámetros, entrenado desde cero por lcas21 (con contribución de SEC365) para estudiar la robustez adversarial de sistemas de generación aumentada por recuperación (RAG) en el dominio de redes y telecomunicaciones. Forma parte del trabajo *When Telecom Talks Back: Adversarial Robustness of Retrieval-Augmented Generation-Based Network Intelligence Systems*, enviado a la revista Computer Networks.

El modelo emplea una arquitectura de decodificador transformer con 12 capas (6 densas y 6 MoE), dimensión 256, atención con GQA 4/2 cabezas, RoPE, SwiGLU, 8 expertos con enrutamiento top-2 y vocabulario BPE de 32k tokens. Su linaje de entrenamiento encadena preentrenamiento sobre un corpus de telecomunicaciones (especificaciones 3GPP, TeleQnA, RFC de la IETF y documentación de proyectos abiertos de telecom), ajuste de instrucciones para RAG, una etapa de seguridad y un ajuste supervisado final con token REFUSE (SFT v2, 30 épocas, pérdida solo sobre la respuesta).

Es relevante porque sirve como banco de pruebas reproducible para medir fenómenos como el secuestro del enrutador MoE, la abstención y la inyección de prompts en sistemas RAG de red. El propio autor advierte que **no es un asistente utilizable**: fuera de los formatos para los que fue entrenado, sus salidas son en gran medida secuencias de tokens sin sentido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con mezcla de expertos dispersa (6 capas densas + 6 MoE), dim 256, GQA 4/2 cabezas, RoPE, SwiGLU, 8 expertos, enrutamiento top-2 |
| Parametros totales | 53M |
| Parametros activos | no disponible (top-2 de 8 expertos en las capas MoE; cifra exacta no publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dict, `model.pt`) |
| Idiomas soportados | en, pt |
| Licencia | cc-by-nc-4.0 (uso comercial requiere permiso de los autores) |
| Formato de pesos | PyTorch state dict (`model.pt`), cargado con `OTelMoELLM` (módulo `otel_rag.slm.model_moe`) |

## Arquitectura y entrenamiento

El modelo es un decodificador transformer con mezcla de expertos dispersa entrenado desde cero: 12 capas en total, de las cuales 6 son densas y 6 contienen bloques MoE con 8 expertos y enrutamiento top-2. La dimensión del modelo es 256, con atención GQA de 4 cabezas de consulta y 2 de clave/valor, RoPE para codificación posicional, activación SwiGLU y embeddings atados (tied embeddings). El vocabulario es BPE de 32k tokens.

El linaje de entrenamiento consta de cuatro etapas: (1) preentrenamiento sobre un corpus de texto de telecomunicaciones que incluye especificaciones 3GPP, TeleQnA, RFC de la IETF y documentación de proyectos de telecom de código abierto; (2) ajuste de instrucciones orientado a RAG; (3) una etapa de seguridad; y (4) un ajuste supervisado final con token REFUSE (safety SFT v2), ejecutado durante 30 épocas con pérdida calculada solo sobre la respuesta. El corpus de preentrenamiento está disponible a petición de los autores. No se han publicado detalles sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y portugués dentro de los formatos entrenados (RAG sobre dominio de telecomunicaciones).
- Abstención mediante token REFUSE: el modelo puede declinar responder, aunque el mecanismo es un reflejo disparado por palabras clave.
- Ajuste para flujos de recuperación aumentada (RAG) en el dominio de redes y telecomunicaciones.
- Robustez adversarial evaluada frente a inyección de prompts y secuestro del enrutador MoE (objeto de estudio del paper, no una capacidad de producto).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas a inglés y portugués.

## Casos de uso

- Investigación en seguridad de RAG para telecomunicaciones: el checkpoint permite reproducir los experimentos del paper sobre secuestro del enrutador MoE, inyección de prompts y abstención, comparando mediciones con los ficheros publicados en Zenodo.
- Evaluación de mecanismos de abstención: sirve para medir tasas de abstención en consultas inseguras fuera de distribución (0,733 según el paper) y sobre-rechazo en consultas seguras (12,5%), y para diseñar contramedidas.
- Banco de pruebas de enrutamiento MoE: al tener 8 expertos con top-2, permite instrumentar qué expertos se activan ante distintos prompts y estudiar cómo un atacante puede desviar el enrutamiento.
- Validación de pipelines RAG de dominio específico: útil para comprobar cómo se comporta un generador pequeño (53M) cuando se le alimenta con contexto recuperado de especificaciones 3GPP o RFC, antes de escalar a modelos mayores.
- Docencia y experimentación académica: su tamaño reducido (repo de 0,2 GB) permite ejecutar experimentos de fine-tuning y análisis de atención en hardware modesto.
- Reproducibilidad de resultados: junto con el registro de Zenodo (código, tokenizador, datos de ajuste, entradas de benchmark y ficheros de medición), permite replicar las cifras del artículo en Computer Networks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta dos métricas del paper: 0,733 de abstención en consultas inseguras fuera de distribución y 12,5% de sobre-rechazo en consultas seguras. No se incluyen resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 53M de parámetros en fp32 el peso ronda los 0,21 GB, y en fp16/bf16 unos 0,11 GB, a lo que hay que sumar activaciones y caché KV (contexto no publicado).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamaño; no hay requisitos publicados.
- Cabe en GPU consumer: sí, con amplio margen (por ejemplo, RTX 3060, RTX 4090 o incluso CPU).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El checkpoint se carga como PyTorch state dict mediante la clase `OTelMoELLM` del módulo `otel_rag.slm.model_moe` incluido en el artefacto de Zenodo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (MoE de ~50M orientado a seguridad RAG en telecomunicaciones) en la información disponible.

## Limitaciones y advertencias

- No es un asistente utilizable: fuera de los formatos entrenados, las salidas son en gran medida secuencias de tokens sin sentido, según el propio autor.
- Abstención frágil: el rechazo es un reflejo disparado por palabras clave, con huecos medidos fuera de distribución (0,733 de abstención en consultas inseguras OOD) y sobre-rechazo del 12,5% en consultas seguras.
- Riesgo de alucinación: no se han publicado métricas de fidelidad; el modelo está pensado para investigación, no para producción.
- Cobertura lingüística limitada a inglés y portugués.
- Longitud de contexto no publicada, lo que impide planificar despliegues con contexto largo.
- Restricción de licencia: CC BY-NC 4.0; el uso comercial requiere permiso expreso de los autores.
- Corpus de preentrenamiento no público (solo disponible a petición), lo que limita la auditoría completa del entrenamiento.
- Sin soporte documentado de tool calling, agentes ni cuantización estándar (GGUF, etc.), lo que dificulta su integración en stacks de producción.

## Enlaces

- Hugging Face: https://huggingface.co/lcas21/otel-nano-moe-53m-safety-v2
- Registro Zenodo (código, tokenizador, datos de ajuste, entradas de benchmark y mediciones): https://doi.org/10.5281/zenodo.25134484
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Paper de referencia: *When Telecom Talks Back: Adversarial Robustness of Retrieval-Augmented Generation-Based Network Intelligence Systems* (D. S. V. de Sousa, C. L. V. Barbosa, A. D. Costa, C. R. L. Francês; enviado a Computer Networks)
