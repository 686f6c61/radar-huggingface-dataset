# dymoo/Qwen4-35B-A3B-ROCmFPx

## Resumen

Qwen4-35B-A3B-ROCmFPx es una colección de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario dymoo bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de una reempaquetación optimizada del modelo original de Qwen mediante una técnica propia denominada ROCmFPx (v3.1), que combina formatos de punto flotante de baja precisión con una asignación de bits guiada por sensibilidad por tensor. El objetivo es reducir el peso del modelo manteniendo una degradación mínima en perplejidad y divergencia KL respecto al original en BF16.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.896.263.296 parámetros totales y, según el nombre, aproximadamente 3.000 millones de parámetros activos por token. La model card menciona además componentes SSM (ssm_conv1d, ssm_alpha/beta) y mecanismos de Hyper-Connections de cuatro flujos, lo que apunta a una arquitectura híbrida. Los ficheros publicados ocupan entre 13,98 GB y 21,95 GB según la variante de cuantización, con valores de bits por peso (BPW) entre 3,11 y 4,89.

La relevancia de esta ficha es doble: por un lado, documenta una familia de cuantizaciones GGUF pensadas para ejecución en hardware ROCm (aunque los ficheros son compatibles con motores GGML estándar); por otro, sirve como referencia de cómo se evalúa una cuantización con métricas objetivas de divergencia KL y perplejidad a dos longitudes de contexto (512 y 4096 tokens). La información disponible proviene exclusivamente de la model card del autor; el modelo base Qwen4-35B-A3B no aporta aquí más datos que los derivados de sus metadatos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con componentes SSM y Hyper-Connections de 4 flujos (según model card) |
| Parametros totales | 35.896.263.296 (~35,9 mil millones) |
| Parametros activos | ~3 mil millones (deducido del nombre A3B; no confirmado en la model card) |
| Longitud de contexto | Evaluado a 512 y 4096 tokens; máximo nativo no disponible |
| Tipos de cuantizacion | ROCmFP4-STRIX (4,8883 BPW), ROCmFP4-FAST (4,6778 BPW), ROCmFP3 (4,06 BPW), ROCmFP2 (3,11 BPW), MXFP4 de referencia (4,6759 BPW) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos base también Apache-2.0) |
| Formato de pesos | GGUF (tipos GGML 100/101/102/104/107, con tensores .scale F32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, según los indicios de la model card, un transformer con mezcla de expertos (MoE) que incorpora capas de estado espacio-temporal (SSM) y conexiones residuales de cuatro flujos denominadas Hyper-Connections. La nomenclatura de tensores presente en la receta de cuantización (ffn_gate_inp, ffn_gate_inp_shexp, ffn_down_exps, ssm_conv1d, ssm_alpha/beta, blk.1.ple_key/ple_value, indexer QSA) confirma una arquitectura híbrida con atención y componentes recurrentes/selectivos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta ficha no está en el entrenamiento, sino en el proceso de cuantización. ROCmFPx v3.1 aplica una asignación de precisión guiada por sensibilidad: fija en F32 los tensores críticos (ffn_gate_inp, ffn_gate_inp_shexp, ssm_conv1d y todas las normas), mantiene en BF16 blk.1.ple_key/ple_value y el indexer QSA, y reserva Q8_0 para las Hyper-Connections, output.weight y ssm_alpha/beta. Además, promueve a Q6_0_ROCMFPX el pico de ffn_down_exps en las capas 20 a 29 (patrón en U invertida). Cada tensor ROCmFPx lleva un tensor compañero .scale en F32, y todos los ficheros se validan bloque a bloque con auditoría de integridad UE4M3 y verificación de que ningún tensor no experto se filtre a formatos ROCmFPx. La evaluación se hace dequantizando a FP16 con 0 ULP y comparando contra una línea base BF16 idéntica.

## Capacidades

- Generación de texto conversacional: el tag conversational y la compatibilidad con endpoints indican uso previsto en diálogo multi-turno.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4, no detalladas en la model card.
- Generación de código: presumible en la familia Qwen, aunque no se documenta explícitamente en esta ficha.
- Soporte de contexto largo: evaluado hasta 4096 tokens con métricas de divergencia KL; el máximo real del modelo base no se especifica.
- Tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: no disponible el listado de idiomas.
- Modo thinking: no mencionado en la model card.

## Casos de uso

- Despliegue en hardware AMD con ROCm: los ficheros están construidos con la rama qwen4 de ROCmFPX y tipos GGML compatibles, lo que permite ejecutar el modelo en GPUs AMD con aceleración ROCm sin recurrir a CUDA.
- Inferencia en GPUs de consumo con 24 GB de VRAM: la variante ROCmFP4-FAST ocupa 21,0 GB y cabe en una RTX 4090 o una L4, lo que facilita prototipado local de un MoE de 35,9 mil millones de parámetros.
- Servicios de chat con contexto medio: con ventana de 4096 tokens verificada y perplejidad de 5,9762 en c4096, es adecuado para asistentes conversacionales que no requieran documentos muy largos.
- Evaluación comparativa de cuantizaciones: el conjunto de métricas KLD y PPL a dos contextos permite medir el impacto real de cada nivel de compresión antes de elegir uno para producción.
- Pipelines de investigación en cuantización: la receta detallada (tensores fijados, patrón L20-29, escalas F32) sirve como referencia reproducible para experimentos con otras arquitecturas MoE.
- Despliegue en entornos con presupuesto de memoria ajustado: la variante ROCmFP2 de 13,98 GB permite ejecutar el modelo en GPUs de 16 GB, a costa de una KLD de 0,214 en c512.
- Integración en motores GGML estándar: al ser GGUF engine-agnostic, puede cargarse en llama.cpp, Ollama u otros motores compatibles con los tipos 100/101/102/104/107.

## Benchmarks y rendimiento

Datos publicados en la model card. Línea base BF16: c512 PPL = 6,1370; c4096 PPL = 5,9508. KLD menor es mejor; Top-1 mayor es mejor.

| Fichero | Version | Tamano | BPW | KLD c512 | KLD c4096 | PPL c4096 | Top-1 c4096 |
|---|---|---:|---:|---:|---:|---:|---:|
| SG-ROCmFP4-STRIX | v3.1 | 21,952 GB | 4,8883 | 0,06262 | 0,04720 | 6,0246 | 91,28% |
| SG-ROCmFP4-FAST | v3.1 | 21,006 GB | 4,6778 | 0,06714 | 0,05181 | 5,9762 | 90,42% |
| SG-MXFP4 (referencia) | — | 20,998 GB | 4,6759 | 0,09037 | 0,07147 | no disponible | no disponible |
| SG-ROCmFP3 | v2 | 18,25 GB | 4,06 | 0,097 | no disponible | no disponible | no disponible |
| SG-ROCmFP2 | v2 | 13,98 GB | 3,11 | 0,214 | no disponible | no disponible | no disponible |

Comparaciones destacadas por el autor: ROCmFP4-FAST (4,6778 BPW) mejora a MXFP4 estándar al mismo BPW en 0,0232 (c512) y 0,0197 (c4096) de KLD. ROCmFP4-STRIX (4,8883 BPW) supera a Unsloth UD-IQ4_XS tanto en c512 (0,06262 frente a 0,06331) como en c4096 (0,04720 frente a 0,04755).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 14 GB (ROCmFP2) y 22 GB (ROCmFP4-STRIX) solo para pesos; añadir overhead de contexto KV y buffers del motor.
- GPUs recomendadas: AMD con soporte ROCm (el autor cita NVIDIA A100-SXM4-40GB y L4 24GB para la construcción); en NVIDIA, A100, H100, L4 y RTX 4090 son suficientes para las variantes de 4 bits.
- ¿Cabe en GPU de consumo? Sí: ROCmFP4-FAST (21,0 GB) y ROCmFP4-STRIX (22,0 GB) caben en RTX 4090 (24 GB) y L4 (24 GB). ROCmFP2 (14,0 GB) cabe en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp y motores GGML compatibles con los tipos 100/101/102/104/107; Ollama si soporta dichos tipos; el autor indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles. El ledger de cómputo reporta 6,85 horas totales de GPU (2,00 h en A100 para v2 y 4,85 h en L4 para v3.1), pero no mide inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROCmFPx (este) | 35,9 mil M (MoE) | 4096 evaluado | ROCmFP4/FP3/FP2 GGUF | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35,9 mil M (MoE) | no disponible | BF16 safetensors | Apache-2.0 | Hugging Face |
| Unsloth UD-IQ4_XS (referencia del autor) | 35,9 mil M | no disponible | IQ4_XS GGUF | Apache-2.0 (heredada) | Hugging Face |
| MXFP4 estándar (referencia del autor) | 35,9 mil M | no disponible | MXFP4 GGUF | Apache-2.0 (heredada) | Hugging Face |

La comparación se limita a las alternativas citadas en la propia model card, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Qwen4-35B-A3B, no analizados aquí.
- Riesgo de alucinación: no evaluado; las métricas publicadas miden fidelidad distribucional (KLD, PPL), no veracidad factual.
- Limitaciones de contexto: la validación solo cubre 512 y 4096 tokens; el comportamiento más allá de 4096 no está verificado en esta ficha.
- Idiomas: no se especifica la cobertura lingüística, lo que impide garantizar calidad multilingüe.
- Licencia: Apache-2.0 permite uso comercial, pero los pesos base siguen sujetos a la licencia de Qwen/Qwen4-35B-A3B (también Apache-2.0 según la model card).
- Compatibilidad de motores: los tipos GGML 100/101/102/104/107 son específicos de ROCmFPx; motores que no los implementen no podrán cargar los ficheros.
- Variantes v2 (ROCmFP3 y ROCmFP2): solo tienen métrica KLD a c512 y no se han reevaluado con la receta v3.1; su calidad a contexto 4096 es desconocida.
- Reproducibilidad: la receta depende de la rama qwen4 del repositorio ROCmFPX y de la variable LLAMA_ROCMFPX_TENSOR_SCALE=1; cambios aguas arriba pueden afectar a la build.
- Ausencia de datos de tool calling, agentes y modo thinking: no se puede confirmar su soporte sin pruebas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dymoo/Qwen4-35B-A3B-ROCmFPx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Colección del autor (Open Speculative & Quantization Suite): https://huggingface.co/collections/dymoo/qwen4-35b-a3b-open-speculative-and-quantization-suite-6b1320b154a19681daddba0f
- Modelo de sensibilidad del autor: https://huggingface.co/dymoo/Qwen4-35B-A3B-Sensitivity
