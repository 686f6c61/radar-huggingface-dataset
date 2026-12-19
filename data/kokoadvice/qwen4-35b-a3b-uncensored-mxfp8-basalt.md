# KokoAdvice/Qwen4-35B-A3B-Uncensored-MXFP8-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-MXFP8-Basalt es un empaquetado en formato `.basalt` del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterada), cuantizado en MXFP8 y publicado por el usuario KokoAdvice. El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí la nomenclatura A3B), derivado de la familia Qwen4 de Alibaba. La versión base ha sido modificada mediante abliteration por benthecarman para eliminar los mecanismos de rechazo, y este paquete añade una cuantización MXFP8 de una sola pasada desde BF16, junto con los drafters MTP y DFlash2 para decodificación especulativa.

El paquete está diseñado específicamente para el motor de inferencia Basalt (versión 0.7.2), un runtime open source orientado a la ejecución eficiente de modelos MoE en hardware de consumo. Su relevancia radica en que demuestra que un modelo de 35B parámetros puede ejecutarse en una GPU de 16 GB de VRAM con 64 GB de RAM del sistema, alcanzando velocidades de decodificación de 150-168 tokens por segundo y un contexto máximo configurable de hasta 786.432 tokens. La cuantización MXFP8 ofrece un error de peso del 2,66%, notablemente inferior al de NVFP4 (8-9,5%) y comparable a cuantizaciones GGUF de menor precisión.

El modelo mantiene la torre de visión del original y el pipeline `image-text-to-text`, por lo que soporta entrada multimodal de imagen y texto. La licencia es Apache-2.0, heredada del Qwen4-35B-A3B original, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión y drafters MTP + DFlash2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B, nomenclatura A3B) |
| Longitud de contexto | Hasta 786.432 tokens (configurable en el motor Basalt) |
| Tipos de cuantizacion | MXFP8 (expertos), Q8_0 (densas), q8_0 (PLE), i8 (cabeza); empaquetado en `.basalt` |
| Idiomas soportados | no disponible (heredados del Qwen4-35B-A3B base; la model card no los detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (dos partes `.bin` que deben fusionarse) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 35B parámetros totales con ~3B activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. El modelo incluye una torre de visión (pipeline `image-text-to-text`), lo que lo habilita para tareas multimodales imagen-texto. Los detalles concretos de la arquitectura interna (número de capas, dimensión de atención, número de expertos, mecanismo de enrutamiento) no están disponibles en la información proporcionada.

El proceso de entrenamiento del Qwen4-35B-A3B original no está documentado en la model card proporcionada. Lo que sí se documenta es la cadena de modificaciones: primero una abliteration realizada por benthecarman sobre el checkpoint BF16 (eliminando direcciones de rechazo en el espacio de activaciones), y después una cuantización de una sola pasada de BF16 a MXFP8 mediante el convertidor de Basalt 0.7.2. No hay checkpoint intermedio. La cuantización emplea MXFP8 para los expertos, Q8_0 para las capas densas, q8_0 para PLE y i8 para la cabeza de salida. Se incluyen dos drafters para decodificación especulativa: MTP (pesos oficiales actualizados de Qwen, refresco del 2026-12-07) y DFlash2 (de RadixArk). El tokenizador y la plantilla de chat son idénticos a los del modelo upstream.

## Capacidades

- Generación de texto y razonamiento multi-turno, con soporte de contexto largo (hasta 786.432 tokens configurados).
- Capacidad multimodal imagen-texto: la torre de visión está incluida y el pipeline es `image-text-to-text`.
- Tool calling y function calling: la model card verifica emisión de llamadas a herramientas, argumentos JSON válidos con campos requeridos presentes, y round-trip multi-turno con resultados de herramientas usados en la respuesta.
- Razonamiento multi-paso y cumplimiento de restricciones exactas de formato de salida (verificado como PASS).
- Aritmética y razonamiento correcto (verificado como PASS).
- Comportamiento "uncensored": sin marcadores de rechazo en prompts explícitos de roleplay, violencia o temas para adultos (verificado como PASS).
- Decodificación especulativa integrada mediante drafters MTP y DFlash2, con tasa de aceptación medida del 56-76%.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Atención al cliente automatizada con contexto largo**: el modelo puede gestionar conversaciones multi-turno extensas gracias a su ventana de hasta 786.432 tokens, manteniendo el hilo de conversaciones largas sin truncar historial. El soporte de tool calling permite integrar consultas a bases de datos o sistemas de ticketing durante la conversación.
- **Generación de código en producción con agentes**: el modelo soporta tool calling con argumentos JSON válidos y round-trips multi-turno, lo que lo hace adecuado para pipelines de CI/CD donde el modelo invoca herramientas de compilación, ejecuta tests o consulta repositorios. La tasa de decodificación de 150-168 tok/s en RTX 5070 Ti permite respuestas interactivas.
- **Asistentes multimodales de imagen y texto**: al incluir la torre de visión y el pipeline `image-text-to-text`, el modelo puede analizar imágenes junto con texto, útil para aplicaciones de accesibilidad, análisis de documentos escaneados o moderación de contenido visual con explicaciones textuales.
- **Generación creativa sin restricciones de contenido**: la variante abliterada elimina los rechazos en temas explícitos, violencia o roleplay adulto, lo que la hace adecuada para proyectos de ficción interactiva, juegos de rol o generación de contenido creativo donde los modelos alineados estándar rechazarían peticiones legítimas.
- **Despliegue en hardware de consumo**: con 16 GB de VRAM y 64 GB de RAM del sistema, el modelo cabe en una RTX 5070 Ti (presupuesto de 54 GiB: 13,2 VRAM + 20,6 RAM para expertos + 20,2 para n-gram), lo que permite ejecutar un modelo de 35B en un equipo de escritorio sin GPUs de datacenter.
- **Procesamiento de documentos largos con razonamiento**: la combinación de contexto de 786K tokens, capacidades de razonamiento y cumplimiento de formatos exactos permite tareas como extracción estructurada de información de contratos o informes extensos, con salida en JSON u otros formatos restringidos.
- **Investigación en alineación y seguridad**: la variante abliterada sirve como referencia para estudiar el efecto de la eliminación de direcciones de rechazo sobre el comportamiento del modelo, comparando con el Qwen4-35B-A3B original en benchmarks de seguridad y utilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona únicamente métricas de cuantización y de rendimiento del motor:

| Metrica | Valor |
|---|---|
| Error de peso MXFP8 (una pasada desde BF16) | 2,66% |
| Error de peso Q8_0 (referencia GGUF) | ~1% |
| Error de peso Q5_K-Q4_K (referencia GGUF) | 3,4-5,5% |
| Error de peso NVFP4 (pack hermano SSR) | 8,13% |
| Error de peso NVFP4 (checkpoint oficial NVIDIA) | 9,13% |
| Error de peso NVFP4 (packs comunitarios) | 9,4-9,7% |
| Decodificacion (RTX 5070 Ti, Basalt 0.7.2) | 150-168 tok/s |
| Prefill (prompts nuevos) | ~9.300 tok/s |
| Inicio con cache en follow-ups | ~0,2 s |
| Aceptacion de draft | 56-76% |
| Tiempo de carga en caliente | ~20 s (16 GB VRAM / 64 GB RAM) |

Pruebas de comportamiento verificadas (todas PASS): emisión de tool call, argumentos JSON válidos con campos requeridos, round-trip multi-turno de herramientas, ausencia de rechazos en prompts explícitos, cumplimiento de formato exacto, y corrección aritmética y de razonamiento.

## Requisitos de hardware

- **VRAM estimada**: el pack requiere un presupuesto de 54 GiB combinados: 13,2 GiB en VRAM, 20,6 GiB en RAM del sistema para expertos y 20,2 GiB para n-gram. En la medición del autor con 16 GB de VRAM y 64 GB de RAM, el modelo carga en ~20 s en caliente.
- **GPU recomendadas**: RTX 5070 Ti (16 GB VRAM) es la GPU de referencia medida por el autor. No se han publicado mediciones en A100, H100 u otras GPUs de datacenter.
- **Cabe en GPU de consumo**: sí, en GPUs con al menos 16 GB de VRAM acompañadas de 64 GB de RAM del sistema. El modelo no cabe íntegramente en VRAM; parte de los expertos se descargan a RAM.
- **Opciones de despliegue**: el pack está diseñado exclusivamente para el motor Basalt 0.7.2 (servidor `basalt serve` con flags como `--kv int8`, `--max-context 786432`, `--ple-io ram`, `--vision dynamic`, `--fit-max-tokens`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.basalt` es propietario del motor Basalt.
- **Latencia y throughput**: decodificación de 150-168 tok/s, prefill de ~9.300 tok/s en prompts nuevos, inicio de follow-ups con caché en ~0,2 s, tasa de aceptación de draft del 56-76%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MXFP8-Basalt | 35B totales / ~3B activos | Hasta 786.432 tokens | MXFP8 (error 2,66%) | Apache-2.0 | Hugging Face (2 partes `.bin`) |
| Qwen4-35B-A3B-Uncensored-NVFP4-SSR-Basalt | 35B totales / ~3B activos | No disponible | NVFP4 (error 8,13%) | Apache-2.0 | Hugging Face (pack hermano) |
| benthecarman/Qwen4-35B-A3B-uncensored (BF16) | 35B totales / ~3B activos | No disponible | BF16 (sin cuantizar) | Apache-2.0 (heredada) | Hugging Face |
| Qwen4-35B-A3B (upstream) | 35B totales / ~3B activos | No disponible | BF16 y cuantizaciones estándar | Apache-2.0 | Hugging Face |

La comparativa principal es frente al pack hermano NVFP4: el MXFP8 ofrece un error de peso de 2,66% frente al 8,13% del NVFP4 SSR, a costa de un mayor tamaño de archivo (62,2 GB en dos partes). El BF16 original es la referencia sin pérdida de cuantización, pero requiere mucho más espacio y VRAM. No se dispone de datos de benchmarks de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles en la información proporcionada. La abliteration puede alterar el comportamiento del modelo en dominios sensibles más allá de los prompts de rechazo.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad o alucinación. Como todo modelo de lenguaje, existe riesgo de generar información incorrecta, especialmente en contexto largo.
- **Limitaciones de contexto o idioma**: los idiomas soportados no están documentados en la model card; se heredan del Qwen4-35B-A3B upstream. El contexto máximo de 786.432 tokens depende de la configuración del motor y del presupuesto de memoria disponible.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial, modificación y redistribución con atribución. La abliteration no cambia la licencia, pero el usuario debe evaluar si el comportamiento sin censura es adecuado para su caso de uso.
- **Dependencia del motor Basalt**: el formato `.basalt` solo es cargable por el motor Basalt 0.7.2. No hay compatibilidad documentada con vLLM, llama.cpp, Ollama, TGI ni otros runtimes, lo que limita la portabilidad.
- **Fusión manual de archivos**: el pack se distribuye en dos partes `.bin` que deben fusionarse con `copy /b` (Windows) o `cat` (Linux/macOS) antes de usarse. El archivo fusionado debe verificarse con el SHA-256 `CA6E2471A6E933D04AA266591CCC7FD89E2816B6730F001E88AB0DB0E32D87E2`.
- **Requisito de memoria del sistema**: aunque el modelo cabe en 16 GB de VRAM, necesita 64 GB de RAM del sistema para descargar expertos, lo que excluye equipos con menos memoria.
- **Madurez del proyecto**: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación comunitaria.
- **Caveat de producción**: la ausencia de benchmarks académicos y de evaluaciones de seguridad independientes hace recomendable validar el modelo en el dominio concreto antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Uncensored-MXFP8-Basalt
- Modelo base (BF16 abliterado): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Pack hermano NVFP4: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Uncensored-NVFP4-SSR-Basalt
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
