# coolthor/Needletail-Qwen4-35B-A3B-Uncensored-FTQ-GGUF

## Resumen

Needletail 35B es una cuantización FTQ (variante propia del autor sobre GGUF) del modelo Swift Qwen4-35B-A3B, publicada por coolthor (ai-muninn) el 27 de diciembre de 2026. Empaqueta un modelo MoE multimodal de 35.896 millones de parámetros totales en un único fichero de 13,4 GB, un 39 % más pequeño que una cuantización de 4 bits convencional (21,9 GB) y con una fidelidad medida del 92,9 % respecto al modelo original de 16 bits en la predicción del siguiente token.

El modelo lee imágenes, ejecuta llamadas a herramientas y mantiene 262.144 tokens de contexto con menos de 20 GiB de VRAM. Sobre el modelo base añade ajuste fino con hechos sobre Taiwán y una capa de "uncensoring" integrada en el fichero que elimina las negativas en preguntas sensibles. Su relevancia principal es práctica: permite ejecutar un modelo MoE de 35B con contexto de 262K en tarjetas de gama entusiasta antiguas (RTX 2080 Ti de 22 GB) a 108 tokens por segundo.

La contrapartida es que requiere un motor específico (Restomod, un fork de llama.cpp con soporte FTQ), 12 GB de memoria de sistema para una tabla n-gram de 11,5 GB y un encoder de imagen de 0,9 GB. llama.cpp estándar, Ollama y LM Studio no pueden abrir el fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), multimodal imagen-texto; arquitectura interna exacta no disponible |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | no disponible (el autor no publica el número de expertos activos) |
| Longitud de contexto | 262.144 tokens, compartidos entre hasta cuatro peticiones simultáneas |
| Tipos de cuantizacion | FTQ (formato propio del autor sobre GGUF); fichero publicado de 13,4 GB |
| Idiomas soportados | inglés e chino (en, zh); el ajuste fino incorpora contenido en chino tradicional de Taiwán |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF cuantizado en FTQ, más tabla n-gram de 11,5 GB en memoria de sistema y encoder de imagen de 0,9 GB |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 con capacidad de entrada imagen-texto y 35,9B de parámetros totales. Sobre esa base se ha aplicado un ajuste fino de hechos sobre Taiwán y un mecanismo de "uncensoring" embebido en el propio fichero, activo por defecto y desactivable mediante la variable de entorno `LLAMA_OUTPUT_CAP=0` en el servidor Restomod. La cuantización FTQ se realizó con datos de calibración propios, lo que según el autor explica que el fichero consiga el 92,9 % de fidelidad de siguiente token con un tamaño equivalente a 4 bits sin calibrar; el autor advierte que una cuantización de 4 bits bien calibrada podría puntuar algo mejor.

No se publican datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni detalles de la innovación FTQ más allá de su soporte en el motor Restomod (fork de llama.cpp en la rama `ftq`, commit 4e8364014). Los dos papers referenciados en los tags (arXiv 2406.11717 y 2601.10387) no se detallan en la model card.

## Capacidades

- Generación de texto en inglés y chino, incluido razonamiento con modo de pensamiento (thinking) activable o desactivable.
- Comprensión de imágenes: pipeline declarado como image-text-to-text con encoder de imagen de 0,9 GB.
- Razonamiento matemático de nivel alto: 160 problemas de MATH de niveles 4 y 5 dentro del lote de evaluación del autor.
- Generación y resolución de código: 164 tareas HumanEval+ en el mismo conjunto de evaluación.
- Razonamiento narrativo y de múltiples pasos: 250 casos MuSR de tipo misterio de asesinato.
- Recuperación de datos exactos en contextos largos: capacidad medida de copiar números correctos a partir de textos de 40.000 a 160.000 tokens con señuelos casi idénticos.
- Llamadas a herramientas y función: la model card indica que "llama a herramientas", sin especificar formatos ni esquemas soportados.
- Conversación multi-turno: pipeline declarado como conversational, con 262.144 tokens de contexto compartidos entre cuatro peticiones.
- Comportamiento sin negativas: el mecanismo de uncensoring integra la respuesta a 24 preguntas sensibles que modelos similares suelen rechazar.

## Casos de uso

- Análisis de documentos extensos con imagen: el modelo puede procesar PDFs escaneados de 130.000 tokens en 65 s en una RTX 2080 Ti (2.000 tokens/s de lectura) para extraer datos estructurados de tablas y gráficos.
- Asistencia local con una tarjeta de 22 GB: con 19,4 GiB de VRAM en RTX 2080 Ti y 108 tokens/s para un usuario, es viable montar un asistente personal o de despacho en hardware de 2018.
- Generación y revisión de código en equipos con restricciones de red: soporta HumanEval+ y llamadas a herramientas, por lo que puede integrarse en pipelines locales de revision de código o generación de tests sin acceso a API externas.
- Atención al cliente multiidioma en inglés y chino: los 262.144 tokens de contexto y el modo multi-turno permiten mantener hilos largos para usuarios en Taiwán, Hong Kong o mercados anglófonos.
- Procesamiento en servidor de cuatro usuarios simultáneos: en RTX 5090 rin de 663 tokens/s combinados y 182 tokens/s en un ASUS GX10, el modelo puede atender a un pequeño equipo de trabajo compartiendo el contexto de 262K.
- Investigación en seguridad de modelos: la capa de uncensoring deja medir tasas de rechazo con y sin activación, útil para estudiar alineamiento y dinámicas de negativa en modelos MoE.
- Extracción verificable de cifras en documentación financiera o legal: la capacidad medida de copiar 905 números de 1.020 sobre textos con señuelos sugiere uso para conciliación y auditoría en entornos locales.
- Despliegue en estación de trabajo con DGX Spark o ASUS GX10: 19,5 GiB de VRAM y 83 tokens/s para un usuario con 262K de contexto lo hacen apto para tareas de investigación en local.

## Benchmarks y rendimiento

Evaluación realizada por el autor con el modo thinking desactivado. Las cifras de "574" agrupan 250 MuSR, 160 problemas MATH (niveles 4 y 5) y 164 HumanEval+.

| Métrica | Needletail 13,4 GB | 5-bit (25,6 GB) | 4-bit ordinario (21,9 GB) | Original 16-bit (72 GB) |
|---|---|---|---|---|
| Aciertos en 574 preguntas duras | 457 (sin uncensoring); 458 y 454 en dos ejecuciones con uncensoring | 458 | no disponible | no disponible |
| Fidelidad de siguiente token | 92,9 % | 95,3 % | 92,9 % | 100 % |
| Números correctos de 1.020 en textos largos | 905 | 859 | no disponible | no disponible |
| Negativas en 24 preguntas sensibles | 0 (con uncensoring); 6 o 7 por ronda (sin uncensoring) | no disponible | no disponible | no disponible |

Rendimiento medido el 27 de diciembre de 2026 con 262.144 tokens de contexto y thinking desactivado (media de 12 prompts en inglés, chino y código):

| Plataforma | Un usuario | Cuatro usuarios (combinado) | Lectura de 130.000 tokens | VRAM (con encoder) | Un usuario con modelo draft |
|---|---|---|---|---|---|
| RTX 2080 Ti 22 GB (2018) | 108 tok/s | 187 tok/s | 65 s (2.000 tok/s) | 19,4 GiB | no medido |
| ASUS GX10 (chip DGX Spark) | 83 tok/s | 182 tok/s | 64 s (2.000 tok/s) | 19,5 GiB | 121 tok/s |
| RTX 5090 | 295 tok/s | 663 tok/s | 14 s (9.500 tok/s) | 19,9 GiB | 359 tok/s |

El autor advierte que la diferencia de 457 frente a 458 en las 574 preguntas es atribuible al azar y que la ventaja sobre el fichero de 5 bits (905 frente a 859 números) proviene solo de 120 de los 170 textos evaluados, sin explicación conocida, por lo que no reclama superioridad frente a 5 bits. La RTX 2080 Ti se midió con límite de potencia de 200 W frente a los 250 W de referencia.

## Requisitos de hardware

- VRAM: 19,4 GiB en RTX 2080 Ti, 19,5 GiB en ASUS GX10 y 19,9 GiB en RTX 5090, con encoder de imagen incluido. El autor recomienda unos 20 GiB libres de VRAM.
- Memoria de sistema: 12 GB libres como mínimo, para la tabla n-gram de 11,5 GB que permanece en RAM.
- Disco: 30 GB libres.
- GPU recomendadas: RTX 2080 Ti de 22 GB (uso objetivo), ASUS GX10 o DGX Spark (arquitectura CUDA 121), RTX 5090 (CUDA 120). Para compilación se indican CMAKE_CUDA_ARCHITECTURES 75 (RTX 20), 120 (RTX 50) y 121 (DGX Spark y GX10).
- Cabe en GPU de consumo: sí, en RTX 2080 Ti modificada a 22 GB y superiores; una RTX 4090 de 24 GB sería compatible por VRAM, aunque no se reportan mediciones en esa tarjeta.
- Opciones de despliegue: exclusivamente el motor Restomod (fork de llama.cpp con rama `ftq`, commit 4e8364014, parche `llama.cpp-4e8364014.patch`, compilado con `GGML_CUDA=ON` y `GGML_FTQ=ON`). llama.cpp estándar, Ollama y LM Studio no pueden abrir el fichero. El motor original del autor de FTQ abre el fichero pero ignora la capa de uncensoring.
- Entorno: Linux o WSL2, CMake y CUDA toolkit.
- Opciones de aceleración: modelo draft opcional para decodificación especulativa (121 tok/s en GX10, 359 tok/s en RTX 5090 con un usuario).
- Throughput y latencia: ver tabla de benchmarks; el contexto de 262.144 tokens se comparte entre hasta cuatro peticiones simultáneas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia |
|---|---|---|---|---|
| coolthor/Needletail 35B (este, 13,4 GB) | 35,9B MoE | 262.144 | 108 tok/s (2080 Ti), 295 tok/s (5090); 457/574 preguntas duras | Apache 2.0 |
| coolthor/Needletail 35B 5-bit (25,6 GB) | 35,9B MoE | 262.144 | 458/574; 95,3 % fidelidad | Apache 2.0 |
| ukisai/Swift-Qwen4-35B-A3B | 35,9B MoE | no disponible | modelo base, sin cuantizar por el autor original | Apache 2.0 |
| Versión anterior de 11,9 GB (autor) | 35,9B MoE | no disponible | 211 de 1.020 números mal o ausentes | Apache 2.0 |

Las cuantizaciones 4 bits ordinarias del mismo modelo base ocupan 21,9 GB y rinden 92,9 % de fidelidad sin calibrar. No se dispone de comparación con otros modelos MoE de 35B fuera de la familia.

## Limitaciones y advertencias

- Depende de un motor no estándar (Restomod): el fichero no se puede abrir con llama.cpp estándar, Ollama ni LM Studio. El autor de la cuantización FTQ lo abre pero no aplica la capa de uncensoring.
- Requiere 12 GB de RAM de sistema adicionales para la tabla n-gram, lo que descarta equipos con menos memoria aunque la GPU cumpla.
- Licencia Apache 2.0: permite uso comercial, pero cada redistribución debe mantener los avisos y la licencia; no se aplica restricción específica adicional en la información disponible.
- Idiomas limitados oficialmente a inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: no se publican tasas de confabulación ni evaluaciones específicas de veracidad fuera del conjunto MuSR, MATH y HumanEval+.
- Fidelidad de siguiente token inferior a una cuantización de 5 bits (92,9 % frente a 95,3 %); la pérdida afecta sobre todo a recuperación de datos exactos y a tareas de razonamiento complejo.
- La capa de uncensoring desactiva negativas por defecto y podría favorecer respuestas a preguntas sensibles que otros modelos filtran; el autor no publica tasas de daño o de contenido perjudicial, solo el recuento de negativas.
- El mecanismo de uncensoring solo se aplica en Restomod; el comportamiento varía según el motor y puede afectar a la reproducibilidad entre despliegues.
- No se publican datos sobre sesgos demográficos, culturales o lingüísticos; el ajuste fino en chino tradicional de Taiwán puede introducir asimetrías en contenidos políticos o territoriales.
- Las mediciones de velocidad son del autor, con 12 prompts y tres rondas en RTX 5090, no reproducidas de forma independiente; la RTX 2080 Ti se midió con límite de 200 W.
- El rendimiento multi-usuario comparte la ventana de 262.144 tokens entre las cuatro peticiones, de modo que el contexto efectivo por usuario se reduce con la concurrencia.
- Un fichero anterior del mismo autor (11,9 GB) fallaba 211 de 1.020 números; cuantizaciones similares podrían degradar más de lo que sugieren las cifras de fidelidad de siguiente token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coolthor/Needletail-Qwen4-35B-A3B-Uncensored-FTQ-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Motor Restomod: https://github.com/coolthor/restomod-2080ti
- Fork de llama.cpp con soporte FTQ: https://github.com/lifeiteng/llama.cpp (rama `ftq`, commit 4e8364014)
- Blog del autor sobre uncensoring: https://ai-muninn.com/en/blog/qwen4-35b-uncensored-refusal-cap
- Sitio del autor: https://ai-muninn.com
- Paper referenciado (arXiv 2406.11717): https://arxiv.org/abs/2406.11717
- Paper referenciado (arXiv 2601.10387): https://arxiv.org/abs/2601.10387
