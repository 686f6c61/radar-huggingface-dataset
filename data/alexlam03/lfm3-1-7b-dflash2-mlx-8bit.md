# alexLam03/LFM3-1.7B-DFlash2-MLX-8bit

## Resumen

LFM3-1.7B-DFlash2-MLX-8bit es una conversion no oficial a MLX en cuantizacion de 8 bits del modelo borrador (draft model) LiquidAI/LFM3-1.7B-DFlash2, publicado por el usuario alexLam03. No es un modelo autonomo: es un drafter de 360 MB pensado para acelerar por decodificacion especulativa al modelo objetivo LFM3-1.7B en equipos Apple Silicon. En cada pasada propone un bloque de 15 tokens y el modelo objetivo verifica el bloque completo; los tokens incorrectos se descartan, de modo que el borrador afecta a la velocidad y no al texto generado.

La relevancia practica esta en el rendimiento medido en un Apple M4 Pro de 24 GB: hasta 277 tokens por segundo con razonamiento matematico activado, frente a 122 tokens por segundo del modelo objetivo sin borrador (x2.3). La cuantizacion a 8 bits reduce el tamano de 678 MB (BF16) a 360 MB con una tasa de aceptacion practicamente identica (6.42 frente a 6.40 tokens aceptados por pasada en GSM8K con thinking activado, +0.3%).

El repositorio incluye un script `generate.py` autocontenido porque ningun runtime MLX conocido soporta todavia LFM3 con este drafter de forma nativa. El modelo base es de Liquid AI y la licencia es la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (draft model DFlash2) sobre base LFM3; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el autor indica un peso de 360 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (grupo de 64) en capas lineales y en los dos codebooks del selector; normas y kernels base de convolucion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (limitada para empresas con ingresos anuales de 10 millones de dolares o mas) |
| Formato de pesos | safetensors (layout MLX / mlx-vlm) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de decodificacion especulativa: genera un bloque de 15 tokens en una sola pasada y el modelo objetivo LFM3-1.7B verifica el bloque completo, descartando las predicciones erroneas. La verificacion se realiza con rollback de cache real en decodificacion greedy. Liquid AI verifica un arbol de tokens en lugar de una cadena unica, segun indica el autor, por lo que sus cifras publicadas no son directamente comparables con las de esta conversion.

La conversion parte de LiquidAI/LFM3-1.7B-DFlash2 (revision `2e5428869729d8afd7824b06d88c531d06593a92`). Los cambios aplicados son: cuantizacion a 8 bits con `mx.quantize` (redondeo afin estandar de MLX, sin calibracion) de las capas lineales y de los dos codebooks del selector, con tamano de grupo 64; mantenimiento en BF16 de las normas y de los kernels base de convolucion; renombrado de tensores al layout de mlx-vlm; reescritura de `config.json` con los parametros de cuantizacion; y adicion del script `generate.py`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decodificacion especulativa como modelo borrador: propone bloques de 15 tokens que el modelo objetivo verifica en una sola pasada.
- No es un modelo autonomo: no genera texto por si mismo sin un modelo objetivo LFM3-1.7B.
- Compatibilidad con el layout `DFlash2DraftModel` de mlx-vlm: `load_drafter` en la version 0.8.6 carga los ficheros y produce los mismos borradores, aunque esa version no puede usar LFM3 como objetivo.
- Soporte de modo thinking del modelo objetivo mediante el script incluido (opcion `--no-thinking` para desactivarlo).
- Ajuste del numero de tokens borrador por pasada (`--draft-tokens`).
- Ejecucion en Apple Silicon mediante MLX.
- Capacidades de generacion de texto, razonamiento, matematicas, codigo, tool calling o multilingues: no disponibles para este componente, dependen del modelo objetivo LFM3-1.7B.

## Casos de uso

- Aceleracion de inferencia local en Mac: usar el drafter junto a LFM3-1.7B-MLX-8bit para elevar el throughput de 122 a 277 tokens por segundo en tareas de razonamiento matematico (M4 Pro, 24 GB), manteniendo respuestas equivalentes a la decodificacion greedy.
- Servicio de razonamiento matematico en local: en prompts de tipo GSM8K con thinking activado se obtiene la mayor ganancia (x2.3), por lo que es adecuado para asistentes de resolucion de problemas aritmeticos ejecutados en portatiles Apple.
- Generacion de codigo asistida en el portatil del desarrollador: con `--draft-tokens 5` el rendimiento en instrucciones cotidianas sube a 144-146 tokens por segundo (x1.2), util para autocompletado interactivo con baja latencia percibida.
- Evaluacion comparativa de estrategias de decodificacion especulativa: el script `generate.py --compare` imprime la velocidad con y sin drafter sobre el mismo prompt, lo que permite medir el beneficio real antes de desplegar.
- Integracion en pipelines de investigacion sobre MLX: los ficheros siguen el layout de mlx-vlm, de modo que se pueden cargar con `load_drafter` (v0.8.6) para experimentar con verificacion de bloques frente a verificacion de arbol.
- Prototipado en entornos con memoria limitada: el borrador ocupa 360 MB en 8 bits (frente a 678 MB en BF16), lo que deja mas memoria unificada disponible para el modelo objetivo y la cache KV en equipos de 16-24 GB.
- Despliegue experimental en oMLX: existe un pull request abierto (jundot/omlx#6872) para dar soporte, aunque el autor no lo ha probado; puede servir como banco de pruebas para integraciones futuras.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Pro de 24 GB con LFM3-1.7B-MLX-8bit como objetivo (tokens por segundo; entre parentesis, ganancia frente al objetivo sin borrador). Decodificacion greedy, 15 tokens borrador por pasada, prompts de GSM8K e IFEval, 6 por columna, hasta 256 tokens nuevos, sin contar el procesamiento del prompt.

| Build | Tamano | Matematicas, thinking on | Matematicas, thinking off | Instrucciones cotidianas |
|---|---:|---:|---:|---:|
| Sin borrador | | 122 | 121 | 121 |
| BF16 original | 678 MB | 254 (x2.1) | 187 (x1.5) | 119 (x1.0) |
| 8-bit | 360 MB | 277 (x2.3) | 212 (x1.8) | 134 (x1.1) |
| 6-bit | 275 MB | 291 (x2.4) | 209 (x1.7) | 134 (x1.1) |
| 5-bit | 233 MB | 275 (x2.3) | 204 (x1.7) | 130 (x1.1) |
| 4-bit | 191 MB | 267 (x2.2) | 206 (x1.7) | 128 (x1.1) |

Con `--draft-tokens 5`, la columna de instrucciones cotidianas sube a 144-146 tok/s (x1.2) en los cuatro builds, mientras que matematicas baja a 243-249 y 201-207 tok/s.

Tasa de aceptacion (tokens aceptados + 1 por pasada del objetivo; entre parentesis, cambio frente a BF16). 24 prompts por columna, hasta 256 tokens nuevos, greedy, los 15 tokens borrador verificados contra las respuestas del objetivo:

| Build | Tamano | GSM8K, thinking on | GSM8K, thinking off | IFEval, thinking off |
|---|---:|---:|---:|---:|
| BF16 original | 678 MB | 6.40 | 4.92 | 2.68 |
| 8-bit | 360 MB | 6.42 (+0.3%) | 4.94 (+0.5%) | 2.69 (+0.3%) |
| 6-bit | 275 MB | 6.39 (-0.2%) | 4.95 (+0.7%) | 2.69 (+0.3%) |
| 5-bit | 233 MB | 6.26 (-2.2%) | 4.92 (+0.0%) | 2.67 (-0.6%) |
| 4-bit | 191 MB | 6.13 (-4.3%) | 4.69 (-4.7%) | 2.63 (-1.9%) |

Notas del autor: las diferencias de unos pocos por ciento entre builds estan dentro del ruido; el texto coincide con decodificacion greedy plana salvo cuando dos tokens siguientes estaban empatados o casi empatados; las diferencias de 1-3% en aceptacion deben tratarse como aproximadas porque Liquid AI verifica un arbol de tokens en lugar de una cadena.

## Requisitos de hardware

- VRAM/memoria unificada del borrador: 360 MB en 8 bits (678 MB en BF16; 275 MB en 6 bits; 233 MB en 5 bits; 191 MB en 4 bits). A esto se suma la memoria del modelo objetivo LFM3-1.7B-MLX-8bit y la cache KV.
- Hardware medido: Apple M4 Pro con 24 GB de memoria unificada.
- Recomendacion del autor: en chips M4 o anteriores, empezar por DSpark (6-bit), que fue mas rapido en todas las columnas de su prueba en M4 Pro. Liquid AI recomienda DFlash2 para chips mas nuevos; no hay mediciones en M5.
- No hay datos de requisitos en GPU NVIDIA ni en consumer GPU x86: el formato es MLX y la libreria es exclusiva de Apple Silicon.
- Opciones de despliegue: script `generate.py` incluido en el repositorio (requiere `mlx-lm` desde git, ya que LFM3 no esta en una release; comprobado con 0.32.2); carga mediante `load_drafter` de mlx-vlm 0.8.6 (sin soporte de LFM3 como objetivo en esa version); soporte en oMLX mediante pull request abierto no probado.
- Latencia y throughput: 277 tok/s en matematicas con thinking on (x2.3), 212 tok/s con thinking off (x1.8) y 134 tok/s en instrucciones cotidianas (x1.1) en M4 Pro de 24 GB; con `--draft-tokens 5`, 144-146 tok/s en instrucciones cotidianas.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (M4 Pro 24 GB) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LFM3-1.7B-DFlash2-MLX-8bit (este) | 360 MB | no disponible | 277 tok/s en matematicas thinking on (x2.3) | LFM Open License v1.0 | Hugging Face, MLX |
| LFM3-1.7B-DFlash2-MLX-6bit | 275 MB | no disponible | 291 tok/s en matematicas thinking on (x2.4); aceptacion 6.39 en GSM8K thinking on | LFM Open License v1.0 | Hugging Face, MLX |
| LFM3-1.7B-DFlash2-MLX-4bit | 191 MB | no disponible | 267 tok/s en matematicas thinking on (x2.2); aceptacion 6.13 (-4.3%) | LFM Open License v1.0 | Hugging Face, MLX |
| LFM3-1.7B-DSpark-MLX-6bit | 275 MB (segun enlace del autor) | no disponible | Mas rapido que DFlash2 en todas las columnas en M4 Pro; cifras no publicadas en la informacion disponible | LFM Open License v1.0 | Hugging Face, MLX |
| LFM3-1.7B-DFlash2 (original BF16) | 678 MB | no disponible | 254 tok/s en matematicas thinking on (x2.1) | LFM Open License v1.0 | Hugging Face, MLX |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere LFM3-1.7B como modelo objetivo; no genera texto por si solo.
- Conversion no oficial: no esta respaldada ni avalada por Liquid AI.
- Ningun runtime MLX conocido soporta LFM3 con este drafter de forma nativa; es necesario el script `generate.py` incluido o versiones de desarrollo de `mlx-lm` (LFM3 no estaba en la release 0.32.2).
- mlx-vlm 0.8.6 puede cargar el drafter con `load_drafter`, pero no puede usar LFM3 como objetivo.
- El soporte en oMLX depende de un pull request abierto que el autor no ha probado.
- En chips M4 o anteriores el autor recomienda DSpark en lugar de DFlash2; no hay mediciones en M5.
- La ganancia es muy dependiente del tipo de tarea: x2.3 en razonamiento matematico con thinking, pero solo x1.1 en instrucciones cotidianas con 15 tokens borrador; con `--draft-tokens 5` la ganancia en instrucciones sube a x1.2 pero matematicas cae.
- Las diferencias de aceptacion de 1-3% deben considerarse aproximadas; Liquid AI verifica arboles de tokens, no cadenas, por lo que sus cifras no son comparables directamente.
- El texto generado puede diferir de la decodificacion greedy plana cuando dos tokens siguientes estan empatados o casi empatados, debido a como la aritmetica BF16 resuelve un token frente a un bloque.
- Diferencias de unos pocos por ciento entre builds de cuantizacion estan dentro del ruido de medida.
- Licencia LFM Open License v1.0: limita el uso comercial a empresas con ingresos anuales de 10 millones de dolares o mas; revisar el fichero LICENSE antes de uso en produccion.
- Idiomas soportados, sesgos y riesgo de alucinacion: no disponibles para este componente; dependen del modelo objetivo LFM3-1.7B.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo objetivo LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Objetivo cuantizado MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Variante 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- Variante 5-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- Variante 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- Alternativa DSpark 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Pull request de soporte en oMLX: https://github.com/jundot/omlx/pull/6872
- Licencia: LICENSE en el repositorio de Hugging Face
