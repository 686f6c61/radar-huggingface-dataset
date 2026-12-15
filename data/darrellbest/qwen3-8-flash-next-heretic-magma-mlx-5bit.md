# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-5bit

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-5bit es una cuantizacion no oficial en 5 bits del modelo ablacionado trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. El autor de esta ficha, darrellbest, no ha modificado los pesos mas alla de la cuantizacion: el trabajo de ablacion corresponde a Heretic (fork personalizado v1.3.0+custom) y a trohrbaugh. El modelo se distribuye en el formato de checkpoint `qwen4_exp` de MLX y esta pensado para ejecutarse en Apple silicon mediante mlx-serve o magma-mlx.

La relevancia de este paquete reside en que incluye la tabla n-gram (PLE) completa en BF16 (102 GB) como `ngram_table.bin`, de modo que el repositorio es autonomo y no depende de descargar la tabla del modelo original. La cuantizacion es uniforme de 5 bits con grupo de 64 e imatrix ponderada, calibrada para uso en programacion y agentes. El modelo base emplea una arquitectura experimental `qwen4_exp` con mezcla de expertos (MoE), atencion lineal en parte de las capas y una cabeza MTP.

Se trata de un modelo sin censura (abliterated) cuyo comportamiento de rechazo es previsiblemente mucho menor que el del modelo original, lo que traslada al usuario toda la responsabilidad sobre el uso. La licencia es Qwen Community License 1.0, con restricciones para servicios gestionados y requisitos de atribucion para productos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE experimental (`qwen4_exp`) con capas de atencion lineal y cabeza MTP; inferencia via MLX |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits uniforme, grupo 64, imatrix ponderada; tabla n-gram en BF16 (16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | safetensors en layout MLX `qwen4_exp`; tabla n-gram como `ngram_table.bin` (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next utiliza una arquitectura experimental denominada `qwen4_exp`, con mezcla de expertos (MoE) y capas de atencion lineal en parte de la red. La ablacion de Heretic afecta a 26 tensores respecto al modelo original: las proyecciones `down_proj` de expertos y expertos compartidos de las capas 31 a 35, y las proyecciones de salida de atencion (`o_proj` y `out_proj` de atencion lineal) de las capas 32 a 47. El resto de tensores es identico byte a byte al original, incluida la tabla n-gram (PLE) de 102 GB y la cabeza MTP, verificadas las 128 particiones de la tabla.

La cuantizacion se realizo a partir del checkpoint BF16 ablacionado, aplicando una imatrix recalculada para el modelo heretic (el repositorio GGUF del mismo autor documenta el metodo). No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original. La evaluacion de calidad (KL y tasas de rechazo) en Apple silicon esta pendiente; el repositorio GGUF contiene las mediciones equivalentes en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento en el modelo base; no se documentan capacidades especificas adicionales en esta ficha.
- Uso orientado a programacion y agentes segun la calibracion declarada de la imatrix.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.
- Comportamiento sin censura (abliterated): el modelo atiende solicitudes daninas con mucha mas frecuencia que el original.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la ablacion de 26 tensores concretos altera las tasas de rechazo respecto al modelo original, comparando capas y proyecciones especificas.
- Evaluacion de cuantizacion en Apple silicon: sirve para medir la perdida de calidad (KL) de una cuantizacion 5 bits con imatrix frente al checkpoint BF16 en hardware MLX.
- Desarrollo de agentes locales en Mac: el layout `qwen4_exp` es compatible con mlx-serve y magma-mlx, lo que permite ejecutar un modelo MoE de gran tamano en memoria unificada sin GPU dedicada.
- Generacion de codigo en entornos controlados: la imatrix esta calibrada para programacion, por lo que es adecuada para asistencia de codigo en un puesto de trabajo local con datos que no deben salir del equipo.
- Pruebas de red teaming: al reducir los rechazos, el modelo es util para generar casos de prueba adversarios y evaluar filtros de seguridad propios.
- Experimentacion con tablas n-gram cuantizadas: el repositorio permite sustituir la tabla BF16 de 102 GB por versiones de 8, 6 o 4 bits y medir el compromiso entre disco y calidad.
- Inferencia offline en portatiles Apple: la tabla n-gram se mapea en memoria y solo se leen unas pocas filas por token, de modo que el coste es de disco (NVMe rapido) y no de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion (KL y tasas de rechazo) en Apple silicon esta pendiente y remite al repositorio GGUF para las mediciones en llama.cpp.

## Requisitos de hardware

- VRAM/unified memory: no disponible; el tamano del repo es de 191,6 GB, pero el recuento de parametros no esta verificado y no se debe inferir el consumo de memoria a partir de el.
- La tabla n-gram (`ngram_table.bin`, BF16, 102 GB) se mapea en memoria y se leen unas pocas filas por token: requiere almacenamiento NVMe rapido, no memoria unificada.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple silicon (chips de la serie M).
- Cabe en GPU consumer: no disponible; no hay datos de consumo de memoria para confirmarlo.
- Opciones de despliegue: mlx-serve (MIT) y magma-mlx, ambos compatibles con el layout `qwen4_exp`; el repositorio GGUF del mismo autor cubre llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-5bit | no disponible | no disponible | Qwen Community 1.0 | MLX 5 bits + tabla BF16 | Cuantizacion de heretic-2; 58 descargas |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | Qwen Community 1.0 | BF16 | Modelo base ablacionado del que deriva esta cuantizacion |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | Qwen Community 1.0 | no disponible | Modelo original sin ablacionar |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable | no disponible | no disponible | Qwen Community 1.0 | tablas 8/6/4 bits | Tablas n-gram cuantizadas para sustituir la BF16 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: cumple solicitudes daninas con mucha mas frecuencia que el original; la responsabilidad de uso recae en el usuario.
- Cuantizacion no oficial de la comunidad, sin afiliacion ni respaldo de Qwen, Alibaba ni los autores de Heretic.
- Evaluacion de calidad en Apple silicon pendiente; no hay cifras de KL ni de tasas de rechazo para esta variante concreta.
- La tabla n-gram en BF16 ocupa 102 GB de disco; sustituirla por una tabla cuantizada reduce el espacio pero degrada la calidad.
- Licencia Qwen Community 1.0: un producto con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales debe mostrar el nombre del modelo; los negocios de Model-as-a-Service o asistente de trabajo con IA necesitan una licencia separada de Qwen antes del uso comercial.
- El repositorio tiene previsto trasladarse a darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX; este espacio se mantiene hasta verificar la carpeta de destino.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no documentados en la informacion disponible.
- Solo se ha verificado la ejecucion en mlx-serve y magma-mlx; no hay datos de otros motores de inferencia para este formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-5bit
- Repositorio unificado de builds MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX
- Modelo base ablacionado: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Tablas n-gram cuantizadas: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
