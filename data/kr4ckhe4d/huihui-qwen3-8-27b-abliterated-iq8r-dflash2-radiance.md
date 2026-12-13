# kr4ckhe4d/huihui-qwen3.8-27b-abliterated-iq8r-dflash2-radiance

## Resumen

Esta ficha describe un contenedor de inferencia en formato `.rad` para el motor Radiance 2.9.0, no un modelo entrenado desde cero. Empaqueta una cuantizacion int8 (formato IQ8R, redondeo al mas cercano) del modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, que a su vez es una version del Qwen3.8-27B de Qwen con el filtrado de rechazos (abliteration) reducido. El contenedor incluye ademas la torre de vision y el drafter z-lab/Qwen3.8-27B-DFlash2 para decodificacion especulativa.

El autor, kr4ckhe4d, no entrena ni modifica los pesos mas alla de la conversion: su aportacion es el empaquetado en el formato IQ8R con rotacion Hadamard y redondeo al mas cercano (en lugar del GPTQ original de StillDeadcode, cuyos Hessianos de calibracion no estan publicados), pensado para ejecutarse sobre ROCm en GPUs AMD. El resultado es un artefacto de unos 30,9 GB que cabe en una unica tarjeta de 32 GB con contexto de 128K y cache KV en int8.

Es relevante para quienes trabajan con hardware AMD y quieren desplegar un modelo multimodal de 27B con decodificacion especulativa sin salir del ecosistema ROCm. La licencia es Apache-2.0, la misma que el modelo base y el drafter. El pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas delta net (atencion lineal) y torre de vision; cuantizacion int8 IQ8R sobre el tronco |
| Parametros totales | 27B (heredados del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128K), con cache KV en int8 y una sola secuencia |
| Tipos de cuantizacion | IQ8R int8 (codigos int8 con escala u8 por fila y cada 256 de K bajo escala de fila bf16, rotacion Hadamard cada 128 de K); lm_head int8 con escala bf16 por 128 columnas; drafter a 4 bits con cabeza a 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (contenedor Radiance); recipe `.recipe` incluida |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer con proyecciones de delta net (atencion lineal) ademas de la atencion clasica, y una torre de vision que se mantiene en bf16 en este contenedor. La cuantizacion afecta a todas las lineales (atencion, proyecciones de la delta net y MLP) en int8, mientras que las normas, el embedding, las proyecciones a/b de la delta net y la torre de vision permanecen en bf16. El `lm_head` va en int8 con escala bf16 por cada 128 columnas.

La innovacion tecnica del empaquetado es doble. Por un lado, se sustituye el ajuste GPTQ del recipe original por redondeo al mas cercano manteniendo codigos, grupos, escalas y rotacion, lo que evita depender de Hessianos de calibracion no publicados. Por otro, se incorpora el drafter DFlash2 de z-lab (entrenado sobre el Qwen3.8-27B original) a 4 bits sobre la misma rejilla rotada, con una copia de la cabeza a 2 bits cuyos 32 mejores candidatos el motor re-puntua contra la cabeza real. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante etiquetas think y niveles de esfuerzo (low, medium, xhigh; high se mapea a xhigh).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida en el contenedor.
- Decodificacion especulativa con el drafter DFlash2, que acelera la generacion token a token.
- Conversaciones multi-turno con contexto largo de hasta 128K tokens.
- Generacion de codigo y matematicas, heredada de la familia Qwen3.8 (no se detallan capacidades especificas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el recipe incluye `checkpoint-dir` para reutilizar prefijos entre turnos de agente, lo que sugiere uso agéntico, aunque no se documentan capacidades explicitas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en GPUs AMD con ROCm: el contenedor esta construido para Radiance 2.9.0 sobre ROCm y cabe en una Radeon AI PRO R9700 de 32 GB, lo que permite servir un modelo de 27B multimodal sin hardware NVIDIA.
- Asistente conversacional de contexto largo: con 131.072 tokens de ventana y cache KV en int8, puede mantener conversaciones multi-turno sobre documentos extensos o historiales largos en una sola tarjeta.
- Procesamiento de documentos con imagen y texto: al incluir la torre de vision, sirve para tareas de image-text-to-text como descripcion de capturas, extraccion de datos de formularios escaneados o preguntas sobre figuras.
- Generacion de codigo asistida: el modelo base Qwen3.8-27B esta orientado a codigo; el contenedor permite integrarlo en un servidor local compatible con la API de Radiance para autocompletado o generacion en editores.
- Experimentacion en investigacion sobre alineacion y seguridad: la abliteration reduce el filtrado de rechazos, lo que lo hace util para estudiar comportamientos del modelo sin capas de rechazo, siempre en entornos controlados.
- Agentes con reutilizacion de prefijo: la opcion `checkpoint-dir` guarda instantaneas del estado de la delta net en disco para que los turnos de un agente reutilicen su prefijo y reduzcan el coste de prefill.
- Evaluacion de tecnicas de cuantizacion: el recipe y la metrica de divergencia KL permiten reproducir la conversion y comparar IQ8R con redondeo al mas cercano frente a GPTQ o GGUF Q8_0.

## Benchmarks y rendimiento

| Metrica | Este archivo | UD-Q6_K_XL GGUF (llama.cpp) | GPTQ IQ8R de Qwen3.8-27B stock | Q8_0 de llama.cpp |
|---|---:|---:|---:|---:|
| KLD media frente a BF16 de huihui | 0,00037 ± 0,00001 | 0,00058 ± 0,00002 | 0,00030 (frente a BF16 stock) | 0,00023 |
| Mismo token top-1 | 99,51% | 99,39% | no disponible | no disponible |

La prueba de calidad usa 32 prompts de chat respondidos de forma greedy y luego cada archivo forzado sobre esas respuestas, comparando las 20 logprobs mas altas.

Rendimiento medido en una Radeon AI PRO R9700 (32 GB), contexto 128K, KV int8, una secuencia, greedy, pensamiento desactivado, 4 prompts de 512 tokens y dos ejecuciones:

| Metrica | Valor |
|---|---|
| Decodificacion con DFlash2 | 91,9 tok/s |
| Decodificacion de UD-Q6_K_XL en llama.cpp | ~52 tok/s |
| Decodificacion del IQ8R stock en la misma tarjeta | 92,6 tok/s |
| Prefill a 7K / 30K / 60K | ~3,1K / 2,7K / 2,4K tok/s |
| Decodificacion con dos tarjetas (tp: 2, archivo stock) | 163 tok/s |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: el archivo pesa 28,76 GiB (30,9 GB); con contexto de 128K, KV en int8 y una secuencia se necesita una GPU de 32 GB con 256 MiB de margen. Dos secuencias reducen el contexto a unos 124K cada una.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) verificada por el autor; en configuracion `tp: 2` se puede combinar con una tarjeta de 16 GB, pero el margen de KV cae a unos 25K tokens.
- GPU de consumo: no se documenta compatibilidad con tarjetas de consumo; el requisito de 32 GB y el soporte ROCm limitan las opciones.
- Despliegue: exclusivamente mediante Radiance 2.9.0 en Docker sobre ROCm (`stilldeadcode/radiance:2.9.0`), con los dispositivos `/dev/kfd` y `/dev/dri` expuestos. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- RAM de host: el contenedor bloquea unos 7 GiB de RAM del sistema.
- Latencia y throughput: 91,9 tok/s de decodificacion y ~3,1K tok/s de prefill a 7K en la R9700; el prefill baja a 2,7K y 2,4K tok/s a 30K y 60K respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Este contenedor (huihui Qwen3.8-27B IQ8R DFlash2) | 27B | 131.072 | `.rad` (Radiance) | Apache-2.0 | Abliterado, vision, drafter DFlash2, ROCm |
| StillDeadcode/qwen3.8-27b-iq8r-dflash | 27B | no disponible | `.rad` (Radiance) | no disponible | IQ8R con GPTQ sobre Qwen3.8-27B stock, sin abliteration |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | bf16 y GGUF | Apache-2.0 | Modelo base abliterado, sin cuantizacion IQ8R ni drafter |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible (drafter) | no disponible | no disponible | Apache-2.0 | Drafter de decodificacion especulativa entrenado sobre Qwen3.8-27B stock |

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido por la abliteration: puede generar contenido sensible o controvertido y no es apto para audiencias publicas, menores o aplicaciones con filtrado estricto.
- El autor del modelo base recomienda uso experimental y de investigacion, no produccion ni servicios comerciales de cara al publico.
- La responsabilidad legal y etica del uso recae en el usuario, que debe cumplir la legislacion local.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la cuantizacion.
- La cuantizacion IQ8R introduce una divergencia pequena pero medible (KLD 0,00037, 99,51% de coincidencia en el token top-1) frente al BF16 de referencia.
- El drafter DFlash2 se entreno sobre el Qwen3.8-27B original, no sobre la version abliterada, lo que puede reducir la tasa de aceptacion especulativa en algunos prompts.
- El despliegue esta atado al motor Radiance 2.9.0 y a ROCm; no hay soporte documentado para otros runners.
- Idiomas soportados no documentados.
- El archivo `.rad` figuraba como en subida en el momento de la publicacion (2026-12-13), por lo que la disponibilidad completa puede no estar garantizada de inmediato.

## Enlaces

- Hugging Face: https://huggingface.co/kr4ckhe4d/huihui-qwen3.8-27b-abliterated-iq8r-dflash2-radiance
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Recipe IQ8R de referencia: https://huggingface.co/StillDeadcode/qwen3.8-27b-iq8r-dflash
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
