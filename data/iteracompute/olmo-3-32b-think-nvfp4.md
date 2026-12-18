# IteraCompute/Olmo-3-32B-Think-NVFP4

## Resumen

Olmo-3-32B-Think-NVFP4 es una versión cuantizada en NVFP4 (W4A16) del modelo de razonamiento allenai/Olmo-3-32B-Think, publicada por IteraCompute. Se trata de un transformer denso de 32B parámetros con 64 capas, orientado a razonamiento científico y matemático de cadena larga, que conserva el modo de pensamiento ("thinking") del modelo original. La cuantización reduce el tamaño de los pesos de 60,04 GiB en BF16 a 18,26 GiB, una compresión del 69,6 %, lo que permite desplegarlo en una única GPU de 24–32 GB (RTX 5090, RTX 4090 o L4).

La relevancia de esta build radica en que mantiene en BF16 nativo los módulos sensibles: embeddings y `lm_head` sin atar (100K), las QK-Norms de las 64 capas y las RMSNorms posteriores a cada capa. IteraCompute reporta un SQNR medio de 20,453 dB (mínimo 20,34 dB) sobre las 448 proyecciones cuantizadas, con escalas FP8-E4M3 por bloque y `group_size=16`. El modelo base es de código abierto bajo Apache-2.0, con soporte declarado para inglés, chino y multilingüe, y está empaquetado para servirse con vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Olmo3ForCausalLM), 64 capas, con QK-Norms y RMSNorms post-capa |
| Parámetros totales | 32B (según el nombre del modelo base; recuento de parámetros no verificado en la información disponible) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 E2M1 con `group_size=16`, escalas FP8-E4M3 por bloque y `weight_global_scale` FP32 co-fusionada; esquema W4A16; módulos sensibles en BF16 nativo |
| Idiomas soportados | inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 1.603 tensores), compatible con `compressed-tensors` y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32B parámetros y 64 capas, con QK-Norms en cada capa de atención y RMSNorms posteriores a cada capa, lo que aporta estabilidad en cadenas de atención profundas. El modelo declara un modo de razonamiento ("thinking") mediante etiquetas think, orientado a tareas científicas y matemáticas de cadena larga.

Esta build concreta no reentrena el modelo: parte del commit fijado `f2edda15216e738ef2bb73771e11890e152b2112` de allenai/Olmo-3-32B-Think y aplica cuantización por streaming reproducible. Se cuantizan 448 proyecciones elegibles (16,35 GiB) y se preservan 1,92 GiB en BF16/FP32 nativo. Los `weight_global_scale` de NVFP4 están co-fusionados de forma bit-idéntica entre `q_proj`/`k_proj`/`v_proj` y entre `gate_proj`/`up_proj`, lo que evita avisos al cargar en vLLM. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento de cadena larga con modo "thinking" (etiquetas think).
- Razonamiento matemático y científico, objetivo declarado del modelo base.
- Generación de código y tareas de razonamiento estructurado (capacidad heredada del modelo base; sin benchmarks publicados en esta ficha).
- Soporte multilingüe: inglés, chino y otros idiomas (etiqueta `multilingual`).
- Conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Compatibilidad con vLLM para despliegue en servidor.
- No se declara soporte de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de varios pasos activando el modo thinking, útil en herramientas educativas o de verificación de demostraciones, siempre que se validen las salidas.
- Investigación científica reproducible: al ser Apache-2.0 y con artefacto de cuantización verificable (SHA256SUMS, `quantization-run.json`), encaja en entornos de investigación que exigen trazabilidad del checkpoint.
- Despliegue en una sola GPU de consumo: con 18,26 GiB de pesos cabe en una RTX 4090 o RTX 5090 de 24 GB, lo que permite servir el modelo en estaciones de trabajo sin clúster.
- Evaluación de cuantización NVFP4: sirve como referencia práctica para medir la degradación de un modelo de razonamiento al pasar de BF16 a W4A16 con protección BF16 en módulos sensibles.
- Servicio de chat multilingüe en inglés y chino: el soporte declarado de ambos idiomas permite atender consultas conversacionales en esos mercados.
- Prototipado con vLLM: al estar empaquetado para vLLM con `compressed-tensors`, se integra directamente en pipelines de inferencia existentes sin conversión adicional.
- Generación de código en entornos con VRAM limitada: aunque no hay benchmarks específicos, el modelo base está orientado a razonamiento, lo que lo hace apto para asistencia de programación en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento reportado es la fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (448 proyecciones) | 20,453 dB |
| SQNR mínimo | 20,34 dB |
| RMSE aproximado | 9,49 % |
| Tamaño de pesos | 18,26 GiB (-69,6 % frente a 60,04 GiB en BF16) |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,26 GiB solo de pesos; con caché KV y overhead de vLLM, el autor indica una GPU de 24–32 GB.
- GPU recomendadas: RTX 5090 (Blackwell, soporte nativo NVFP4), RTX 4090 (24 GB), L4; el autor cita también PRO 6000 y B200 para NVFP4 nativo.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 de 24 GB.
- Opciones de despliegue: vLLM (librería declarada, con `compressed-tensors`); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Alternativa de compatibilidad: la build hermana MXFP4 (17,35 GiB) está pensada para Blackwell con Marlin, Ampere/Hopper y AMD ROCm.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Olmo-3-32B-Think-NVFP4 | 32B (denso) | no disponible | NVFP4 W4A16, 18,26 GiB | Apache-2.0 | Hugging Face, vLLM |
| allenai/Olmo-3-32B-Think (BF16) | 32B (denso) | no disponible | BF16, 60,04 GiB | Apache-2.0 | Hugging Face |
| IteraCompute/Olmo-3-32B-Think-MXFP4 | 32B (denso) | no disponible | MXFP4, 17,35 GiB | Apache-2.0 | Hugging Face |

La diferencia principal entre las tres variantes es el formato de cuantización y el hardware objetivo: NVFP4 prioriza fidelidad (SQNR 20,45 dB) en Blackwell; MXFP4 prioriza versatilidad entre fabricantes con menor SQNR (18,96 dB); BF16 es la referencia sin pérdida pero requiere 80 GB o varias GPU.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión (RMSE aproximado del 9,49 % en las proyecciones cuantizadas); no se han publicado evaluaciones de tareas que cuantifiquen el impacto en razonamiento.
- Riesgo de alucinación inherente a modelos de razonamiento; no hay datos específicos de esta build.
- El soporte multilingüe está declarado para inglés y chino; el rendimiento en otros idiomas no está verificado.
- La longitud de contexto no está documentada en la información disponible, lo que limita su planificación en producción.
- NVFP4 requiere hardware Blackwell para máximo rendimiento; en Ampere/Hopper puede no haber kernels nativos y recurrirse a emulación o a la build MXFP4.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas aquí; conviene revisar la model card de allenai/Olmo-3-32B-Think.
- El recuento de parámetros no está verificado en la información proporcionada; el tamaño de 32B proviene del nombre del modelo.
- No se declara soporte de tool calling ni de agentes; no asumir esas capacidades en producción.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/IteraCompute/Olmo-3-32B-Think-NVFP4
- Modelo base: https://huggingface.co/allenai/Olmo-3-32B-Think
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Olmo-3-32B-Think-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
