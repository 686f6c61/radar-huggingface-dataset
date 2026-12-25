# infosave/Nanbeige4.3-33B-cmf

## Resumen
Nanbeige4.3-33B-cmf es una conversion cuantizada del modelo Nanbeige/Nanbeige4.3-33B, distribuida por el usuario infosave en formato CMF (Cortiq Memory-mapped Format) para el motor de inferencia Rust `cortiq`. El modelo base es un Transformer tipo Llama de 33.000 millones de parametros con 52 capas, anchura oculta de 7.168, 56 cabezas de atencion y 8 cabezas KV, licenciado bajo Apache-2.0 y orientado a generacion de texto y razonamiento en ingles y chino.

El artefacto principal empaqueta en un unico archivo los pesos cuantizados, el tokenizador, la plantilla de chat y los hashes de integridad, lo que simplifica su despliegue sin Python ni compilaciones CUDA especificas. Se ofrecen dos variantes: Q4TP (matrices cuantizadas a 4 bits con tensores f16, archivo de 17,25 GB y 471 tensores: 366 q4tp y 105 f16) y Q8_2F (formato de mayor precision). La conversion es relevante porque permite ejecutar un modelo de 33B parametros en una GPU de consumo de 24 GB (RTX 4090) con decodificacion de aproximadamente 42 tok/s bajo Vulkan.

El modelo conserva el modo de razonamiento de la plantilla del upstream (etiquetas think), que puede desactivarse con `--no-think` para respuestas directas. La licencia Apache-2.0 del modelo original se mantiene en la conversion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (52 capas, 7.168 de anchura oculta, 56 cabezas de atencion, 8 cabezas KV) |
| Parametros totales | 33B (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4TP (matrices Q4TP con tensores f16) y Q8_2F (matrices Q8_2F con tensores f16) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (archivo unico con pesos, tokenizador, plantilla de chat y hashes) |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-33B es un Transformer tipo Llama de 33.000 millones de parametros y 52 capas, con 7.168 de anchura oculta, 56 cabezas de atencion y 8 cabezas KV (atencion con Grouped-Query Attention). La conversion CMF no altera la arquitectura original: aplica cuantizacion Q4TP o Q8_2F a las matrices y mantiene los tensores restantes en f16, empaquetando todo en un contenedor memory-mapped legible por el motor `cortiq` (version 0.8.30 citada en las pruebas).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el modelo upstream. La model card tampoco detalla innovaciones tecnicas del entrenamiento. Si se menciona que la plantilla integrada mantiene el modo de razonamiento del upstream, con etiquetas think, desactivable mediante la opcion `--no-think` del CLI.

## Capacidades
- Generacion de texto en ingles y chino.
- Modo de razonamiento integrado en la plantilla de chat (etiquetas think), desactivable para respuestas directas.
- Aritmetica basica verificada en pruebas deterministas (operaciones como 17 x 23).
- Generacion de codigo: validada en pruebas con generacion de funciones lambda en Python.
- Razonamiento logico: supera comprobaciones con silogismos.
- Respuestas factuales de una palabra y control de longitud (respuesta de exactamente dos frases) en las pruebas de calidad del autor.
- Soporte multilingue limitado a los idiomas declarados (en, zh), con pruebas adicionales en ruso no oficiales.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Ejecucion sin Python mediante el binario Rust `cortiq`, con backends CPU y GPU (Vulkan).

## Casos de uso
- Razonamiento paso a paso en local: con el modo think activado por defecto, el modelo descompone problemas matematicos y logicos; util para asistencia tecnica sin conexion con un archivo de 17,25 GB.
- Generacion de codigo en entornos sin Python ni CUDA: el motor `cortiq` se instala con `cargo install cortiq-cli` y ejecuta la generacion de funciones (por ejemplo, lambdas Python) en CPU o Vulkan.
- Despliegue en estaciones de trabajo con RTX 4090: con 24 GB de VRAM, la variante Q4TP ofrece 42 tok/s de decodificacion, adecuada para asistentes interactivos sobre hardware de consumo.
- Procesamiento por lotes en servidores CPU: con 8 hilos en Ryzen 9 7950X se obtienen 2,54 tok/s de decodificacion, suficiente para tareas offline de generacion de texto y resumenes en ingles o chino.
- Aplicaciones bilingues ingles-chino: el modelo esta entrenado para ambos idiomas, por lo que sirve para traduccion asistida, atencion al cliente o documentacion tecnica en esos pares linguisticos.
- Verificacion de integridad en pipelines: el artefacto incluye hashes SHA-256 y el comando `cortiq verify`, lo que permite validar pesos y metadatos antes de desplegar en produccion.
- Respuestas deterministas y de formato controlado: con `--greedy` y `--no-think` se obtienen salidas reproducibles y de longitud exacta, utiles para pruebas automatizadas y extraccion de datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente mediciones de rendimiento del motor `cortiq` con la variante Q4TP (mediana de tres ejecuciones con `cortiq bench --core --ignore-eos --tokens 120 --json`, Cortiq 0.8.30):

| Hardware | Backend | Decode (tok/s) | Prompt prefill (tok/s) |
|---|---|---:|---:|
| NVIDIA RTX 4090, 24 GB | Vulkan | 42,04 | 73,14 |
| AMD Ryzen 9 7950X, 8 hilos | CPU | 2,54 | 11,80 |

Ademas, las seis comprobaciones deterministas directas (`--greedy --no-think`) de aritmetica, hecho de una palabra, generacion de lambda en Python, silogismo, pregunta de fecha en ruso y respuesta de exactamente dos frases pasaron tanto en CPU como en Vulkan.

## Requisitos de hardware
- VRAM estimada para inferencia: el artefacto Q4TP ocupa 17,25 GB en disco y cabe en 24 GB de VRAM con margen para el contexto; la variante Q8_2F ocupa mas (tamano no disponible en la informacion, dentro del repo de 50,4 GB).
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) con backend Vulkan, con 42,04 tok/s medidos; no se proporcionan datos para A100, H100 ni otras GPU.
- Cabida en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090; no se garantiza en tarjetas con 16 GB o menos para Q4TP.
- Ejecucion en CPU: Ryzen 9 7950X con 8 hilos a 2,54 tok/s (decode) y 11,80 tok/s (prefill).
- Opciones de despliegue: motor Rust `cortiq` (CLI `cortiq-cli` via cargo), con backends CPU y Vulkan; variables como `CMF_GPU=0` y `CMF_THREADS=8`; requiere `cortiq verify` e `cortiq info` para validar el archivo. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos solo para Q4TP; la variante Q8_2F no tiene cifras publicadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-cmf (Q4TP) | 33B | No disponible | 42,04 tok/s en RTX 4090 (Vulkan) | Apache-2.0 | CMF, un archivo de 17,25 GB, motor cortiq |
| Nanbeige/Nanbeige4.3-33B (original) | 33B | No disponible | No disponible | Apache-2.0 | Pesos upstream en Hugging Face (formato no detallado) |
| nanbeige43-33b-q8_2f.cmf | 33B | No disponible | No disponible | Apache-2.0 | CMF Q8_2F (mayor tamanio, mayor precision) |

No se dispone de datos de otros modelos de 33B de la misma categoria en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias
- Uso limitado a ingles y chino: no se declara soporte oficial de espanol ni de otros idiomas; las pruebas en ruso son anecdoticas y no implican capacidad multilingue general.
- Riesgo de alucinacion inherente a los modelos de lenguaje; las pruebas de calidad del autor son seis comprobaciones deterministas muy acotadas, no evaluaciones exhaustivas.
- El modo de razonamiento viene activado por defecto mediante la plantilla; sin `--no-think` las respuestas incluyen las etiquetas think y consumen mas tokens.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones de contexto largo.
- La cuantizacion Q4TP introduce perdida de precision frente a los pesos originales; no hay evaluaciones de degradacion frente al modelo upstream.
- Dependencia de un formato propietario (CMF) y de un motor concreto (`cortiq`): no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento en CPU muy bajo (2,54 tok/s) para uso interactivo; practicamente requiere GPU para produccion en tiempo real.
- Repositorio con poca traccion (65 descargas, 1 like en la fecha de consulta) y creado en octubre de 2026: menor validacion comunitaria que el modelo upstream.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Nanbeige/Nanbeige4.3-33B en su repositorio original.
- No se documenta soporte de tool calling ni de agentes; no asumir esas capacidades en produccion sin validacion previa.

## Enlaces
- Hugging Face: https://huggingface.co/infosave/Nanbeige4.3-33B-cmf
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio del formato y runtime: https://github.com/infosave2007/cmf
- Crate del motor: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
