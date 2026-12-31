# Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF es una cuantización GGUF de bajo bit del modelo MoE deepseek-ai/DeepSeek-V4.1-Flash-1214, preparada por el usuario Harsha001 para ejecutarse en equipos AMD Strix Halo con 128 GB de memoria unificada. El trabajo combina poda de expertos (se conservan 312 de los 384 expertos por capa), cuantización de 1 a 2 bits con kernels ROCmFPX/ROCMIQ específicos para Strix Halo y una variante "uncensored" obtenida mediante abliteration. El resultado son dos builds: `ROCMIQ_STRIX_FAST` (Q4) y `IQ1_S_ROCMIQ-E312` (Q5), que ocupan unos 93,5 GiB y 94,9 GiB de memoria de GPU respectivamente, sin contar el contexto.

El interés actual radica en que permite ejecutar un modelo de 646.558.342.704 parámetros totales en una sola máquina de consumo con 128 GB de memoria unificada, a velocidades medidas de 28 a 30 tok/s en prosa y chat y hasta 45 tok/s en edición de ficheros con la opción de especulación por n-gramas. Es un caso claro de cuantización extrema orientada a hardware concreto, no un modelo nuevo entrenado desde cero.

El repositorio acumula 84.778 descargas y 11 likes en el momento de la consulta, y su licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), derivada de DeepSeek-V4.1-Flash-1214; 384 expertos por capa en el modelo base, 312 conservados tras poda |
| Parametros totales | 646.558.342.704 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas con ventanas de 40.000 y 59.000 tokens) |
| Tipos de cuantizacion | GGUF de bajo bit: `ROCMIQ_STRIX_FAST` (Q4) e `IQ1_S_ROCMIQ-E312` (Q5, con expertos a 1-2 bits); uso de imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de 547,8 GB repartido en shards) |

## Arquitectura y entrenamiento

El modelo es una cuantización de un MoE preentrenado: DeepSeek-V4.1-Flash-1214. La model card indica que en el modelo base cada capa contiene 384 expertos y que esta cuantización elimina 72 por capa, conservando los 312 considerados más útiles, lo que hace viable el ajuste en 128 GB. Los expertos conservados se almacenan a 1-2 bits y el router (con parte en Q4_K y F16) se mantiene en mayor precisión. El proceso de cuantización utiliza imatrix y presets propios de `llama-quantize` definidos en el repositorio ROCmFPX (`ROCMIQ_STRIX_FAST` y `ROCMIQ_STRIX`).

No se publican en la información disponible detalles sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo RLHF o DPO. La variante "uncensored" se obtiene por abliteration (eliminación de la dirección de rechazo en los pesos), según las etiquetas del repositorio. La build Q5 se reconstruyó el 31 de diciembre de 2026 seleccionando de nuevo los 312 expertos a partir de una evaluación del modelo completo sobre unos 620.000 ejemplos de texto (el detalle queda truncado en la model card). La decodificación especulativa se realiza mediante especulación por n-gramas (`--spec-type ngram-adapt`), sin drafter separado.

## Capacidades

- Generación de texto conversacional en modo multi-turno.
- Generación y edición de código; se cita una evaluación de 60 tareas de HumanEval dentro de una misma conversación.
- Razonamiento con modo de pensamiento extendido, truncado a 16.000 tokens en los ejemplos de la model card (etiquetas think).
- Capacidades de visión, según la model card ("Vision included").
- Edición de ficheros y tareas de agente en un único chat, con aceleración específica mediante especulación por n-gramas.
- Adherencia a instrucciones mejorada para prompts que el modelo original rechazaría, al haber aplicado abliteration ("most refusals removed").
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y pipeline `text-generation`.
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistente de programación local sobre hardware AMD Strix Halo: con 93,5 GiB de memoria de GPU y 28-30 tok/s en código nuevo, permite autocompletar y revisar código sin depender de servicios en la nube.
- Edición y refactorización de ficheros en repositorios pequeños y medianos: la especulación por n-gramas lleva la edición de ficheros a 45,8 tok/s en pruebas, lo que la hace adecuada para tareas de reescritura repetitiva dentro de un mismo chat.
- Atención al cliente o chat multi-turno en entornos con requisitos de privacidad: el modelo se ejecuta íntegramente en una máquina local con 128 GB de memoria unificada, sin envío de datos a terceros.
- Investigación en seguridad y alineamiento: la variante abliterated permite estudiar respuestas ante prompts que un modelo alineado rechazaría, aunque con cautela por la pérdida de seguridad asociada.
- Generación de documentación y prosa técnica: el rendimiento medido en prosa (26-28 tok/s) es suficiente para redactar y resumir documentos largos en modalidad interactiva.
- Procesamiento de conversaciones largas: se documentan pruebas con ventanas de 40.000 y 59.000 tokens, útiles para análisis de documentos extensos o revisión de logs, aunque a mayor longitud baja la velocidad (unos 25 tok/s de media sobre 40.000 tokens).
- Prototipado de agentes locales con tool calling: la etiqueta `endpoints_compatible` y el uso con servidor de inferencia (llama.cpp/ROCmFPX) permiten montar un backend compatible con clientes de chat o agentes.

## Benchmarks y rendimiento

No se han publicado resultados completos de benchmarks en la información disponible. Los únicos datos de calidad son los aportados por el colaborador blueandhack: 58 de 60 tareas de HumanEval resueltas con la opción de especulación por n-gramas frente a 57 sin ella, y perplejidad 3,056 frente a 3,055. La model card afirma que la build Q5 está "aproximadamente un 30 % más cerca del modelo completo" que la anterior, sin cifras absolutas.

| Metrica | Valor | Notas |
|---|---|---|
| HumanEval (60 tareas) | 58/60 | Con especulación por n-gramas |
| HumanEval (60 tareas) | 57/60 | Sin especulación por n-gramas |
| Perplejidad | 3,056 / 3,055 | Con y sin especulación |
| Velocidad prosa | 28,1 tok/s | Strix Halo MS-S1 MAX, Linux, Vulkan RADV, sin drafter |
| Velocidad código | 27,8 tok/s (28,6 tras optimizaciones de shaders) | Mismo equipo |
| Edición de ficheros | 45,8 tok/s | Con parche de especulación por n-gramas |
| Edición en chat de 59.000 tokens | 34,8 tok/s | Con parche |
| 60 tareas de código en un chat | 30,3 tok/s | Con parche |
| Prosa sobre 40.000 tokens | ~25 tok/s | Media declarada |

## Requisitos de hardware

- Memoria: unos 93,5 GiB de GPU para `ROCMIQ_STRIX_FAST` y 94,9 GiB para `IQ1_S_ROCMIQ-E312`, sin contar el contexto. Encaja en máquinas con 128 GB de memoria unificada como el Minisforum MS-S1 MAX o portátiles Strix Halo.
- GPU: orientado exclusivamente a APUs AMD Strix Halo (128 GB); no está pensado para tarjetas NVIDIA ni para GPUs de consumo de menor memoria.
- Cabe en GPU de consumo: sí, en el sentido de APU de consumo Strix Halo de 128 GB; no cabe en RTX 4090 (24 GB) ni en GPUs similares.
- Despliegue: requiere el fork ROCmFPX (https://github.com/HV3002/ROCmFPX) en su rama `main` posterior al 23 de diciembre de 2026, compilado con CMake. El servidor se arranca con `LLAMA_GRAPH_SLOTS=1` y `--spec-type ngram-adapt` para la especulación por n-gramas.
- Latencia y throughput: 28-30 tok/s en conversación y código nuevo, hasta 45,8 tok/s en edición de ficheros, unos 25 tok/s de media en respuestas de 40.000 tokens. No se han medido los tiempos en Windows ni en ROCm con las builds actuales.
- Descarga: 211 GB para la build Q4 y 212,2 GB para la Q5, repartidas en shards de un repositorio de 547,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion / formato | Rendimiento medido | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo (`ROCMIQ_STRIX_FAST`) | 646.558.342.704 | no disponible | GGUF 1-2 bits + poda de expertos (312/384) | 28-30 tok/s chat, hasta 45,8 tok/s edición | MIT | AMD Strix Halo 128 GB |
| DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo (`IQ1_S_ROCMIQ-E312`) | 646.558.342.704 | no disponible | GGUF, expertos 1-2 bits, 312/384 expertos | 22,9 tok/s (build anterior; Q5 nueva sin medir) | MIT | AMD Strix Halo 128 GB |
| DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | safetensors originales | no disponible | no disponible | Servidor/nube |
| deepseek-ai/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF (release anterior del mismo autor) | 646.558.342.704 | no disponible | GGUF con kernels ROCmFPX anteriores | 18,4-22,9 tok/s | no disponible | AMD Strix Halo 128 GB |

## Limitaciones y advertencias

- La poda de 72 de los 384 expertos por capa reduce la calidad respecto al modelo completo; la propia model card reconoce que hay que "acercarse" al modelo original y que la Q5 está "un 30 % más cerca" tras el recuento del 31 de diciembre.
- El estado "uncensored" por abliteration elimina buena parte de los rechazos: aumenta el riesgo de generar contenido dañino, sesgado o inapropiado en producción y debilita las salvaguardas de alineamiento del modelo base.
- La cuantización a 1-2 bits en expertos es agresiva: los estudios citados (perplejidad 3,056 frente a 3,055 y 58/60 frente a 57/60 en HumanEval) son comparaciones internas y no certifican fidelidad frente al modelo original.
- Riesgo de alucinación: no se dispone de evaluaciones de veracidad o coherencia en la información disponible.
- Rendimiento dependiente de plataforma: los datos medidos son en Linux con Vulkan RADV sobre un MS-S1 MAX; Windows y ROCm no están medidos, y las velocidades dependen del driver, la versión de kernels, el modo de consumo y la longitud del prompt.
- La instalación exige compilar el fork ROCmFPX y estar en una versión concreta de `main` posterior al 23 de diciembre de 2026; no es un despliegue estándar de llama.cpp.
- Requisitos de memoria de 93,5-94,9 GiB sin contexto: añadir un contexto largo puede exceder los 128 GB de un equipo Strix Halo.
- Licencia MIT sobre la cuantización, pero la model card no detalla la licencia del modelo base ni restricciones adicionales de DeepSeek; conviene verificarlas antes de un uso comercial.
- Idiomas soportados no disponibles: no hay confirmación oficial del conjunto de idiomas cubiertos.
- El tamaño del repositorio (547,8 GB) y de las descargas (211-212 GB) implican costes de almacenamiento y tiempo de descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Repositorio ROCmFPX: https://github.com/HV3002/ROCmFPX
- Commit de la mejora de especulación por n-gramas: https://github.com/HV3002/ROCmFPX/commit/dc91524c2
- Recetas de cuantización: https://github.com/HV3002/ROCmFPX/blob/main/tools/strix-bed/RECIPES.md
- Página de blueandhack con datos de velocidad: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/2
- Datos del parche de velocidad: https://huggingface.co/datasets/blueandhack/strix-fast-pelican-runs/tree/main/speed-patch
- Release anterior del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Papers citados en las etiquetas: https://arxiv.org/abs/2604.18556 y https://arxiv.org/abs/2605.00649
