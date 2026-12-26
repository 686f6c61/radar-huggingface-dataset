# MouseWurX/Wicked-Dory2.0-4B-GGUF

## Resumen

Wicked Dory2.0 4B GGUF es una cuantizacion en formato GGUF del modelo NVIDIA Nemotron-Labs Dory2.0 4B BF16, elaborada por el usuario MouseWurX mediante su metodo propio de cuantizacion mixta de precision llamado WickTrim, que emplea matrices de importancia (imatrix). El modelo base es un transformer de 4.116.202.816 parametros con modo de razonamiento ("looped model", segun los tags), disenado por NVIDIA para generar respuestas tras un proceso interno de pensamiento.

La relevancia de esta ficha radica en que el modelo original aun no es compatible con el llama.cpp estandar: requiere compilaciones especificas (Lamplight de MouseWurX o la rama propia de NVIDIA) hasta que se acepte su pull request. La cuantizacion permite ejecutar el modelo en GPUs de consumo con archivos de 2,4 a 3,0 GB, midiendo el error de divergencia frente al modelo BF16 original en seis dominios de texto.

Los datos disponibles cubren tres cuantizaciones (IQ4_XS, Q4_K_M y Q5_K_M), comparativas de error frente a cuantizaciones de otros autores y detalles del proceso de cuantizacion. No se publican resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modo de razonamiento (looped model, segun tags); detalles internos no disponibles |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (2,4 GB), Q4_K_M (2,7 GB), Q5_K_M (3,0 GB); cuantizacion mixta con imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (etiqueta license: other en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs Dory2.0 4B, del que la informacion disponible indica que es un modelo pequeno que "piensa antes de responder" y que pertenece a la familia de modelos con bucles (looped models), segun los tags del repositorio. No se dispone de detalles sobre numero de capas, dimensiones, atencion, datos de entrenamiento, tokens procesados ni si hubo RLHF o DPO.

La cuantizacion WickTrim se realiza con precision mixta e imatrix, optimizando la asignacion de bits por capa o tensor para minimizar la divergencia respecto al modelo BF16 original. El autor evalua el error midiendo la distancia entre las distribuciones de prediccion del siguiente token del modelo cuantizado y del original, promediada sobre seis tipos de texto: Wikipedia, codigo, medicina, ciencia e ingenieria, matematicas y llamadas a herramientas. El autor indica que, en promedio, sus archivos tienen el menor error de todos los evaluados en IQ4_XS, Q4_K_M y Q5_K_M, aunque en texto de Wikipedia los archivos de Xylolabs son mejores a 2,7 GB y 3,0 GB (17% y 26% mas de error para WickTrim en esos tamanos). El layout GGUF es compatible con el de NVIDIA para poder abrirse en la rama de llama.cpp de NVIDIA, aunque el autor senala que esto no esta probado en su laboratorio.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento previo a la respuesta (el modelo base "piensa antes de responder").
- Generacion de codigo (evaluado por el autor en el dominio de codigo).
- Razonamiento matematico y cientifico (dominios evaluados en la medicion de error).
- Llamadas a herramientas (tool calling), segun el dominio evaluado en la medicion de error.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Ejecucion local en GPUs de consumo: los archivos de 2,4 a 3,0 GB permiten cargar el modelo en tarjetas con 6-8 GB de VRAM usando Lamplight (build de llama.cpp de MouseWurX desde la release 56) o la rama de llama.cpp de NVIDIA, que son los dos motores que el autor indica compatibles.
- Asistencia conversacional en ingles: el modelo base esta disenado para generar respuestas con un paso previo de razonamiento, adecuado para chat tecnico en entornos sin conexion.
- Generacion de codigo en local: el autor reporta errores bajos en el dominio de codigo (0,0104 en IQ4_XS, 0,0052 en Q4_K_M, 0,0024 en Q5_K_M frente al BF16), lo que permite usar el modelo en asistentes de codigo locales con recursos limitados.
- Uso con tool calling: el modelo incluye soporte evaluado de llamadas a herramientas, util para integrarlo en flujos de agentes sencillos en ingles.
- Investigacion sobre cuantizacion: los archivos y graficas del repositorio permiten comparar metodos de cuantizacion mixta (WickTrim frente a Xylolabs y otros) en seis dominios de texto, util para estudiar el impacto de la cuantizacion en modelos con razonamiento.
- Despliegue en servidores de baja capacidad: al ser GGUF compatible con llama.cpp (via las build mencionadas), puede servirse con baja huella de memoria en contenedores o maquinas sin GPU dedicada, aunque la latencia no esta documentada.
- Evaluacion de divergencia frente al modelo original: los datos de error por dominio sirven para decidir que cuantizacion usar segun el tipo de texto dominante (por ejemplo, Q5_K_M para codigo y matematicas, o archivos de otros autores para Wikipedia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica publicada es el error de divergencia frente al modelo BF16 original, por dominio:

| Archivo | Error medio (6 dominios) | Error Wikipedia | Error codigo |
|---|---|---|---|
| 2,4GB-IQ4_XS (WickTrim) | 0,0094 | 0,0134 | 0,0104 |
| 2,7GB-Q4_K_M (WickTrim) | 0,0047 | 0,0068 | 0,0052 |
| 3,0GB-Q5_K_M (WickTrim) | 0,0022 | 0,0031 | 0,0024 |
| 2,4GB (Xylolabs, mismo tamano) | 0,0119 | 0,0146 | 0,0141 |
| 2,7GB (Xylolabs) | 0,0051 | 0,0058 | 0,0060 |
| 3,0GB (Xylolabs) | 0,0022 | 0,0025 | 0,0026 |

El error se mide en la prediccion del siguiente token frente al modelo original BF16; 0 seria una copia perfecta. Otros autores evaluados en las graficas del repositorio incluyen netprojects, JoaoZaokk, Me-Daniel, niruai, superbolt-labs, maternion y tenet-lab.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB para IQ4_XS, 3-4 GB para Q4_K_M y 3,5-4,5 GB para Q5_K_M, incluyendo margen para el contexto de chat (el autor recomienda "algo de espacio libre para el chat").
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, con 6-8 GB de VRAM es suficiente para los tres archivos, siempre que se use un motor compatible.
- Opciones de despliegue: Lamplight (build de llama.cpp de MouseWurX, release 56 o superior) y la rama de llama.cpp de NVIDIA (hasta que se acepte el pull request ggml-org/llama.cpp#32766); Ollama, vLLM o TGI no estan mencionados como compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Wicked Dory2.0 4B GGUF (WickTrim) | 4.116.202.816 | No disponible | Error 0,0094-0,0022 (6 dominios) | OpenMDW-1.1 | GGUF |
| Xylolabs NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | Mismo base (4B) | No disponible | Error 0,0119-0,0022 (mejor en Wikipedia a 2,7 y 3,0 GB) | OpenMDW-1.1 | GGUF |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4.116.202.816 | No disponible | Referencia original (error 0 por definicion) | OpenMDW-1.1 | BF16 |
| Otras cuantizaciones de Dory2.0 4B (netprojects, Me-Daniel, niruai, etc.) | Mismo base | No disponible | Error 0,0055-0,0230 segun archivo | OpenMDW-1.1 | GGUF |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo esta declarado para ingles; no se garantiza calidad en otros idiomas.
- Es una cuantizacion no oficial de NVIDIA; el autor indica explicitamente que NVIDIA no la respalda.
- La compatibilidad con llama.cpp estandar es nula en el momento de la ficha: requiere Lamplight (release 56 o superior) o la rama de llama.cpp de NVIDIA, con el pull request ggml-org/llama.cpp#32766 pendiente de aceptacion.
- La compatibilidad con la rama de NVIDIA se basa en mantener el layout de su GGUF, pero no esta probada en el laboratorio del autor.
- El autor recomienda los archivos de Xylolabs para texto tipo Wikipedia a 2,7 GB y 3,0 GB, donde tienen 17% y 26% menos de error que los WickTrim.
- La cuantizacion introduce divergencia frente al modelo BF16 original; el error depende del dominio de texto.
- No hay datos sobre sesgos, tasa de alucinacion, longitud de contexto efectiva ni comportamiento en produccion.
- Los archivos actuales tienen 0 descargas y 0 likes en el Hub; la validacion externa es practicamente inexistente.
- La licencia OpenMDW-1.1 aparece con etiqueta license: other en el Hub; deben revisarse sus terminos para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Cuantizacion de Xylolabs: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- GGUF oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Perfil del autor: https://huggingface.co/MouseWurX
- Codigo WickTrim: https://github.com/MouseWurX/WickTrim
- Informe tecnico (paper): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Lamplight (build de llama.cpp): https://github.com/MouseWurX/lamplight/releases
- Pull request de llama.cpp para Dory2.0: https://github.com/ggml-org/llama.cpp/pull/32766
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Articulos citados en los tags: arxiv:2505.22988, arxiv:2611.26157
