# leonoxo/MiST-30B-A3B-NVFP4

## Resumen

MiST-30B-A3B-NVFP4 es una versión cuantizada y optimizada para despliegue del modelo dreamgroup/MiST-30B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 30B parámetros totales y aproximadamente 3B activos por token, orientado a instrucciones, tool calling y consultas de investigación en ciberseguridad. La cuantización NVFP4 (W4A16) se ha aplicado con NVIDIA ModelOpt sobre los pesos lineales y de atención, manteniendo las activaciones en FP16 para preservar la fidelidad en instrucciones y el uso de herramientas. El checkpoint está publicado por el usuario leonoxo bajo licencia Apache-2.0.

La relevancia del modelo reside en su perfil de despliegue: al comprimir los pesos a 4 bits, se reduce drásticamente la presión sobre el ancho de banda de memoria, que es el coste dominante en la inferencia de arquitecturas MoE. Según la model card, el modelo alcanza 77,8 tok/s de media en el benchmark GB10 con vLLM, lo que lo sitúa como una opción para inferencia local o de borde con latencia baja y endpoints compatibles con OpenAI.

El repositorio ocupa 21,5 GB y contiene pesos en safetensors con cuantización de 8 bits según los tags de Hugging Face, si bien la model card describe el esquema como NVFP4 (4 bits en pesos). El modelo base emplea la arquitectura nemotron_h y está etiquetado para inglés. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (nemotron_h), 30B total / ~3B activos por forward pass |
| Parámetros totales | 16.145.720.768 (según safetensors); la model card declara 30B totales |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 16.384 tokens (configurado en el recipe de vLLM como `--max-model-len`) |
| Tipos de cuantización | NVFP4 (W4A16): pesos 4 bits no uniformes, activaciones FP16; KV cache FP8 en el recipe recomendado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 21,5 GB) |

## Arquitectura y entrenamiento

El modelo base dreamgroup/MiST-30B-A3B es un transformer MoE con 30B parámetros totales y aproximadamente 3B activos por token, lo que permite alta capacidad con un coste de cómputo y memoria reducido, adecuado para servir en configuraciones de una sola GPU. La arquitectura se etiqueta como nemotron_h y está orientada a instrucciones, tool calling y consultas de seguridad.

La cuantización aplicada es NVFP4 en esquema W4A16: pesos de 4 bits no uniformes con escalado por canal y activaciones FP16 con escalado por tensor, siguiendo los valores por defecto de NVIDIA ModelOpt para backbones MoE. La receta de reproducción usa `opt_quant` con un dataset wikitext de 50.000 tokens objetivo y un fichero `compression.yml` que habilita la cuantización de las capas `Linear`. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y seguimiento de instrucciones, heredados del modelo base.
- Tool calling y function calling, con parser `hermes` en vLLM y soporte de `--enable-auto-tool-choice`.
- Consultas de investigación en ciberseguridad, según la orientación declarada del modelo base.
- Razonamiento multi-turno dentro de la ventana de contexto de 16.384 tokens.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente de ciberseguridad en local: el modelo puede responder consultas de investigación y análisis de amenazas en un despliegue de una sola GPU, manteniendo los datos dentro de la infraestructura del cliente gracias a su formato NVFP4 de bajo consumo de VRAM.
- Automatización de tool calling en pipelines de seguridad: con el parser `hermes` y `--enable-auto-tool-choice`, se puede integrar en flujos que consulten APIs de inteligencia de amenazas, gestores de tickets o sistemas SIEM mediante funciones estructuradas.
- Atención al cliente técnica multi-turno: la ventana de 16.384 tokens permite mantener conversaciones con historial extenso y documentación adjunta, con latencias de aproximadamente 12,9 ms por token en el benchmark GB10.
- Inferencia de borde o en estaciones de trabajo: el checkpoint de 21,5 GB y la cuantización W4A16 permiten desplegarlo en GPUs de gama alta para consumo con vLLM, reduciendo el coste de memoria frente al modelo en FP16.
- Generación asistida de código y scripts de automatización: el modelo puede producir fragmentos de código y comandos en el contexto de tareas de seguridad, integrándose en herramientas de desarrollo mediante el endpoint compatible con OpenAI.
- Coexistencia de múltiples modelos en una misma GPU: la receta con `--gpu-memory-utilization 0.28` y KV cache FP8 está pensada para compartir una tarjeta Hopper con otra carga de trabajo, lo que facilita entornos de desarrollo con varios servicios de IA.
- Prototipado rápido de agentes: el soporte de tool calling y la baja latencia permiten construir agentes de varios pasos para tareas de clasificación, extracción y enriquecimiento de datos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de throughput en el benchmark GB10 con vLLM:

| Secuencia | Prompt (tokens) | Generación (tokens) | Throughput (tok/s) | Latencia (ms/token) |
|---|---|---|---|---|
| GB10-short | 256 | 256 | 81,3 | 12,3 |
| GB10-medium | 2048 | 512 | 78,4 | 12,8 |
| GB10-long | 8192 | 1024 | 74,1 | 13,5 |
| GB10 (agregado) | 3668 | 621 | 77,8 | 12,9 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 21,5 GB en safetensors; con cuantización NVFP4 y overhead de activaciones y KV cache, se estima un consumo en torno a 24-30 GB, aunque no se dispone de una cifra oficial.
- GPU recomendadas: tarjetas Hopper (H100, H200) y GB10 según la model card; el recipe de co-existencia reserva 0,28 de una tarjeta de 119,6 GiB (~33,5 GiB).
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (24 GB) en la información disponible; el tamaño del checkpoint sugiere que podría requerir más VRAM que la disponible en una 4090 para el conjunto completo.
- Opciones de despliegue: vLLM es el stack recomendado y documentado; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 77,8 tok/s agregados y 12,9 ms/token en GB10 con la receta de producción; el pool de KV cache FP8 mide 385.024 tokens, permitiendo cuatro peticiones concurrentes de 16.384 tokens ocupando aproximadamente el 17 % del pool.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiST-30B-A3B-NVFP4 | 30B total / ~3B activos | 16.384 | NVFP4 (W4A16) | Apache-2.0 | Hugging Face |
| dreamgroup/MiST-30B-A3B | 30B total / ~3B activos | no disponible | FP16 (modelo base) | Apache-2.0 | Hugging Face |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con otras alternativas concretas de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 puede reducir ligeramente la precisión en contextos largos frente al modelo base en FP16, según advierte la propia model card.
- El modelo está orientado al inglés; no se documentan capacidades en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- No se han publicado evaluaciones de sesgos ni de seguridad del modelo cuantizado.
- La model card indica que este checkpoint es un producto de compresión del modelo base y no debe redistribuirse como sustituto equivalente en pesos.
- El uso comercial está permitido por la licencia Apache-2.0, pero se recomienda validar métricas downstream antes de producción, tal como señala el autor.
- El recipe de vLLM con `--gpu-memory-utilization 0.28` está pensado para co-existencia con otra carga; un despliegue exclusivo puede requerir ajustar este valor a 0,50-0,60.
- No se dispone de información sobre el proceso de entrenamiento del modelo base (datos, RLHF/DPO) ni sobre su robustez frente a ataques adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leonoxo/MiST-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/dreamgroup/MiST-30B-A3B
- NVIDIA ModelOpt: no disponible en la información proporcionada
- vLLM: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
