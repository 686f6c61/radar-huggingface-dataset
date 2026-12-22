# cglab-org/NemoChonk-Nano-95B-Warp2-EXL3

## Resumen

NemoChonk-Nano-95B-Warp2-EXL3 es una cuantizacion mixta por experto (Per-Expert Mixed-Bit EXL3) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario cglab-org en Hugging Face. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 95.000 millones de parametros nominales y aproximadamente 7.000 millones de parametros activos por token, segun se deduce de la nomenclatura "95B-A7B" del identificador del modelo base.

La cuantizacion emplea un esquema de precision mixta que asigna bits por componente y por experto: 4,0 bpw para atencion, FFN densa, expertos compartidos y proyecciones latentes; 6,0 bpw para la cabeza LM; y una distribucion en tres niveles para los 512 expertos enrutados por capa (25 % a 3,0 bpw, 35 % a 2,0 bpw y 40 % a 1,5 bpw), con una media ponderada de 2,12 bpw y un tamano aproximado de 26 GiB. El objetivo es reducir el peso del modelo lo suficiente para que quepa en una unica GPU de 32 GB sin descargar expertos a memoria principal ("0 % Cold-MoE"), manteniendo los 512 expertos enrutados sin poda.

El modelo se publica bajo la licencia mistral-5-ecosystem-open-weight-license y esta marcado como "under-evaluation", con evaluaciones en curso sobre TEB 3.3.1 Hardmode y gBench (LCB-150, CRUXEval, IFEVAL, MMLU-Pro). Es relevante ahora porque demuestra una tecnica de cuantizacion agresiva especifica para MoE que permite desplegar modelos de ~95B en hardware de consumo profesional (una sola GPU de 32 GB) sin eliminar expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 512 expertos enrutados por capa; cuantizacion EXL3 de precision mixta por experto |
| Parametros totales | 95B nominales en el modelo base (13.704.920.287 parametros en los pesos cuantizados publicados) |
| Parametros activos | ~7B (segun la nomenclatura "A7B" del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixed-bit: 4,0 bpw (atencion, FFN densa, expertos compartidos, proyecciones latentes), 6,0 bpw (LM head), 3,0/2,0/1,5 bpw por nivel de experto enrutado; media 2,12 bpw |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI con 512 expertos enrutados por capa y aproximadamente 7.000 millones de parametros activos por token sobre un total nominal de 95.000 millones. La cuantizacion EXL3 aplicada es una tecnica de cuantizacion de precision mixta que opera a nivel de experto individual: dentro de cada capa, los 512 expertos se clasifican en tres niveles de bitwidth (top 25 % a 3,0 bpw, 35 % intermedio a 2,0 bpw y 40 % "frio" a 1,5 bpw) segun un criterio de saliencia que combina siete dominios: codigo, tool-calling y razonamiento. Los componentes no expertos (atencion, FFN densa, expertos compartidos y proyecciones latentes) se mantienen a 4,0 bpw y la cabeza LM a 6,0 bpw.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo tecnicas de RLHF o DPO. La model card no documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El modelo se encuentra en estado "under-evaluation", con evaluaciones en curso sobre TEB 3.3.1 Hardmode y gBench (LCB-150, CRUXEval, IFEVAL, MMLU-Pro).

## Capacidades

- Generacion de texto en el modelo base; las capacidades especificas de la cuantizacion no se detallan en la informacion disponible.
- Razonamiento y matemeticas: el modelo base es un MoE con ~7B de parametros activos, orientado presumiblemente a tareas de razonamiento, aunque no hay confirmacion explicita en la model card.
- Codigo: la clasificacion de saliencia de los expertos incluye "7-domain coding", lo que sugiere capacidad de generacion de codigo, aunque no se documentan resultados.
- Tool calling / function calling: mencionado explicitamente como dominio de saliencia en la cuantizacion.
- Agentes y razonamiento multi-paso: mencionado como dominio de saliencia ("reasoning").
- Capacidades multilingues: no disponibles (no se listan idiomas soportados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Despliegue de un modelo MoE de ~95B en una unica GPU de 32 GB: la cuantizacion a 2,12 bpw con ~26 GiB permite ejecutar el modelo completo (con los 512 expertos enrutados) en hardware como una RTX 5090 o una A6000/A40 de 32 GB, sin necesidad de descargar expertos a RAM ("0 % Cold-MoE").
- Generacion de codigo en produccion: el modelo base y la clasificacion de saliencia incluyen dominios de codigo; puede integrarse en pipelines de generacion asistida, aunque su estado "under-evaluation" desaconseja uso productivo sin validacion previa.
- Agentes con tool calling: la cuantizacion preserva expertos de tool-calling y razonamiento, lo que permite usar el modelo en flujos de agentes con llamadas a funciones, siempre que se valide el impacto de la cuantizacion agresiva (1,5-2,0 bpw en expertos frios).
- Evaluacion e investigacion de tecnicas de cuantizacion MoE: el modelo sirve como caso de estudio para medir el impacto de la cuantizacion mixta por experto (2,12 bpw) frente a cuantizaciones uniformes, comparando resultados en TEB 3.3.1 Hardmode y gBench.
- Razonamiento multi-paso en entornos con VRAM limitada: al caber en 32 GB, permite experimentar con cadenas de razonamiento y agentes en estaciones de trabajo de un solo GPU.
- Servicio de inferencia autoalojado con vLLM/TGI: si el formato EXL3 y el custom_code son compatibles con el backend elegido, permite servir un modelo de ~95B con ~7B activos en un nodo de una GPU, reduciendo costes frente a despliegues multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo esta "under evaluation" con TEB 3.3.1 Hardmode y gBench (LCB-150, CRUXEval, IFEVAL, MMLU-Pro), pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: ~26 GiB para los pesos cuantizados (2,12 bpw), mas overhead de activaciones y KV cache; la model card afirma que cabe en 1 GPU de 32 GB con "0 % Cold-MoE".
- GPU recomendadas: RTX 5090 (32 GB), A6000 (48 GB), A40 (48 GB), L40S (48 GB); cualquier GPU con 32 GB o mas de VRAM.
- Cabe en consumer GPU: si, en GPU de consumo con 32 GB (RTX 5090); no cabe en GPU de 24 GB (RTX 4090, RTX 3090) sin descarga de expertos o cuantizacion adicional.
- Opciones de despliegue: no disponibles en la informacion proporcionada; el formato EXL3 con custom_code puede requerir backends especificos (no confirmado si vLLM, llama.cpp, Ollama o TGI soportan EXL3).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-Warp2-EXL3 | 95B nominales, ~7B activos (13,7B en pesos cuantizados) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (cglab-org), under-evaluation |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B nominales, ~7B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de ~95B MoE cuantizadas a ~2-3 bpw | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Estado "under-evaluation": no hay resultados de benchmarks publicados; no se recomienda su uso en produccion sin validacion previa.
- Cuantizacion agresiva: los expertos "frios" (40 % de los 512 por capa) se cuantizan a 1,5 bpw y los intermedios a 2,0 bpw, lo que puede degradar la calidad en dominios no representados en la clasificacion de saliencia.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion a baja precision puede incrementarlo.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingue.
- Longitud de contexto: no disponible.
- Licencia: mistral-5-ecosystem-open-weight-license; restricciones de uso comercial no detalladas en la informacion proporcionada, pero se trata de una licencia "other" que debe revisarse antes de uso comercial.
- Compatibilidad de despliegue: el formato EXL3 con custom_code puede no ser compatible con backends estandar (vLLM, llama.cpp, Ollama, TGI); no confirmado.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/cglab-org/NemoChonk-Nano-95B-Warp2-EXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/cglab-org/NemoChonk-Nano-95B-Warp2-EXL3/blob/main/LICENSE.md
