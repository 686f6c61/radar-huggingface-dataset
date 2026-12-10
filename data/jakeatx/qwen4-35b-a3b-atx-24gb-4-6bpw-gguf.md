# jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35.896.231.808 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (la designación A3B indica esa activación). El modelo base emplea una arquitectura híbrida que combina atención lineal, atención completa y una tabla de embeddings N-gram por capa de gran tamaño (20.000 millones de parámetros), además de una cabeza MTP (multi-token prediction) integrada para decodificación especulativa. Está publicado con licencia Apache 2.0 y admite entrada de imagen y texto.

La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF publicada por el usuario jakeatx bajo el nombre Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF. Su objetivo es empaquetar los 35.900 millones de parámetros en un único archivo de 20,47 GB (19,06 GiB) que quepa íntegramente en los 24 GB de VRAM de una RTX 3090 o 3090 Ti, manteniendo hasta 500.224 tokens de contexto con caché KV de 4 bits. Es relevante porque permite ejecutar localmente un MoE multimodal de 35B con contexto de 500K en hardware de consumo de gama alta, algo que las cuantizaciones estándar de llama.cpp no logran con ese nivel de fidelidad.

La cuantización emplea formatos propietarios de llamAmpere (AI6.5NL, AmpInt+, SJ-KVaRN) que no cargan en llama.cpp estándar: requiere llamAmpere v0.8.1 o superior, con v0.8.2.2+ recomendada para aprovechar la cabeza MTP de diciembre integrada. Además, el modelo depende de una tabla de embeddings N-gram externa de entre 11,52 y 21,76 GB que se descarga por separado y se comparte entre niveles de cuantización.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal y completa, tabla de embeddings N-gram por capa y cabeza MTP integrada (42 capas) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | ~3.000 millones por token (designación A3B) |
| Longitud de contexto | Hasta 500.224 tokens (verificado con caché KV de 4 bits SJ-KVaRN) |
| Tipos de cuantizacion | 4,6 bpw global: AI6.5NL (6,5 bits) en proyecciones de atención sensibles, expertos compartidos y cabeza de salida; AmpInt+ de 5 y 4 bits en expertos enrutados (calibración Hessiana); Q8_0 en embeddings y residuales de hiperconexión; BF16 en normas y puertas de atención lineal |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere); archivo principal de 20,47 GB más tabla N-gram externa en GGUF (q8_0, q5_1 o iq4_nl) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 42 capas con 35.900 millones de parámetros totales y unos 3.000 millones activos por token. La arquitectura incorpora atención lineal combinada con atención completa, residuales de hiperconexión y una tabla de embeddings N-gram por capa de 20.000 millones de parámetros que el modelo original separa del tronco principal. Incluye además una cabeza MTP (multi-token prediction) que actúa como borrador para decodificación especulativa.

Esta cuantización concreta preserva la cabeza MTP de diciembre de Qwen in situ dentro del mismo archivo, sin VRAM adicional ni archivo borrador separado, y mantiene las 40 capas principales del tronco bit a bit intactas respecto al original. Los expertos enrutados se calibran con cuantización ponderada por Hessiana usando tipos AmpInt+ de 4 y 5 bits, mientras que las proyecciones de atención sensibles, los expertos compartidos y la cabeza de salida se guardan en AI6.5NL de 6,5 bits. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con modo thinking (etiquetas think) y muestreo recomendado de temperature=1.0, top_p=0.95, top_k=20.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector multimodal opcional mmproj-Qwen4-35B-A3B-BF16.gguf.
- Procesamiento de vídeo a través del mismo proyector multimodal opcional.
- Decodificación especulativa con la cabeza MTP integrada (activa por defecto en llamAmpere v0.8.2.2+) y modo DFlash 2 de muestreo exacto mediante el borrador opcional de 5 capas en Q5_K_M.
- Servido multi-usuario con llama-server y -np mayor que 1, con la cabeza MTP integrada funcionando también en ese modo.
- API compatible con OpenAI en http://127.0.0.1:8080.
- Soporte de contexto largo de hasta 500.224 tokens con caché KV cuantizada en 4 bits (SJ-KVaRN).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en local: con 500.224 tokens de contexto, el modelo puede ingerir libros técnicos completos, expedientes o bases de código de gran tamaño en una sola pasada sobre una RTX 3090, sin depender de servicios en la nube.
- Asistente de programación en estación de trabajo: el MoE de 3B activos mantiene latencia baja por token mientras el tronco de 35B aporta calidad de razonamiento; se integra vía API compatible con OpenAI en editores e IDE.
- Procesamiento de imágenes y vídeo con descripción textual: con el proyector mmproj cargado, sirve para extraer descripciones, transcribir escenas o responder preguntas sobre fotogramas en pipelines de catalogación local.
- Atención al cliente autoalojada: el contexto de 500K permite mantener historiales de conversación muy largos y documentación de producto en la misma ventana, con la API OpenAI-compatible facilitando la integración en backends existentes.
- Investigación sobre decodificación especulativa: la cabeza MTP integrada y el borrador DFlash 2 opcional permiten medir aceleraciones de generación sin archivos adicionales, útil para experimentos de optimización de inferencia en Ampere.
- Servido multi-usuario en un solo equipo: llama-server con -np mayor que 1 y caché KV de 4 bits permite atender varias sesiones concurrentes en 24 GB de VRAM, adecuado para equipos pequeños o laboratorios.
- Evaluación de cuantizaciones de alta fidelidad: la tabla N-gram externa en tres niveles (q8_0, q5_1, iq4_nl) con desviaciones KLD documentadas permite estudiar el compromiso entre disco y calidad en modelos MoE con embeddings separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente documenta métricas de ajuste y calidad de cuantización:

| Metrica | Valor |
|---|---|
| VRAM maxima verificada | 22.356 MiB de un techo de 23.552 MiB (1.196 MiB de margen) |
| Contexto verificado | 500.224 tokens (99,2 % de llenado de prompt) |
| Capas en GPU | 42 de 42 |
| Tamano del archivo principal | 20.468.150.688 bytes (20,47 GB / 19,06 GiB) |
| Tamano del borrador DFlash 2 | 346.120.864 bytes (0,35 GB / 330,1 MiB) |
| Tabla N-gram q8_0 | 21,76 GB; coincide con BF16 dentro de 0,0003 KLD |
| Tabla N-gram q5_1 | 15,36 GB; dentro de ~1 % (0,0002 KLD) de BF16 |
| Tabla N-gram iq4_nl | 11,52 GB; +0,0004 a +0,0008 KLD frente a BF16 |

Los datos de velocidad (throughput y latencia) medidos en RTX 3090 a 350 W con llamAmpere v0.8.2.2 aparecen truncados en la información proporcionada y no se pueden reproducir.

## Requisitos de hardware

- VRAM estimada para inferencia: 22.356 MiB de pico con contexto de 500.224 tokens y caché KV de 4 bits, sobre un techo de 24 GB (23.552 MiB). Con contextos menores el consumo baja, pero el peso del modelo ya ocupa 20,47 GB.
- GPU recomendadas: RTX 3090 y RTX 3090 Ti (Ampere, 24 GB), que son el objetivo declarado de esta cuantización. No se garantiza compatibilidad con otras arquitecturas, ya que los formatos AI6.5NL y AmpInt+ son específicos de llamAmpere para Ampere.
- Cabe en GPU de consumo: sí, en RTX 3090/3090 Ti de 24 GB. No cabe en tarjetas de 16 GB o menos sin offload parcial.
- Almacenamiento: se requiere además la tabla N-gram externa (11,52 a 21,76 GB según variante), que por defecto se transmite bajo demanda desde SSD NVMe sin ocupar VRAM ni RAM del sistema.
- Opciones de despliegue: exclusivamente llamAmpere v0.8.1 o superior (v0.8.2.2+ recomendada), en Linux y Windows, mediante llama-server con API compatible con OpenAI. No carga en llama.cpp estándar, Ollama, vLLM ni TGI.
- Flags de ejecución: -c 500224 -np 1 -fa on -ctk sjkvarn4 -ctv sjkvarn4, más --ple apuntando a la tabla N-gram y, opcionalmente, --mmproj para imagen y vídeo.
- Latencia y throughput: no disponibles en la información proporcionada (la sección de velocidad de la model card está truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-24GB-4.6bpw (esta ficha) | 35,9B totales / ~3B activos | 500.224 | Apache 2.0 | Solo llamAmpere | Cuantización 4,6 bpw con tabla N-gram externa; 20,47 GB |
| Qwen/Qwen4-35B-A3B (modelo base) | 35,9B totales / ~3B activos | No disponible | Apache 2.0 | Ecosistema estándar (según publicación original) | Pesos sin cuantizar; requiere hardware muy superior a 24 GB |
| Cuantizaciones GGUF estándar de llama.cpp | No disponible | No disponible | Según modelo base | llama.cpp, Ollama | No soportan los formatos AI6.5NL, AmpInt+ ni SJ-KVaRN de esta ficha |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta cuantización con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia exclusiva de llamAmpere: los archivos no cargan en llama.cpp estándar ni en otros runners; el usuario queda atado a las releases de un fork mantenido por un solo desarrollador.
- La tabla de embeddings N-gram es obligatoria y se descarga aparte (hasta 21,76 GB adicionales); sin ella el modelo no funciona correctamente.
- La verificación de encaje en 24 GB se realizó en una RTX 3090 a 350 W con un margen de solo 1.196 MiB; variaciones de driver, versión de llamAmpere o contexto pueden agotar la VRAM.
- La cabeza MTP integrada usa una distribución de muestreo ligeramente distinta al muestreo exacto; para reproducibilidad exacta hay que recurrir al borrador DFlash 2 opcional.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; se aplican los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponible; conviene validar el comportamiento multilingüe antes de usarlo en producción fuera del inglés.
- Soporte de tool calling y function calling: no confirmado en la documentación; verificar antes de diseñar agentes sobre esta cuantización.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del fork llamAmpere y las condiciones de redistribución de los formatos propietarios deben revisarse por separado.
- La model card advierte que el contenido citado es material de referencia del autor y no debe tratarse como instrucciones de ejecución.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de companions (tabla N-gram y proyector multimodal): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Repositorio de llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
