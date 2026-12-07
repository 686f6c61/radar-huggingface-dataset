# d9beuD/Qwen4-35B-A3B-oQ8-mtp

## Resumen

Qwen4-35B-A3B-oQ8-mtp es una cuantizacion de 8 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5) con cuantizacion de precision mixta. El modelo conserva la arquitectura MoE original (denominada `qwen4_moe`), el codificador de vision, la cabeza de prediccion multi-token (MTP) y la tabla de embeddings N-gram, empaquetados en formato MLX safetensors para ejecucion en hardware Apple Silicon.

El objetivo de esta version es hacer desplegable en un Mac con memoria unificada un modelo cuyo checkpoint en bfloat16 no cabe en equipos de 128 GB. Con un tamano efectivo de aproximadamente 8,74 bits por peso y 62 GB de pesos, requiere un Mac con al menos 96 GB de memoria unificada. La cuantizacion afecta al 100 % de los parametros a 8 bits, con tamanos de grupo de 64 por defecto y algunos modulos a 32 o 128.

Es relevante porque demuestra el estado del ecosistema de cuantizacion para Apple Silicon: soporte de arquitecturas MoE multimodales con decodificacion especulativa MTP en MLX, algo que las librerias estandar `mlx-lm` y `mlx-vlm` todavia no cubren. El modelo hereda la licencia Apache 2.0 del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (Mixture of Experts, transformer multimodal con vision encoder) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (100 % de parametros), grupo 64 por defecto, algunos modulos a 32 o 128; tamano efectivo ~8,74 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto, segun el pipeline `image-text-to-text` y la presencia del codificador de vision en el checkpoint cuantizado. Incluye una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificacion especulativa para acelerar la generacion. Tambien incorpora una tabla de embeddings N-gram.

Esta version concreta no ha sido reentrenada: es una cuantizacion del checkpoint oficial. El mapa de sensibilidad por capas de oQ se midio sobre otra cuantizacion (d9beuD/Qwen4-35B-A3B-oQ4e-mtp) con 128 muestras de 256 tokens del conjunto de calibracion `code_multilingual`, en lugar del checkpoint completo en bf16, que no cabe en un Mac de 128 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de imagenes mediante el vision encoder incluido en el checkpoint.
- Decodificacion especulativa mediante la cabeza MTP preservada, que acelera la inferencia en oMLX.
- Tokenizer oficial Qwen4 con codificacion de chat (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.
- Plantilla de chat Jinja y tokenizer rapido disponibles en `tokenizer-compat/` para herramientas que no ejecutan el encoder Python.
- Capacidades de tool calling, agentes, codigo o matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en Mac: el modelo permite procesar imagenes y texto en un unico equipo Apple Silicon con 96 GB o mas de memoria unificada, sin depender de GPUs dedicadas ni de servicios en la nube.
- Prototipado de aplicaciones de vision-lenguaje: investigadores pueden validar pipelines de imagen-a-texto en local antes de escalar a infraestructura mayor, usando el vision encoder incluido.
- Evaluacion de cuantizacion de precision mixta: util para comparar el comportamiento de oQ a 8 bits frente a la version rotada con Hadamard (oQh) y frente al checkpoint bf16 en tareas de codigo multilingue, el conjunto usado para calibrar.
- Desarrollo de agentes con decodificacion especulativa: la cabeza MTP permite experimentar con generacion acelerada en oMLX para flujos de multiples pasos.
- Servicio de chat local con contexto de codigo: el calibrado sobre `code_multilingual` sugiere un uso orientado a asistencia de programacion en local, aunque no hay benchmarks publicados que lo confirmen.
- Integracion en herramientas con tokenizer alternativo: mediante `tokenizer-compat/` se puede conectar el modelo a entornos que solo aceptan plantillas Jinja y tokenizers rapidos.
- Experimentacion con arquitecturas MoE en MLX: sirve como referencia para desarrolladores que quieran portar o servir modelos `qwen4_moe` en el ecosistema oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: aproximadamente 62 GB de pesos; se necesita un Mac con mas de esa memoria unificada, por ejemplo 96 GB.
- GPU: hardware Apple Silicon con memoria unificada suficiente; no aplica a GPU dedicadas (A100, H100, RTX 4090) porque el formato es MLX.
- Consumer GPU: no es compatible con GPUs de consumo tipo RTX; el requisito es un Mac de gama alta con 96 GB o mas.
- Despliegue: oMLX v0.8.5 o superior, que sirve `qwen4_moe` mediante su motor Qwen4 (texto, entrada de imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura.
- Carga del tokenizer: requiere `trust_remote_code=True` para ejecutar el encoder Python oficial de Qwen4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8-mtp (este) | 56,8 B totales | no disponible | 8 bits, ~8,74 bits/peso, 62 GB | Apache 2.0 | MLX, oMLX >= 0.8.5 |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales | no disponible | bf16 | Apache 2.0 | no disponible en detalle |
| d9beuD/Qwen4-35B-A3B-oQ8h-mtp | 56,8 B totales | no disponible | 8 bits con rotacion Hadamard | Apache 2.0 | MLX, oMLX |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | 56,8 B totales | no disponible | 4 bits (usado para calibrar sensibilidad) | Apache 2.0 | MLX, oMLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un Mac con al menos 96 GB de memoria unificada; no es desplegable en GPUs convencionales ni en equipos de consumo de gama media.
- Dependencia de oMLX v0.8.5 o superior: `mlx-lm` y `mlx-vlm` estandar no soportan la arquitectura `qwen4_moe`.
- El tokenizer exige `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; conviene auditar los ficheros antes de usarlo en produccion.
- El mapa de sensibilidad de la cuantizacion se midio sobre un checkpoint de 4 bits y un conjunto de calibracion especifico (`code_multilingual`), no sobre el modelo completo en bf16; el comportamiento en otros dominios puede diferir.
- No hay benchmarks publicados que permitan cuantificar la perdida de calidad frente al checkpoint bf16.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base, sobre el que tampoco se aportan detalles.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B.
- El modelo tiene pocas descargas (97) y cero likes en el momento de la consulta, lo que indica validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version rotada con Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8h-mtp
- Version de 4 bits usada para calibracion: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Documentacion del tokenizer: README-tokenizer.md (dentro del repositorio)
- Plantilla de chat y tokenizer rapido: tokenizer-compat/ (dentro del repositorio)
