# IteraCompute/MiniCPM5-1B-NVFP4

## Resumen

MiniCPM5-1B-NVFP4 es una cuantización de solo pesos en formato NVFP4, empaquetada con la librería `compressed-tensors`, del modelo denso openbmb/MiniCPM5-1B (1B parámetros, arquitectura LlamaForCausalLM) publicado por OpenBMB. La conversión la firma IteraCompute y su objetivo declarado es reducir la huella del checkpoint de 2,01 GiB en BF16 a 1,10 GiB (un 45,2 % menos) para que el modelo quepa en una GPU de borde o portátil con 2 GB de VRAM.

El interés técnico está en el reparto de precisión: solo se cuantizan 168 matrices lineales (0,36 GiB empaquetados) en NVFP4 con escalado en dos niveles (grupo de 16, escala de bloque FP8 E4M3 y escala global FP32), mientras que 0,75 GiB correspondientes a embeddings, cabeza de salida y todas las capas RMSNorm se mantienen en BF16/FP32 nativos. El autor declara una SQNR media de reconstrucción de pesos de 20,454 dB (mínima 20,42 dB) medida sobre 555 tensores de salida frente a la revisión `ac83f813` del modelo base.

Es relevante para despliegues en el borde, prototipado en portátiles y como modelo borrador en decodificación especulativa de alto lote, siempre que el runtime soporte NVFP4 (W4A16) vía `compressed-tensors`. La licencia Apache-2.0 se hereda del modelo upstream y el repositorio ocupa 1,2 GB con un único shard.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (LlamaForCausalLM), cuantización NVFP4 de solo pesos |
| Parámetros totales | 1B (según nomenclatura del modelo base; recuento no verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `--max-model-len 16384`, que es un ajuste de runtime, no una especificación del modelo) |
| Tipos de cuantización | NVFP4 (E2M1) de solo pesos, grupo 16, escala de bloque FP8 E4M3 + escala global FP32, perfil W4A16; módulos sensibles en BF16/FP32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada de openbmb/MiniCPM5-1B) |
| Formato de pesos | safetensors con `compressed-tensors` (1 shard, 1,10 GiB / 1,19 GB); repo completo de 1,2 GB |

## Arquitectura y entrenamiento

El modelo base es un checkpoint denso de 1B parámetros con arquitectura LlamaForCausalLM, diseñado por OpenBMB para inferencia de baja latencia en dispositivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la ficha disponible corresponde únicamente a la versión cuantizada.

Sobre el checkpoint BF16 de 2,01 GiB, IteraCompute aplica una cuantización NVFP4 de solo pesos con `compressed-tensors`: 168 matrices lineales se empaquetan en 0,36 GiB con cuantización E2M1 en grupos de 16 elementos y escalado jerárquico (escala de bloque E4M3 por grupo y escala global FP32). Quedan intactos en precisión nativa 0,75 GiB de `embed_tokens`, `lm_head` y todas las capas RMSNorm. La verificación declarada incluye divisibilidad de grupos, formas de los tensores de escala, ausencia de NaN/Inf y sumas SHA256 de referencia. El autor indica que la reconstrucción de pesos alcanza 20,454 dB de SQNR media (equivalente a un RMSE del 9,49 %) sobre 555 tensores de salida.

## Capacidades

- Generación de texto conversacional en inglés y chino, en el rango de capacidad de un modelo denso de 1B parámetros.
- Razonamiento y resolución de tareas básicas de lenguaje dentro de los límites de un modelo de 1B; no se declaran mejoras específicas por la cuantización.
- Uso como modelo borrador en decodificación especulativa de alto lote, escenario que el autor cita como objetivo por su reducida huella de memoria.
- Compatibilidad con el pipeline `text-generation` de `transformers` y con `text-generation-inference` (según etiquetas del repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional local en portátil: con 1,10 GiB de pesos cabe en GPUs de 2 GB y permite ejecutar un chat en inglés o chino sin conexión, manteniendo conversaciones multi-turno en el límite de contexto que admita el runtime.
- Decodificación especulativa: su tamaño reducido y su perfil W4A16 lo hacen adecuado como modelo borrador que propone tokens para un modelo grande, reduciendo la latencia del modelo principal en despliegues de alto lote.
- Aplicaciones de borde en dispositivos con memoria limitada: clasificación y resumen de textos cortos, etiquetado y extracción de campos en inglés o chino donde no es viable cargar un modelo de mayor tamaño.
- Prototipado e investigación de cuantización de cuarto de bit: permite comparar NVFP4 frente a BF16 y MXFP4 sobre el mismo modelo base midiendo calidad por tarea en hardware Blackwell o con kernels Marlin.
- Servicio de inferencia económico con vLLM: el ejemplo oficial levanta `vllm serve` con `--dtype bfloat16` y `--gpu-memory-utilization 0.90`, adecuado para servir peticiones de baja complejidad en un único dispositivo de gama baja.
- Generación en aplicaciones de escritorio integradas: el ecosistema del autor lo orienta a un asistente de escritorio local, de modo que encaja en herramientas que necesitan un modelo empotrado sin depender de una API externa.
- Aumento de datos y generación de borradores textuales por lotes: el bajo consumo de memoria permite paralelizar muchas instancias pequeñas en una misma máquina o servir varias replicas en una GPU mayor.

## Benchmarks y rendimiento

El `model-index` del autor declara el modelo con una lista de resultados vacía, es decir, no publica puntuaciones de MMLU, HumanEval, GSM8K ni de otras tareas. La única métrica técnica disponible es la integridad de la cuantización: SQNR media de reconstrucción de pesos de 20,454 dB (mínima 20,42 dB, RMSE equivalente del 9,49 %) frente al BF16 de `openbmb/MiniCPM5-1B@ac83f813`.

| Métrica | BF16 upstream | NVFP4 (este repo) |
|---|---|---|
| Huella del artefacto | 2,01 GiB (2,16 GB) | 1,10 GiB (1,19 GB), −45,2 % |
| Matrices lineales cuantizadas | No aplica | 168 (0,36 GiB empaquetados) |
| Módulos en precisión nativa | Modelo completo | 0,75 GiB (embeddings, lm_head, RMSNorm) |
| SQNR de reconstrucción de pesos | Referencia | 20,454 dB media (mín. 20,42 dB) |
| Resultados de benchmarks por tarea | No publicados | No publicados |

No se han publicado resultados de benchmarks de tareas en la información disponible. El propio autor advierte de que no se afirma ninguna métrica de exactitud más allá del modelo upstream y recomienda evaluar en el hardware y la carga de trabajo concretos antes de pasar a producción.

## Requisitos de hardware

- VRAM estimada de inferencia: los pesos ocupan 1,10 GiB (1,19 GB); con activaciones y caché KV para 16 384 tokens hay que sumar memoria adicional, por lo que un dispositivo de 2 GB es el mínimo objetivo declarado por el autor.
- GPU objetivo declarada: 1x GPU de borde de 2 GB o portátil; las especificaciones de GPU recomendadas concretas (A100, H100, RTX 4090) no están disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, según el objetivo declarado de 2 GB; no se enumeran modelos concretos de tarjeta en la documentación disponible.
- Despliegue: vLLM (`vllm>=0.8.5`) con `transformers>=4.53.0` y `compressed-tensors`, usando `--dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.90`. Los kernels citados son Marlin (W4A16) y Blackwell. No se mencionan llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles; el autor solo indica que el modelo base está orientado a inferencia de baja latencia en dispositivo y que la variante cuantizada encaja en borradores especulativos de alto lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM5-1B-NVFP4 | 1B (recuento no verificado) | No disponible | NVFP4 W4A16, `compressed-tensors` | Apache-2.0 | Solo SQNR de pesos (20,454 dB) |
| openbmb/MiniCPM5-1B | 1B | No disponible | BF16 | Apache-2.0 | No disponible en la información proporcionada |
| IteraCompute/MiniCPM5-1B-MXFP4 | 1B (recuento no verificado) | No disponible | MXFP4 | Apache-2.0 | No disponible en la información proporcionada |

La comparativa se limita a estas variantes porque la información proporcionada solo nombra el modelo upstream y la edición MXFP4 del mismo autor. No hay datos para comparar frente a otros modelos de 1B de otros fabricantes.

## Limitaciones y advertencias

- La cuantización es de solo pesos y el autor no publica evaluación por tarea: la posible degradación de calidad frente a BF16 en el modelo upstream no está cuantificada y debe medirse por caso de uso.
- La SQNR de reconstrucción de pesos (20,454 dB) es una métrica estructural, no una garantía de exactitud en tareas; no sustituye a una evaluación downstream.
- Idiomas: solo se declaran inglés y chino; el comportamiento en castellano no está documentado.
- Sesgos: no hay información sobre sesgos conocidos del modelo base ni de la variante cuantizada.
- Riesgo de alucinación: un modelo denso de 1B sin datos de entrenamiento publicados en esta ficha presenta riesgo relevante de contenido inventado; no se han divulgado salvaguardas específicas.
- La cuantización NVFP4 requiere runtime compatible con `compressed-tensors` NVFP4 (W4A16) y kernels Marlin o Blackwell; no sirve con runners que solo lean GGUF o safetensors en BF16.
- Contexto: no se especifica la longitud de contexto nativa del modelo; el valor de 16 384 del ejemplo de vLLM es un ajuste de despliegue y puede exceder la ventana para la que fue entrenado.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios; los términos adicionales del ecosistema comercial del autor (API y escritorio) no forman parte de la licencia del modelo.
- El recuento de parámetros del campo del repositorio no está verificado y el tamaño del repo (1,2 GB) incluye pesos y activos, no solo parámetros.
- Advertencia del propio autor: ejecutar evaluación downstream en el hardware y la carga reales antes de desplegar en producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/MiniCPM5-1B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Edición MXFP4: https://huggingface.co/IteraCompute/MiniCPM5-1B-MXFP4
- Repositorio de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Colección de modelos FP4/FP8: https://huggingface.co/IteraCompute/collections
- Web del autor: https://iteracompute.com/
- Plataforma API: https://iteracompute.com/models/
- Asistente de escritorio IteraBot: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Librería compressed-tensors: https://github.com/vllm-project/compressed-tensors
