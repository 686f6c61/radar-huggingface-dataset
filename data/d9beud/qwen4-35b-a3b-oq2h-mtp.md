# d9beuD/Qwen4-35B-A3B-oQ2h-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-mtp es una cuantizacion de 2 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario d9beuD. Se trata de una build en formato MLX safetensors pensada para ejecutar el modelo en Apple Silicon con memoria unificada, empleando la herramienta oQh (oMLX v0.8.5) con cuantizacion de precision mixta calibrada por imatrix y rotacion de Hadamard. El resultado ocupa unos 27 GB de pesos con un tamano efectivo de aproximadamente 3,84 bits por peso, lo que reduce el modelo original a una fraccion de su huella.

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE (mixture of experts) con vision encoder, orientado a tareas image-text-to-text y con cabecera de prediccion multi-token (MTP) para decodificacion especulativa. Esta cuantizacion preserva esa cabecera MTP, el encoder de vision y la tabla de embeddings N-gram, por lo que mantiene las capacidades multimodales y de decodificacion acelerada del original.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE de gran tamano en un Mac con 48 GB de memoria unificada, algo imposible con los pesos en bfloat16. La contrapartida es que depende de oMLX y de sus kernels propietarios para los tensores rotados, y que la cuantizacion a 2 bits introduce perdida de calidad que conviene evaluar antes de usar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder y cabecera MTP |
| Parametros totales | 27.142.453.907 (27,14 mil millones, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 2; mezcla de 8, 4, 3 y 2 bits; group size 64 (algunos modulos 32 o 128); tamano efectivo ~3,84 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) denominada qwen4_moe, que incluye atencion, expertos compartidos, proyecciones enrutadas por experto y un encoder de vision. La version cuantizada conserva la cabecera de prediccion multi-token (MTP) con una capa oculta, lo que permite decodificacion especulativa en oMLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La cuantizacion se realizo con oQh sobre el checkpoint bf16, transmitiendo una capa decodificadora cada vez desde los safetensors originales, sin modelo proxy. La matriz de importancia se calibro con el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, con esquema adaptativo de 128 a 1.024 muestras en 8 rondas). La cobertura de expertos fue del 99,96% (31.476 de 31.488 expertos enrutados activados; 12 expertos sin tokens de calibracion). La innovacion principal es la rotacion de Hadamard: 120 proyecciones de expertos enrutados (gate/up/down de `switch_mlp` en cada capa) se rotan con una transformada de Walsh-Hadamard con signos aleatorios fijos sobre bloques de 256 canales de entrada, y las activaciones se rotan al vuelo con los kernels de oMLX. Los codigos son uniformes de 2 o 3 bits con una escala por fila de salida; los bytes ahorrados en escalas se reinvierten en bits para las proyecciones con mayor error. El error ponderado por Hessiana es un 25,6% inferior al redondeo simple en los tensores rotados.

## Capacidades

- Generacion de texto y razonamiento en el modelo base (no se detallan tareas especificas en la informacion disponible).
- Procesamiento de imagen y texto: el pipeline declarado es image-text-to-text y el encoder de vision esta incluido en la cuantizacion.
- Decodificacion especulativa mediante cabecera MTP preservada (`mtp_num_hidden_layers: 1`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el conjunto de calibracion se llama `oqe_code_multilingual`, lo que sugiere cobertura de codigo y varios idiomas, pero no se detallan los idiomas soportados.
- Tokenizer oficial Qwen4 con codificacion de chat propia (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.
- Tabla de embeddings N-gram incluida.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en un Mac con 48 GB de memoria unificada, lo que permite ejecutar un MoE multimodal de 27 mil millones de parametros en hardware de consumo sin GPU dedicada.
- Prototipado de asistentes multimodales: al incluir vision encoder, se puede usar para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en un entorno de desarrollo local.
- Decodificacion especulativa en produccion ligera: la cabecera MTP permite acelerar la generacion en oMLX, util para aplicaciones interactivas donde la latencia por token importa.
- Evaluacion de cuantizacion: sirve como referencia para comparar la calidad de oQh con rotacion de Hadamard frente a la version oQe sin rotacion del mismo tamano, ambas publicadas por el mismo autor.
- Procesamiento de codigo y texto multilingue: el conjunto de calibracion orientado a codigo sugiere un uso razonable en tareas de generacion y explicacion de codigo, aunque la calidad a 2 bits debe validarse.
- Experimentacion en investigacion: permite estudiar el impacto de la cuantizacion mixta y la rotacion de Hadamard en modelos MoE multimodales sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 27 GB solo para los pesos, por lo que se necesita un Mac con mas de 27 GB de memoria unificada (el autor sugiere 48 GB).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; no se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: no se indica compatibilidad con GPU de consumo tipo RTX 4090; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior (motor Qwen4 con soporte de texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura.
- Latencia y throughput: no disponibles. El autor advierte que los tensores oQh no usan aun los kernels fusionados de decodificacion MoE en oMLX v0.8.5, por lo que la decodificacion puede ser algo mas lenta que la build oQe del mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2h-mtp (este) | 27,14 mil millones | no disponible | 2 bits, ~3,84 bits/peso, 27 GB | Apache 2.0 | MLX, solo oMLX |
| Qwen4-35B-A3B-oQ2e-mtp | mismo tamano | no disponible | 2 bits sin rotacion, 27 GB | Apache 2.0 | MLX, solo oMLX |
| Qwen4-35B-A3B-oQ2-mtp | mismo tamano | no disponible | 2 bits estandar | Apache 2.0 | MLX, solo oMLX |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | bf16 | Apache 2.0 | safetensors originales |

Las tres variantes cuantizadas proceden del mismo autor y del mismo modelo base; la diferencia esta en la tecnica de cuantizacion (rotacion de Hadamard frente a ausencia de rotacion). No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits (29,5% de los parametros en 2 bits y 27,6% en 3 bits) implica perdida de calidad respecto al modelo bf16; conviene validar en la tarea concreta antes de usar en produccion.
- Dependencia exclusiva de oMLX v0.8.5 o superior: los tensores oQh (`.oqh_scales`, `.oqh_signs`) son rechazados por otros cargadores por diseno, lo que limita la portabilidad.
- El tokenizer requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; hay que revisarlo antes de desplegar.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen4-35B-A3B; conviene revisar el LICENSE del repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su calidad o estabilidad.
- La decodificacion puede ser mas lenta que la build oQe del mismo nivel al no usar aun los kernels fusionados de MoE en oMLX v0.8.5.
- No se han publicado benchmarks que respalden el rendimiento de esta cuantizacion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2h-mtp
- Version oQe sin rotacion: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2e-mtp
- Version oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQh (oMLX): https://github.com/jundot/omlx
- Informe de imatrix: `oq_imatrix_report.json` (en el repositorio)
- Documentacion del tokenizer: `README-tokenizer.md` (en el repositorio)
- Compatibilidad de tokenizer: carpeta `tokenizer-compat/` (en el repositorio)
