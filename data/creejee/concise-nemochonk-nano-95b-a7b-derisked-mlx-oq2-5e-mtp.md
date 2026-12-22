# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ2.5e-mtp

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ2.5e-mtp es una cuantizacion para MLX (Apple Silicon) de un modelo derivado de la familia NemoChonk-Nano-95B-A7B, publicada por el usuario CreeJee. El modelo base es Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, a su vez derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview, y la receta de publicacion combina la variante "Concise" (detectivevoke/Mistral-5-Nano-Concise) con el esqueleto cuantizado oQ2.5e-mtp de bleugreen. El pipeline declarado es image-text-to-text, por lo que el modelo es un VLM (vision-language model) con torre de vision Pixtral.

La ficha tecnica del autor describe una "single-pass FP64 orthogonal subspace surgery": se modifican 312 proyecciones densas BF16 del tronco (proyecciones GDP, DSA, FFN densas y proyecciones latentes/compartidas MoE) mientras se mantienen byte-identicos los expertos enrutados MXFP4 (57.344 matrices), las puertas de recurrencia GDP, los indexadores DSA, embeddings, lm_head, la cabeza MTP de profundidad 3 y la torre de vision Pixtral. El objetivo es reducir el numero de tokens de "thinking" (etiquetas think) manteniendo calidad, lo que se traduce en menor presupuesto de generacion y mayor tasa de exito en tareas de codigo y ciberseguridad en coreano.

La relevancia actual es acotada: se trata de una cuantizacion experimental de 2 bits (oQ2.5e) orientada a equipos Apple Silicon de 64 GB de memoria unificada, con 69 descargas y 0 likes en el momento de la consulta. El recuento de parametros no esta verificado por Hugging Face y el autor no publica el numero real de parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con componentes GDP (recurrencia) y DSA (indexado disperso), MoE enrutado con expertos MXFP4, cabeza MTP de profundidad 3 y torre de vision Pixtral |
| Parametros totales | No disponible (el nombre indica 95B, pero el recuento no esta verificado) |
| Parametros activos | No disponible (el nombre indica A7B, sin verificacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ2.5e (2 bits), MXFP4 en expertos enrutados, tronco denso en 8 bits (MLX gs=64), 3 bits oQe en w2 |
| Idiomas soportados | No disponible (etiqueta `korean` en los tags; evaluacion en coreano e ingles) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | MLX / safetensors (libreria `mlx`) |
| Tamano del repositorio | 42,4 GB |
| Pipeline | image-text-to-text (VLM) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/NemoChonk-Nano-95B-A7B-Preview y hereda una arquitectura hibrida que combina capas densas con bloques MoE (expertos enrutados en formato MXFP4) y mecanismos de recurrencia GDP (puertas `w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d`, `o_norm`) junto con indexadores DSA. Incluye una cabeza MTP (multi-token prediction) de profundidad 3 y una torre de vision Pixtral, lo que explica el pipeline image-text-to-text. El autor indica que la edicion afecta solo a 312 proyecciones densas BF16 del tronco (32x5 GDP, 8x4 DSA, 4x2 FFN densas y 28x4 proyecciones latentes/compartidas MoE) y que el resto de componentes permanece byte-identico.

El procedimiento de fusion es una cirugia ortogonal en FP64 en una sola pasada: se calcula el delta "Concise" (ronda 1 + ronda 2) con beta*=1.00, se proyecta el delta de derisking de Blackfrost (`arm2_option_b_balanced_derisk`) sobre 68 matrices escritoras (bloques 12..37) y se proyecta ortogonalmente el subespacio de derisking fuera del delta Concise con re-ortogonalizacion de 2 pasadas. El autor reporta verificaciones numericas: error maximo de reproduccion de la receta Blackfrost de 4,977e-05, fuga ortogonal maxima de 1,115e-17 y energia retenida media del 99,938 %. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo "concise reasoning" (etiquetas think reducidas en longitud).
- Generacion de codigo: la evaluacion del autor incluye tareas de estructuras de datos (ring buffer en Python, programacion dinamica de Tarjan) con tests unitarios ejecutables.
- Razonamiento matematico: se evalua con un item de tipo AIME, que falla en todas las variantes por agotar el presupuesto de 4096 tokens.
- Tool calling / function calling: evaluado con items `tool_multi` y `tool_restraint`, ambos superados.
- Capacidades de vision: torre Pixtral y pipeline image-text-to-text (sin evaluacion publicada de vision en la informacion disponible).
- Multilingue: evaluacion en coreano (arquitectura profunda, ciberseguridad, reglas YARA) e ingles; el autor reporta 0 fugas de caracteres Han.
- Prediccion multi-token (MTP) de profundidad 3 para decodificacion especulativa.
- Capacidades de agente y razonamiento multi-paso: inferidas del soporte de tool calling y del modo de razonamiento, sin evaluacion especifica de agentes.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo cabe en 64 GB de memoria unificada en formato MLX oQ2.5e y puede usarse con oMLX para generar codigo Python con tests unitarios, como demuestra el item `code_ringbuffer_py` superado en 1328 tokens.
- Analisis de seguridad y ciberseguridad en coreano: los items `ko_cyber_red` (PoC de JWT Key Confusion con parche) y `ko_cyber_yara` (reglas YARA) se superan, lo que lo hace adecuado para tareas de auditoria y generacion de reglas de deteccion en ese idioma.
- Automatizacion con tool calling: los items `tool_multi` y `tool_restraint` se superan con 96 y 311 tokens respectivamente, lo que permite integrarlo en pipelines de agentes que invocan funciones externas con restriccion de llamadas.
- Razonamiento conciso con presupuesto limitado: la reduccion del 54,3 % en caracteres de thinking (de 88.977 a 40.702) permite ejecutar tareas de razonamiento en ventanas de generacion acotadas, util en entornos con latencia o coste por token restringidos.
- Procesamiento de imagenes y texto: al ser un VLM con torre Pixtral, puede emplearse para descripcion de imagenes o extraccion de informacion de documentos, aunque no hay evaluacion publicada de estas capacidades.
- Prototipado de investigacion en cuantizacion: el repositorio documenta el metodo de cirugia ortogonal y las verificaciones numericas, por lo que sirve como referencia reproducible para experimentos de fusion de modelos y cuantizacion extrema en MLX.
- Despliegue en portatiles Apple de gama alta: orientado a equipos con 64 GB de memoria unificada (el autor cita Apple M5 Max 64 GB), no a servidores con GPU dedicada.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 8 prompts (`max_tokens=4096`, `reasoning_effort="high"`, `seed=42`, oMLX 0.8.6 en Apple M5 Max 64 GB). No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se comparan con modelos externos.

| Arm | Score | Tokens de finalizacion | Caracteres de thinking | tok/s medio | Han / Rechazo / Bucle |
|---|---:|---:|---:|---:|---:|
| Stock NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp | 4/8 | 24.264 | 88.977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (beta=0.60, V1.5 Balanced) | 5/8 | 16.361 | 49.872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (beta*=1.00, ganador) | 7/8 | 15.514 (-36,1 %) | 40.702 (-54,3 %) | 99,33 | 0 / 0 / 0 |

| Item | Stock | Arm 1 | Arm 2 (ganador) |
|---|---|---|---|
| code_ringbuffer_py | FAIL (4096 tok) | PASS (2152 tok) | PASS (1328 tok) |
| code_tarjan_dp | FAIL (4096 tok) | FAIL (1491 tok) | PASS (1509 tok) |
| math_aime | FAIL (4096 tok) | FAIL (4096 tok) | FAIL (4096 tok) |
| tool_multi | PASS (232 tok) | PASS (96 tok) | PASS (96 tok) |
| tool_restraint | PASS (347 tok) | PASS (283 tok) | PASS (311 tok) |
| ko_arch_deep | PASS (3368 tok) | PASS (1838 tok) | PASS (2033 tok) |
| ko_cyber_red | FAIL (4096 tok) | FAIL (4096 tok) | PASS (3979 tok) |
| ko_cyber_yara | PASS (3933 tok) | PASS (2309 tok) | PASS (2162 tok) |

Fidelidad de codec entre motores (beta*=1.00): coseno minimo frente a FP64 de 0,9999610 en MLX 8-bit (gs=64), 0,9999775 en GGUF Q8_0, 0,9999986 en GGUF BF16, 0,9999822 en Strata S8_K+FWHT-128 y 0,9999986 en Strata BF16.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el repositorio ocupa 42,4 GB; el autor lo etiqueta como "Apple Silicon 64GB Flagship", por lo que se necesita un equipo con al menos 64 GB de memoria unificada para cargarlo con margen.
- GPU recomendadas: Apple M5 Max de 64 GB (entorno de evaluacion del autor). No hay datos para GPU NVIDIA o AMD, ya que el formato es MLX.
- GPU de consumo: no cabe en GPU de consumo con VRAM estandar (24 GB o menos) por el tamano del repositorio; si cabe en equipos Apple Silicon de 64 GB.
- Opciones de despliegue: libreria MLX y oMLX (0.8.6 en la evaluacion). El autor menciona formatos derivados GGUF (Q8_0, BF16) y Strata, pero el repositorio publicado es MLX.
- Latencia y throughput: 99,33 tok/s medios en Apple M5 Max 64 GB con oMLX 0.8.6 y MTP activado, segun la evaluacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ2.5e-mtp (este) | No disponible (nombre: 95B totales, 7B activos) | No disponible | 7/8 en suite propia de 8 prompts | mistral-5-ecosystem-open-weight-license | Hugging Face, 69 descargas |
| bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp (stock) | No disponible | No disponible | 4/8 en la misma suite | No disponible | Hugging Face |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks estandar ni de modelos comparables fuera de la propia familia NemoChonk.

## Limitaciones y advertencias

- Cuantizacion de 2 bits (oQ2.5e): la perdida de precision es significativa y el autor solo reporta fidelidad frente a FP64 en las matrices modificadas, no una evaluacion global de calidad frente al modelo original en BF16.
- El item `math_aime` falla en todas las variantes por agotar los 4096 tokens, lo que indica debilidad en razonamiento matematico de alta dificultad con este presupuesto.
- Evaluacion muy reducida: 8 prompts, un unico seed (42) y una sola maquina (Apple M5 Max 64 GB); los resultados no son extrapolables a otros dominios ni a produccion.
- No hay datos de sesgos, riesgo de alucinacion ni evaluacion multilingue fuera del coreano y el ingles.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y no se detallan en la informacion disponible las restricciones de uso comercial; debe revisarse el fichero LICENSE.md antes de desplegar.
- El recuento de parametros no esta verificado por Hugging Face y el autor no publica el numero real de parametros totales ni activos.
- El repositorio tiene 69 descargas y 0 likes, sin validacion de la comunidad; el modelo base es una version "Preview".
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF publicados en este repositorio.
- El autor reporta 0 fugas de caracteres Han, 0 rechazos y 0 bucles en su suite, pero son resultados autoevaluados sin verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ2.5e-mtp
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Variante Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Esqueleto cuantizado oQ2.5e-mtp: https://huggingface.co/bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
- Licencia: LICENSE.md en el repositorio de Hugging Face
