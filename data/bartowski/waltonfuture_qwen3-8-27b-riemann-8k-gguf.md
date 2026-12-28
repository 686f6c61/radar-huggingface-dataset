# bartowski/WaltonFuture_Qwen3.8-27B-Riemann-8K-GGUF

## Resumen

WaltonFuture_Qwen3.8-27B-Riemann-8K-GGUF es la version cuantizada en formato GGUF del modelo WaltonFuture/Qwen3.8-27B-Riemann-8K, un modelo de 27.000 millones de parametros afinado mediante supervisión (SFT) sobre el dataset WaltonFuture/Riemann-8K-SFT para demostración de teoremas en Lean 4. Lo ha cuantizado bartowski utilizando llama.cpp (release b13714) con matriz de importancia (imatrix), lo que permite ejecutar el modelo en hardware de consumo con perdidas reducidas de calidad en comparación con cuantizaciones sin imatrix.

El proposito del modelo original es recibir un teorema con un marcador en el lugar de la demostración y generar un termino de prueba que pueda ser verificado por Lean. El pipeline declarado en el Hub es image-text-to-text, lo que indica soporte de entrada de texto e imagen cuando se acompaña del fichero mmproj apropiado. El repositorio incluye un rango amplio de cuantizaciones, desde BF16 completo (53,81 GB) hasta formatos legacy y Q4_1 (17,51 GB), pasando por Q8_0, Q6_K, Q5_K y Q4_K_M (17,14 GB), que el autor recomienda como equilibrio entre tamano y rendimiento.

Es relevante ahora por dos motivos: primero, porque la cuantizacion GGUF con imatrix facilita desplegar modelos de razonamiento matemático especializado en entornos locales; segundo, porque el modelo emplea un formato de prompt con etiquetas think y un modo de esfuerzo de razonamiento configurable ("xhigh" en la plantilla incluida), que permite ajustar la profundidad de la cadena de razonamiento a tareas de demostración formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen, transformer; el modelo base es Qwen3.8-27B según la model card) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M y otras variantes del repo |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con llama.cpp b13714 + imatrix); fichero mmproj para multimodal |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de indicar que procede de Qwen3.8-27B. El modelo original es un checkpoint de 27B afinado con supervisión (SFT) sobre el dataset WaltonFuture/Riemann-8K-SFT, que el autor describe como datos de prueba formal en Lean 4. El pipeline declarado es image-text-to-text, lo que implica que el checkpoint base admite entrada multimodal (texto e imagen) cuando se usa junto al archivo mmproj correspondiente.

La cuantizacion la ha realizado bartowski con llama.cpp release b13714, aplicando matriz de importancia (imatrix) para compensar la perdida de precision en las capas mas sensibles. La model card indica explicitamente que no se utiliza decodificacion especulativa. El prompt de la plantilla arranca con un mensaje de sistema que fija el esfuerzo de razonamiento en "xhigh" y solicita validar supuestos, considerar alternativas y priorizar correccion, consistencia y claridad; el turno del asistente comienza con una etiqueta think abierta, de modo que el modelo genera su cadena de razonamiento antes de la respuesta final. La plantilla tambien documenta un formato de llamada a herramientas en XML (<tool_call>, <function=...>, <parameter=...>) para function calling.

## Capacidades

- Generación y finalización de demostraciones formales en Lean 4: recibe un teorema con un marcador y produce un termino de prueba pensado para su verificacion por Lean.
- Cadena de razonamiento configurable mediante etiquetas think y un nivel de esfuerzo de razonamiento ("xhigh") indicado en el mensaje de sistema.
- Function calling / tool calling con un formato XML especificado en la plantilla de prompt, que desacopla la llamada a la herramienta de la respuesta en lenguaje natural.
- Entrada multimodal (texto e imagen) cuando se acompaña del fichero mmproj, segun el pipeline image-text-to-text declarado.
- Razonamiento matemático en lenguaje natural y en formalizacion combinada, dado el entrenamiento sobre datos de prueba formal en Lean 4.
- Conversacional (tag "conversational"), con soporte multi-turno: la plantilla marca con im_start/im_end turnos de sistema, usuario y asistente.
- Compatible con endpoints del Hugging Face Hub (tag "endpoints_compatible").
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia a demostración formal en Lean 4: enviar a un desarrollador o investigador un teorema formalizado con un agujero en la prueba y recibir un termino candidato para verificar con `lean`. Es el proposito directo del modelo y aprovecha su afinado sobre Riemann-8K-SFT.
- Coautoría en formalizaciones de análisis y teoría de números: integrar el modelo en un flujo de trabajo de IDE (VS Code con extensiones de Lean) para proponer pasos intermedios y terminos de prueba, validandolos siempre con el verificador.
- Extracción de estructura de pruebas para entrenamiento posterior: usar el modelo como generador de borradores en un pipeline de destilacion o de augmentation de datos de prueba formal.
- Prototipos de asistentes de function calling con el formato XML propuesto en la plantilla (por ejemplo, invocar utilidades de consulta de precios, busquedas o calculos) mediante un parser propio del formato <tool_call>.
- Despliegue local de razonamiento matematico en estaciones de trabajo: la cuantizacion Q4_K_M (17,14 GB) o Q5_K_M (20,61 GB) permite cargar el modelo en GPUs de consumo con 24 GB, sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece bf16, Q8_0, Q6_K, Q5_K y Q4_K en multiples variantes, lo que permite medir la degradacion en verificaciones de Lean sobre el mismo conjunto de teoremas.
- Audiencia investigadora que necesite experimentar con el modelo base sin infraestructura de inferencia a gran escala, usando llama.cpp o Ollama con el fichero GGUF correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (cifras tomadas de los tamanos de fichero de la model card): Q8_0 28,60 GB; Q6_K_L 24,65 GB; Q6_K 23,54 GB; Q6_K_S 22,54 GB; Q5_K_M 20,61 GB; Q5_K_S 19,25 GB; Q4_K_L 18,56 GB; Q4_1 17,51 GB; Q4_K_M 17,14 GB; BF16 53,81 GB. Hay que sumar el desbordamiento por KV cache, que depende de la longitud de contexto, no disponible.
- GPU recomendadas: para BF16 completo, H100 80 GB o A100 80 GB. Para Q8_0 y Q6_K, 32-40 GB (A100 40 GB, L40S). Para Q5 y Q4, GPUs de 24 GB como RTX 4090, RTX 3090 o RTX 4090 D.
- Cabe en GPU de consumo: si, con Q4_K_M (17,14 GB) o Q5_K_M (20,61 GB) en tarjetas de 24 GB; conviene reducir el contexto o usar cuantizacion Q4 si la KV cache es grande.
- Opciones de despliegue: llama.cpp (el formato GGUF es nativo), Ollama, servidores compatibles con llama.cpp; tambien es posible usar el formato en herramientas que consuman GGUF como LM Studio. El tag "endpoints_compatible" indica compatibilidad con endpoints del Hub. No hay informacion sobre soporte en vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- La model card recomienda Q4_K_M (17,14 GB) como compromiso entre tamano y calidad.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos suficientes para comparar rendimiento o disponibilidad con otros modelos de demostración formal de tamano similar (por ejemplo, versiones afinadas de Qwen o de Llama para Lean). La licencia del modelo tambien aparece como "no disponible", por lo que no se puede contrastar con alternativas bajo licencias conocidas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaltonFuture_Qwen3.8-27B-Riemann-8K-GGUF | ~27B | no disponible | sin benchmarks publicados | no disponible | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al tratarse de un afinado sobre datos de prueba formal, el comportamiento fuera del dominio matematico puede degradarse respecto al modelo base.
- Riesgo de alucinacion: alto en terminos de pruebas formales, porque el modelo puede generar terminos sintacticamente plausibles que no pasen la verificacion de Lean. Toda salida debe comprobarse con `lean` u otro verificador; no se debe asumir correccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican. El prompt de la plantilla asume etiquetas think y un formato concreto con im_start/im_end; el uso con otras plantillas puede empeorar los resultados.
- Restricciones de licencia: la licencia aparece como "no disponible". No se debe asumir uso comercial permitido sin consultar primero el repositorio del modelo base (WaltonFuture/Qwen3.8-27B-Riemann-8K) y su licencia original.
- Multiplicidad de cuantizaciones: la calidad de cada fichero varia; la model card indica que no hay decodificacion especulativa y que la cuantizacion usa imatrix, pero no cuantifica la degradacion en cada nivel. No asumir equivalencia entre Q4 y Q8.
- Fichero mmproj: el soporte multimodal requiere el archivo mmproj asociado; la model card remite a una seccion "multimodal" que no se ha podido revisar en su totalidad en la informacion proporcionada.
- Repositorio de 438,1 GB: la descarga completa es onerosa; conviene fijar un unico fichero de cuantizacion segun la VRAM disponible.
- Fecha de creacion reciente (2026-12-28) y cero descargas/likes en los metadatos: el modelo no cuenta aun con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bartowski/WaltonFuture_Qwen3.8-27B-Riemann-8K-GGUF
- Modelo base: https://huggingface.co/WaltonFuture/Qwen3.8-27B-Riemann-8K
- Dataset de SFT: https://huggingface.co/datasets/WaltonFuture/Riemann-8K-SFT
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp utilizada (b13714): https://github.com/ggml-org/llama.cpp/releases/tag/b13714
- Fichero recomendado Q4_K_M: https://huggingface.co/bartowski/WaltonFuture_Qwen3.8-27B-Riemann-8K-GGUF/blob/main/WaltonFuture_Qwen3.8-27B-Riemann-8K-Q4_K_M.gguf
