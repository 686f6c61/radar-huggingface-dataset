# d9beuD/Qwen4-35B-A3B-oQ2.5e-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5e-mtp es una cuantizacion de tipo MLX del modelo Qwen/Qwen4-35B-A3B, desarrollada por el usuario d9beuD mediante la herramienta oQe (oMLX v0.8.5) con cuantizacion de precision mixta ponderada por matriz de importancia (imatrix). El objetivo es reducir el peso del modelo base de aproximadamente 56.800 millones de parametros totales (arquitectura MoE con unos 35.000 millones nominales y 3.000 millones activos, segun la nomenclatura del modelo base) hasta unos 28 GB, manteniendo la mayor parte de la calidad mediante la asignacion selectiva de bits por capa.

El modelo conserva la cabeza de prediccion multi-token (MTP), el codificador de vision y la tabla de embeddings n-gram del modelo original, lo que permite decodificacion especulativa, entrada de imagen y texto, y el tokenizador oficial de Qwen4. Esta pensado para ejecutarse en Macs con memoria unificada suficiente (por ejemplo, 48 GB) usando el motor oMLX, que es el unico que soporta actualmente la arquitectura `qwen4_moe`.

Es relevante porque demuestra que es posible comprimir un modelo MoE multimodal de gran tamano a menos de 4 bits efectivos por peso sin descartar modulos clave (vision, MTP), algo que las herramientas de cuantizacion estandar de `mlx-lm` y `mlx-vlm` todavia no permiten para esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabeza MTP y codificador de vision |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre del modelo base sugiere 3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ nivel 2.5: 5,1% a 8 bits, 37,8% a 4 bits, 7,6% a 3 bits, 49,5% a 2 bits; ~3,92 bits efectivos por peso; group size 64 (algunos modulos 32 o 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal (entrada de imagen y texto), cabeza de prediccion multi-token (MTP, `mtp_num_hidden_layers: 1`) y una tabla de embeddings n-gram. Esta cuantizacion no reentrena el modelo: parte del checkpoint bf16 original y aplica cuantizacion de precision mixta oQe guiada por una matriz de importancia.

La matriz de importancia se genero con el conjunto de calibracion `oqe_code_multilingual` (1.024 muestras de 512 tokens, con esquema adaptativo de 128 a 1.024 muestras en 8 rondas), transmitiendo una capa decodificadora a la vez directamente desde el checkpoint bf16, sin modelo proxy. Se activaron 31.476 de los 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar. El mapa de sensibilidad por capa tambien se midio sobre el checkpoint bf16 real. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento (heredadas del modelo base Qwen4).
- Entrada de imagen y texto (pipeline `image-text-to-text`, codificador de vision incluido).
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Uso de la tabla de embeddings n-gram incluida.
- Tokenizador oficial de Qwen4 con codificacion de chat propia (requiere `trust_remote_code=True`).
- Capacidades de tool calling, agentes, matematicas o multilingues: no disponibles en la informacion proporcionada (dependen del modelo base, no documentadas en esta model card).

## Casos de uso

- Inferencia local en Mac: el modelo cabe en equipos Apple Silicon con 48 GB o mas de memoria unificada, lo que permite ejecutar un MoE multimodal de ~57.000 millones de parametros en hardware de escritorio sin GPU dedicada.
- Prototipado de asistentes multimodales: al conservar el codificador de vision, sirve para experimentar con tareas de imagen y texto (descripcion, VQA) en local antes de desplegar en infraestructura mayor.
- Generacion de codigo asistida: el conjunto de calibracion esta orientado a codigo multilingue (`oqe_code_multilingual`), por lo que la cuantizacion preserva mejor la calidad en ese dominio; util para autocompletado y explicacion de codigo en local.
- Decodificacion especulativa acelerada: la cabeza MTP permite generar varios tokens por paso en oMLX, adecuada para aplicaciones interactivas donde la latencia importa.
- Evaluacion de tecnicas de cuantizacion: util como referencia para comparar oQ estandar, oQe (imatrix) y oQh (rotacion Hadamard) sobre el mismo modelo base, al existir las tres variantes publicadas.
- Experimentacion con plantillas de chat y tokenizadores: incluye el tokenizador oficial y una carpeta `tokenizer-compat/` con plantilla Jinja y tokenizador rapido para herramientas que no ejecutan el codificador Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del modelo: aproximadamente 28 GB de safetensors MLX.
- Memoria unificada necesaria: mas de 28 GB; el autor recomienda un Mac con 48 GB como minimo practico.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que el formato MLX esta pensado para Apple Silicon; no hay datos de conversion a otros backends.
- Opciones de despliegue: oMLX v0.8.5 o superior (unico motor que soporta `qwen4_moe` con texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5e-mtp (este) | 56,8B totales | no disponible | ~3,92 bits efectivos, MLX | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen4-35B-A3B-oQ2.5-mtp | 56,8B totales (base) | no disponible | oQ estandar nivel 2.5, MLX | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-oQ2.5h-mtp | 56,8B totales (base) | no disponible | oQh con rotacion Hadamard, MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base bf16) | 56,8B totales | no disponible | bf16 sin cuantizar | Apache 2.0 | Hugging Face |

Las tres variantes cuantizadas comparten tamano (~28 GB) y difieren en la tecnica de cuantizacion; no hay datos de benchmarks que permitan comparar su calidad relativa.

## Limitaciones y advertencias

- La cuantizacion a ~3,92 bits efectivos, con casi la mitad de los parametros a 2 bits, puede degradar la calidad frente al modelo bf16; no se aportan metricas que cuantifiquen esa perdida.
- Requiere oMLX v0.8.5 o superior; no funciona con `mlx-lm` ni `mlx-vlm` estandar, lo que limita la portabilidad.
- El tokenizador necesita `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; conviene revisarlo antes de usarlo en produccion.
- 12 expertos enrutados quedaron sin calibracion y usan cuantizacion oQ estandar, lo que puede introducir heterogeneidad de calidad en esas rutas.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; conviene verificar las condiciones del modelo base Qwen4 por si anaden restricciones adicionales.
- Solo 105 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5-mtp
- Variante oQh (Hadamard): https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5h-mtp
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: `oq_imatrix_report.json` (en el repositorio del modelo)
- Documentacion del tokenizador: `README-tokenizer.md` (en el repositorio del modelo)
