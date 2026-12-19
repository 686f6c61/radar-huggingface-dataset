# infosave/flint-v1.1-cmf

## Resumen
Flint v1.1 CMF es una distribucion cuantizada del modelo Recursive Flint 1.1, un modelo de mezcla de expertos (MoE) orientado a agentes de programacion, desarrollado por RecursiveSI. El modelo base cuenta con 39.800 millones de parametros, de los cuales unos 2.500 millones estan activos por token, y esta disenado para tareas de generacion de codigo, razonamiento y uso de herramientas.

Esta ficha concreta, publicada por el usuario infosave, empaqueta el modelo en dos ficheros CMF independientes para `cortiq`, un motor de inferencia escrito en Rust que no requiere Python ni frameworks de aprendizaje automatico. La relevancia de esta distribucion radica en que permite ejecutar un modelo MoE de casi 40.000 millones de parametros en GPU de consumo, concretamente en una NVIDIA L4 de 24 GB, con velocidades de decodificacion de entre 90 y 95 tokens por segundo en CUDA.

La cuantizacion emplea dos perfiles: `q2tp`, que comprime las proyecciones `gate_proj` y `up_proj` de los expertos enrutados a 2 bits y el resto a 4 bits, y `q4tp`, que mantiene todas las matrices a 4 bits. Ambos ficheros incluyen tokenizador, plantilla de chat y geometria del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion; 49 capas (2 con FFN denso SwiGLU y 47 MoE), todas con atencion |
| Parametros totales | 39.800 millones |
| Parametros activos | Aproximadamente 2.500 millones por token |
| Longitud de contexto | 262.144 tokens configurados en el modelo; 32.768 tokens por defecto en el servidor `cortiq serve` |
| Tipos de cuantizacion | q2tp (expertos enrutados `gate_proj`/`up_proj` a 2 bits, resto a 4 bits, normas/router/sinks en f16) y q4tp (todas las matrices a 4 bits, normas/router/sinks en f16) |
| Idiomas soportados | Ingles, ruso y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propio de `cortiq`, dos ficheros: 14,6 GB y 21,0 GB) |

## Arquitectura y entrenamiento
El modelo base es una arquitectura transformer de mezcla de expertos con 49 capas: las dos primeras emplean un FFN denso SwiGLU y las 47 restantes son capas MoE. Todas las capas incorporan atencion, y el modelo utiliza atencion de ventana deslizante en parte de sus capas. El modelo se presenta como un post-entrenamiento de la base Flint, orientado especificamente a agentes de programacion.

No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica referencia tecnica relevante es que el perfil de cuantizacion `q2tp` coincide tensor por tensor con el que ya distribuyo Flint.

## Capacidades
- Generacion de texto y codigo en ingles, ruso y chino.
- Razonamiento con modo de pensamiento opcional: el modelo decide en cada turno si razonar antes de responder, y la opcion `--no-think` o `enable_thinking: false` fuerza una respuesta directa.
- Soporte de llamada a funciones (`tools`) a traves de la API compatible con OpenAI de `cortiq serve`.
- Capacidad de agente y razonamiento multi-paso, con presupuesto de salida recomendado de al menos 32.768 tokens para tareas dificiles.
- Generacion de codigo en Python y otros lenguajes, segun los ejemplos de la model card.
- Inferencia en CUDA, Vulkan, DX12 y Metal mediante el motor `cortiq`.

## Casos de uso
- Agentes de programacion autonomos: el modelo puede planificar y ejecutar tareas de codigo multi-paso gracias a su ventana de contexto configurada de 262.144 tokens y al soporte de llamada a funciones, lo que permite integrarlo en flujos de trabajo con acceso a herramientas.
- Asistente de codigo en IDE o CLI: con una ventana de 4.096 tokens leida en 2,4 segundos en CUDA, el modelo responde con latencia adecuada para autocompletado y explicacion de funciones en entornos de desarrollo.
- Generacion de codigo en pipelines de CI/CD: la API compatible con OpenAI permite invocar el modelo desde scripts de integracion para generar pruebas, revisar diffs o documentar cambios.
- Atencion al cliente tecnica multilingue: el soporte de ingles, ruso y chino, junto con conversaciones multi-turno de hasta 32.768 tokens por defecto, lo hace apto para asistencia tecnica en esos idiomas.
- Procesamiento de documentos largos: con `q2tp` un prompt de 65.536 tokens cabe en una L4 de 24 GB (17,9 GB) y decodifica a 41,7 tokens por segundo, lo que permite analizar repositorios o documentacion extensa en una sola pasada.
- Despliegue local en estaciones de trabajo: el servidor `cortiq serve` expone una API HTTP con dashboard web en el mismo puerto, lo que facilita prototipos sin infraestructura en la nube.
- Razonamiento con presupuesto de tokens: para tareas de matematicas o logica complejas, el modo de pensamiento con un presupuesto de al menos 32.768 tokens permite al modelo elaborar cadenas de razonamiento extensas antes de responder.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de inferencia y fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Decodificacion CUDA, q2tp (NVIDIA L4) | 92-95 tok/s |
| Decodificacion CUDA, q4tp (NVIDIA L4) | 89-93 tok/s |
| Lectura de prompt de 4.096 tokens, CUDA | 2,4 s |
| Prompt de 65.536 tokens en q2tp, CUDA | 17,9 GB en tarjeta, 41,7 tok/s de decodificacion |
| Decodificacion Vulkan, q2tp (NVIDIA L4) | 60-70 tok/s |
| Decodificacion Vulkan, q4tp (NVIDIA L4) | 50-63 tok/s |
| Lectura de prompt de 4.096 tokens, Vulkan | 4,3 s |
| Lectura de 16.384 tokens en q2tp, Vulkan | 20,2 s dentro de 16,5 GB |
| Contexto maximo en q4tp, Vulkan, tarjeta de 24 GB | 8.192 tokens |
| Fidelidad frente a PyTorch f32 | KL medio de 0,005-0,020 en ambos backends |

## Requisitos de hardware
- VRAM estimada: el fichero `q2tp` ocupa 14,6 GB y cabe en una GPU de 24 GB con espacio para la cache KV; el fichero `q4tp` ocupa 21,0 GB y requiere una tarjeta de 24 GB o superior con margen limitado.
- GPU recomendadas: NVIDIA L4 de 24 GB es la referencia medida; cualquier GPU NVIDIA con 24 GB o mas es apta para CUDA. En Vulkan, DX12 o Metal se puede ejecutar en la misma L4.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090 o la L4. No se dispone de datos para tarjetas de 16 GB o menos.
- Opciones de despliegue: `cortiq` (CLI y servidor HTTP compatible con OpenAI), con compilacion para CUDA (`--features cuda`) o para Vulkan/DX12/Metal (`CMF_GPU=wgpu`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 92-95 tok/s en CUDA con `q2tp` y 89-93 tok/s con `q4tp`; en Vulkan, 60-70 tok/s y 50-63 tok/s respectivamente. La lectura de un prompt de 4.096 tokens tarda 2,4 s en CUDA y 4,3 s en Vulkan.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo base Recursive Flint 1.1 es un MoE de 39.800 millones de parametros con unos 2.500 millones activos, contexto de 262.144 tokens y licencia Apache 2.0, pero no se han encontrado comparaciones con alternativas de la misma categoria en la documentacion disponible.

## Limitaciones y advertencias
- Riesgo de alucinacion: no se documenta ningun analisis especifico; como modelo de generacion de codigo, puede producir APIs o funciones inexistentes.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: solo se declaran ingles, ruso y chino; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Recursive Flint 1.1.
- El servidor `cortiq serve` no comprueba clave de API y por defecto escucha en todas las interfaces; debe restringirse con `--host 127.0.0.1` en entornos no confiables.
- El limite de contexto del servidor es de 32.768 tokens por defecto, muy inferior a los 262.144 configurados en el modelo; debe ajustarse `CMF_MAX_SEQ` si se necesita mas.
- La cuantizacion q2tp comprime los expertos enrutados a 2 bits, lo que introduce una perdida de fidelidad medida como KL de 0,005-0,020 frente a f32; para tareas sensibles a la precision se recomienda q4tp.
- El modelo puede seguir esbozando su plan en la respuesta aunque se use `--no-think`; el modo de pensamiento no garantiza respuestas directas.
- Dependencia del motor `cortiq` (version 0.9.27 o superior) y del formato CMF, sin soporte documentado en otros motores de inferencia.

## Enlaces
- Hugging Face: https://huggingface.co/infosave/flint-v1.1-cmf
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Modelo Flint original: https://huggingface.co/RecursiveSI/flint
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core
- Revision del modelo base: https://huggingface.co/RecursiveSI/flint-v1.1/tree/db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469
- Perfil de autor: https://huggingface.co/infosave
