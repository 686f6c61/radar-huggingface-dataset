# infosave/Qwen4-35B-A3B-OBLITERATED-cmf

## Resumen

Qwen4-35B-A3B-OBLITERATED-cmf es una distribucion cuantizada del modelo Qwen4-35B-A3B-OBLITERATED, una version con el mecanismo de rechazo eliminado (abliterated) del Qwen4-35B-A3B original de Qwen. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, mas una tabla de embeddings de n-gramas de 20.500 millones de parametros. La edicion de pesos se realizo sin fine-tuning, segun indica la model card del autor original.

Este repositorio, publicado por infosave, contiene el modelo de texto en dos ficheros CMF independientes para cortiq, un motor de inferencia escrito en Rust que no depende de Python ni de frameworks de aprendizaje automatico. La cuantizacion q4tp permite que los expertos encajen en una GPU de 24 GB, mientras que la variante q8_2f ofrece mayor fidelidad al original a costa de unos 64 GB de memoria.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran tamano, una modificacion abliterated que elimina las negativas del modelo y un formato de pesos propietario (CMF) con un motor de inferencia alternativo. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, hyper-connections y tabla de embeddings de n-gramas |
| Parametros totales | 35.000 millones (aprox.) + 20.500 millones en tabla n-gram |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 32.768 tokens por defecto (configurable con `CMF_MAX_SEQ`) |
| Tipos de cuantizacion | q4tp (expertos y tabla n-gram en q4tp, atencion y embeddings en q8_2f, normas y routers en f16); q8_2f (todas las matrices en q8_2f, normas y routers en f16) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (dos ficheros: q4tp de 31,4 GB y q8_2f de 56,5 GB, mas cabecera draft de 520 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atencion Gated DeltaNet, hyper-connections y una tabla de embeddings de n-gramas de 20.500 millones de parametros. La version OBLITERATED modifica los pesos para eliminar el comportamiento de rechazo sin recurrir a fine-tuning adicional, segun la model card del autor original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica mas destacable de esta distribucion es el formato CMF y el motor cortiq: un unico binario Rust que carga los pesos cuantizados y ejecuta inferencia con soporte CUDA, Vulkan, DX12 y Metal. La cuantizacion q4tp combina precision de 4 bits para los expertos y la tabla n-gram con precision de 8 bits para atencion y embeddings, y 16 bits para normas y routers. Ademas, incluye una cabecera de prediccion multi-token (draft head) que acelera la decodificacion especulativa en modo greedy, con una tasa de aceptacion de 165 de 196 borradores en la prueba realizada.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`xhigh`, `high`, `low`, `off`), siendo `high` el valor por defecto.
- Generacion de codigo, incluyendo funciones completas verificadas en la prueba de inicio rapido (funcion `merge_intervals` en Python).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) activable o desactivable mediante `--no-think`.
- Decodificacion especulativa mediante cabecera draft para acelerar la generacion en modo greedy.
- API compatible con OpenAI: endpoints `/v1/chat/completions`, `/v1/completions` y `/v1/models`.
- Plantilla de chat oficial de Qwen4 incluida en los ficheros.
- Capacidades multilingues limitadas al ingles segun la model card.
- No incluye vision: el codificador visual del modelo original no forma parte de estos ficheros.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede generar funciones y fragmentos de codigo con una latencia de 81-111 tok/s en una GPU L4, adecuado para asistentes de programacion integrados en editores o pipelines de CI/CD.
- Servicio de chat con API compatible con OpenAI: el servidor `cortiq serve` expone endpoints estandar que permiten integrar el modelo en aplicaciones existentes sin cambios en el cliente.
- Razonamiento controlado por nivel de esfuerzo: en tareas que requieren analisis profundo se puede usar `--reasoning-effort xhigh`, mientras que para respuestas rapidas se usa `off`, optimizando el coste computacional.
- Procesamiento de documentos largos: con 32.768 tokens de contexto por defecto (ampliable con `CMF_MAX_SEQ`), puede manejar conversaciones multi-turno o analisis de codigo extenso.
- Despliegue en hardware de gama media: la cuantizacion q4tp ocupa 20,8 GiB en una GPU de 24 GB, lo que permite ejecutar un modelo de 35.000 millones de parametros en tarjetas como la L4 o la RTX 4090.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, permite estudiar el comportamiento del modelo sin el mecanismo de rechazo, util para analisis de sesgos y robustez.
- Inferencia sin dependencias de Python: el motor cortiq en Rust elimina la necesidad de un entorno Python o de frameworks como PyTorch, simplificando el despliegue en entornos de produccion.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad y perplejidad realizadas por el autor en una NVIDIA L4 (24 GB) con 12 vCPU y 52 GB de RAM, usando cortiq 0.9.36 con CUDA.

| Metrica | Valor |
|---|---|
| Decodificacion con draft head (prompt 116 tokens) | 108,8 tok/s |
| Decodificacion con draft head (prompt 17.232 tokens) | 81,2 tok/s |
| Decodificacion sin draft head (prompt 116 tokens) | 57,9 tok/s |
| Decodificacion sin draft head (prompt 17.232 tokens) | 47,8 tok/s |
| Primer token (prompt 5.289 tokens) | 2,67 s |
| Memoria pico en GPU (con draft head) | 20,8 GiB |
| Memoria pico en GPU (sin draft head) | 19,8 GiB |
| Tasa de aceptacion de borradores (greedy, 256 tokens) | 165 de 196 |
| Perplejidad en prosa inglesa (q4tp) | 3,751 (vs. 3,670 del Qwen4-35B-A3B original) |
| Perplejidad en codigo Rust (q4tp) | 3,084 (vs. 3,038 del original) |
| Rendimiento en CPU (q8_2f) | 1,1 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,8 GiB en GPU para la variante q4tp con draft head; 19,8 GiB sin draft head. La variante q8_2f requiere 64 GB de memoria o mas.
- GPU recomendadas: NVIDIA L4 (24 GB) es la plataforma de referencia medida. Cualquier GPU con 24 GB o mas de VRAM puede ejecutar la variante q4tp.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB como la RTX 4090 o la RTX 3090, siempre que se use la cuantizacion q4tp.
- Opciones de despliegue: cortiq (motor Rust con soporte CUDA, Vulkan, DX12 y Metal), con servidor HTTP compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 81-111 tok/s en decodificacion con draft head en L4; primer token en 0,13 s para prompts de 116 tokens y 9,92 s para prompts de 17.232 tokens. En CPU con q8_2f, 1,1 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-cmf (este) | 35B totales, 3B activos | 32.768 | Apache 2.0 | CMF (cortiq) | Abliterated, cuantizado q4tp/q8_2f |
| Qwen4-35B-A3B (original) | 35B totales, 3B activos | No disponible | No disponible | No disponible | Modelo base sin modificacion abliterated |
| Qwen4-35B-A3B-cmf (infosave) | 35B totales, 3B activos | 32.768 | Apache 2.0 | CMF (cortiq) | Version cuantizada del original, sin abliterated |

No se dispone de datos de benchmarks estandar para comparar el rendimiento cualitativo con otras alternativas. La comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- El modelo es una version abliterated: se ha eliminado el mecanismo de rechazo, lo que puede generar contenido inapropiado o danoso sin las salvaguardas del modelo original.
- Solo procesa texto: el codificador visual del modelo original no esta incluido.
- Idiomas soportados limitados al ingles segun la model card.
- La cuantizacion q4tp introduce un aumento de perplejidad del 2,2 % en prosa inglesa y del 1,5 % en codigo Rust respecto al original.
- En modo greedy con draft head, la respuesta puede divergir de la generacion sin draft head tras unas frases.
- La variante q8_2f requiere 64 GB de memoria o mas y no cabe en una GPU de 24 GB con 52 GB de RAM; en CPU rinde a 1,1 tok/s.
- El servidor cortiq no verifica clave de API por defecto; debe configurarse con `--host 127.0.0.1` para uso local o protegerse adecuadamente en produccion.
- No se dispone de informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterated puede tener implicaciones legales o eticas segun el contexto de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-OBLITERATED-cmf
- Modelo base OBLITERATED: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version cuantizada del original: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Repositorio del motor cortiq: https://github.com/infosave2007/cmf
