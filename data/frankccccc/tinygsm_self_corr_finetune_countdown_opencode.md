# FrankCCCCC/tinygsm_self_corr_finetune_countdown_opencode

## Resumen

`FrankCCCCC/tinygsm_self_corr_finetune_countdown_opencode` es un repositorio de checkpoints de ajuste fino supervisado (SFT) de modelos de lenguaje basados en difusion y flow matching, publicado por el usuario FrankCCCCC. El repositorio agrupa los pesos finales y con mejor evaluacion de cuatro barridos de experimentos sobre tres metodos de generacion no autorregresiva (`duo`, `sfm`, `mdlm`) mas una linea base autorregresiva (`ar`), con tres semillas cada uno, hasta 48 ejecuciones en total. El tamano del repositorio es de 653,9 GB, lo que indica un conjunto masivo de checkpoints duplicados en formato `.ckpt` (pesos y EMA).

El ajuste se hace sobre dos tareas: generacion de codigo con el conjunto OpenCoder y razonamiento aritmetico con Countdown, partiendo de checkpoints entrenados sobre OWT (OpenWebText) y TinyGSM. La relevancia practica es acotada pero clara para investigacion: proporciona puntos de control convergidos, con manifiesto de pasos y resultados de evaluacion, para comparar metodos de difusion discreta frente a decodificacion autorregresiva en tareas de codigo y razonamiento.

El modelo no es un modelo listo para produccion: sus resultados de pass@1 en HumanEval son muy bajos (maximo 8,54 % en eval1 con `mdlm` y 17,68 % en eval2 con `ar`), por lo que debe tratarse como material experimental de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion / flow matching (metodos duo, sfm, mdlm) y linea base autorregresiva; etiqueta de family s-flm |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.ckpt` (pesos y EMA), con manifiesto `checkpoints_manifest.json` |

## Arquitectura y entrenamiento

La model card describe el repositorio como checkpoints finales convergidos de cuatro barridos de SFT con 4 experimentos por 4 metodos (`duo`, `sfm`, `mdlm`, `ar`) por 3 semillas, lo que da 48 ejecuciones. Se incluye una escalera de extension de convergencia del +50 % hasta 155k pasos. Las etiquetas del repositorio confirman `diffusion`, `flow-matching`, `language-modeling` y `s-flm`, lo que situa el trabajo en el campo de los modelos de lenguaje difusivos discretos y flow matching, comparados sistematicamente contra un modelo autorregresivo de control.

El entrenamiento es de tipo SFT sobre dos tareas: OWT hacia OpenCoder (codigo) y OWT hacia Countdown (razonamiento aritmetico). Para cada ejecucion se guardan dos checkpoints, el mejor en evaluacion held-out y el final, lo que resulta en 80 ficheros `.ckpt` de pesos y EMA. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, el computo ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de codigo en Python evaluada con HumanEval (pass@1) y sobre un conjunto `opencoder-heldout`.
- Generacion de razonamiento aritmetico evaluada con Countdown.
- Comparacion experimental de decodificacion difusiva y flow matching frente a autorregresiva.
- Soporte de checkpoints con pesos y EMA para analisis de estabilidad de convergencia.
- No disponible: tool calling, uso como agente, capacidades multilingues, vision, audio o modo de razonamiento extendido.

## Casos de uso

- Investigacion reproducibility: usar los 48 pares de checkpoints y `checkpoints_manifest.json` para reproducir los resultados de las tablas de HumanEval y Countdown.
- Estudio de convergencia de metodos difusivos: la escalera de extension del +50 % hasta 155k pasos permite analizar si los modelos `duo`, `sfm` y `mdlm` mejoran al prolongar el entrenamiento (la tabla de convergencia indica que `ar` converge antes, en 15k pasos).
- Comparativa de metodos en codigo: los datos de `opencoder-heldout` eval2 muestran un techo de ~34 % en difusion frente a ~71 % en autorregresiva, util como referencia en articulos sobre decodificacion arbitral.
- Analisis de varianza entre semillas: las tablas reportan desviacion estandar con n=3 (o n=2 en `ar`), lo que permite estudiar la estabilidad de cada metodo.
- Punto de partida para nuevos SFT: los checkpoints finales pueden servir de base para ajustes posteriores en otras tareas de code o razonamiento.
- Referencia docente o de benchmark interno: el par HumanEval eval1/eval2 y Countdown held-out ofrece una comparativa lista para replicar en laboratorios academicos.

## Benchmarks y rendimiento

Resultados seleccionados de la model card (pass@1, %; media ± desviacion estandar):

| Benchmark / metodo | duo | sfm | mdlm | ar |
|---|---|---|---|---|
| HumanEval eval1, best held-out | 7,32 ± 1,22 (n=3) | 1,42 ± 0,35 (n=3) | 8,33 ± 1,27 (n=3) | 16,46 ± 2,59 (n=2) |
| HumanEval eval2, best held-out | 11,59 ± 1,61 (n=3) | 2,24 ± 0,70 (n=3) | 12,20 ± 1,22 (n=3) | 17,68 ± 2,59 (n=2) |
| Opencoder-heldout eval1, mejor ckpt | 22,83 ± 0,55 (n=3) | 20,40 ± 7,37 (n=3) | 22,70 ± 0,95 (n=3) | 65,95 ± 0,78 (n=2) |
| Opencoder-heldout eval2, mejor ckpt | 33,30 ± 0,36 (n=3) | 23,30 ± 6,59 (n=3) | 34,17 ± 1,04 (n=3) | 71,35 ± 0,21 (n=2) |

En Countdown held-out (eval1, accuracy %) los datos disponibles son parciales: a step 0 los cuatro metodos marcan 0,00; a step 10000 `duo` 21,47 ± 1,70, `sfm` 22,93 ± 0,61; a step 20000 `duo` 30,47 ± 1,33, `sfm` 26,40 ± 0,92; a step 30000 `duo` 34,07 ± 2,00; a step 40000 y 45000 `duo` 36,60; a step 60000 `duo` 37,80; y el mejor ckpt de `duo` 37,00 ± 0,69. El mejor ckpt de `sfm` es 26,00. El resto de celdas no aparecen en la informacion proporcionada.

En el chequeo de convergencia (opencoder-heldout eval2), `ar` alcanza su mejor resultado a 15k pasos (71,20 y 71,50 en dos semillas) con ganancia de extensión +0,00; `mdlm` alcanza 35,00 (semilla 1, 105k pasos) y 34,50 (semilla 3, 105k pasos); `duo` llega a 33,70 (semilla 1, 50k); `sfm` a 27,40 (semilla 1, 65k).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repositorio ocupa 653,9 GB, lo que refleja 80 checkpoints de pesos y EMA, no un unico modelo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (los pesos estan en `.ckpt`, no en safetensors ni GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Criterio | Este repositorio (S-FLM) | MDLM / DUO / S-FLM de referencia | Modelos autorregresivos pequenos (p. ej. Qwen2.5-Coder) |
|---|---|---|---|
| Parametros | no disponible | no disponibles en esta ficha | 1,5B-7B segun variante |
| Contexto | no disponible | no disponible | 32k-128k segun variante |
| Licencia | no disponible | no disponible | Apache 2.0 en la mayoria de variantes |
| Disponibilidad | Un solo repo experimental de 653,9 GB | publicaciones academicas | amplia en Hugging Face |
| HumanEval pass@1 | 8,33 % (mdlm, eval1); 16,46 % (ar, eval1) | no disponible | >70 % en variantes 7B |

Nota: la comparativa de modelos autorregresivos solo se incluye como referencia general de categoria; no se han cargado datos de esos modelos en esta ficha. No disponible en la informacion proporcionada sobre alternativas especificas directas mas alla de las lineas base internas (`duo`, `sfm`, `mdlm`, `ar`).

## Limitaciones y advertencias

- Calidad muy baja para uso en produccion: HumanEval pass@1 maximo de 17,68 % y `opencoder-heldout` maximo de 71,35 %, todo medido en modelos de investigacion pequenos.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar el repo o al autor.
- El repositorio no dispone de model card completa ni de ficha de parametros o contexto, por lo que no se pueden planificar despliegues.
- Los pesos estan en formato `.ckpt` no estandarizado, sin conversion a safetensors ni GGUF; la carga requiere codigo del autor.
- El tamano de 653,9 GB impide despliegue en consumo y exige almacenamiento y ancho de banda significativos.
- Sesgos conocidos y riesgo de alucinacion: no evaluados en la informacion disponible; los modelos de difusion en texto suelen producir contenido incoherente en ventanas cortas.
- Idiomas: no disponibles; las evaluaciones se limitan a codigo y Countdown en ingles.
- La comparacion de metodos `duo`, `sfm` y `mdlm` muestra varianza alta entre semillas (por ejemplo, 23,30 ± 6,59 en `opencoder-heldout` eval2 para `sfm`), lo que hace que los resultados individuales sean poco concluyentes.
- Los `n=2` en las ejecuciones `ar` limitan la inferencia estadistica.

## Enlaces

- https://huggingface.co/FrankCCCCC/tinygsm_self_corr_finetune_countdown_opencode
- Checkpoints manifest: [checkpoints_manifest.json](./checkpoints_manifest.json) (incluido en el repo)
- Detalles de entrenamiento y evaluacion: [EXPERIMENT.md](./EXPERIMENT.md) (incluido en el repo)
