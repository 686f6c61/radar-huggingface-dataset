# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF

## Resumen

Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario kingjones777. Se trata de una variante optimizada específicamente para hardware AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151) que emplea los tipos de tensor ROCmFP4, un formato de cuantización de 4 bits desarrollado para GPUs AMD con ROCm. El modelo cuenta con aproximadamente 177.000 millones de parámetros en pesos completos, según los metadatos del Hub, y el repositorio ocupa 94,4 GB distribuidos en tres shards GGUF.

La relevancia de esta publicación radica en que permite ejecutar un modelo de gran escala en un equipo de consumo con memoria unificada (128 GB en el Ryzen AI Max+ 395), algo que normalmente requeriría GPUs de centro de datos. El autor reporta velocidades de generación de aproximadamente 34 tokens por segundo y procesamiento de prompt superior a 1400 tokens por segundo en dicho hardware, con soporte de contexto de 131.072 tokens. No obstante, requiere un fork específico de llama.cpp (ROCmFPX) con soporte para la arquitectura `qwen4exp` y los tipos ROCmFP4, por lo que no funciona con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer, según el identificador de arquitectura del GGUF; detalles internos no disponibles) |
| Parametros totales | 176.943.899.520 (aprox. 177.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en los ejemplos de ejecución del autor) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0-ROCmFP4-FAST); el autor menciona también variantes STRIX_LEAN-imatrix y Uncensored FAST (imatrix) en la familia |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (3 shards, 94,4 GB en total) |

## Arquitectura y entrenamiento

La información disponible identifica la arquitectura del GGUF como `qwen4exp`, un identificador que no aparece en el llama.cpp upstream y que requiere un fork específico (kingjones30/ROCmFPX) para cargarse. El modelo base es Qwen/Qwen3.8-Flash-Next, del que no se proporcionan detalles sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica si se trata de un transformer denso o de una arquitectura MoE, aunque el tamaño de 177.000 millones de parámetros y la nomenclatura "Flash-Next" sugieren un modelo de gran escala; no hay confirmación en la información disponible.

La innovación técnica destacable de esta publicación es la cuantización ROCmFP4, un formato de 4 bits diseñado para GPUs AMD con ROCm, que permite reducir el peso del modelo a 94,4 GB y ejecutarlo en memoria unificada de 128 GB. Además, el autor documenta soporte para decodificación especulativa mediante cabezas MTP (Multi-Token Prediction) separadas, con una mejora medida del 27,7% en velocidad de generación a contexto corto (31,80 tok/s frente a 24,9 tok/s sin draft, con aceptación de 0,94 usando una cabeza Q8_0). El autor también menciona que la arquitectura `qwen4exp` incluye "hyper-connection streams" en el grafo MTP, cuyo combinador estaba defectuoso y ha sido corregido mediante parches incluidos en el repositorio.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Razonamiento con modo "thinking" activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Generación de código: el autor reporta 33,7 tok/s en dos prompts de código y pruebas de tool calling con 7/8 llamadas requeridas y 6/8 automáticas.
- Soporte de tool calling / function calling (verificado en las mediciones del autor).
- Contexto largo: 131.072 tokens cargados en las pruebas, con caché de prompt funcional (6961 de 6986 tokens cacheados en el segundo turno).
- Decodificación especulativa mediante cabezas MTP externas (familia Qwen3.8-Flash-Next-MTP-Heads-GGUF).
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131.072 tokens en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, aprovechando la caché de prompt (6961 de 6986 tokens reutilizados en el segundo turno) para reducir la latencia en diálogos largos.
- Generación de código en local: con 33,7 tok/s medidos en prompts de código y soporte de tool calling, es adecuado para asistentes de programación integrados en editores o pipelines locales que no pueden enviar código a servicios en la nube por requisitos de confidencialidad.
- Automatización de agentes con llamadas a herramientas: las pruebas del autor muestran 7/8 llamadas a herramientas correctas en modo requerido, lo que permite construir agentes que invoquen APIs o funciones locales con verificación de esquemas.
- Resumen de documentos largos: el contexto de 131.072 tokens permite procesar informes, contratos o documentación técnica extensa en una sola pasada, con velocidades de prompt processing de 1435-1591 tok/s que hacen viable el preprocesado de documentos de decenas de miles de tokens.
- Inferencia privada en entornos sanitarios o legales: al ejecutarse íntegramente en hardware local sin conexión externa, el modelo es adecuado para procesar datos sensibles que no pueden salir de la organización.
- Prototipado de investigación en IA: investigadores con hardware Strix Halo pueden experimentar con un modelo de 177.000 millones de parámetros cuantizado a 4 bits, incluyendo decodificación especulativa con cabezas MTP, sin acceso a clústeres de GPUs.
- Despliegue con Super Roc o Lemonade: el autor proporciona integración con el motor Super Roc y con Lemonade (`lemonade pull Qwen3.8-Flash-Next-ROCmFP4-FAST`), lo que facilita su uso como servidor local compatible con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta mediciones de rendimiento de inferencia en hardware específico:

| Metrica | Valor | Condiciones |
|---|---|---|
| Tiempo de carga | 28 s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2 |
| Prompt processing (p1k) | 1435,9 tok/s | 1 petición simultánea |
| Prompt processing (p8k) | 1591,6 tok/s | 1 petición simultánea |
| Generación (p1k) | 33,95 tok/s | 1 petición simultánea |
| Generación (p8k) | 33,38 tok/s | 1 petición simultánea |
| Generación de código | 33,7 tok/s | Media de 2 prompts |
| Tool calls (requerido / auto) | 7/8 / 6/8 | — |
| Caché de prompt (turno 2) | 6961 / 6986 tokens | — |
| Contexto cargado | 131.072 tokens | — |

Mediciones de decodificación especulativa (familia Flash-Next, cabeza Q8_0, contexto 2048, greedy, 256 tokens generados, gfx1151 / ROCm 7.2.4, 2026-09-17):

| Carga de trabajo | Sin draft | draft-n-max 4 | draft-n-max 1 |
|---|---|---|---|
| Razonamiento | 23,91 tok/s | 30,94 (+29%, acc 0,680) | 31,94 (+34%, acc 0,945) |
| Salida JSON | 23,99 tok/s | 28,31 (+18%, acc 0,597) | 27,24 (+14%, acc 0,758) |
| Código | 24,09 tok/s | 21,56 (−10%, acc 0,422) | 26,80 (+11%, acc 0,711) |
| Resumen de documento largo | 23,80 tok/s | 20,36 (−14%, acc 0,352) | 24,14 (+1%) |

Nota: el autor advierte que estas mediciones de MTP corresponden a la variante Uncensored FAST (imatrix) y que la velocidad MTP de este tier concreto no ha sido medida.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 94,4 GB en GGUF ROCmFP4, por lo que se necesita al menos esa cantidad de memoria. En el Ryzen AI Max+ 395 con 128 GB de memoria unificada el modelo se carga correctamente.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el objetivo declarado y verificado. No hay datos sobre otras GPUs AMD o NVIDIA.
- Cabe en GPU de consumo: sí, en el Ryzen AI Max+ 395 con 128 GB. No hay información sobre si cabe en GPUs de consumo con menos memoria (por ejemplo, RTX 4090 con 24 GB), y el tamaño de 94,4 GB lo descarta para tarjetas con menos de 96 GB.
- Opciones de despliegue: llama.cpp mediante el fork kingjones30/ROCmFPX (no funciona con llama.cpp upstream), Super Roc 0.20.2, y Lemonade configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`. Se requiere compilar con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151` y aplicar los parches incluidos (`qwen4exp-qsa-checkpoint-fix.patch` y, opcionalmente, `qwen4exp-mtp-graph-fork.patch`).
- Latencia y throughput: 33,95 tok/s en generación y 1435,9 tok/s en prompt processing a contexto 1k, con una petición simultánea. Tiempo de carga de 28 s.
- Requisito adicional para MTP: `-np 1` es obligatorio con `--spec-type draft-mtp`; se recomienda `--spec-draft-n-max 1` para evitar regresiones en código y resúmenes largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF (este) | ~177.000 M | 131.072 | GGUF ROCmFP4 (94,4 GB) | qwen-community-1.0 | Hugging Face, requiere fork ROCmFPX |
| Qwen/Qwen3.8-Flash-Next (base) | ~177.000 M | no disponible | pesos originales (no disponible) | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-MTP-Heads-GGUF | cabezas draft (no es un modelo completo) | no aplica | GGUF (Q8_0, Q6_K, Q4) | no disponible | Hugging Face (kingjones777) |

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que no es posible comparar rendimiento numérico con alternativas de la misma categoría. La comparativa se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (kingjones30/ROCmFPX): llama.cpp estándar no carga el archivo porque la arquitectura `qwen4exp` no está en upstream. Hay que aplicar los parches incluidos antes de compilar; una versión anterior del parche MTP compilaba con error (`'graph_mtp' was not declared in this scope`), por lo que conviene re-descargar si se obtuvo antes del 2026-09-17.
- Hardware objetivo muy restringido: las mediciones y la configuración están verificadas en gfx1151 (Ryzen AI Max+ 395). No hay garantía de funcionamiento en otras GPUs AMD o NVIDIA, ni datos de rendimiento en ellas.
- Tamaño de 94,4 GB: no cabe en GPUs de consumo convencionales con 24 GB o 48 GB; requiere memoria unificada de 128 GB o GPUs de centro de datos con suficiente VRAM.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo cuantizado a 4 bits, la pérdida de precisión puede afectar a tareas de razonamiento complejo, aunque el autor no reporta métricas de calidad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano u otros idiomas.
- Restricciones de licencia: la licencia qwen-community-1.0 (etiquetada como "other") puede imponer condiciones específicas para uso comercial; no se detallan en la información disponible, por lo que debe consultarse el texto completo de la licencia antes de usarlo en producción.
- Decodificación especulativa MTP: la mejora medida (+27,7%) corresponde a la variante Uncensored FAST (imatrix) con cabeza Q8_0 a contexto corto; el rendimiento MTP de este tier concreto no ha sido medido, y con `--spec-draft-n-max 4` se observan regresiones de hasta el −14% en código y resúmenes largos.
- El autor menciona variantes "Uncensored" en la familia, lo que puede implicar que el modelo base o algunas versiones tengan menos restricciones de seguridad; no se detalla en la información disponible si este archivo concreto es una de ellas.
- Compatibilidad de endpoints: la etiqueta "endpoints_compatible" está presente, pero no se especifica con qué plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cabezas MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork ROCmFPX del autor: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
