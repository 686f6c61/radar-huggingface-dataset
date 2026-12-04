# mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-GGUF

## Resumen

Cyber-Tiel-Neuromancer-27B-A3B-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo Cyber-Tiel-Neuromancer-27B-A3B, publicado por el usuario mradermacher en Hugging Face. El modelo base, alojado en la cuenta ManniX-ITA, es una variante de 27B de parámetros totales con arquitectura de mezcla de expertos (MoE), según se deduce del sufijo "A3B" (aproximadamente 3B parámetros activos por token) y del recuento real de parámetros en safetensors (26.213.016.704). Este repositorio no introduce ningún entrenamiento nuevo: su función es ofrecer los pesos ya convertidos y cuantizados para su uso con llama.cpp y herramientas compatibles.

La relevancia de esta ficha es limitada pero práctica: permite ejecutar en hardware de consumo un modelo MoE de ~26B con un coste de cómputo por token cercano al de un modelo de ~3B activos, algo especialmente atractivo para inferencia local. El repositorio ocupa 88,6 GB e incluye múltiples niveles de cuantización (desde Q2_K hasta Q8_0 y F16), lo que cubre desde despliegues muy ajustados de memoria hasta usos que requieren mayor fidelidad numérica.

No se dispone de información sobre la licencia, los idiomas soportados, el pipeline declarado ni la composición del dataset de entrenamiento del modelo base. La model card del repositorio es puramente técnica y se limita a listar los tipos de cuantización generados y a enlazar el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, inferida del sufijo A3B y del recuento de parámetros; no confirmada en la documentación |
| Parametros totales | 26.213.016.704 (~26,2B) |
| Parametros activos | ~3B (inferido del sufijo A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El repositorio es una conversión a GGUF del modelo Cyber-Tiel-Neuromancer-27B-A3B, generada con la herramienta de cuantización de mradermacher (se observan metadatos como `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, que indican conversión desde pesos Hugging Face y cuantización por tensor). El sufijo "A3B" sugiere una arquitectura MoE con aproximadamente 3.000 millones de parámetros activos por token sobre un total de 26.200 millones, patrón habitual en modelos tipo Mixtral o Qwen-MoE, pero la model card no detalla el número de expertos, la dimensión oculta ni la estrategia de enrutamiento.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta si el modelo base es un fine-tuning de otro modelo o un entrenamiento desde cero; el nombre "Cyber-Tiel-Neuromancer" apunta a un ajuste temático o de rol conversacional, pero no se puede confirmar.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio y el nombre del modelo indican un uso orientado a diálogo, aunque no se detallan capacidades específicas.
- Razonamiento y código: no disponible; no hay evidencia en la documentación de que el modelo base haya sido entrenado o evaluado en estas tareas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en hardware de consumo: gracias a su naturaleza MoE con ~3B parámetros activos, las cuantizaciones Q4_K_M o IQ4_XS permiten ejecutar el modelo en GPUs con 16-24 GB de VRAM o incluso en CPU con suficiente RAM, manteniendo un throughput superior al de un modelo denso de 26B.
- Experimentación con modelos MoE: el repositorio ofrece 12 niveles de cuantización, lo que facilita comparar el impacto de la precisión numérica en la calidad de salida sin necesidad de convertir pesos manualmente.
- Despliegue en entornos con memoria limitada: las variantes Q2_K y Q3_K_S reducen el espacio en disco y RAM a costa de calidad, útiles para prototipos o entornos de CI donde el modelo solo debe responder consultas simples.
- Chat conversacional de rol o temático: si el modelo base mantiene el ajuste implícito en su nombre, podría usarse para asistentes de personaje o narrativa interactiva, aunque sin benchmarks que lo respalden.
- Servido con llama.cpp u Ollama: al ser GGUF, se integra directamente en `llama-server`, Ollama o LM Studio, lo que simplifica la puesta en marcha de un endpoint compatible con la API de OpenAI.
- Evaluación comparativa de cuantizaciones: investigadores que necesiten medir la degradación de perplexity entre Q2_K y Q8_0 sobre un mismo modelo MoE pueden usar este repositorio como base reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, aproximada a partir de los 26,2B parámetros totales):
  - F16: ~52 GB
  - Q8_0: ~28 GB
  - Q6_K: ~21 GB
  - Q5_K_M: ~18 GB
  - Q4_K_M: ~16 GB
  - Q3_K_M: ~13 GB
  - Q2_K: ~10 GB
- GPU recomendadas: A100 40/80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q5_K_M y Q4_K_M; RTX 4080/4070 Ti (16 GB) para Q4_K_M con offload parcial; RTX 3090/4090 para Q6_K.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q4_K_S o IQ4_XS y offload de capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían los safetensors originales.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos, se espera un throughput notablemente superior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Cyber-Tiel-Neuromancer-27B-A3B | ~26,2B | ~3B (inferido) | no disponible | no disponible | GGUF, safetensors |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | ~14,3B | ~2,7B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | ~15,7B | ~2,4B | 32K | DeepSeek License | safetensors, GGUF |

La comparativa es aproximada: no se dispone de datos de contexto, licencia ni rendimiento del modelo evaluado, por lo que solo se puede contrastar el tamaño y el patrón MoE. Frente a Mixtral 8x7B, este modelo tiene menos parámetros totales y muchos menos activos, lo que reduce el coste por token pero probablemente también la calidad. Frente a Qwen1.5-MoE-A2.7B y DeepSeek-V2-Lite, el tamaño es mayor, lo que puede traducirse en mejor capacidad a cambio de más memoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor del modelo base (ManniX-ITA) antes de desplegarlo en producción.
- Idiomas no declarados: no hay garantía de calidad en castellano ni en otros idiomas distintos del inglés, si es que el modelo base fue entrenado principalmente en inglés.
- Riesgo de alucinación: sin benchmarks ni documentación de entrenamiento, no se puede estimar la fiabilidad factual del modelo.
- Contexto desconocido: la longitud de ventana no está documentada, lo que impide planificar casos de uso con documentos largos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad; el modelo base tampoco cuenta con datos de rendimiento publicados en la información disponible.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la coherencia y la calidad de las respuestas; se recomienda Q4_K_M o superior para uso real.
- Conversión de terceros: al ser una cuantización de mradermacher y no del autor original, pueden existir diferencias respecto a los pesos safetensors; verificar la integridad de los archivos antes de usarlos.
- Fecha de creación futura (2026-12-04): el metadato del repositorio es inconsistente con la fecha actual, lo que puede indicar un error de catalogación o un repositorio de prueba.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B
- Perfil del cuantizador: https://huggingface.co/mradermacher
