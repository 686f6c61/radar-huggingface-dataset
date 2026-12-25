# alexLam03/LFM3-1.7B-DFlash2-MLX-6bit

## Resumen

LFM3-1.7B-DFlash2-MLX-6bit es una cuantizacion en 6 bits, en formato MLX para Apple Silicon, del modelo borrador (draft model) LiquidAI/LFM3-1.7B-DFlash2, una pieza de decodificacion especulativa disenada para acelerar la inferencia de LFM3-1.7B de Liquid AI en equipos Mac. No es un modelo autonomo: su unica funcion es proponer bloques de hasta 15 tokens que el modelo objetivo (LFM3-1.7B) verifica en una sola pasada, descartando las predicciones erroneas. Publicado por el usuario alexLam03 el 22 de diciembre de 2026, ocupa 275 MB en disco y se distribuye bajo licencia lfm1.0.

El interes practico reside en la ganancia de velocidad: segun las mediciones del autor en un Apple M4 Pro con 24 GB de memoria y LFM3-1.7B-MLX-8bit como modelo objetivo, alcanza 291 tok/s en tareas de matematicas con el modo de pensamiento activado, frente a 122 tok/s sin borrador (un factor de hasta 2,4x), mientras que en instrucciones cotidianas la mejora se reduce a 134 tok/s (1,1x). Con muestreo y ajustes recomendados por Liquid AI en una app Swift nativa sobre mlx-swift-lm, la mejora es de 2,1x en matematicas y 1,2x en instrucciones, con un pico de memoria de 2,36 GB.

Es relevante porque aparece como una de las opciones mas equilibradas de la familia de builds cuantizados del mismo borrador: el autor la recomienda por ofrecer velocidad comparable a la version de 8 bits con aproximadamente un cuarto menos de tamano y una tasa de aceptacion practicamente identica a BF16. Ademas, la cuantizacion en 6 bits abre la decodificacion especulativa de LFM3 a Macs con menos memoria disponible. El autor advierte de que en chips M4 o anteriores conviene probar DSpark en su lugar, ya que en sus pruebas resulto mas rapido en todas las columnas; Liquid AI recomienda DFlash2 para chips mas recientes, aunque el autor no lo ha medido en M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft model) para decodificacion especulativa sobre LFM3-1.7B; arquitectura interna no detallada en la informacion disponible, etiquetado con los tags qwen3 y liquid (el modelo base usa la familia LFM3 de Liquid AI) |
| Parametros totales | Tamanos del modelo base (LiquidAI/LFM3-1.7B-DFlash2): no disponible; la cuantizacion resultante pesa 275 MB |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en formato MLX; existen tambien builds del mismo borrador en BF16, 8 bits, 5 bits y 4 bits publicadas por el mismo autor (678 MB, 360 MB, 233 MB y 191 MB respectivamente) |
| Idiomas soportados | No disponible (el README menciona ensayos en ingles con prompts de GSM8K e IFEval; no se documenta soporte multilingue) |
| Licencia | lfm1.0 (etiqueta `other` en Hugging Face, con enlace a LICENSE en el repo) |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa integrado en el flujo de LFM3-1.7B. Su mecanismo es el habitual en este tipo de arquitecturas: el borrador genera en una sola pasada un bloque de hasta 15 tokens candidatos y el modelo objetivo verifica todo el bloque a la vez; los tokens rechazados se descartan, por lo que el borrador afecta a la velocidad y no al contenido de la respuesta. El autor documenta soporte real de verificacion y rollback de cache en las pruebas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la arquitectura interna del borrador ni la existencia de fases de RLHF o DPO. El model card solo describe el proceso de cuantizacion y los scripts de evaluacion. En el ecosistema tecnico, los ficheros siguen el esquema `DFlash2DraftModel` de mlx-vlm (la funcion `load_drafter` de la version 0.8.6 los carga y produce los mismos borradores, aunque esa version aun no admite LFM3 como modelo objetivo). Para ejecutarlo se incluye `generate.py`, un script autocontenido que descarga el objetivo de 8 bits en el primer uso; requiere instalar `mlx-lm` desde el repositorio de GitHub, ya que LFM3 no estaba en la release 0.32.2. Existe una pull request abierta para integrarlo en oMLX, sin probar por el autor, y un port en Swift del borrador, propio y no incluido en el repositorio, usado en las pruebas con mlx-swift-lm.

## Capacidades

- Generacion de texto como borrador especulativo: propone bloques de hasta 15 tokens que el objetivo verifica; no es un modelo de generacion autonoma.
- Aceleracion de razonamiento matematico: las mayores ganancias se observan en cadenas de razonamiento con el modo de pensamiento de LFM3 activado (291 tok/s frente a 122 tok/s en la prueba greedy).
- Aceleracion de instrucciones de uso cotidiano (tipo IFEval), con una ganancia mas moderada (1,1x con 15 tokens de borrador; 1,2x con `--draft-tokens 5`).
- Gestion del esfuerzo de borrado: en la app Swift, el numero de tokens borradorados se acorta automaticamente cuando el objetivo empieza a rechazarlos.
- Integracion con el ecosistema MLX: carga con mlx-vlm (`DFlash2DraftModel`), script propio `generate.py` con opciones `--target`, `--draft-tokens`, `--no-thinking` y `--max-tokens`, y soporte via el port Swift sobre mlx-swift-lm.
- No se documentan tool calling, capacidades de agentes, vision, audio ni soporte multilingue especifico.

## Casos de uso

- Inferencia local acelerada en Mac: desarrolladores que ejecutan LFM3-1.7B en Apple Silicon pueden añadir este borrador con `mlx-lm` y el script incluido para aumentar el throughput hasta 2,4x en tareas de razonamiento, sin cambiar las respuestas generadas.
- Razonamiento matematico interactivo: con el modo de pensamiento activado, el modelo acelera la generacion de cadenas de razonamiento (hasta 291 tok/s en M4 Pro), util para asistentes de resolucion de problemas en local donde importa la latencia percibida.
- Aplicaciones Swift nativas en macOS/iOS: el borrador forma parte de un flujo probado sobre mlx-swift-lm con los ajustes recomendados por Liquid AI (temperatura 0,1, top-k 50, penalizacion de repeticion 1,1), lo que permite integrar decodificacion especulativa en apps nativas con un pico de memoria de 2,36 GB.
- Evaluacion de builds cuantizados de LFM3: `generate.py --compare` imprime la velocidad con y sin borrador, util para elegir entre las variantes de 8, 6, 5 y 4 bits segun la memoria disponible y el tipo de tarea.
- Optimizacion de pipelines de generacion con preferencia por texto predecible: para tareas con estructura repetitiva (matematicas, plantillas de razonamiento), el borrador aporta la mayor parte de su beneficio, por lo que conviene priorizar estos flujos.
- Prototipado de decodificacion especulativa con modelos pequeños: investigadores que estudian tasas de aceptacion y politicas de longitud de borrador pueden reutilizar los ficheros estandar `DFlash2DraftModel` y los datos de acceptance reportados (6,39 en GSM8K con pensamiento activado; 2,69 en IFEval).
- Pruebas de compatibilidad con oMLX: el borrador esta siendo objeto de una pull request abierta en oMLX; sirve como caso de prueba para integraciones de borradores en entornos MLX.

## Benchmarks y rendimiento

El model card no incluye benchmarks de calidad tipo MMLU, HumanEval o GSM8K; publica mediciones de velocidad y de tasa de aceptacion del borrador sobre LFM3-1.7B-MLX-8bit en un Apple M4 Pro de 24 GB. Se reproducen a continuacion.

Velocidad (tok/s, greedy, 15 tokens borradorados, prompts de GSM8K e IFEval, hasta 256 tokens nuevos, sin contar el procesado del prompt):

| Build | Tamano | Matematicas, pensamiento activado | Matematicas, pensamiento desactivado | Instrucciones cotidianas |
|---|---:|---:|---:|---:|
| Sin borrador | - | 122 | 121 | 121 |
| BF16 original | 678 MB | 254 (x2,1) | 187 (x1,5) | 119 (x1,0) |
| 8 bits | 360 MB | 277 (x2,3) | 212 (x1,8) | 134 (x1,1) |
| 6 bits (este modelo) | 275 MB | 291 (x2,4) | 209 (x1,7) | 134 (x1,1) |
| 5 bits | 233 MB | 275 (x2,3) | 204 (x1,1) | 130 (x1,1) |
| 4 bits | 191 MB | 267 (x2,2) | 206 (x1,7) | 128 (x1,1) |

Con `--draft-tokens 5`, la columna de instrucciones cotidianas sube a 144-146 tok/s (x1,2) en los cuatro builds cuantizados, mientras que matematicas baja a 243-249 y 201-207 tok/s.

Aplicacion Swift nativa sobre mlx-swift-lm (temperatura 0,1, top-k 50, penalizacion de repeticion 1,1, 18 prompts, hasta 256 tokens nuevos):

| Build | Matematicas, pensamiento activado | Matematicas, pensamiento desactivado | Instrucciones cotidianas | Pico de memoria |
|---|---:|---:|---:|---:|
| Sin borrador | 117 | 117 | 117 | 2,09 GB |
| 8 bits | 242 (x2,1) | 206 (x1,8) | 144 (x1,2) | 2,44 GB |
| 6 bits (este modelo) | 244 (x2,1) | 216 (x1,8) | 145 (x1,2) | 2,36 GB |
| 4 bits | 237 (x2,0) | 216 (x1,8) | 143 (x1,2) | 2,27 GB |

El primer token tambien llega antes: unos 66 ms en lugar de 84 ms en los prompts de matematicas.

Tasa de aceptacion (tokens aceptados + 1 por pasada del objetivo):

| Build | Tamano | GSM8K, pensamiento activado | GSM8K, pensamiento desactivado | IFEval, pensamiento desactivado |
|---|---:|---:|---:|---:|
| BF16 original | 678 MB | 6,40 | 4,92 | 2,68 |
| 8 bits | 360 MB | 6,42 (+0,3%) | 4,94 (+0,5%) | 2,69 (+0,3%) |
| 6 bits (este modelo) | 275 MB | 6,39 (-0,2%) | 4,95 (+0,7%) | 2,69 (+0,3%) |

El autor indica que las diferencias de unos pocos puntos porcentuales entre builds estan dentro del ruido, y que en dos ejecuciones greedy separadas de unos 4.000 tokens por build todos los tokens coincidieron con la primera opcion del objetivo o quedaron a 0,375 logits de ella (empate casi exacto; la decodificacion simple muestra hasta 0,125).

## Requisitos de hardware

- El modelo es exclusivo de Apple Silicon: usa la libreria MLX y el ecosistema mlx-lm / mlx-vlm / mlx-swift-lm.
- El borrador ocupa 275 MB; el requisito dominante es el modelo objetivo LFM3-1.7B (en la prueba de 8 bits, pico de memoria total de 2,36 GB con el borrador de 6 bits y 2,44 GB con el de 8 bits).
- Cabe con holgura en Macs con 16-24 GB de memoria unificada, incluido el M4 Pro de 24 GB usado en las pruebas.
- El autor advierte de que en chips M4 o anteriores la alternativa DSpark fue mas rapida en todas las columnas, y recomienda DFlash2 para chips mas recientes; no lo ha medido en M5.
- Latencia de primer token: unos 66 ms en lugar de 84 ms en prompts de matematicas con el flujo Swift.
- Throughput segun el caso: hasta 291 tok/s (greedy) o 244 tok/s (Swift con muestreo) en matematicas; 134-145 tok/s en instrucciones cotidianas.
- No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI; los entornos mencionados son `generate.py` con mlx-lm, load_drafter de mlx-vlm 0.8.6 y mlx-swift-lm.

## Comparativa con modelos similares

| Modelo | Rol | Tamano en disco | Contexto | Velocidad maxima medida | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| LFM3-1.7B-DFlash2-MLX-6bit (este) | Borrador especulativo 6 bits | 275 MB | no disponible | 291 tok/s (greedy, M4 Pro) | lfm1.0 | Hugging Face, MLX |
| LFM3-1.7B-DFlash2-MLX-8bit | Borrador especulativo 8 bits | 360 MB | no disponible | 277 tok/s (greedy) / 242 tok/s (Swift) | lfm1.0 | Hugging Face, MLX |
| LFM3-1.7B-DFlash2-MLX-4bit | Borrador especulativo 4 bits | 191 MB | no disponible | 267 tok/s (greedy) / 237 tok/s (Swift) | lfm1.0 | Hugging Face, MLX |
| LFM3-1.7B-DSpark-MLX-6bit | Borrador especulativo alternativo | no disponible | no disponible | mas rapido que DFlash2 en M4 Pro segun el autor | lfm1.0 (segun base) | Hugging Face, MLX |

La comparativa directa con modelos borradores de otros proyectos (por ejemplo, de las familias Qwen3 o Llama) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un objetivo LFM3-1.7B verificado, no genera respuestas. Un uso como modelo de texto independiente no es el previsto.
- La ganancia de velocidad depende fuertemente de la tarea: 2,4x en matematicas con pensamiento activado y 1,1x en instrucciones cotidianas con el borrado de 15 tokens; con `--draft-tokens 5` la ganancia de instrucciones sube a 1,2x a costa de las matematicas.
- Las diferencias de unos pocos puntos porcentuales entre builds de cuantizacion estan dentro del ruido de medida segun el autor.
- No hay soporte integrado en las releases actuales de mlx-lm: requiere instalarlo desde el repositorio de GitHub (LFM3 no estaba en la version 0.32.2).
- Solo MLX / Apple Silicon: no hay versiones GGUF ni soporte documentado en llama.cpp, Ollama, vLLM o TGI.
- El soporte en oMLX es una pull request abierta no probada por el autor; en mlx-vlm 0.8.6 la carga del borrador funciona, pero LFM3 no puede usarse aun como objetivo.
- El port Swift del borrador usado en las pruebas es propio del autor y no se incluye en el repositorio.
- En chips M4 o anteriores la alternativa DSpark fue mas rapida segun el autor; el comportamiento en M5 no esta medido.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este borrador; al ser un modelo base cuantizado hereda las limitaciones del modelo base LiquidAI/LFM3-1.7B-DFlash2.
- Licencia lfm1.0: el autor la marca como `other`; deben consultarse los terminos del archivo LICENSE antes de un uso comercial, y no se detallan en la informacion disponible.
- Reputacion limitada del repositorio: 86 descargas, 0 likes y publicado el 22 de diciembre de 2026; conviene validar los resultados el propio entorno.
- No se proporciona informacion sobre idiomas soportados; las pruebas se limitaron a prompts en ingles.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo objetivo recomendado en las pruebas (LFM3-1.7B-MLX-8bit): https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Variante 8 bits del borrador: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- Variante 5 bits del borrador: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- Variante 4 bits del borrador: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- Alternativa DSpark 6 bits: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Pull request de soporte en oMLX: https://github.com/jundot/omlx/pull/6872
