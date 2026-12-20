# desert-ant-labs/muse-glimmer-1.5

## Resumen

Muse Glimmer 1.5 es un modelo de lenguaje de 30 000 millones de parámetros desarrollado por Meta y redistribuido por Desert Ant Labs en formato `.antk` para su SDK de inferencia en dispositivo. Se trata de la conversión sin pérdidas de los pesos NVFP4 originales de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, empaquetados junto con un cabezal de borrador DFlash-2 de decodificación especulativa por difusión de bloques. El modelo está pensado para ejecutarse en macOS (Apple Silicon con Metal), Linux y Windows, sobre GPU NVIDIA con CUDA, otras GPU con Vulkan o sobre CPU.

Su relevancia radica en combinar una ventana de contexto nativa de 1 millón de tokens con pesos NVFP4 de 4 bits y decodificación especulativa integrada, lo que permite alcanzar velocidades de generación muy altas en hardware de escritorio. Según las mediciones del autor, el modelo genera 598 tokens/s en una NVIDIA RTX 5090, 126,7 tokens/s en un Mac Studio M3 Ultra y 65 tokens/s en un Mac mini M6 de 32 GB, siempre con lote 1 y decodificación greedy.

La arquitectura es un transformer de 52 capas con un esquema de atención mixto 3:1 entre ventana deslizante con RoPE y atención global sin codificación posicional (NoPE), respaldado por una caché KV global Q8 con paginación perezosa. Está orientado a código de contexto largo, matemáticas y razonamiento profundo de un solo turno en equipos con 24 GB de memoria o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con atención mixta 3:1 (ventana deslizante RoPE + global NoPE) |
| Parametros totales | 30B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1 000 000 tokens nativos (caché KV global Q8 con paginación perezosa) |
| Tipos de cuantizacion | NVFP4 (4 bits nativo); pesos empaquetados en `.antk` |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (Desert Ant SDK); edición Silver 17,44 GB con DFlash-2, edición Standard 15,68 GB sin cabezal de borrador; `tokenizer.json` de 28,1 MB |
| Modelo base | `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (relación: cuantizado) |
| Libreria | desert-ant |
| Estado | Beta |
| Plataformas | macOS, Linux, Windows (Metal, CUDA, Vulkan, CPU) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 52 capas con un diseño de atención híbrido: tres capas de atención de ventana deslizante con RoPE por cada capa de atención global sin codificación posicional (NoPE). Esta combinación reduce el coste de la caché KV en contextos muy largos y permite sostener una ventana nativa de 1 millón de tokens mediante una caché KV global cuantizada a Q8 con paginación perezosa. Los pesos base están en NVFP4, un formato de coma flotante de 4 bits con escala por bloque, lo que reduce el tamaño del modelo a unos 15,68 GB sin cabezal de borrador.

La innovación técnica principal del paquete es la integración de DFlash-2, un mecanismo de decodificación especulativa basada en difusión de bloques. El cabezal de borrador (17,44 GB en la edición Silver) propone varios tokens por paso y el modelo base los verifica en paralelo, multiplicando el rendimiento de generación respecto a la decodificación autoregresiva convencional: en la RTX 5090 la velocidad pasa de 94,4 tokens/s sin borrador a 598 tokens/s con DFlash-2 en la tarea `code_long`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y otros idiomas.
- Razonamiento profundo de un solo turno con control de esfuerzo de razonamiento (`reasoning_effort`).
- Generación de código de contexto largo, con resultados de 99,4 % pass@1 en HumanEval.
- Resolución de problemas matemáticos, con 97,0 % en GSM8K.
- Ventana de contexto nativa de 1 millón de tokens para tareas que requieren arrastrar documentos o repositorios completos.
- Decodificación especulativa DFlash-2 integrada para acelerar la inferencia.
- Ejecución en dispositivo en Apple Silicon (Metal), GPU NVIDIA (CUDA), otras GPU (Vulkan) y CPU.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistencia de programación en repositorios grandes: con 1 millón de tokens de contexto, el modelo puede recibir varios archivos y el historial de cambios de un repositorio completo para responder preguntas, generar parches o refactorizar código sin fragmentar el contexto.
- Generación de código en pipelines de CI/CD: los 444 tokens/s medidos en HumanEval en una RTX 5090 permiten integrar el modelo en tareas de revisión automática, generación de pruebas o corrección de errores con latencias bajas.
- Razonamiento matemático y análisis técnico: los 97 puntos sobre 100 en GSM8K lo hacen adecuado para cuadernos interactivos de cálculo, verificación de derivaciones y resolución de problemas paso a paso en local.
- Asistentes de escritorio privados: al ejecutarse en un MacBook Pro M4 Max o en un Mac mini M6 de 32 GB, permite desplegar un asistente conversacional sin enviar datos a la nube, útil en entornos con requisitos de confidencialidad.
- Procesamiento de documentos extensos: informes legales, contratos o manuales de cientos de miles de tokens pueden analizarse en una sola pasada gracias a la ventana nativa de 1M y a la caché KV Q8 paginada.
- Evaluación y benchmarking local de modelos: el SDK incluye el comando `da bench muse-glimmer-15` para medir velocidad en la máquina del usuario, útil para dimensionar hardware antes de desplegar.
- Prototipado de aplicaciones Swift: la integración con el paquete Swift del SDK (`LLM.load(.museGlimmer15)`) permite incorporar el modelo en aplicaciones nativas de macOS con streaming de tokens.

## Benchmarks y rendimiento

Resultados de calidad medidos por Desert Ant Labs en una NVIDIA RTX 5090 con CUDA, lote 1, decodificación greedy, DFlash-2 activado y `reasoning_effort=low` (19 de diciembre de 2026):

| Benchmark | Resultado | Velocidad |
|---|---|---|
| GSM8K (100 problemas) | 97/100 (97,0 %) | 407,3 tokens/s |
| HumanEval (164 problemas) | 163/164 (99,4 % pass@1) | 444,0 tokens/s |

Velocidad de decodificación (tokens/s, B=1 greedy, contexto nativo de 1M, edición Silver):

| Dispositivo | Tarea | Desert Ant DFlash-2 | Meta `muse-inference` DFlash-2 | Desert Ant sin borrador |
|---|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB) | `code_long` | 598,0 | 580,9 | 94,4 |
| NVIDIA RTX 5090 (32 GB) | `quicksort` | 266,8 | 250,4 | 95,3 |
| Mac Studio M3 Ultra (96 GB) | `code_long` | 126,7 | 92,1 | 39,7 |
| Mac Studio M3 Ultra (96 GB) | `quicksort` | 61,9 | 52,5 | 40,1 |
| MacBook Pro M4 Max (36 GB) | `code_long` | 86,1 | 77,5 | 22,5 |
| MacBook Pro M4 Max (36 GB) | `quicksort` | 45,7 | 46,4 | 23,1 |
| Mac mini M6 (32 GB) | `code_long` | 65,0 | 41,7 | 9,7 |
| Mac mini M6 (32 GB) | `quicksort` | 25,9 | 21,3 | 9,9 |

No se han publicado resultados de benchmarks adicionales (MMLU, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada mínima: 24 GB para la edición Standard (15,68 GB de pesos); 32 GB recomendados para contextos largos con la edición Silver (17,44 GB de pesos más caché KV).
- GPU NVIDIA: RTX 5090 de 32 GB validada con 598 tokens/s en `code_long`; el SDK usa CUDA.
- Apple Silicon: Mac Studio M3 Ultra (96 GB), MacBook Pro M4 Max (36 GB) y Mac mini M6 (32 GB) validados con Metal; el modelo cabe en equipos de 32 GB.
- Otras GPU: soporte mediante Vulkan, sin cifras de rendimiento publicadas.
- CPU: soporte incluido, sin cifras de rendimiento publicadas.
- Opciones de despliegue: Desert Ant SDK (Swift, versión 7.0.3 o superior) y Desert Ant CLI (`da run muse-glimmer-15`, `da bench muse-glimmer-15`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; el modelo sin borrador rinde entre 6 y 10 veces menos en `code_long` en RTX 5090, por lo que DFlash-2 es determinante para el rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Muse Glimmer 1.5 (Desert Ant) | 30B | 1M | Apache-2.0 | `.antk`, SDK Desert Ant |
| Muse Glimmer 1.5 30B NVFP4 (Meta, upstream) | 30B | 1M | Apache-2.0 | NVFP4, `muse-inference` |
| Alternativas de 30B de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el repositorio upstream de Meta, del que este paquete es una conversión sin pérdidas: comparten pesos base y cabezal DFlash-2, y las diferencias medidas se deben al motor de inferencia (Ant Kernels v0.1.6 frente a `muse-inference 0.1.0rc6`). En la mayoría de las filas Desert Ant es más rápido, con la excepción de `quicksort` en el MacBook Pro M4 Max (45,7 frente a 46,4 tokens/s). No se dispone de datos de otros modelos comparables de 30B en la información proporcionada.

## Limitaciones y advertencias

- Estado beta: el paquete se marca como Beta y puede cambiar sin aviso.
- Dependencia del SDK: los pesos en `.antk` solo se cargan con el SDK o la CLI de Desert Ant; no son directamente utilizables con vLLM, llama.cpp u otras herramientas estándar.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; como todo LLM, puede generar contenido incorrecto con apariencia de certeza.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Idiomas: la model card declara inglés y multilingüe, pero no se especifica la lista de idiomas ni la calidad por idioma; el rendimiento en castellano no está verificado.
- Contexto: aunque la ventana nativa es de 1M tokens, la caché KV Q8 con paginación perezosa requiere memoria adicional; con 24 GB de memoria el contexto práctico será menor que con 32 GB o más.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta y del SDK de Desert Ant.
- Rendimiento: las cifras de velocidad se midieron con lote 1 y decodificación greedy; con lotes mayores o sampling el throughput puede variar.
- La edición Standard no incluye el cabezal DFlash-2, por lo que pierde la mayor parte de la aceleración en tareas de código largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/muse-glimmer-1.5
- Pesos (tag v0.1.0): https://huggingface.co/desert-ant-labs/muse-glimmer-1.5/tree/v0.1.0
- Modelo base upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- CLI de Desert Ant: https://github.com/Desert-Ant-Labs/desert-ant-cli
