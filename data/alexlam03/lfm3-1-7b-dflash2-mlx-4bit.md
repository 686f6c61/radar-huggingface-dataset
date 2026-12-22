# alexLam03/LFM3-1.7B-DFlash2-MLX-4bit

## Resumen

LFM3-1.7B-DFlash2-MLX-4bit es una conversion no oficial a 4 bits (formato MLX) del modelo borrador (draft model) LFM3-1.7B-DFlash2 de Liquid AI, publicada por el usuario alexLam03. No es un modelo autonomo: es un borrador de decodificacion especulativa disenado para acelerar la inferencia de LFM3-1.7B en Apple Silicon. En cada pasada propone un bloque de 15 tokens que el modelo objetivo verifica de una sola vez; las propuestas erroneas se descartan, de modo que el borrador afecta a la velocidad y no al texto generado.

Con 191 MB de pesos, esta es la variante mas pequena de la familia DFlash2 en MLX (frente a 233 MB en 5 bits, 275 MB en 6 bits y 360 MB en 8 bits), pensada para dispositivos con memoria muy ajustada como telefonos. Segun las mediciones del autor en un M4 Pro de 24 GB con LFM3-1.7B-MLX-8bit como objetivo, alcanza hasta 267 tok/s en tareas de matematicas con modo thinking activado (x2,2 frente a los 122 tok/s sin borrador), aunque la ganancia en instrucciones cotidianas es marginal (128 tok/s, x1,1).

Su relevancia es practica: permite acelerar decodificacion especulativa en Mac y iPhone dentro del ecosistema MLX, un nicho con soporte todavia incipiente, ya que ningun runtime MLX conocido integra LFM3 con este borrador de serie y el repositorio incluye un script `generate.py` para ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa (draft model) para LFM3-1.7B; basado en la arquitectura DFlash2 de Liquid AI |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; tamano del repo: 0,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el borrador propone bloques de 15 tokens por pasada) |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX affine); normas y kernels base de convolucion en BF16 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (etiqueta `other`, licencia `lfm1.0`) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador para decodificacion especulativa: en lugar de generar token a token, propone un bloque de 15 tokens en una sola pasada que el modelo objetivo LFM3-1.7B verifica simultaneamente. El autor indica que Liquid AI verifica un arbol de tokens en lugar de una cadena unica, por lo que sus cifras publicadas no son directamente comparables con las de esta conversion. No se dispone de informacion sobre el entrenamiento del modelo base (datos, numero de tokens, uso de RLHF o DPO).

La conversion parte de `LiquidAI/LFM3-1.7B-DFlash2` (revision `2e5428869729d8afd7824b06d88c531d06593a92`) y aplica cuantizacion a 4 bits con group size 64 sobre las capas lineales y los dos codebooks selectores, manteniendo normas y kernels base de convolucion en BF16. Las escalas y sesgos se reajustan por minimos cuadrados, ponderados por el error cuadratico medio de activacion de cada canal de entrada. Los tensores se renombran al layout de mlx-vlm (`DFlash2DraftModel`) y se anaden los parametros de cuantizacion en `config.json`. El formato de almacenamiento es MLX affine estandar, sin necesidad de cargador especial.

## Capacidades

- No genera texto de forma autonoma: es un borrador que acelera la decodificacion especulativa de LFM3-1.7B.
- Propone bloques de 15 tokens por pasada, verificados por el modelo objetivo con rollback de cache.
- Compatible con el layout `DFlash2DraftModel` de mlx-vlm (version 0.8.6, funcion `load_drafter`), que produce los mismos borradores.
- El script incluido `generate.py` soporta modo comparativa (con y sin borrador), configuracion de `--target`, `--draft-tokens`, `--no-thinking` y `--max-tokens`.
- Ganancias mayores en texto predecible (razonamiento matematico) que en instrucciones cotidianas.
- No se dispone de informacion sobre capacidades multilingues, tool calling ni agentes, al no ser un modelo autonomo.

## Casos de uso

- Aceleracion de inferencia en Mac con Apple Silicon: usar este borrador junto a LFM3-1.7B-MLX-8bit para multiplicar por hasta 2,2 la velocidad en tareas de razonamiento matematico (267 frente a 122 tok/s en M4 Pro), manteniendo las mismas respuestas.
- Despliegue en dispositivos con memoria ajustada: con solo 191 MB de pesos, es adecuado para telefonos y equipos donde el borrador de 8 bits (360 MB) no cabe, a cambio de una perdida de aceptacion de en torno al 4 % frente a BF16.
- Razonamiento matematico interactivo: en prompts tipo GSM8K con modo thinking activado, el bloque de 15 tokens se acepta con una media de 6,13 tokens por pasada del objetivo, lo que reduce la latencia percibida en calculos paso a paso.
- Investigacion sobre decodificacion especulativa en MLX: el script `generate.py` con `--compare` permite medir velocidad y aceptacion con y sin borrador sobre prompts propios, util para evaluar configuraciones de `--draft-tokens`.
- Integracion en pipelines mlx-vlm: los archivos siguen el layout `DFlash2DraftModel`, por lo que `load_drafter` de mlx-vlm 0.8.6 los carga directamente (aunque esa version aun no admite LFM3 como objetivo).
- Evaluacion de compromisos memoria-velocidad: permite comparar esta variante de 4 bits con las de 5, 6 y 8 bits del mismo autor para elegir el punto de equilibrio en un despliegue concreto.
- Pruebas de integracion en runtimes emergentes: util para validar soporte de LFM3 con borradores DFlash2 en proyectos como oMLX (hay un pull request abierto, no probado por el autor).

## Benchmarks y rendimiento

Velocidad en Apple M4 Pro (24 GB) con LFM3-1.7B-MLX-8bit como objetivo, en tokens por segundo (entre parentesis, ganancia frente al objetivo solo). Decodificacion greedy, 15 tokens borrador por pasada, prompts de GSM8K e IFEval, 6 por columna, hasta 256 tokens nuevos:

| Build | Tamano | Matematicas, thinking on | Matematicas, thinking off | Instrucciones cotidianas |
| --- | ---: | ---: | ---: | ---: |
| Sin borrador | - | 122 | 121 | 121 |
| BF16 original | 678 MB | 254 (x2,1) | 187 (x1,5) | 119 (x1,0) |
| 8-bit | 360 MB | 277 (x2,3) | 212 (x1,8) | 134 (x1,1) |
| 6-bit | 275 MB | 291 (x2,4) | 209 (x1,7) | 134 (x1,1) |
| 5-bit | 233 MB | 275 (x2,3) | 204 (x1,7) | 130 (x1,1) |
| 4-bit | 191 MB | 267 (x2,2) | 206 (x1,7) | 128 (x1,1) |

Con `--draft-tokens 5`, la columna de instrucciones cotidianas sube a 144-146 tok/s (x1,2) en las cuatro variantes cuantizadas, mientras matematicas baja a 243-249 y 201-207 tok/s.

Aceptacion (tokens aceptados + 1 por pasada del objetivo; entre parentesis, cambio frente a BF16; 24 prompts por columna):

| Build | Tamano | GSM8K, thinking on | GSM8K, thinking off | IFEval, thinking off |
| --- | ---: | ---: | ---: | ---: |
| BF16 original | 678 MB | 6,40 | 4,92 | 2,68 |
| 8-bit | 360 MB | 6,42 (+0,3 %) | 4,94 (+0,5 %) | 2,69 (+0,3 %) |
| 6-bit | 275 MB | 6,39 (-0,2 %) | 4,95 (+0,7 %) | 2,69 (+0,3 %) |
| 5-bit | 233 MB | 6,26 (-2,2 %) | 4,92 (+0,0 %) | 2,67 (-0,6 %) |
| 4-bit | 191 MB | 6,13 (-4,3 %) | 4,69 (-4,7 %) | 2,63 (-1,9 %) |

La calibracion uso 36 de las 72 respuestas de la tabla; en las otras 36 el cambio frente a BF16 fue de -4,1 %, -4,7 % y -2,2 % en el mismo orden de columnas. No hay benchmarks de calidad del modelo objetivo en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria del borrador: 191 MB en 4 bits (frente a 233 MB en 5 bits, 275 MB en 6 bits, 360 MB en 8 bits y 678 MB en BF16).
- Hardware objetivo: Apple Silicon (MLX). Las mediciones del autor son en un M4 Pro de 24 GB; no se ha medido en M5.
- El autor recomienda DSpark (6 bits) en chips M4 o anteriores, donde fue mas rapido en todas las columnas de su prueba en M4 Pro; Liquid AI recomienda DFlash2 para chips mas nuevos.
- No aplica a GPU NVIDIA/AMD: es un formato MLX, no GGUF ni safetensors estandar de PyTorch.
- Despliegue: libreria MLX; `mlx-lm` desde el repositorio git (LFM3 no esta en release, comprobado con 0.32.2); `generate.py` incluido en el repo; mlx-vlm 0.8.6 (`load_drafter`); soporte en oMLX mediante pull request abierto no probado.
- El modelo objetivo LFM3-1.7B-MLX-8bit se descarga automaticamente en el primer uso del script.
- Latencia/throughput: hasta 267 tok/s en matematicas con thinking (M4 Pro) y 128 tok/s en instrucciones cotidianas (146 tok/s con `--draft-tokens 5`).

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Velocidad matematicas (thinking on) | Aceptacion GSM8K (thinking on) | Licencia |
| --- | ---: | --- | ---: | ---: | --- |
| LFM3-1.7B-DFlash2-MLX-4bit (este) | 191 MB | 4 bits | 267 tok/s (x2,2) | 6,13 (-4,3 %) | LFM Open License v1.0 |
| LFM3-1.7B-DFlash2-MLX-5bit | 233 MB | 5 bits | 275 tok/s (x2,3) | 6,26 (-2,2 %) | LFM Open License v1.0 |
| LFM3-1.7B-DFlash2-MLX-6bit | 275 MB | 6 bits | 291 tok/s (x2,4) | 6,39 (-0,2 %) | LFM Open License v1.0 |
| LFM3-1.7B-DFlash2-MLX-8bit | 360 MB | 8 bits | 277 tok/s (x2,3) | 6,42 (+0,3 %) | LFM Open License v1.0 |
| LFM3-1.7B-DFlash2 BF16 | 678 MB | BF16 | 254 tok/s (x2,1) | 6,40 (referencia) | LFM Open License v1.0 |
| LFM3-1.7B-DSpark-MLX-6bit | No disponible | 6 bits | Mas rapido en todas las columnas en M4 Pro (cifras no publicadas aqui) | No disponible | No disponible |

No se dispone de comparativas con borradores de otros fabricantes (por ejemplo, borradores EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere LFM3-1.7B como objetivo; por si solo no genera texto.
- Conversion no oficial y no respaldada por Liquid AI.
- Licencia LFM Open License v1.0: limita el uso comercial a empresas con ingresos anuales de 10 millones de dolares o mas.
- Soporte de runtime incompleto: ningun runtime MLX conocido integra LFM3 con este borrador de serie; mlx-vlm 0.8.6 carga el borrador pero no admite LFM3 como objetivo; el soporte en oMLX es un pull request abierto no probado.
- Perdida de aceptacion frente a BF16 de en torno al 4 % en GSM8K (6,13 frente a 6,40) y del 1,9 % en IFEval; diferencias de 1-3 % deben tratarse como aproximadas.
- Las cifras de aceptacion no son directamente comparables con las publicadas por Liquid AI, que verifica un arbol de tokens en lugar de una cadena.
- Las diferencias de unos pocos por ciento entre builds estan dentro del ruido de medida.
- El texto generado coincide con decodificacion greedy simple salvo en empates o casi empates entre dos tokens siguientes, que la aritmetica BF16 resuelve de forma distinta para un token y para un bloque.
- Solo medido en M4 Pro; comportamiento en M5 no medido y en chips M4 o anteriores el autor recomienda DSpark.
- Idiomas soportados no disponibles en la informacion.
- Riesgo de alucinacion y sesgos: no disponible (el borrador no altera el texto del objetivo, pero no se documentan evaluaciones de seguridad).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- Modelo base (DFlash2 original): https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo objetivo LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Objetivo MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Variante 5-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- Variante 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- Variante 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- Alternativa DSpark 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- mlx-lm (instalacion desde git): https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Pull request de soporte en oMLX: https://github.com/jundot/omlx/pull/6872
