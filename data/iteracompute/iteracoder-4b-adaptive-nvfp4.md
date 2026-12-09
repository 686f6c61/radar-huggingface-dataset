# IteraCompute/IteraCoder-4B-Adaptive-NVFP4

## Resumen

IteraCoder-4B-Adaptive-NVFP4 es una cuantización de 4 bits en formato NVFP4 del modelo IteraCompute/IteraCoder-4B-Adaptive, desarrollada por IteraCompute. Se trata de un derivado de Qwen/Qwen3.5-4B afinado en dos etapas (LoRA SFT y ORPO) y posteriormente comprimido con la librería compressed-tensors para su despliegue en GPUs NVIDIA Blackwell. El objetivo es reducir el peso del checkpoint un 55 % respecto a BF16 (de 8,68 GiB a 3,91 GiB) manteniendo intactas las partes sensibles del modelo, lo que permite ejecutar un agente de código con visión y tool calling en tarjetas con 8 GB o más de VRAM.

El modelo combina un codificador visual de 27 bloques con un backbone de lenguaje que integra capas Gated-DeltaNet y capas de decodificación especulativa MTP. La cuantización NVFP4 se aplica solo a las 200 matrices lineales del tronco lingüístico (W4A16, group_size=16, escalas de bloque FP8-E4M3 y escalas globales FP32 compartidas con los operadores fusionados de vLLM), mientras que el encoder visual, las puertas de estado DeltaNet, los embeddings, las normas y las capas MTP conservan precisión BF16 nativa.

Es relevante ahora porque demuestra que un modelo de 4,66 mil millones de parámetros orientado a agentes de código y uso de herramientas puede desplegarse en hardware de consumo Blackwell con contexto de 32 768 tokens, sin renunciar a la multimodalidad ni a la decodificación especulativa, y con una pérdida de reconstrucción de pesos de 20,456 dB de SQNR medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated-DeltaNet, codificador visual y capas MTP de decodificación especulativa (base Qwen3.5) |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (configuración recomendada en vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16, group_size=16, escalas de bloque FP8-E4M3 y escalas globales FP32; subsistemas críticos en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (nvfp4-pack-quantized), 1 shard, 1.138 tensores |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5, un transformer híbrido que intercala atención con capas Gated-DeltaNet (un mecanismo de estado recurrente con puertas de decaimiento) y añade un codificador visual de 27 bloques para entrada image-text-to-text. Incorpora además capas MTP (multi-token prediction) que habilitan decodificación especulativa. El proceso de ajuste fue en dos etapas: LoRA SFT seguido de ORPO, sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, partiendo de Qwen/Qwen3.5-4B.

La cuantización NVFP4 se aplicó únicamente a las 200 matrices lineales del tronco lingüístico, agrupando pesos en bloques de 16 con escalas FP8-E4M3 y escalas globales FP32 compartidas entre los operadores fusionados de vLLM (gate_up_proj, qkv_proj, in_proj_qkvz). Se preservaron en BF16 nativo el codificador visual completo, las puertas de estado Gated-DeltaNet (in_proj_a/b, conv1d, A_log, dt_bias), los embeddings, las normas y las capas MTP. El resultado es un SQNR medio de reconstrucción lineal de 20,456 dB (mínimo 20,43 dB, RMSE relativo aproximado del 9,49 %).

## Capacidades

- Generación de texto y razonamiento adaptativo con modo de pensamiento controlable (etiquetas think), heredado del ajuste con ORPO.
- Generación y edición de código, con orientación específica a tareas de SWE-agent y resolución de issues.
- Tool calling y function calling nativo, con parser qwen3_xml en vLLM.
- Razonamiento multi-paso y flujos de agente con uso iterativo de herramientas.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) gracias al codificador visual de 27 bloques.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante capas MTP para reducir latencia.
- Razonamiento adaptativo: reduce la sobrecarga de tokens think un 15,6 % de media y un 32,6 % en tareas rápidas de un solo paso.

## Casos de uso

- Agente de resolución de incidencias en repositorios: el modelo puede leer un issue, inspeccionar fragmentos de código y proponer un parche, apoyándose en tool calling y en su entrenamiento específico para SWE-agent.
- Asistente de código en IDE con contexto largo: con 32 768 tokens de ventana puede mantener el historial de un fichero completo más las conversaciones previas, y su modo de razonamiento adaptativo evita gastar tokens think en autocompletados simples.
- Automatización de revisión de pull requests: integrado en un pipeline de CI/CD mediante vLLM, analiza diffs, ejecuta herramientas de lint o test y comenta resultados, beneficiándose de la reducción del 32,6 % en tokens de razonamiento en tareas de un solo paso.
- Análisis de capturas y diagramas técnicos: al aceptar entrada image-text-to-text, puede interpretar screenshots de errores o diagramas de arquitectura y generar explicaciones o código asociado.
- Despliegue en estaciones de trabajo con GPU Blackwell de consumo: cabe en 8 GB o más de VRAM con margen para caché KV, lo que permite ejecutar un agente local sin depender de la nube.
- Generación de documentación técnica bilingüe inglés-chino: útil para equipos que mantienen documentación en ambos idiomas y necesitan resúmenes o traducciones consistentes.
- Servicio de atención a desarrolladores: responde consultas multi-turno sobre APIs y SDKs combinando contexto largo y tool calling para consultar documentación externa.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan el modelo padre con Qwen3.5-4B base.

| Metrica | IteraCoder-4B-Adaptive (padre) | Qwen3.5-4B base |
|---|---|---|
| Pass@1 en 36 tareas deterministas | 52,8 % | 41,7 % (+11,1 pp) |
| Sobrecarga media de tokens think | -15,6 % | referencia |
| Sobrecarga en tareas rápidas de un solo paso | -32,6 % | referencia |
| Aceleración de latencia por petición | 1,12× | referencia |

| Metrica de cuantizacion | Valor |
|---|---|
| SQNR medio de reconstrucción lineal | 20,456 dB |
| SQNR mínimo | 20,43 dB |
| RMSE relativo aproximado | 9,49 % |
| Reducción de tamano frente a BF16 | 55,0 % |

No se han publicado resultados de benchmarks específicos para la variante NVFP4 en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 3,91 GiB; con caché KV para 32 768 tokens el modelo cabe cómodamente en 8 GB o más de VRAM.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, RTX PRO 6000, B200/GB200) por el soporte nativo de NVFP4.
- Para GPUs Ampere, Ada (RTX 30/40) o ROCm se recomienda la variante hermana IteraCoder-4B-Adaptive-MXFP4 (OCP MXFP4).
- Cabe en GPU de consumo: sí, en la gama RTX 50 de NVIDIA con 8 GB o más.
- Opciones de despliegue: vLLM con --quantization compressed-tensors, --enable-auto-tool-choice, --tool-call-parser qwen3_xml, --reasoning-parser qwen3 y --max-model-len 32768.
- Latencia y throughput: la model card reporta 1,12× de aceleración en latencia de petición única respecto al modelo base, atribuible a la reducción de tokens think; no se publican cifras absolutas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| IteraCoder-4B-Adaptive-NVFP4 | 4,66 B | 32 768 | NVFP4 W4A16 | Apache 2.0 | Agente de código con visión y tool calling |
| IteraCoder-4B-Adaptive (BF16) | 4,66 B | 32 768 | BF16 | Apache 2.0 | Mismo modelo sin comprimir |
| IteraCoder-4B-Adaptive-MXFP4 | 4,66 B | 32 768 | OCP MXFP4 | Apache 2.0 | Variante para Ampere, Ada y ROCm |
| Qwen3.5-4B base | 4 B aprox. | no disponible | BF16 | Apache 2.0 | Modelo generalista de partida |

No se dispone de datos de benchmarks de terceros para establecer comparaciones de rendimiento con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización NVFP4 introduce un RMSE relativo de pesos de aproximadamente el 9,49 %, lo que puede degradar ligeramente tareas sensibles a precisión numérica.
- El formato NVFP4 requiere GPUs Blackwell; en Ampere, Ada o ROCm debe usarse la variante MXFP4 para evitar problemas de compatibilidad.
- Riesgo de alucinación inherente a modelos de 4 B en tareas de razonamiento complejo o código de gran extensión.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-4B y del dataset de ajuste antes de un uso comercial a gran escala.
- El contexto máximo práctico está fijado en 32 768 tokens en la configuración de vLLM; superarlo requiere ajustes no documentados.
- El modo de razonamiento adaptativo puede omitir pasos de verificación en tareas que parecen simples, lo que exige validación externa en producción.
- No se han publicado evaluaciones independientes de sesgos ni de robustez adversarial para esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-NVFP4
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Repositorio de código y pipeline de cuantización: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio de IteraCompute: https://iteracompute.com/
