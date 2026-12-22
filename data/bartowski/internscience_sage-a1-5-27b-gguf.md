# bartowski/InternScience_Sage-A1.5-27B-GGUF

## Resumen

InternScience Sage-A1.5-27B es un modelo de lenguaje y vision (VLM) orientado a tareas de investigacion cientifica que requieren varios pasos de analisis y verificacion. Lo desarrolla InternScience y esta construido sobre Qwen3.8-27B, con un pipeline `image-text-to-text` y capacidades declaradas de razonamiento agentico, generacion de codigo y uso de herramientas (tool calling). El checkpoint original cuenta con unos 28B parametros (27.320.697.856 segun los metadatos del Hub).

Esta ficha corresponde a la cuantizacion GGUF realizada por bartowski mediante llama.cpp (release b13560) con calibracion imatrix, lo que permite ejecutar el modelo en entornos locales y con hardware de consumo. La relevancia practica esta en que combina vision, agentes multi-paso y soporte de herramientas en un unico modelo abierto bajo licencia Apache 2.0, con decodificacion especulativa (MTP) y archivos que van desde 17,38 GB (Q4_K_M) hasta 54,66 GB (bf16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (built on Qwen3.8-27B; VLM) |
| Parametros totales | 27.320.697.856 (fuente: 28B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL (lista truncada en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp); requiere archivo mmproj para entrada de imagen |

## Arquitectura y entrenamiento

La informacion disponible indica que Sage-A1.5-27B es un modelo de vision-lenguaje construido sobre Qwen3.8-27B, con un recuento de parametros de 28B en el checkpoint fuente. Se declara soporte de decodificacion especulativa mediante MTP (multi-token prediction), lo que puede reducir la latencia de generacion cuando el runtime lo aprovecha. El pipeline declarado es `image-text-to-text`, y la entrada multimodal (texto e imagen) requiere un archivo `mmproj` adicional en el ecosistema GGUF.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La cuantizacion GGUF se genero con llama.cpp b13560 y calibracion imatrix, lo que suele mejorar la calidad relativa de las cuantizaciones de baja precision frente a una cuantizacion sin calibracion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un modo de "reasoning effort" configurable en el prompt (`xhigh` en los ejemplos de la model card, con etiquetas think).
- Entrada de imagen junto con texto (image-text-to-text) mediante archivo mmproj.
- Tool calling / function calling con un formato XML especifico (`tool_call`, `function`, `parameter`).
- Comportamiento agentico: la model card indica que puede dividir una pregunta en subtareas ejecutadas por subagentes y revisar su plan cuando los resultados entran en conflicto.
- Generacion de codigo (tag `code`).
- Capacidades multilingues: no disponible.
- Decodificacion especulativa via MTP.

## Casos de uso

- Revision bibliografica asistida: el modelo puede leer figuras o tablas de articulos cientificos (entrada de imagen) y resumir hallazgos, combinando vision y razonamiento multi-paso para contrastar resultados entre fuentes.
- Analisis de datos experimentales con verificacion: gracias a su capacidad de dividir subtareas y revisar el plan ante conflictos, es adecuado para flujos donde hay que comprobar hipotesis y recalcular cuando un resultado no cuadra.
- Agentes de investigacion con herramientas: mediante tool calling puede consultar APIs (por ejemplo, precios, bases de datos o buscadores) e integrar las respuestas en una cadena de razonamiento.
- Automatizacion de pipelines de analisis en local: al disponer de cuantizaciones GGUF desde 17,38 GB, se puede desplegar en estaciones de trabajo con una sola GPU de consumo para tareas de extraccion y resumen de documentos cientificos.
- Asistente de codigo para scripts cientificos: el tag `code` y el soporte de herramientas permiten generar y depurar scripts de analisis, invocando funciones externas para ejecutar o validar resultados.
- Extraccion estructurada de informacion desde imagenes: clasificacion y transcripcion de tablas, graficos o diagramas en informes tecnicos, con salida en formato controlado.
- Prototipado de agentes multi-paso en entornos sin conexion: la licencia Apache 2.0 y el formato GGUF facilitan pruebas locales de orquestacion de subagentes sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni mmproj): Q4_K_M ~17,38 GB; Q4_K_L ~18,80 GB; Q5_K_M ~20,85 GB; Q6_K ~23,78 GB; Q8_0 ~29,05 GB; bf16 ~54,66 GB.
- Con contexto largo y el proyector multimodal (mmproj) hay que sumar memoria adicional para la KV cache y las imagenes; no se dispone de cifras concretas en la informacion disponible.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una GPU de 24 GB (por ejemplo RTX 4090) es el minimo practico; para Q6_K y Q8_0 se recomienda 32 GB o mas (A100 40 GB, H100, RTX 6000 Ada); bf16 requiere 80 GB (A100/H100) o descarga parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4/Q5; en GPUs de 16 GB solo con cuantizaciones mas agresivas no listadas en el fragmento disponible o con offload parcial a RAM.
- Opciones de despliegue: llama.cpp (runtime de referencia para estos GGUF), Ollama y servidores compatibles con la API de endpoints (el repo esta marcado como `endpoints_compatible`); vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: no disponible; el soporte de MTP (decodificacion especulativa) puede mejorar el throughput cuando el runtime lo habilita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| InternScience Sage-A1.5-27B (esta ficha) | ~27,3B (28B fuente) | no disponible | Apache 2.0 | GGUF (y checkpoint original) | VLM, agentico, tool calling, MTP |
| Qwen3.8-27B (modelo base declarado) | ~27B | no disponible | no disponible | no disponible | Base sobre la que se construye Sage-A1.5 |
| Alternativas VLM de ~27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar construido sobre Qwen3.8-27B hereda los sesgos de su base, pero no se documentan en la informacion disponible.
- Riesgo de alucinacion: propio de modelos de razonamiento multi-paso; la model card recomienda validar supuestos y alternativas, lo que sugiere que el propio autor considera necesario verificar las salidas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se debe asumir cobertura multilingue sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.8-27B, no incluida en la informacion disponible.
- El formato de tool calling es estricto (XML con `tool_call`, `function` y `parameter`); un prompt mal formado puede romper la llamada a herramientas.
- La entrada de imagen requiere descargar y configurar el archivo mmproj; sin el, el modelo funciona solo como texto.
- El repo GGUF ocupa 444,9 GB en total por incluir todas las cuantizaciones; hay que descargar unicamente el archivo deseado.
- La lista de cuantizaciones de la model card aparece truncada en la informacion disponible (termina en IQ4_NL), por lo que pueden existir archivos adicionales no listados aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/InternScience_Sage-A1.5-27B-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- llama.cpp (release b13560): https://github.com/ggml-org/llama.cpp/releases/tag/b13560
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
