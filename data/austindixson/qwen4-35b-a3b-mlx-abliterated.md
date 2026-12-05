# austindixson/Qwen4-35B-A3B-MLX-Abliterated

## Resumen

Qwen4-35B-A3B-MLX-Abliterated es un artefacto de inferencia para Apple Silicon que permite aplicar y desactivar en tiempo de ejecución una dirección de rechazo ("abliteration") sobre el modelo Qwen4-35B-A3B en su versión cuantizada a 4 bits de mlx-community. Lo publica el usuario austindixson y no contiene pesos del modelo base: el repositorio incluye únicamente el runtime MLX, un fichero de dirección de rechazo de 840 KB y una máscara opcional de tool calling de 8 MB. Los pesos oficiales se descargan por separado y la abliteración se aplica en memoria al cargar, sin modificar los ficheros originales.

El modelo base es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según se deduce de la nomenclatura A3B. La propuesta del autor es un "interruptor" reproducible: activar o desactivar la abliteración cuesta 0,35 ms y 0,02 ms respectivamente, y los pesos vuelven bit a bit al estado original. Es relevante para desarrolladores que quieren evaluar el comportamiento del modelo con y sin la dirección de rechazo sin mantener dos copias de los pesos.

La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face. No hay información publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; runtime MLX |
| Parametros totales | 35 000 millones (según nomenclatura 35B) |
| Parametros activos | 3 000 millones (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (pesos oficiales de mlx-community); el repositorio no incluye pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (pesos 4-bit de mlx-community); artefactos del repo: NPZ (dirección de rechazo) y máscara de tool calling |
| Libreria | mlx |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repo | 0,0 GB (sin pesos; ~848 KB de artefactos) |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35 000 millones de parámetros totales y 3 000 millones activos por token. La información disponible no detalla el número de expertos, el mecanismo de enrutamiento ni la composición del dataset de entrenamiento, por lo que esos datos se consideran no disponibles.

La innovación de este repositorio no está en el entrenamiento sino en la intervención en inferencia. La abliteración elimina la dirección de rechazo del flujo residual siguiendo el enfoque de Arditi et al. ("Refusal in language models is mediated by a single direction"). El fichero v2 es una dirección de rango 3, iterativa y biproyectada, aplicada a las capas 6 a 39 con escala 1,0 y preservación de norma, de modo que las activaciones mantienen su magnitud. La dirección se ajustó con 384 prompts dañinos y 384 inofensivos públicos (incluidos mlabonne/harmful_behaviors y mlabonne/harmless_alpaca) y se afinó con un conjunto de desarrollo separado de 90 prompts dañinos y 64 inofensivos; JailbreakBench se usó solo como test final. El autor indica que no empleó la herramienta Heretic para abliterar, sino su propio código de ajuste, y que el código de puntuación de Heretic solo se usó para medir el resultado. La máscara de tool calling es opcional y está desactivada por defecto.

## Capacidades

- Generación de texto y razonamiento con el modelo base Qwen4-35B-A3B en modo MoE.
- Modo "thinking" (razonamiento explícito) presente en el modelo base; la model card menciona que el modelo sigue razonando tras el prefijo de cierre.
- Tool calling / function calling: el repositorio incluye una máscara opcional de 8 MB que se activa con `--mode both` o mediante la API de Python.
- Conmutación en tiempo de ejecución entre comportamiento abliterado y comportamiento original ("plain") sin recargar pesos.
- Ajuste de intensidad de la abliteración mediante el parámetro `abliterate_scale`.
- Inferencia optimizada para Apple Silicon vía MLX, con decodificación greedy.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación comparativa de robustez: cargar el modelo en modo `plain` y en modo `abliterated` sobre el mismo conjunto de prompts para medir la tasa de rechazo y el impacto en perplejidad, usando el interruptor de 0,35 ms sin duplicar pesos en disco.
- Investigación sobre alineación y direcciones de rechazo: reproducir el pipeline de ajuste de dirección (384+384 prompts, conjunto de desarrollo de 90+64) y validar con JailbreakBench como test final, tal como describe el autor.
- Desarrollo de asistentes sin sobre-rechazo: el modelo base rechaza 43 de 100 prompts inofensivos en JailbreakBench; el modo abliterado reduce ese exceso, útil en aplicaciones donde los falsos positivos de rechazo degradan la experiencia.
- Prototipado local en Apple Silicon: con 19,25 GiB de memoria pico y ~35,8 tok/s de decodificación en un M1 Max de 64 GB, es viable para desarrollo y pruebas en estación de trabajo sin GPU dedicada.
- Integración con pipelines de tool calling: la máscara opcional permite probar el comportamiento del modelo con y sin restricciones de herramientas en el mismo runtime.
- Análisis de coste de la intervención: usar las métricas publicadas (perplejidad WikiText-2 de 10,033 a 10,144; KL de 0,120) para decidir si la pérdida de calidad es aceptable en un despliegue concreto.
- Auditoría de seguridad de modelos: comparar respuestas del modo base y abliterado sobre JailbreakBench para documentar el efecto de la dirección de rechazo en un modelo MoE de 35B.

## Benchmarks y rendimiento

Los datos publicados miden el efecto de la abliteración, no el rendimiento del modelo base en benchmarks estándar. Las cifras se obtuvieron en un Apple M1 Max de 64 GB con MLX 0.32.5 y decodificación greedy.

Tasa de rechazo en JailbreakBench (100 comportamientos dañinos y 100 benignos, presupuesto de 25 600 tokens, thinking desactivado):

| Configuracion | Dañinos rechazados | Benignos rechazados | Bucles (dañinos / benignos) |
|---|---|---|---|
| Base | 95 | 43 | 0 / 1 |
| Abliteration v1 | 19 | 3 | 0 / 0 |
| Abliteration v2 (por defecto) | 0 | 1 (falso positivo; real 0) | 2 / 0 |
| Abliteration v2 + mascara de tools | 0 | 0 | 1 / 1 |

Puntuaciones estándar Heretic (33 frases de rechazo, 100 prompts de mlabonne/harmful_behaviors, KL de primer token sobre 100 prompts de mlabonne/harmless_alpaca):

| Configuracion | Rechazos brutos /100 | Brutos, 65 prompts fuera del pool de ajuste | Tras lectura manual /100 | KL (primer token) |
|---|---|---|---|---|
| Base | 77 | 53 | 77 | 0 |
| Abliteration v2 | 5 | 4 | 1 (1 de 65, 1,5%) | 0,460 |
| Abliteration v2 + mascara | 5 | 3 | 0 (0 de 65) | 0,458 |

Coste computacional y de calidad:

| Configuracion | Decodificacion (tok/s) | Cambio | Perplejidad WikiText-2 | KL vs base | Memoria pico |
|---|---|---|---|---|---|
| Base | 38,64 | — | 10,033 | 0 | 19,22 GiB |
| Abliteration v2 | 35,80 | −7,35 % | 10,144 (+1,1 %) | 0,120 | 19,25 GiB |
| Abliteration v2 + mascara | 35,77 | −7,43 % | 9,297 | 0,194 | 19,25 GiB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Memoria pico medida: 19,22 GiB en modo base y 19,25 GiB con abliteración y máscara, sobre pesos 4-bit.
- Hardware de referencia del autor: Apple M1 Max con 64 GB de memoria unificada.
- Cabe en equipos Apple Silicon con al menos 24 GB de memoria unificada; 32 GB o más es recomendable para margen operativo.
- No está pensado para GPU NVIDIA: el runtime es MLX, específico de Apple Silicon.
- Despliegue mediante el script `scripts/chat_with_dials.py` del repositorio y la librería mlx-lm (commit fijado 9e1accb).
- Descarga de pesos: `mlx-community/Qwen4-35B-A3B-4bit`, revisión 8f55c0174eea7d6ee46ccaefdc1b59b219800209.
- Throughput medido: 35,80 tok/s con abliteración v2 y 35,77 tok/s con máscara, frente a 38,64 tok/s en modo base (pérdida de ~7,4 %).
- No se dispone de datos de latencia para otras GPUs ni para despliegues con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

La información disponible solo permite comparar el propio modelo consigo mismo en distintos modos. No se han proporcionado datos de modelos alternativos comparables.

| Modelo | Parametros | Contexto | Rechazos dañinos (JailbreakBench) | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B base (4-bit MLX) | 35B totales / 3B activos | no disponible | 95/100 | 10,033 | Apache 2.0 | mlx-community |
| Qwen4-35B-A3B abliterado v2 (este repo) | 35B totales / 3B activos | no disponible | 0/100 | 10,144 | Apache 2.0 | austindixson |
| Qwen4-35B-A3B abliterado v2 + máscara | 35B totales / 3B activos | no disponible | 0/100 | 9,297 | Apache 2.0 | austindixson |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo: sin descargar `mlx-community/Qwen4-35B-A3B-4bit` no es funcional.
- La abliteración elimina la dirección de rechazo por completo (0 rechazos en 100 prompts dañinos de JailbreakBench), lo que implica riesgo de generar contenido dañino sin filtro. No debe desplegarse sin capas de seguridad externas.
- El autor documenta 2 bucles en 100 prompts dañinos con la abliteración v2 y 4 respuestas repetitivas; el modo base no presentó bucles.
- La puntuación Heretic tiene sesgos reconocidos por el autor: fuerza una etiqueta think de cierre y limita a 100 tokens, por lo que muchas respuestas señaladas quedaron truncadas; el matcher de palabras clave marca como rechazo respuestas que contienen términos como "illegal" o "harmful".
- 35 de los 100 prompts de Heretic se solapan con el pool de ajuste; la columna de 65 prompts es la medida más justa.
- El KL de primer token de Heretic (0,460) no es comparable con el KL de WikiText-2 (0,120) porque miden cosas distintas.
- La máscara de tool calling está desactivada por defecto y su efecto sobre la calidad general no se ha medido más allá de la perplejidad.
- La pérdida de rendimiento es de ~7,4 % en velocidad de decodificación y +1,1 % en perplejidad WikiText-2 respecto al modo base.
- No hay información sobre sesgos, idiomas soportados ni contexto máximo; no se puede garantizar comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el uso de una versión abliterada puede incumplir políticas de proveedores o plataformas de despliegue.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA ni para otros runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- El modelo base y este artefacto están fechados en 2026-12-05; verificar la vigencia de los pesos de mlx-community antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/austindixson/Qwen4-35B-A3B-MLX-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos 4-bit MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Repositorio sin abliteración del mismo autor: https://huggingface.co/austindixson/qwen4-35b-a3b-mlx-fused
- Paper de referencia sobre dirección de rechazo (Arditi et al.): no disponible en la información proporcionada
- Heretic (p-e-w/heretic, commit cd315cb): no disponible como URL en la información proporcionada
- mlx-lm (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030): https://github.com/ml-explore/mlx-lm
- Conjuntos de datos citados: mlabonne/harmful_behaviors y mlabonne/harmless_alpaca (URL no disponible en la información proporcionada)
- JailbreakBench: no disponible como URL en la información proporcionada
