# erythropygia/Qwen4-35B-A3B-DFlash2-llamacpp

## Resumen

Qwen4-35B-A3B-DFlash2-llamacpp es un modelo borrador (draft model) para decodificacion especulativa de tipo DFlash2, publicado por el usuario erythropygia y destinado a acelerar la inferencia de Qwen/Qwen4-35B-A3B dentro de llama.cpp. No es un modelo generativo autonomo: se ejecuta junto al modelo objetivo y propone tokens que este valida, reduciendo el numero de pasos de decodificacion y aumentando los tokens por segundo.

El modelo parte de RadixArk/Qwen4-35B-A3B-Dflash2 y se ha reentrenado para adaptarse a las senales que llama.cpp produce en tiempo de ejecucion cuando el objetivo esta cuantizado, algo que el borrador original no contemplaba porque se entreno con estados ocultos de SGLang en precision completa. Incluye entrenamiento especifico para turco, ingles y codigo, con y sin modo de razonamiento (etiquetas think), y se distribuye en formato GGUF bajo licencia Apache 2.0.

Su relevancia practica es acotada pero clara: en un objetivo Qwen4-35B-A3B cuantizado a Q4_K_M sobre una RTX 3090, el autor reporta mejoras de hasta el 76 % en tokens/s frente a la inferencia sin borrador, y correcciones sobre el borrador original, que degradaba el rendimiento en turco con el razonamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model DFlash2 para decodificacion especulativa sobre Qwen4-35B-A3B (transformer; lee estados ocultos de varias capas del objetivo) |
| Parametros totales | 395.158.784 segun metadatos del Hub (el nombre del repo indica 35B-A3B, correspondiente al modelo objetivo, no al borrador) |
| Parametros activos | no disponible (el objetivo Qwen4-35B-A3B es MoE; el borrador no declara su configuracion) |
| Longitud de contexto | no disponible en el borrador; el ejemplo de uso configura el servidor con `-c 40000` y se evalua hasta 30k tokens de contexto |
| Tipos de cuantizacion | BF16 (archivo `Qwen4-35B-A3B-DFlash2-llamacpp-BF16.gguf`); no se listan otras variantes |
| Idiomas soportados | tr, en (turco e ingles), con soporte adicional para codigo (Python, Rust) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); el repo incluye tambien safetensors segun tags |

## Arquitectura y entrenamiento

DFlash2 es una familia de modelos borrador que no predicen solo a partir del texto: leen tambien los estados ocultos del modelo objetivo en varias capas. El borrador original se entreno con estados ocultos generados por SGLang sobre el modelo en precision completa, mientras que en llama.cpp el objetivo suele estar cuantizado y las entradas se calculan de otra forma (para Qwen4, la media de los 4 flujos de hyper-connection). Este desajuste degradaba la aceptacion de tokens en tiempo de ejecucion.

El reentrenamiento se hizo con SpecForge, partiendo del borrador original (warm start), con tres fuentes de datos: caracteristicas capturadas directamente de llama.cpp con el objetivo Q4_K_M tal como se alimentan al borrador; auto-destilacion con 10.300 prompts (mayoritariamente turcos, mas ingles y codigo) respondidos por el propio objetivo a temperatura 0, con razonamiento activado y desactivado; y destilacion KL sobre conversaciones en turco de Quardo/Turkish-Chat_GPT-4O, con la perdida calculada como KL frente a la distribucion del objetivo y no como entropia cruzada sobre el texto del dataset.

El entrenamiento consta de dos rondas. La v1 encadeno un piloto de 1M tokens de auto-destilacion, 1M tokens de Quardo con KL, 2 epocas sobre 3,6M tokens de auto-destilacion y 1 epoca sobre 8,0M tokens de Quardo intercalados. La v2, publicada, anade 1 epoca sobre 2,0M tokens de auto-destilacion con razonamiento activado, 5,0M tokens nuevos de Quardo y 1,8M tokens de replay sin razonamiento, con tasas de aprendizaje de 1e-4 a 4-6e-5, tamano de bloque 8, 512 anclas, ponderacion posicional exponencial (gamma = 7) y secuencias de hasta 4.096 tokens. La longitud de aceptacion simulada en conjunto de evaluacion paso de 1,39 con el borrador original a 2,31 tras la v1, y a 2,205 en la evaluacion mixta final de la v2.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa en llama.cpp (`--spec-type draft-dflash2`).
- Aceleracion de generacion en turco, ingles y codigo (Python, Rust).
- Funcionamiento con modo de razonamiento activado y desactivado (etiquetas think).
- Aceptacion de tokens superior al borrador original en contextos largos (hasta 30k tokens evaluados).
- Aceptacion de tokens redactados del 35 % en texto turco con razonamiento desactivado y del 34 % con razonamiento activado, frente al 12 % y 21 % del borrador original.
- No es un modelo conversacional autonomo: no genera respuestas finales por si mismo ni soporta tool calling propio; su funcion es asistir al modelo objetivo.

## Casos de uso

- Servicio de chat en turco con llama.cpp: el borrador eleva la aceptacion de tokens en turco del 12 % al 35 % con el razonamiento desactivado, lo que se traduce en un 17 % mas de tokens/s en texto turco y un 12 % mas en conversaciones de 30k tokens frente a la inferencia sin borrador.
- Asistente de codigo en produccion sobre GPU de consumo: con `--spec-draft-n-max 6` (razonamiento desactivado) o 5 (activado), el rendimiento en Python y Rust sube un 76 % y un 42 % respectivamente frente a no usar borrador, lo que permite servir completado de codigo en una RTX 3090.
- Conversaciones largas con contexto de 30k tokens: el modelo mantiene ganancias del 12-33 % en conversaciones largas en turco e ingles, adecuado para agentes con historial extenso o analisis de documentos.
- Despliegue en servidor llama.cpp con objetivo cuantizado Q4_K_M: es el escenario para el que fue entrenado, ya que las caracteristicas se capturaron del propio llama.cpp con esa cuantizacion, evitando el desajuste de dominio del borrador original.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir aceptacion de tokens y throughput con y sin borrador en un mismo banco de pruebas.
- Inferencia bilingue turco-ingles con modo de razonamiento: util en aplicaciones de soporte o analisis que alternan ambos idiomas y requieren trazas de razonamiento, con ganancias del 19-28 % segun el caso.

## Benchmarks y rendimiento

Resultados reportados por el autor en RTX 3090 con llama.cpp, objetivo Qwen4-35B-A3B-Uncensored Q4_K_M, decodificacion greedy y `--spec-draft-n-max 4`. Tokens/s, media de 3 ejecuciones.

| Razonamiento desactivado | Sin borrador | Borrador original | Este modelo | Ganancia |
|---|---:|---:|---:|---:|
| Python | 106 | 138 | 187 | +76 % |
| Rust | 105 | 135 | 185 | +76 % |
| Texto en turco | 106 | 75 | 124 | +17 % |
| Texto en ingles | 105 | 101 | 126 | +20 % |
| Conversacion larga en turco (30k) | 99 | 73 | 111 | +12 % |
| Conversacion larga en ingles (30k) | 94 | 113 | 125 | +33 % |

| Razonamiento activado | Sin borrador | Borrador original | Este modelo | Ganancia |
|---|---:|---:|---:|---:|
| Python | 98 | 143 | 151 | +54 % |
| Rust | 98 | 124 | 139 | +42 % |
| Texto en turco | 98 | 100 | 125 | +28 % |
| Texto en ingles | 97 | 99 | 115 | +19 % |
| Conversacion larga en turco (30k) | 98 | 89 | 122 | +24 % |
| Conversacion larga en ingles (30k) | 91 | 93 | 114 | +24 % |

Barrido de `--spec-draft-n-max` (ganancia frente a sin borrador, razonamiento desactivado): n-max 4 es el mejor ajuste general (+76 % en codigo, +20 % en ingles, +17 % en turco, +30 % a 2k de contexto, +17 % a 16k y +13 % a 30k). Para codigo exclusivamente, n-max 6 llega a +92 % con razonamiento desactivado y n-max 5 a +65 % con razonamiento activado. El borrador usa tamano de bloque 8, por lo que llama.cpp limita n-max a 7.

## Requisitos de hardware

- El borrador pesa 3,2 GB en el repositorio y se ejecuta en BF16; debe residir en GPU junto al objetivo para evitar transferencias (`-ngld 99`).
- El ejemplo de uso del autor emplea una RTX 3090 con el objetivo Q4_K_M, `-ngl 99` y contexto de 40.000 tokens.
- Cabe en GPU de consumo con 24 GB de VRAM siempre que el objetivo cuantizado Q4_K_M comparta la misma tarjeta; no se han publicado medidas para tarjetas de menor capacidad.
- Despliegue mediante llama.cpp (`llama-server`), con las opciones `--spec-type draft-dflash2`, `-md`, `-ngld 99`, `-ctkd bf16` y `-ctvd bf16`.
- Throughput reportado en RTX 3090: entre 111 y 187 tokens/s segun tarea y modo de razonamiento, frente a 94-106 tokens/s sin borrador.
- No se han publicado datos de latencia ni de despliegue en vLLM, Ollama o TGI; la integracion documentada es exclusivamente con llama.cpp.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento relativo | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-llamaccpp (este) | Borrador DFlash2 para llama.cpp | 395 M (metadatos) | no disponible (evaluado hasta 30k) | 111-187 tokens/s en RTX 3090 con objetivo Q4_K_M | Apache 2.0 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador DFlash2 original | no disponible | no disponible | 73-143 tokens/s en las mismas pruebas; aceptacion en turco del 12-21 % | no disponible |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE | 35B totales, 3B activos (segun nombre) | no disponible | 94-106 tokens/s sin borrador en RTX 3090 | no disponible |

El borrador original tambien se distribuye bajo el nombre sagittarius-a segun la model card. No se dispone de comparativas con otros borradores de llama.cpp (por ejemplo, borradores EAGLE o MTP de otros modelos) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con llama.cpp y con el modelo objetivo Qwen4-35B-A3B; no es un modelo generativo independiente.
- El rendimiento depende fuertemente de la cuantizacion del objetivo: el entrenamiento se hizo con Q4_K_M y no hay datos para otras cuantizaciones.
- Las ganancias en turco y en contextos largos son modestas (12-17 % con razonamiento desactivado) y con n-max alto pueden volverse negativas (por ejemplo, -7 % a 30k con n-max 7).
- Las cifras de rendimiento proceden de un unico hardware (RTX 3090) y de un conjunto de pruebas pequeno; no hay verificacion independiente.
- El modelo se entreno con datos auto-destilados del objetivo sin censura y con un dataset de conversaciones en turco generadas por GPT-4O; no se documentan evaluaciones de sesgo ni de seguridad.
- El idioma distinto del turco e ingles y del codigo no esta cubierto por el entrenamiento.
- La model card no detalla la configuracion arquitectonica del borrador ni su longitud de contexto nativa.
- La fecha de creacion del repositorio (diciembre de 2026) y el nombre Qwen4 no permiten confirmar la disponibilidad publica del modelo objetivo desde esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/erythropygia/Qwen4-35B-A3B-DFlash2-llamacpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Dataset de auto-destilacion: https://huggingface.co/datasets/erythropygia/Qwen4-35B-A3B-Uncensored-Turkish-SelfDistill
- Dataset de conversaciones en turco: https://huggingface.co/datasets/Quardo/Turkish-Chat_GPT-4O
- Herramienta de entrenamiento SpecForge: https://github.com/sgl-project/SpecForge
