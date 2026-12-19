# infosave/Ternary-Bonsai-2-27B-cmf

## Resumen

Ternary Bonsai 2 27B CMF Q2TP es una conversión al formato CMF (Cortiq Model Format) del paquete MLX de 2 bits de Prism ML, un modelo de lenguaje de 27.000 millones de parámetros con pesos ternarios (Q2TP, cuantización de 2 bits por parámetro). La conversión la firma el usuario infosave y está pensada para ejecutarse con el runtime Cortiq (v0.6.9 o superior), un motor de inferencia escrito en Rust que soporta backends CUDA, Vulkan y Metal nativo.

El modelo resuelve el problema de desplegar un LLM de 27B en hardware de consumo o en una única GPU de gama profesional: al comprimir los pesos a un ternario empaquetado de 2 bits, el artefacto completo ocupa 7,681 GiB, lo que permite cargarlo íntegramente en una RTX A5000 de 24 GB o en un Apple M4 con 24 GiB de memoria unificada. El perfil de contexto y la arquitectura subyacente no se detallan en la información disponible; el modelo base es `prism-ml/Ternary-Bonsai-2-27B-mlx-2bit` y la conversión conserva los tensores auxiliares y de normalización con sus precisiones declaradas.

Es relevante ahora porque demuestra que la cuantización ternaria con operadores afines y Hadamard firmado puede llevarse a producción en GPUs NVIDIA mediante Vulkan y CUDA, con tasas de decodificación medidas de 33,8–33,9 tok/s en una RTX A5000 y alrededor de 42 tok/s en una RTX 4090, aunque todavía por debajo de la referencia oficial de Prism en CUDA (unos 87 tok/s en la misma RTX 4090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: prism-ml/Ternary-Bonsai-2-27B-mlx-2bit; pesos ternarios empaquetados Q2TP con operadores afines y Hadamard firmado) |
| Parametros totales | 27B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2TP ternario de 2 bits empaquetado (dtype16 Q2TP en CMF, con escala afín ajustada); no es una conversión Q4TP |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | CMF (`Ternary-Bonsai-2-27B-Q2TP-Affine.cmf`, 8.247.698.536 bytes / 7,681 GiB) |
| Libreria | cortiq |
| Pipeline | text-generation |
| SHA-256 | `fb0f1a9cdb0434bc9ce50eb6473bc2ca4a71d6994ad61314bbd7e2f11c4e29e8` |
| Runtime requerido | Cortiq v0.6.9 (CUDA requiere 0.8.96 o superior) |
| Backends validados | CUDA en NVIDIA RTX A5000; Vulkan en NVIDIA RTX 4090; Metal nativo en Apple M4 |
| Alcance | Generación de texto; la fusión imagen/texto no está soportada por este perfil |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (tipo de transformer, número de capas, atención, etc.) ni los datos de entrenamiento (tokens, composición del dataset, si hubo RLHF o DPO). Lo que sí se detalla es el esquema de cuantización: las 402 matrices grandes empaquetadas usan el dtype16 Q2TP de CMF con operadores afines y Hadamard firmado explícitos y obligatorios. El operador afín preserva los signos y ceros ternarios, y la escala ajustada de CMF introduce una pequeña aproximación en la escala. El autor advierte explícitamente de que esto no es una conversión Q4TP, ni un nuevo dtype Q2TP-T, ni una copia byte a byte de los pesos originales.

En el plano de la ejecución, Cortiq 0.6.9 incorpora inferencia Vulkan residente y kernels Q2 nativos para Metal; la optimización ternaria en Metal opera directamente sobre los pesos empaquetados de dos bits. El prefill en Metal se hace por trozos (chunked prefill, `CMF_METAL_PREFILL_CHUNK=32`) y la generación usa el kernel ternario nativo. Los runtimes antiguos deben rechazar las características requeridas no soportadas: la versión 0.6.8 no admite este perfil de modelo.

## Capacidades

- Generación de texto en inglés y ruso.
- Modo de razonamiento con etiquetas think, desactivable mediante el flag `--no-think`.
- Decodificación greedy con semilla fija (`--greedy --seed 42`) para resultados reproducibles.
- Salida estructurada: el ejemplo de la model card pide devolver únicamente un objeto JSON con claves concretas, lo que indica capacidad de seguir instrucciones de formato estricto.
- Inferencia con prompts largos: se han medido lecturas de prompts de 4096 tokens a 777 tok/s en CUDA sobre RTX A5000.
- Ejecución en GPU mediante CUDA, Vulkan o Metal nativo según plataforma.
- No soporta fusión imagen/texto en este perfil.
- No hay información disponible sobre tool calling, function calling, uso de agentes o capacidades multimodales adicionales.

## Casos de uso

- Asistente de chat bilingüe inglés-ruso en local: el modelo cubre los dos idiomas declarados y puede ejecutarse íntegramente en una GPU de 24 GB, lo que permite desplegar un asistente conversacional sin depender de APIs externas.
- Generación de JSON y salidas estructuradas en pipelines de datos: el ejemplo oficial pide devolver solo un objeto JSON con claves y valores concretos; con decodificación greedy y semilla fija se obtienen respuestas reproducibles aptas para integración en procesos automáticos.
- Procesamiento de prompts largos en estación de trabajo: con 777 tok/s de lectura de prompt en CUDA sobre RTX A5000, es viable analizar documentos de varios miles de tokens antes de generar una respuesta corta.
- Inferencia en Apple Silicon para desarrollo y prototipado: con Metal nativo en un M4 de 10 núcleos GPU y 24 GiB se obtienen 7,50–8,74 tok/s, suficiente para pruebas interactivas y validación de prompts sin GPU dedicada.
- Evaluación de cuantización ternaria en investigación: el artefacto permite comparar el comportamiento de pesos Q2TP con operadores afines y Hadamard firmado frente al paquete MLX original de Prism, midiendo el impacto de la aproximación de escala.
- Despliegue en entornos con restricciones de memoria: al ocupar 7,681 GiB el archivo de pesos, cabe en GPUs de 24 GB junto con el contexto y los buffers de ejecución, lo que facilita servir el modelo en una sola tarjeta.
- Benchmarking de runtimes de inferencia: los datos medidos (33,8–33,9 tok/s en CUDA sobre A5000, 42 tok/s en Vulkan sobre RTX 4090) sirven como referencia para comparar implementaciones de kernels ternarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay mediciones de rendimiento de inferencia del autor:

| Backend / hardware | Decodificación en caliente | Interpretación |
|---|---:|---|
| CMF Vulkan residente, RTX 4090 24 GB | unos 42 tok/s | Implementación CMF aceptada |
| Referencia oficial Prism CUDA, misma RTX 4090 | unos 87 tok/s | Referencia; CMF no ha alcanzado la paridad en CUDA |
| CMF Metal nativo, Apple M4 10 núcleos GPU / 24 GiB | 7,50–8,74 tok/s, media 7,94 | Últimas tres muestras en caliente |
| CMF Metal anterior, mismo equipo | unos 5,23 tok/s | Línea base histórica no emparejada; no es una ratio de mejora controlada |

Mediciones adicionales en RTX A5000 (24 GB) con CUDA: decodificación a 33,8–33,9 tok/s, lectura de prompt de 4096 tokens a 777 tok/s y primer token en 5,3 s. Con Vulkan en la misma tarjeta: 25,8 tok/s de decodificación y 122 tok/s de lectura de prompt (33,7 s).

La prueba de throughput emparejada usó 1.122 IDs de prompt idénticos y 128 tokens de salida greedy, con un modelo residente, una ejecución en frío y tres en caliente. El tiempo de decodificación cubre 127 intervalos de callback, separado del prefill y de la carga del modelo. La referencia upstream usa su propia frontera de medición interna, por lo que quedan pequeñas diferencias de frontera. El autor advierte de que son mediciones de ingeniería de las implementaciones aceptadas, no garantías universales de hardware.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 7,681 GiB; con contexto y buffers de ejecución cabe holgadamente en GPUs de 24 GB, como confirman las pruebas en RTX A5000 y RTX 4090.
- GPU recomendadas: NVIDIA RTX A5000 (CUDA, 33,8–33,9 tok/s), NVIDIA RTX 4090 (Vulkan, unos 42 tok/s), Apple M4 de 10 núcleos GPU con 24 GiB (Metal nativo, 7,50–8,74 tok/s).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090; no hay datos para tarjetas de menor VRAM.
- Opciones de despliegue: Cortiq v0.6.9 (Vulkan residente y Metal nativo) y Cortiq 0.8.96 o superior con backend CUDA. Instalación mediante `cargo install cortiq-cli --version 0.6.9 --locked --features gpu` o `--features cuda`. En Linux se requiere un driver Vulkan funcional (`vulkaninfo --summary`); en macOS, build para Apple Silicon.
- Latencia y throughput: primer token en 5,3 s con prompt de 4096 tokens en RTX A5000 con CUDA; prefill a 777 tok/s (CUDA) y 122 tok/s (Vulkan) en la misma tarjeta; decodificación de 33,8–33,9 tok/s (CUDA), 25,8 tok/s (Vulkan en A5000), unos 42 tok/s (Vulkan en RTX 4090) y 7,50–8,74 tok/s (Metal en M4).
- Variables de entorno relevantes: `CMF_GPU`, `CMF_Q2TP_GPU=1`, `CMF_GPU_PROBE=0`, `CMF_MTP=0`, `CMF_GPU_WGPU_GRAPH=1` (Vulkan), `CMF_METAL_PREFILL_CHUNK=32` (Metal).
- Los kernels experimentales Q8/Q8×2 y de empaquetado alternativo no se recomiendan como configuración de runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| infosave/Ternary-Bonsai-2-27B-cmf | 27B (ternario Q2TP) | no disponible | 33,8–33,9 tok/s en RTX A5000 (CUDA); 42 tok/s en RTX 4090 (Vulkan); 7,50–8,74 tok/s en M4 (Metal) | apache-2.0 | Hugging Face, formato CMF, runtime Cortiq |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit | 27B (2 bits MLX) | no disponible | referencia oficial CUDA: unos 87 tok/s en RTX 4090 | no disponible | Hugging Face, formato MLX |
| Otros modelos de 27B en cuantización de 4 bits | 27B | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es con el paquete MLX original de Prism ML: mismo modelo base y mismo tamaño, pero la conversión CMF ofrece compatibilidad con CUDA, Vulkan y Metal mediante Cortiq, mientras que la referencia oficial de Prism en CUDA rinde aproximadamente el doble en la RTX 4090 (87 frente a 42 tok/s). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La conversión no es byte a byte idéntica a los pesos originales: la escala ajustada de CMF introduce una pequeña aproximación en la escala, según el propio autor.
- No es una conversión Q4TP ni un nuevo dtype Q2TP-T; no debe tratarse como tal en documentación ni en pipelines.
- La fusión imagen/texto no está soportada por este perfil; el alcance es solo generación de texto.
- Solo se declaran los idiomas inglés y ruso; el rendimiento en otros idiomas no está documentado.
- La versión 0.6.8 de Cortiq no soporta este perfil; se requiere 0.6.9 (o 0.8.96+ para CUDA). Los runtimes antiguos deben rechazar las características requeridas.
- En CUDA, CMF no ha alcanzado la paridad con la referencia oficial de Prism (42 frente a 87 tok/s en RTX 4090 con Vulkan frente a CUDA); las cifras son mediciones de ingeniería, no garantías universales de hardware.
- El rendimiento en Metal nativo (7,50–8,74 tok/s en M4) es bajo para uso interactivo intensivo; la comparación con la implementación Metal anterior (5,23 tok/s) es una línea base histórica no emparejada y no una ratio de mejora controlada.
- No hay datos publicados de benchmarks de calidad, sesgos, riesgo de alucinación ni longitud de contexto en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de Prism ML, no disponible en esta ficha.
- El ejemplo oficial de ejecución usa `--no-think`; el comportamiento del modo de razonamiento con etiquetas think no está documentado en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Ternary-Bonsai-2-27B-cmf
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit/tree/3f926b415992eaa2ae9dd7b573706494d6bbf787
- Repositorio CMF: https://github.com/infosave2007/cmf
- Release Cortiq v0.6.9: https://github.com/infosave2007/cmf/releases/tag/v0.6.9
- Crates.io cortiq-core: https://crates.io/crates/cortiq-core
- Documento de compilación desde fuentes: https://github.com/infosave2007/cmf/blob/main/source/SOURCE_BUILD.md (ruta relativa citada como `source/SOURCE_BUILD.md` en la model card)
- Perfil de modelos del autor: https://huggingface.co/infosave
