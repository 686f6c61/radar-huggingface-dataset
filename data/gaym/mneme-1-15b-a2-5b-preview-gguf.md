# Gaym/mneme-1-15B-A2.5B-preview-GGUF

## Resumen

Mneme-1 15B A2.5B Preview GGUF es una cuantizacion en formato GGUF del modelo Mneme-1 15B A2.5B Preview, desarrollado por TheRofli y empaquetado por el usuario Gaym. Se trata de un fine-tune de MiniCPM5 orientado a generacion de codigo, llamadas a herramientas (tool calling) y respuestas estructuradas en JSON. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token, lo que permite un rendimiento cercano a un modelo denso de mayor tamano con un coste computacional reducido.

El paquete ofrece dos variantes cuantizadas: una version de 16 GiB (Q8_0 + Q4_K) orientada a maxima fidelidad respecto al modelo BF16 original, y una version de 8 GiB Balanced (Q3_K + IQ4_XS) pensada para presupuestos de VRAM ajustados. Ambas incluyen el tokenizador y la plantilla de chat integrados, y estan preparadas para su uso con llama.cpp y llama-server con una API compatible con OpenAI. El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado como research preview, con soporte declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en MiniCPM5 |
| Parametros totales | 15.002.556.640 (aproximadamente 15B) |
| Parametros activos | Aproximadamente 2.5B por token |
| Longitud de contexto | Hasta 32.768 tokens (probado a 8K y 32K) |
| Tipos de cuantizacion | Q8_0 + Q4_K (build 16 GiB); Q3_K + IQ4_XS (build 8 GiB Balanced) |
| Idiomas soportados | Ingles (etiqueta oficial); el autor reporta evaluaciones tambien en ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) derivada de MiniCPM5, con 15B parametros totales y aproximadamente 2.5B activos por token. Esta configuracion permite que, durante la inferencia, solo se compute una fraccion de los parametros, reduciendo el coste de generacion frente a un modelo denso equivalente. El modelo base es TheRofli/mneme-1-15B-A2.5B-preview, y esta ficha corresponde a una cuantizacion GGUF realizada por Gaym con dos configuraciones de precision mixta.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo esta afinado para codigo, llamadas a herramientas y respuestas estructuradas, e incluye un protocolo de relay en JSON con un system prompt especifico. Las cuantizaciones fueron evaluadas midiendo la divergencia KL respecto al modelo BF16 original y la perplejidad en texto mixto, con resultados documentados en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles.
- Llamadas a funciones y herramientas (function calling) con formato estructurado.
- Salidas estructuradas en JSON, incluyendo un protocolo de relay propio del modelo.
- Razonamiento en varios pasos con modo de razonamiento activable (etiquetas think, desactivado por defecto en los benchmarks).
- Generacion de codigo y asistencia en tareas de programacion.
- Capacidad matematica basica verificada en el conjunto de pruebas de relay (6/24 respuestas correctas en el build 16 GiB).
- Soporte multilingue limitado: ingles oficial, con evaluacion adicional en ruso por parte del autor.
- Integracion con llama.cpp y llama-server mediante API compatible con OpenAI.

## Casos de uso

- Asistentes de codigo en local: el modelo puede generar y completar codigo en un entorno sin conexion gracias a su formato GGUF y su integracion con llama.cpp, con un consumo de VRAM de entre 7.4 y 9.4 GiB segun la variante y la longitud de contexto.
- Automatizacion de llamadas a herramientas: su soporte de function calling y salidas JSON lo hace adecuado para orquestar acciones en pipelines internos, validando siempre la accion propuesta antes de ejecutarla.
- Respuestas estructuradas en produccion: el protocolo de relay en JSON permite integrar el modelo en sistemas que requieren salidas parseables, como formularios, extraccion de datos o generacion de informes.
- Chat multi-turno con contexto largo: con hasta 32K tokens de ventana, puede mantener conversaciones extensas o procesar documentos largos en tareas de resumen y preguntas y respuestas.
- Despliegue en hardware modesto: la variante de 8 GiB Balanced permite ejecutar el modelo en GPUs de gama consumer con 8 GiB de VRAM, manteniendo un rendimiento de aproximadamente 136 tokens por segundo cerca de 8K de contexto.
- Evaluacion e investigacion de cuantizaciones: el repositorio incluye benchmarks detallados (KL, perplejidad, Global-MMLU) que lo convierten en un caso de estudio util para investigar el impacto de distintas estrategias de cuantizacion en modelos MoE.
- Prototipado de agentes: el modo de razonamiento y el soporte de tool calling permiten construir agentes de varios pasos en entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento

Los datos provienen de evaluaciones locales del autor con el modo de razonamiento desactivado, comparando las dos variantes GGUF con los archivos oficiales Q4_K_M y Q3_K_M-imatrix-prot del modelo base.

| Prueba | 16 GiB | 8 GiB Balanced | Q4 oficial | Q3 protegido |
|---|---:|---:|---:|---:|
| Global-MMLU, ingles | 208/256 | 208/256 | 201/256 | 207/256 |
| Global-MMLU, ruso | 179/256 | 178/256 | 168/256 | 181/256 |
| Total opcion multiple | 387/512 | 386/512 | 369/512 | 388/512 |
| Llamadas a herramientas requeridas | 48/48 | 48/48 | 48/48 | 48/48 |
| Respuestas directas con herramientas disponibles | 12/12 | 12/12 | 12/12 | 12/12 |
| Respuestas de relay validas | 24/24 | 22/24 | 14/24 | 22/24 |
| Relay valido con respuesta matematica correcta | 6/24 | 8/24 | 5/24 | 7/24 |
| KL medio respecto a BF16 (menor es mejor) | 0.03249 | 0.07358 | 0.12622 | 0.07504 |
| Perplejidad en texto mixto (menor es mejor) | 3.7164 | 3.8127 | 3.9294 | 3.7940 |

El build de 16 GiB reduce la KL un 74,3 % respecto a Q4 y un 56,7 % respecto a Q3 protegido. El build Balanced reduce la KL un 2,1 % respecto a Q3 protegido en 73.728 predicciones, aunque su puntuacion en opcion multiple y su perplejidad son ligeramente peores.

## Requisitos de hardware

- VRAM pico a 8K de contexto: 8,74 GiB (16 GiB) y 7,44 GiB (8 GiB Balanced).
- VRAM pico a 32K de contexto: 9,37 GiB (16 GiB) y 7,80 GiB (8 GiB Balanced).
- Mediciones realizadas en una NVIDIA A40 de 48 GB con llama.cpp, flash attention y cache KV en Q8_0. El autor no ha probado los archivos en tarjetas fisicas de 8 o 16 GiB.
- El build Balanced cabe en una GPU consumer de 8 GiB a 8K de contexto con un solo slot; a 32K quedan aproximadamente 200 MiB de margen antes de reservas del driver, por lo que puede ser necesario descargar capas a CPU.
- Opciones de despliegue: llama.cpp (build reciente con soporte para `minicpm5_moe` e IQ4_XS), llama-server con API compatible con OpenAI, llama-cli.
- Throughput de generacion medido: 137,7 tokens/s (16 GiB) y 136,1 tokens/s (Balanced) cerca de 8K; 81,1 tokens/s y 80,7 tokens/s cerca de 32K.
- Parametros recomendados: `-ngl 99` para descargar todas las capas en GPU, o `-ngl 26` si falta VRAM (reduce la velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mneme-1 15B A2.5B Preview (GGUF) | 15B totales / 2.5B activos | 32K | Apache 2.0 | Hugging Face (Gaym) |
| Mneme-1 15B A2.5B Preview (original) | 15B totales / 2.5B activos | 32K | Apache 2.0 | Hugging Face (TheRofli) |
| MiniCPM5 (modelo base) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (MoE de aproximadamente 15B con soporte de tool calling). La comparativa mas directa es con las cuantizaciones oficiales del propio modelo base, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- Etiquetado como research preview: no esta pensado para uso en produccion sin validacion adicional.
- Soporte de idiomas limitado oficialmente al ingles; el ruso se evalua pero no esta declarado como idioma soportado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el autor recomienda validar las acciones y argumentos propuestos antes de ejecutarlos.
- El protocolo de relay en JSON requiere el system prompt original y el modo de razonamiento desactivado; su uso incorrecto puede degradar la calidad de las respuestas.
- Las etiquetas de 8 y 16 GiB son objetivos de diseno, no limites verificados en tarjetas fisicas de esas capacidades.
- El rendimiento en tareas matematicas dentro del relay es bajo (6/24 y 8/24 respuestas correctas).
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un research preview conviene revisar la model card del modelo base para restricciones adicionales.
- Los resultados de benchmarks son muestras locales del autor, no evaluaciones independientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Gaym/mneme-1-15B-A2.5B-preview-GGUF
- Modelo base: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview
- Cuantizaciones oficiales del modelo base: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/tree/99febac013852cb2c319bcbbaf55ef6ac43bd812
- System prompt del protocolo de relay: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview/blob/5dfc907b350da0c3f9427c00b0566bc162d909a9/mneme_relay_system_prompt.txt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp con soporte para `minicpm5_moe`: https://github.com/ggml-org/llama.cpp/tree/7e99755453eb8bde3054c969bc737ae8c5433268
