# kusuriya-labs/Hy4-flash-EXL3-INT8-3.5bpw

## Resumen

Hy4-flash EXL3-INT8-3.5bpw es una cuantizacion derivada del modelo Tencent Hy4-flash, publicada por el usuario kusuriya-labs. Se trata de un checkpoint de comparacion que, segun el propio autor, no alcanzo los criterios de aceptacion y queda por detras de la variante de 4 bpw, que es la version adoptada. El modelo conserva aproximadamente 98.691 millones de parametros en pesos cuantizados y ocupa 134,7 GB en el repositorio.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion mixta EXL3-INT8 con mezcla de 3 y 4 bits en las capas expertas, lm_head a 6 bits y embeddings Engram en FP8 E4M3. Por otro, sirve como ejemplo de cuantizacion experimental que no cumple los objetivos de velocidad ni de fidelidad de logits, lo que resulta util para quien evalue pipelines de cuantizacion sobre modelos de gran tamano.

El modelo no es cargable con Transformers de forma nativa: requiere una implementacion especifica del runtime shelf, cuya pull request de soporte para Hy4 seguia sin fusionar en la fecha indicada. No se han publicado resultados de perplejidad ni de benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Tencent Hy4-flash (detalles de la arquitectura base no disponibles) |
| Parametros totales | 98.691.493.157 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 mul24; decoder mixto 3/4 bits; lm_head 6 bits; Engram embeddings FP8 E4M3 con escalas BF16; embed_tokens Int8W32 (grupo 32, escalas FP16); routers y norms en precision original |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | safetensors (EXL3); 134.017.854.504 bytes de tensores, unos 124,82 GiB |

## Arquitectura y entrenamiento

El checkpoint es una derivacion cuantizada del modelo base tencent/Hy4-flash, sobre la revision `d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959`. La cuantizacion se realizo con la herramienta `tools/hy4_flash` del proyecto `rocm_exl3_forme`. El esquema es una mezcla de precisiones: de las capas expertas, 10.931 quedan a 3 bits y 10.061 a 4 bits; el resto de lineales del decoder se cuantiza a 4 bits; el lm_head se mantiene a 6 bits. La media de bits por peso del decoder es de 3,499996 bpw en codigo y de 3,520701 bpw en almacenamiento real de los lineales cuantizados. Los routers, las normas y otros tensores no cuantizados conservan su precision original. Los cuatro embeddings Engram se convierten a FP8 E4M3 con escalas BF16.

La calibracion empleo 128 filas de 1024 tokens, procesadas con el tokenizador de Hy4 sobre el corpus mixto estandar incluido en EXL3 (c4, code, multilingual, technical, wiki, tiny y tokens aleatorios). El modelo no incluye las partes de vision ni el modulo DFly. El autor indica que el checkpoint no supero los criterios de aceptacion: la decodificacion especulativa con el drafter DFly2 de 4 bpw alcanzo 25,06 tok/s frente al objetivo de 40 tok/s, y la fidelidad de logits finales quedo ligeramente por debajo del control de orden de acumulacion en CPU (L2 relativa de 0,153211 frente a 0,151771, diferencia de 0,00144).

## Capacidades

- Generacion de texto y decodificacion autorregresiva, heredadas del modelo base Hy4-flash.
- Decodificacion especulativa compatible con un drafter DFly2, aunque en esta variante el drafter disponible corresponde a 4 bpw y no se ha reentrenado para 3,5 bpw.
- Capacidades del modelo base (razonamiento, codigo, matematicas, tool calling, multilingue) no documentadas en la informacion proporcionada para esta derivacion cuantizada.
- Sin soporte de vision: el checkpoint excluye explicitamente la parte de vision del modelo base.
- Sin modulo DFly incluido en los pesos publicados.

## Casos de uso

- Evaluacion de pipelines de cuantizacion: sirve como referencia para medir el impacto de una mezcla 3/4 bits sobre un modelo de unos 98.700 millones de parametros, comparando contra la variante de 4 bpw del mismo autor.
- Investigacion sobre decodificacion especulativa: permite estudiar la tasa de aceptacion de candidatos del drafter DFly2 (1,37 candidatos por verificacion frente a 2,85 de la variante de 4 bpw) en un escenario de cuantizacion agresiva.
- Pruebas de infraestructura en GPUs AMD: el autor reporta mediciones con EP=3 sobre una R9700 y dos V620, por lo que el checkpoint es util para validar despliegues ROCm con paralelismo de expertos.
- Analisis de fidelidad numerica: la comparacion de logits finales contra la acumulacion en CPU (L2 relativa de 0,153211) permite calibrar tolerancias en procesos de validacion de modelos cuantizados.
- Prototipado interno con requisitos de memoria reducidos: los 134,7 GB del repositorio, frente a un modelo sin cuantizar de mayor huella, permiten desplegar el modelo en entornos con VRAM limitada, siempre que se use el runtime shelf.
- Verificacion de equivalencia de salida: el autor confirma que la generacion greedy normal y con DFly coincide durante 256 tokens, lo que permite usar el checkpoint en pruebas de regresion de inferencia.

## Benchmarks y rendimiento

| Metrica | Este checkpoint (3,5 bpw) | Variante 4 bpw (referencia) |
|---|---|---|
| Throughput prefill (pp2048) | 641,54 tok/s | no disponible |
| Throughput decode con DFly2 | 25,06 tok/s | 50,65 tok/s |
| Candidatos aceptados por verificacion | 1,37 | 2,85 |
| L2 relativa de logits finales frente a CPU | 0,153211 | no disponible |
| Control de orden de acumulacion en CPU | 0,151771 | no disponible |
| Perplejidad / benchmarks de calidad | no realizados | no realizados |

Las mediciones se obtuvieron con una compilacion de desarrollo no fusionada de shelf, en configuracion EP=3 (una R9700 y dos V620). El objetivo de 40 tok/s en decode no se alcanzo.

## Requisitos de hardware

- VRAM estimada: el conjunto de tensores ocupa unos 124,82 GiB, por lo que la inferencia requiere un entorno con al menos esa capacidad, distribuida entre varias GPU.
- GPU recomendadas: el autor valida el checkpoint con AMD Radeon R9700 y Radeon V620 en configuracion EP=3. No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una unica GPU de consumo; la huella de 124,82 GiB exige agregacion de memoria entre varios dispositivos.
- Opciones de despliegue: exclusivamente el runtime kusuriya-labs/shelf (a partir del commit `255e8dfc`), con soporte Hy4 disponible en la pull request #39, sin fusionar a fecha de 25 de noviembre de 2026. Transformers no puede cargar estos pesos por si solo.
- Latencia y throughput: 641,54 tok/s en prefill con pp2048 y 25,06 tok/s en decode con el drafter DFly2 de 4 bpw. El rendimiento depende de la carga y de la configuracion de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| kusuriya-labs/Hy4-flash-EXL3-INT8-3.5bpw | 98.691.493.157 | EXL3 mixta 3/4 bits | no disponible | Tencent Hy License 1.0 | Checkpoint de comparacion, no aceptado |
| kusuriya-labs/Hy4-flash-EXL3-INT8-4bpw | no disponible | EXL3 4 bits | no disponible | Tencent Hy License 1.0 | Version adoptada, 50,65 tok/s en decode |
| tencent/Hy4-flash | no disponible | BF16 original (presumiblemente) | no disponible | Tencent Hy License 1.0 | Modelo base sin cuantizar |

No se dispone de datos de benchmarks de calidad para ninguno de los tres, por lo que la comparativa se limita a parametros, esquema de cuantizacion, licencia y estado de publicacion.

## Limitaciones y advertencias

- Checkpoint no aceptado: el autor lo describe como una version de comparacion que no cumplio los criterios de velocidad (25,06 frente a 40 tok/s) ni de fidelidad de logits.
- Sin benchmarks de calidad: no se ha medido perplejidad ni ningun benchmark estandar, por lo que se desconoce la degradacion real frente al modelo base.
- Carga no estandar: requiere el runtime shelf con la pull request #39, sin fusionar; Transformers no puede cargarlo de forma nativa.
- Drafter desalineado: no existe un drafter DFly2 cuantizado especificamente a 3,5 bpw, lo que penaliza la decodificacion especulativa.
- Sin vision ni DFly: el checkpoint excluye estas partes del modelo base.
- Licencia restrictiva: Tencent Hy License 1.0 no equivale a Apache 2.0. La seccion 10 exige licencia escrita adicional para negocios MaaS con ingresos anuales superiores a 50 millones de dolares o mas de 100 millones de usuarios activos mensuales, con excepcion para uso interno segun la seccion 10.3. La redistribucion exige incluir la licencia, indicar los cambios y mantener los avisos correspondientes.
- Idiomas soportados no documentados en esta derivacion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del modelo base, sin cuantificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8-3.5bpw
- Variante aceptada de 4 bpw: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8-4bpw
- Drafter DFly2 de 4 bpw: https://huggingface.co/kusuriya-labs/Hy4-flash-DFly-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia Tencent Hy: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Pull request de soporte Hy4: https://github.com/kusuriya-labs/shelf/pull/39
