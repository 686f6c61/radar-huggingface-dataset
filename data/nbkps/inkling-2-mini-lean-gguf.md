# nbKPS/Inkling-2-Mini-Lean-GGUF

## Resumen

Inkling-2-Mini-Lean-GGUF es una cuantización y ajuste fino ligero del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario nbKPS bajo el paraguas de Kith Precision Services. Se trata de un derivado independiente, no oficial, que no ha sido producido ni respaldado por Thinking Machines Lab. El modelo conserva la arquitectura de mezcla de expertos (MoE) completa del original, sin podar ningún experto, y comprime los pesos a unos 3,3 bits por parámetro (10,75 GB en total) para que quepa íntegramente en una GPU de 24 GB de VRAM.

El ajuste consiste en un LoRA de rango 8 aplicado a la proyección de salida de la atención de las capas 20 a 23, entrenado sobre 73 prompts de código, ingeniería de software, uso de herramientas agéntico, razonamiento y formato de respuesta, generados por el propio modelo. Posteriormente se cuantizaron los pesos con una matriz de importancia, manteniendo atención, embeddings y salida en Q8_0 y los cuatro tensores de atención ajustados en F32. Es un modelo solo de texto: la torre de visión del original no está incluida.

Es relevante porque demuestra una estrategia práctica para desplegar un MoE de 27.000 millones de parámetros totales con contexto entrenado de hasta 1 millón de tokens en hardware de consumo (RTX 3090) o en plataformas con memoria unificada (Strix Halo, Apple Silicon), mediante el servidor de inferencia Annul y un parche específico para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 24 capas (capas 6-17 repetidas tres veces), 128 expertos por capa, 8 activos por token |
| Parametros totales | 26.976.354.816 (aprox. 27,0 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (entrenado a 1M) |
| Tipos de cuantizacion | IQ2_S / IQ3_S en expertos; Q8_0 en atención, embeddings y salida; F32 en cuatro salidas de atención ajustadas; formato GGUF (tipo IQ2_M en los ejemplos de ejecución) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (10.748.822.880 bytes, 3,30 bits por peso) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 24 capas, donde las capas 6 a 17 se ejecutan tres veces (recursión de bloques), con 128 expertos por capa y 8 expertos activos por token. El ajuste fino se realizó con un LoRA de rango 8 sobre la proyección de salida de atención de las capas 20 a 23, entrenado sobre las respuestas propias del modelo a 73 prompts, incluyendo el razonamiento y la respuesta completa sin editar. El LoRA se fusionó en los pesos a precisión completa.

La cuantización utilizó una matriz de importancia calculada sobre texto general y sobre el propio texto del modelo. Se asignaron IQ2_S a las proyecciones gate y up de las capas 0-19, IQ3_S a las capas 20-23, IQ3_S a las proyecciones down de las capas 0-5 y 20-23, e IQ2_S a las capas 6-19. La anchura de los expertos es 1152, que no es múltiplo de 256 (el tamaño de bloque de IQ2_S/IQ3_S); para evitar un tipo de cuantización mayor, cada proyección down se rellenó con columnas de ceros hasta 1280, y la activación se rellena en tiempo de ejecución con ceros para que el producto sea exactamente el original. Esto requiere un parche en llama.cpp (`patches/inkling2-expert-pad-b12800.patch`, contra la etiqueta `b12800`) o el servidor Annul. La perplejidad en texto general (ventanas de 2048 tokens, 69 fragmentos) es de 6,128 ± 0,057, frente a 5,959 antes de la cuantización (+2,8%).

## Capacidades

- Generación de texto en modo conversacional.
- Razonamiento y respuesta con formato, incluyendo etiquetas think (modo de pensamiento) según la model card.
- Programación y ingeniería de software (etiquetas `coding`).
- Uso de herramientas y flujos agénticos (etiqueta `agentic`).
- Razonamiento multi-paso con contexto largo de hasta 1 millón de tokens.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Visión: no incluida (el modelo es solo de texto; la torre de visión del original se ha omitido).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, lo que permite mantener el historial completo de un cliente y documentos de referencia en una sola ventana sin truncamiento.
- Generación de código en producción: gracias a sus capacidades de programación y uso de herramientas, puede integrarse en pipelines de CI/CD para revisión de código, generación de pruebas o resolución de incidencias con acceso a herramientas externas.
- Agentes autónomos de múltiples pasos: la etiqueta `agentic` y el soporte de tool calling permiten construir agentes que planifican, ejecutan herramientas y verifican resultados dentro de un bucle de razonamiento.
- Análisis de documentos extensos: con 1M de tokens de contexto, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código completas.
- Asistente de desarrollo integrado en el IDE: el modelo puede ejecutarse en una RTX 3090 de 24 GB con el servidor Annul, ofreciendo completado y explicación de código con baja latencia (72,9-80,3 tok/s en modo solo con C=1).
- Despliegue en hardware con memoria unificada: en AMD Ryzen AI Max+ 395 (Strix Halo, 128 GB) o Apple Silicon, el modelo puede servir hasta 28 peticiones concurrentes con un rendimiento agregado de 283,1 tok/s, adecuado para equipos de desarrollo o entornos de investigación compartidos.
- Procesamiento por lotes de texto con contexto largo: la reutilización de prompt (`--ink-prompt-reuse`) permite reutilizar prefijos de contexto de hasta 33k tokens con rendimientos de 82,8-89,6 tok/s en Strix Halo, útil para tareas repetitivas sobre el mismo documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento cuantitativo es la perplejidad en texto general:

| Metrica | Valor |
|---|---|
| Perplejidad (ventanas 2048 tokens, 69 fragmentos) | 6,128 ± 0,057 |
| Perplejidad antes de cuantizar | 5,959 |
| Incremento por cuantizacion | +2,8% |

Rendimiento de inferencia medido con Annul (`main @ dd5985f`, KV `TQ4`, contexto 1M, 0 spills):

| Plataforma | Prefill en frio | Decodificacion |
|---|---|---|
| NVIDIA RTX 3090 (24 GB, sm_86, 8 lanes) | 30k tokens en 7,40 s (3.929 tok/s) | C=1: 72,9-80,3 tok/s; C=4: 133,3 agg tok/s; C=8: 247,2 agg tok/s |
| AMD Ryzen AI Max+ 395 / Strix Halo (128 GB, gfx1151, 28 lanes) | 32,9k tokens en 10,70 s (3.075 tok/s) | C=1: 44,4 tok/s (writer); C=8: 148,2 agg tok/s; C=16: 220,2 agg tok/s; C=28: 283,1 agg tok/s |

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 10,75 GB (3,30 bits por peso), diseñado para caber en una GPU de 24 GB con margen para KV cache y buffers.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB, sm_86) con Catalyst-CUDA; AMD Ryzen AI Max+ 395 / Strix Halo (128 GB de memoria unificada) con Catalyst-AQL; Apple Silicon (arm64) con Catalyst-Metal.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB; no se indica compatibilidad con GPUs de menos VRAM.
- Opciones de despliegue: servidor Annul (`annul_vellum_serve`, Apache 2.0, con decodificación especulativa SoloSpec sin modelo borrador y prefill INT4 `TQ4`), y llama.cpp con el parche `patches/inkling2-expert-pad-b12800.patch` contra la etiqueta `b12800`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. En RTX 3090, prefill de 30k tokens en 7,40 s y decodificación de 72,9-80,3 tok/s en solitario; en Strix Halo, 44,4 tok/s en solitario y hasta 283,1 tok/s agregados con 28 slots concurrentes.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base `thinkingmachines/Inkling-2-Mini` es la referencia directa, pero no se incluyen sus especificaciones completas ni resultados de benchmarks para comparar. Tampoco se detallan alternativas de la misma categoría (MoE de ~27B con contexto de 1M).

## Limitaciones y advertencias

- Modelo solo de texto: la torre de visión del original no está incluida, por lo que no puede procesar imágenes.
- Derivado no oficial: no está producido ni respaldado por Thinking Machines Lab; es un ajuste independiente de Kith Precision Services.
- La cuantización agresiva (3,30 bits por peso) introduce una degradación medible: +2,8% de perplejidad respecto a los pesos sin cuantizar.
- El relleno con ceros de la anchura de los expertos (1152 a 1280) requiere un parche específico en llama.cpp o el servidor Annul; el llama.cpp estándar no lee la anchura rellenada.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad o tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se especifica cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado conviene revisar las condiciones del modelo base.
- El ajuste fino se realizó sobre 73 prompts y respuestas del propio modelo, lo que puede introducir sesgos hacia su propio estilo de respuesta.
- La matriz de importancia para la cuantización se calculó sobre texto general y texto propio del modelo; el rendimiento en dominios muy especializados puede degradarse más que la perplejidad general indica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/Inkling-2-Mini-Lean-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Servidor Annul: https://github.com/Kith-Precision-Services/annul
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
