# d9beuD/Qwen4-35B-A3B-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-oQ8h-mtp es una cuantizacion de 8 bits del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD mediante la herramienta oQh (oMLX v0.8.5). El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, con 33.167.571.603 parametros reales almacenados y una arquitectura multimodal image-text-to-text que incluye codificador de vision y cabeza de prediccion multi-token (MTP). Esta version no es un modelo nuevo: es una conversion de pesos orientada a inferencia eficiente en Apple Silicon mediante el framework MLX.

La relevancia de esta ficha reside en que documenta una de las primeras cuantizaciones de 8 bits del ecosistema Qwen4 con rotacion Hadamard e imatrix calibrada, tecnicas que reducen el error de cuantizacion en las proyecciones de los expertos enrutados. El resultado ocupa aproximadamente 61 GB con un tamano efectivo de unos 8,59 bits por peso, lo que exige equipos Mac con memoria unificada superior a esa cifra (por ejemplo, 96 GB).

Se distribuye bajo licencia Apache 2.0, heredada del modelo base, y solo es compatible con oMLX v0.8.5 o superior; las librerias estandar mlx-lm y mlx-vlm no soportan aun esta arquitectura. El tokenizer requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con codificador de vision y cabeza MTP |
| Parametros totales | 33.167.571.603 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (100% de los parametros cuantizados), tamano efectivo ~8,59 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 31.488 expertos enrutados repartidos entre las capas del decodificador, segun se deduce del informe de calibracion (31.476 expertos recibieron tokens de calibracion, el 99,96%). Incorpora un codificador de vision, una tabla de embeddings N-gram y una cabeza de prediccion multi-token con `mtp_num_hidden_layers: 1`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original.

La cuantizacion aplica dos tecnicas combinadas. Por un lado, una matriz de importancia (imatrix) calibrada con el conjunto `oqe_code_multilingual` de 1.024 muestras de 512 tokens, recogida capa a capa directamente desde el checkpoint bf16 sin modelo proxy. Por otro, una rotacion Walsh-Hadamard con signos aleatorios fijos sobre bloques de 256 canales de entrada, aplicada a 120 proyecciones de expertos enrutados (`switch_mlp` gate/up/down de cada capa). Las activaciones se rotan al vuelo en los kernels de oMLX, de modo que el modelo calcula la misma funcion. Los codigos son uniformes de 8 bits con escalas de grupo de 128 entradas rotadas, y el error ponderado por Hessiana es un 23,1% inferior al redondeo simple en los tensores rotados. Las proyecciones de atencion, expertos compartidos, embeddings, cabeza MTP, codificador de vision y tabla N-gram usan un plan afin estandar con grupos de 64 (algunos modulos de 32 o 128).

## Capacidades

- Generacion de texto y razonamiento sobre entradas multimodales de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imagenes mediante el codificador de vision incluido en los pesos.
- Decodificacion especulativa mediante la cabeza de prediccion multi-token (MTP) preservada, soportada por el motor Qwen4 de oMLX.
- Codigo y matematicas: el conjunto de calibracion empleado (`oqe_code_multilingual`) sugiere enfasis en codigo multilingue, aunque no se documentan capacidades especificas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac de alta gama: el modelo esta pensado para ejecutarse en equipos Apple Silicon con 96 GB o mas de memoria unificada, lo que permite desplegar un MoE multimodal de 33B parametros en hardware de escritorio sin GPU dedicada.
- Analisis de documentos con imagenes: gracias al codificador de vision incluido, puede procesar capturas, diagramas o formularios escaneados junto con instrucciones de texto en un mismo prompt.
- Asistencia de codigo en local: el calibrado sobre un corpus de codigo multilingue y el formato MLX permiten integrarlo en flujos de autocompletado o revision de codigo en entornos sin conexion.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP preservada permite acelerar la generacion en oMLX, util para iterar rapidamente sobre prompts y plantillas de agente.
- Investigacion en cuantizacion: sirve como referencia reproducible para comparar el efecto de la rotacion Hadamard y la calibracion imatrix frente a la variante oQe del mismo autor.
- Evaluacion de modelos multimodales en aislamiento: al ejecutarse en local, permite auditar respuestas y comportamiento sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa reportada es la reduccion del error de cuantizacion ponderado por Hessiana del 23,1% frente al redondeo simple en los tensores rotados.

## Requisitos de hardware

- VRAM / memoria unificada: aproximadamente 61 GB de pesos; se recomienda un Mac con mas de 61 GB de memoria unificada (el autor sugiere 96 GB).
- GPU recomendadas: no aplica GPU dedicada; el modelo esta empaquetado para MLX y Apple Silicon. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato MLX safetensors con tensores `.oqh_scales` y `.oqh_signs` esta disenado para oMLX y otros cargadores los rechazan por diseno.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior (motor Qwen4 con soporte de texto, imagen y decodificacion especulativa MTP). mlx-lm y mlx-vlm estandar no soportan la arquitectura.
- Latencia y throughput: no disponibles. El autor advierte que, en oMLX v0.8.5, los tensores oQh no usan aun los kernels fusionados de decodificacion MoE, por lo que la decodificacion puede ser algo mas lenta que la variante oQe del mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d9beuD/Qwen4-35B-A3B-oQ8h-mtp | 33,17B (MoE) | no disponible | 8 bits con rotacion Hadamard | Apache 2.0 | MLX, solo oMLX |
| d9beuD/Qwen4-35B-A3B-oQ8e-mtp | 33,17B (MoE) | no disponible | 8 bits sin rotacion | Apache 2.0 | MLX, oMLX |
| d9beuD/Qwen4-35B-A3B-oQ8-mtp | 33,17B (MoE) | no disponible | 8 bits estandar | Apache 2.0 | MLX, oMLX |
| Qwen/Qwen4-35B-A3B (base) | 33,17B (MoE) | no disponible | bf16 | Apache 2.0 | safetensors, ecosistema amplio |

Las tres variantes cuantizadas comparten tamano (61 GB) y licencia; la diferencia principal es el esquema de cuantizacion. La version oQh aplica rotacion Hadamard para reducir el error en las proyecciones de expertos, la oQe omite la rotacion y la oQ usa el plan estandar. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en oMLX v0.8.5 o superior; mlx-lm, mlx-vlm, vLLM, llama.cpp y Ollama no soportan esta arquitectura ni los tensores oQh.
- Requiere `trust_remote_code=True` para cargar el tokenizer oficial de Qwen4, lo que implica ejecutar codigo personalizado del repositorio.
- Decodificacion potencialmente mas lenta que la variante oQe en oMLX v0.8.5 por falta de kernels fusionados para los tensores rotados.
- Doce expertos enrutados no recibieron tokens de calibracion, lo que puede degradar su precision en dominios poco representados por el corpus de calibracion (codigo multilingue).
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma; deben evaluarse empiricamente antes de un uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse en el repositorio original de Qwen.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- El requisito de 96 GB de memoria unificada limita su uso a equipos Apple de gama alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQe: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8e-mtp
- Variante oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8-mtp
- Herramienta oQh / oMLX: https://github.com/jundot/omlx
- Informe de calibracion: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8h-mtp/blob/main/oq_imatrix_report.json
- Notas del tokenizer: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8h-mtp/blob/main/README-tokenizer.md
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8h-mtp/blob/main/LICENSE
