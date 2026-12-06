# nchapman/Ornith-1.5-35B-A3B-W2.6A16-HGPTQ-RCO

## Resumen

Ornith-1.5-35B-A3B-W2.6A16-HGPTQ-RCO es una cuantizacion mixta de 2 y 4 bits del modelo multimodal Ornith-1.5-35B-A3B, desarrollado por Ornith AI y cuantizado por el usuario nchapman. Se trata de un modelo de mezcla de expertos (MoE) con 25.194.481.520 parametros totales en el checkpoint cuantizado y aproximadamente 3.000 millones de parametros activos por token, disenado para tareas de auto-mejora conversacional y entrada imagen-texto.

La relevancia de esta version radica en su compresion extrema: reduce el modelo original en BF16 (67,0 GiB) a 13,01 GiB en disco, un factor de 5,15 veces, lo que permite ejecutar los 256 expertos completos, la torre de vision y la cabeza especulativa (MTP) en una unica GPU de 16 GB. Esto lo situa en el segmento de consumo (RTX 30/40 de gama media-alta) sin renunciar por completo a las capacidades multimodales ni a la decodificacion especulativa.

La cuantizacion combina capas en 4 bits (atencion, expertos compartidos, vision y MTP, mas las 12 capas de expertos enrutados mas sensibles) con 28 capas de expertos enrutados en 2 bits simetricos. El resultado conserva, segun el autor, el 96,7 % de concordancia top-1 en vision aislada y el 91,2 % en el borrador MTP. Esta optimizado para el motor warp34 y tambien es compatible con vLLM 0.34 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con torre de vision y cabeza especulativa MTP; familia qwen3_5_moe |
| Parametros totales | 25.194.481.520 (checkpoint cuantizado); modelo base nominal de 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ mixta: 2 bits simetricos y 4 bits, con transformada de Hadamard (W2.6A16 / W4A16); layouts estrictos de 2, 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con compressed-tensors; requiere `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos multimodal de la familia qwen3_5_moe con 256 expertos enrutados y un subconjunto de expertos compartidos siempre activos, ademas de una torre de vision para entrada imagen-texto y una cabeza de decodificacion especulativa multi-token (MTP). La variante cuantizada conserva la topologia completa del original: no se eliminan expertos ni se poda la torre de vision.

El proceso de cuantizacion, documentado en el informe tecnico del autor, aplica una transformada de Hadamard antes de la cuantizacion GPTQ para reducir valores atipicos. Se mantienen en 4 bits todas las capas siempre activas (atencion, expertos compartidos, vision y MTP) y las 12 capas de expertos enrutados con mayor sensibilidad, mientras que las 28 restantes se comprimen a 2 bits simetricos. El repositorio incluye rankings precalculados de expertos calientes (`static_hot_cache_rankings.json`) para acelerar el servicio MoE en una sola GPU. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con especial retencion en tareas de UI y OCR segun el autor.
- Razonamiento y resolucion de problemas de varios pasos, segun la naturaleza del modelo base.
- Decodificacion especulativa integrada mediante cabeza MTP, con un 91,2 % de concordancia en el borrador aislado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en una unica GPU de 16 GB: el modelo cabe en RTX 30/40 de gama media-alta con unos 3 GiB libres para cache KV, lo que permite desplegar un asistente multimodal sin infraestructura de centro de datos.
- Procesamiento de documentos con OCR y capturas de interfaz: la cuantizacion conserva el 98,5 % de concordancia en el guardia UI/OCR, adecuado para extraer texto de pantallas y formularios en pipelines internos.
- Prototipado de agentes multimodales: la cabeza MTP y la ventana de contexto del modelo base permiten experimentar con razonamiento multi-paso y llamadas a herramientas en entornos de desarrollo.
- Analisis de imagenes en atencion al cliente: el modelo puede recibir capturas o fotos junto al texto y responder en conversaciones multi-turno, con la ventaja de ejecutarse en hardware asequible.
- Generacion de codigo asistida en local: si el modelo base hereda las capacidades de codigo de la familia qwen3_5_moe, esta variante permite integrarlo en editores o CLI sin depender de la nube, aunque la cuantizacion de 2 bits puede degradar tareas de precision.
- Evaluacion e investigacion en cuantizacion: el repositorio y el laboratorio warp34-quant-lab sirven como referencia reproducible para estudiar el impacto de mezclas 2/4 bits en modelos MoE multimodales.
- Despliegue en vLLM para servicio por API: compatible con vLLM 0.34 o superior mediante `trust_remote_code`, util para montar un endpoint interno con requisitos moderados de VRAM.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Concordancia top-1 en vision aislada | 96,7 % |
| Concordancia en guardia UI/OCR | 98,5 % |
| Concordancia del borrador MTP aislado | 91,2 % |
| Reduccion de tamano frente a BF16 | 5,15 veces (13,01 GiB frente a 67,0 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,01 GiB de pesos en disco; el autor indica que cabe en una GPU de 16 GB dejando unos 3 GiB para cache KV, entradas de vision y decodificacion especulativa.
- GPU recomendadas: RTX 30/40-series de 16 GB (perfil objetivo de warp34); tambien ejecutable en A100, H100 y RTX 4090 con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas. Para calidad completa en 4 bits existe la variante W4A16 de 18,78 GiB, pensada para GPU de 24 GB.
- Opciones de despliegue: warp34 (`warp34 serve`), vLLM 0.34 o superior con `--trust-remote-code`, y transformers con `trust_remote_code`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-W2.6A16-HGPTQ-RCO (este) | 25,19B totales, ~3B activos | No disponible | 2/4 bits mixta, 13,01 GiB | MIT | Hugging Face, warp34, vLLM |
| Ornith-1.5-35B-A3B-W4A16-HGPTQ | ~35B nominales, ~3B activos | No disponible | 4 bits, 18,78 GiB | MIT | Hugging Face |
| Ornith-1.5-35B-A3B (BF16) | ~35B nominales, ~3B activos | No disponible | BF16, 67,0 GiB | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits en 28 capas de expertos enrutados puede degradar tareas de razonamiento fino, matematicas o generacion de codigo; el autor solo reporta retencion en vision y MTP.
- Riesgo de alucinacion inherente a los modelos generativos, potencialmente amplificado por la compresion agresiva.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue uniforme.
- Requiere `trust_remote_code` en transformers y vLLM, lo que implica ejecutar codigo personalizado del repositorio.
- El rendimiento optimo depende del motor warp34 y de los rankings de expertos calientes incluidos; otros motores pueden no aprovechar esas optimizaciones.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base enlazada por el autor.
- No hay datos publicados de benchmarks estandar ni de latencia, por lo que la evaluacion en produccion debe hacerse con pruebas propias.
- Modelo con pocas descargas (90) y sin likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Ornith-1.5-35B-A3B-W2.6A16-HGPTQ-RCO
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- Variante 4 bits: https://huggingface.co/nchapman/Ornith-1.5-35B-A3B-W4A16-HGPTQ
- Motor warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Informe tecnico: TECHNICAL.md (en el repositorio de Hugging Face)
