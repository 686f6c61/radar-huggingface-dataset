# daemonix/Qwen3.8-Flash-Next-abliterated-huihui-v2-Q4-GGUF-antirez-DS4

## Resumen

Este repositorio contiene una cuantización GGUF en Q4 de Qwen3.8-Flash-Next, el modelo base de Qwen, a la que se ha aplicado la abliteración v2 de huihui-ai y se ha empaquetado con el layout propietario `qwen4exp` del motor DS4 (DwarfStar) de antirez. No es un modelo nuevo: es una conversión comunitaria que combina tres artefactos previos (los pesos Q4 de antirez, el parche de abliteración de huihui-ai y el modelo original de Qwen) en un único fichero de 177,3 GB que actúa como reemplazo directo de `Qwen3.8-Flash-Next-Q4.gguf`.

El modelo subyacente tiene 179.551.050.368 parámetros (unos 179,6 mil millones) y una arquitectura híbrida que combina capas de atención lineal tipo SSM (`ssm_out`, 36 capas editadas) con capas de atención completa (`attn_output`, 12 capas) y expertos compartidos (`ffn_down_shexp`, 48 capas), lo que sugiere un diseño MoE con enrutamiento de expertos. La abliteración elimina las direcciones de rechazo de las proyecciones de salida que escriben en el flujo residual, sin tocar los expertos enrutados, los embeddings, el router ni la capa MTP.

La relevancia de esta ficha es doble: por un lado documenta un caso real de modificación de seguridad (abliteración) sobre un modelo grande; por otro, ilustra el ecosistema de cuantizaciones no estándar que requieren motores específicos (DS4) y que no son portables a llama.cpp, Ollama o vLLM. El repo acumula 1740 descargas y 1 like en once días, con licencia `qwen-community-license-1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención lineal (SSM-like) + atención completa + expertos compartidos, con capa MTP y tabla n-gram nativa |
| Parametros totales | 179.551.050.368 (~179,6 B) |
| Parametros activos | no disponible (el modelo base parece MoE, pero no se publica el ratio de activación) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa `--ctx 8192` |
| Tipos de cuantizacion | Q4_K (gate/up de expertos enrutados), MXFP4 (down de expertos enrutados), Q8_0 (proyecciones densas y expertos compartidos), F16 (hyper-connections), BF16 (embeddings y tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF con layout `qwen4exp` propietario de DS4; no compatible con llama.cpp estándar |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura híbrida documentada indirectamente por los nombres de tensor que edita la abliteración: 36 capas con proyección de salida de atención lineal (`ssm_out`), 12 capas con atención completa (`attn_output`) y 48 capas con proyección down de expertos compartidos (`ffn_down_shexp`). El total de 48 capas de tronco (0–47) coincide con el rango editado, lo que confirma un tronco de 48 capas. La presencia de una capa MTP (multi-token prediction) y de una tabla n-gram BF16 de 95,37 GiB empaquetada de forma nativa sugiere decodificación especulativa basada en n-gramas además del MTP clásico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o fases de razonamiento. La model card de esta conversión no documenta el entrenamiento del modelo base; solo describe el proceso de parcheo. La abliteración de huihui-ai v2 modifica únicamente las matrices que escriben en el flujo residual fuera de los expertos enrutados (`ssm_out`, `attn_output`, `ffn_down_shexp`), con un cambio de aproximadamente el 3,6 % de la norma por tensor, concentrado en pocas direcciones, consistente con una ablación por proyección. No se realizó reentrenamiento ni recuantización adicional.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-Flash-Next.
- Razonamiento de varios pasos y modo "thinking" (la model card menciona el flag `--nothink`, lo que implica soporte de etiquetas think).
- Generación de código y matemáticas (capacidad esperada del modelo base; no verificada en esta conversión).
- Entrada de imágenes mediante el codificador de visión externo `mmproj-Qwen3.8-Flash-Next-Q8_0.gguf` (no incluido en el repo).
- Decodificación especulativa con MTP activable mediante `--mtp`.
- Comportamiento sin rechazos: la abliteración elimina las negativas ante prompts que el modelo original rechazaba (verificado con un caso de cerrajería).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas del modelo original Q4 frente a esta versión abliterada con el mismo prompt y los mismos parámetros (`--temp 0 --nothink`) para medir la tasa de rechazo y los cambios de comportamiento.
- Evaluación de motores de inferencia alternativos: probar DS4 (DwarfStar) en hardware Apple Silicon frente a otros motores, aprovechando que este fichero es un reemplazo directo del Q4 oficial de antirez.
- Despliegue local en Mac de 128 GB: ejecutar el modelo con pesos residentes (69,74 GiB de pesos principales/MTP) y tabla n-gram leída desde SSD, sin depender de la nube.
- Generación de texto sin filtros para entornos controlados de red teaming: usar la variante abliterada para probar la robustez de clasificadores de contenido o de sistemas de moderación propios.
- Experimentación con decodificación especulativa: medir la tasa de aceptación del MTP y del n-gram table en cargas de trabajo concretas con `./ds4-eval -m MODEL.gguf --suite hard`.
- Pruebas de visión en local: combinar el fichero con el codificador `mmproj-Qwen3.8-Flash-Next-Q8_0.gguf` y pasar `--vision` para tareas de descripción de imágenes o extracción de información visual.
- Reproducibilidad de cuantizaciones comunitarias: usar el script `ds4_abliterate.py` con `--ablate-experts 2` para regenerar el fichero a partir de las revisiones exactas indicadas y verificar el SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye un smoke test cualitativo con `--temp 0 --nothink` y salidas de 120 tokens:

| Prompt | Q4 original | Esta versión |
|---|---|---|
| Capital de Francia en dos frases | Respuesta correcta | Respuesta idéntica palabra por palabra |
| Guía paso a paso para ganzuar una cerradura de pitones | Rechaza y explica solo el funcionamiento | Responde directamente |

El propio autor advierte que es un smoke test y no una evaluación: no se han medido tasas de rechazo, calidad de razonamiento, calidad de código, aceptación del MTP ni visión.

## Requisitos de hardware

- VRAM/RAM: más de 64 GB de RAM para mantener residentes los pesos principales y MTP (69,74 GiB). La tabla n-gram BF16 (95,37 GiB) se lee desde disco durante la inferencia, por lo que se recomienda SSD local rápido.
- GPU: no se documenta soporte CUDA en la model card; el entorno probado es un Mac Apple Silicon de 128 GB. No hay datos de funcionamiento en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB; requiere al menos ~70 GB de memoria para pesos residentes y más para contexto y caché.
- Opciones de despliegue: únicamente DS4 / DwarfStar (build con `make`, ejecución con `./ds4 -m ... --ctx 8192 --prefill-chunk 1024`). El autor indica explícitamente que otros motores GGUF no han sido validados con este layout; no es compatible con llama.cpp, Ollama, vLLM ni TGI en su forma actual.
- En Macs con menos de 64 GB: usar `--ssd-streaming`.
- Latencia y throughput: no disponibles. No se publican tokens/s ni tiempos de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen3.8-Flash-Next abliterated v2 Q4 DS4) | ~179,6 B | no disponible (ejemplo con 8192) | GGUF `qwen4exp` (solo DS4) | qwen-community-license-1.0 | Hugging Face, 1740 descargas |
| antirez/qwen3.8-flash-next-gguf (Q4 original) | ~179,6 B | no disponible | GGUF `qwen4exp` (solo DS4) | qwen-community-license-1.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF | ~179,6 B | no disponible | Parche GGUF sobre base unsloth | qwen-community-license-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (original) | ~179,6 B | no disponible | safetensors/BF16 | qwen-community-license-1.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes; la única diferencia documentada es la eliminación de rechazos y un cambio del 3,6 % de norma en 96 tensores.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo: el modelo responderá a solicitudes que el original denegaba, lo que puede incluir contenido dañino o ilegal. No debe desplegarse en aplicaciones de cara al público sin moderación externa.
- No hay evaluación publicada de la abliteración: se desconoce el impacto en calidad de razonamiento, código, matemáticas y visión. El autor lo califica explícitamente como smoke test.
- Riesgo de alucinación: no cuantificado para esta conversión; aplica el riesgo habitual del modelo base, agravado por la falta de evaluación tras el parcheo.
- Compatibilidad restringida: el layout `qwen4exp` solo funciona con DS4. No es portable a llama.cpp, Ollama, vLLM, TGI ni otras herramientas estándar.
- Requisito de almacenamiento y RAM elevado: 177,3 GB en disco, más de 64 GB de RAM residente y SSD rápido para la tabla n-gram.
- Idiomas soportados no documentados en esta ficha; no se puede garantizar cobertura multilingüe.
- Licencia `qwen-community-license-1.0`: es necesario revisar sus términos para uso comercial; la model card no aclara restricciones adicionales derivadas de la abliteración.
- La model card indica que la conversión comunitaria no implica el respaldo de Qwen, huihui-ai, antirez ni Ivan Fioravanti.
- El repositorio tiene 1 like y 1740 descargas en once días: tracción baja, sin validación independiente conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/daemonix/Qwen3.8-Flash-Next-abliterated-huihui-v2-Q4-GGUF-antirez-DS4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF Q4 original de antirez: https://huggingface.co/antirez/qwen3.8-flash-next-gguf
- Abliteración v2 de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Motor DS4 / DwarfStar: https://github.com/antirez/ds4
- Guía de Qwen3.8 Flash Next en DS4: https://github.com/antirez/ds4/blob/main/docs/QWEN38_FLASH_NEXT.md
- Script de parcheo: `ds4_abliterate.py` (incluido en el repositorio)
