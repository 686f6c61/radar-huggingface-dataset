# abacusai/NemoChonk-Flash-422B-A24B-calibration-dial

## Resumen

NemoChonk-Flash-422B-A24B-calibration-dial es un DIAL (Dynamic Inference-Time Activation Levels) publicado por Abacus.AI sobre el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`. No es un modelo de pesos completos: es un fichero de 1,4 MB con niveles de activacion para las unidades MLP del modelo base que modifica su comportamiento en inferencia sin reentrenamiento, sin adaptador y sin system prompt. El objetivo concreto es reducir la tasa de alucinacion en preguntas factuales dificiles.

El repositorio contiene unicamente el DIAL (`dial/tune_gain.pt`) y un script `apply_dial.py` que reescribe 40 tensores BF16 en los pesos del modelo base (de un total de 77.432), dejando los otros 77.392 tensores byte a byte identicos, incluidos los 75.776 tensores de expertos enrutados. Segun la model card, la tasa de alucinacion en AA-Omniscience baja del 49,2 % al 7,7 % y el indice de omnisciencia pasa de 6,5 a 20,8, manteniendo el rendimiento en GSM8K (198 a 199 de 200).

Es relevante porque propone una via de calibracion muy ligera (1,4 MB frente a los 258 GB del checkpoint base) aplicable mediante una unica pasada de escritura de tensores, con intensidad configurable y reversible (intensidad 0 restaura el modelo original), en vez de un fine-tune o un despliegue con prompt de sistema especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (deriva del modelo base NemoChonk-Flash-422B-A24B; el DIAL actua sobre unidades MLP) |
| Parametros totales | 422B (segun el identificador del modelo base); el DIAL en si ocupa 1,4 MB |
| Parametros activos | 24B (segun el identificador del modelo base) |
| Longitud de contexto | 32768 tokens en el ejemplo de despliegue con llama-server (`-c 32768`) |
| Tipos de cuantizacion | BF16 (aplicacion in-place en los pesos del modelo base); MXFP4 en la build GGUF precalibrada; expertos enrutados en 4-bit (pesos propietarios de Mistral) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (LICENSE.md), incluida la seccion 2 sobre ofrecimiento del modelo como servicio |
| Formato de pesos | DIAL en `dial/tune_gain.pt` (carga con `torch.load(..., weights_only=True)`); pesos base en BF16; builds GGUF aparte |

## Arquitectura y entrenamiento

El DIAL no entrena nada: es un fichero de niveles de activacion para las unidades MLP del modelo base, con un script que reescribe 40 de los 77.432 tensores BF16 del checkpoint y verifica cada escritura. Las copias originales se guardan en `dial_backup` (unos 1 GB) y la intensidad 0 restaura el modelo exactamente. La arquitectura del modelo base no se detalla en la informacion disponible mas alla de su identificador (422B totales, 24B activos, lo que implica un esquema de mezcla de expertos) y de que el pipeline es `image-text-to-text`.

No hay datos de dataset de entrenamiento, numero de tokens, composicion del corpus ni uso de RLHF/DPO en la informacion proporcionada. La unica medicion sistematica es de inferencia: en la model card se indica que los resultados corresponden a una ejecucion propia sobre 300 preguntas publicas de AA-Omniscience, dos semillas por brazo y evaluacion unica con el grader oficial, a esfuerzo de razonamiento maximo y con intensidad 0,75. Las intensidades superiores no estan soportadas. La verificacion del script se hizo sobre el checkpoint base real en la revision `5941d164b2d55751022d52304750b9878eafac29`.

## Capacidades

- Generacion de texto y razonamiento: GSM8K pasa de 198 a 199 aciertos de 200 con el DIAL aplicado, es decir, el razonamiento matematico no se degrada.
- Reduccion de alucinacion en conocimiento factual: el modelo declina cuando no esta seguro; las preguntas no intentadas suben del 31,2 % al 67,3 % y las respuestas correctas caen del 37,3 % al 26,5 %.
- Entrada de imagen y texto: el pipeline declarado es `image-text-to-text`.
- Capacidades del modelo base (tool calling, agentes, multi-step reasoning, thinking mode, audio): no disponibles en la informacion proporcionada; la model card indica explicitamente que el uso de herramientas no fue medido.
- Multilingue: no disponible.
- Aplicacion reversible con intensidad configurable (0 restaura el modelo original), sin necesidad de system prompt ni adaptador.

## Casos de uso

- Atencion al cliente automatizada: el modelo base ocupa 258 GB y la ventana de despliegue documentada en la build GGUF es de 32768 tokens, suficiente para conversaciones multi-turno extensas. La reduccion de respuestas erroneas del 30,8 % al 5,7 % encaja con entornos donde una respuesta incorrecta tiene coste alto.
- Asistentes sobre dominio factual regulado: en escenarios (legal, sanitario, financiero) donde es preferible declinar que acertar a medias, el aumento de preguntas no intentadas (del 31,2 % al 67,3 %) resulta deseable y medible.
- Verificacion documental con imagen y texto: el pipeline `image-text-to-text` permite procesar capturas, escaneos o tablas junto a la pregunta; el DIAL reduce las respuestas inventadas en la parte textual.
- Despliegue de una calibracion especifica sin reentrenar: equipos que ya sirven el modelo base con vLLM o llama.cpp pueden aplicar el DIAL y revertirlo (intensidad 0 o `dial_backup`), util para comparar comportamientos A/B en produccion.
- Sistemas de busqueda de respuestas con abstenccion: el modelo puede integrarese como capa de respuesta donde la declaracion "no lo se" desencadena recuperacion RAG o escalado a un humano.
- I+D en seguridad de modelos: el DIAL es un objeto de estudio concreto (40 tensores, 1,4 MB) para medir el efecto de la calibracion de activaciones MLP sobre la tasa de alucinacion con un grader publico.
- Extraccion de informacion con baja tolerancia a errores: sobre preguntas de dominio con respuesta verificable, la bajada de respuestas erroneas reduce la necesidad de revision humana posterior.

## Benchmarks y rendimiento

AA-Omniscience, 300 preguntas publicas, grader oficial, esfuerzo de razonamiento maximo, intensidad 0,75:

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Indice de omnisciencia | 6,5 | 20,8 | +14,3 |
| Tasa de alucinacion | 49,2 % | 7,7 % | −41,5 puntos |
| Respuestas erroneas | 30,8 % | 5,7 % | −25,2 puntos |
| GSM8K (200 problemas) | 198 | 199 | +1 |

Datos adicionales de la model card:

| Metrica | Base | Con DIAL |
|---|---:|---:|
| Preguntas no intentadas | 31,2 % | 67,3 % |
| Respuestas correctas | 37,3 % | 26,5 % |

- Intervalos de confianza al 95 % del cambio: indice +14,3 [+8,0, +20,7]; tasa de alucinacion −41,5 [−47,4, −35,4].
- En 600 preguntas propias mas faciles, la ganancia de indice baja a +1,5 [−1,8, +4,8].
- No es una entrada oficial de leaderboard; las comparaciones con el leaderboard usan cifras a 23 de diciembre de 2026 (mejor tasa de alucinacion del top 10 general: 8,5 %; el DIAL declarado es 7,7 %; indice 20,8 situa al modelo tercero entre modelos de peso abierto en esa escala, frente al sexto puesto del modelo sin modificar con 8,2).
- Otros benchmarks, esfuerzos de razonamiento inferiores y uso de herramientas no fueron medidos.

## Requisitos de hardware

- El DIAL solo anade 1,4 MB y una pasada de escritura sobre 40 tensores BF16; el requisito real lo marca el modelo base, cuyo checkpoint ocupa 258 GB.
- El ejemplo oficial de despliegue usa `llama-server` con la build GGUF MXFP4 y ventana de 32768 tokens (`--jinja --temp 1.0 --min-p 0.005`), lo que reduce sustancialmente el espacio frente a BF16.
- No cabe en GPU de consumo: con 422B parametros totales y 24B activos, incluso una cuantizacion de 4 bits requiere del orden de 200 GB o mas; no se dispone de cifras exactas de VRAM en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por volumen de pesos son necesarios nodos multi-GPU de clase H100/B200 o memoria de sistema abundante en el caso GGUF.
- Opciones de despliegue: llama.cpp (b13448 o posterior) con la build `abacusai/Smaug-NemoChonk-Flash-422B-A24B-calibrated-GGUF` y cuantizacion MXFP4; para el modelo base en BF16, la model card indica servir exactamente igual que el modelo base, sin cambios de arquitectura, tokenizador, chat template ni ajustes de muestreo.
- Aplicacion del DIAL: `python apply_dial.py /path/to/NemoChonk-Flash-422B-A24B-Preview dial/tune_gain.pt 0.75`, con respaldo de unos 1 GB en `dial_backup`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | NemoChonk-Flash-422B-A24B con DIAL | NemoChonk-Flash-422B-A24B (base) | Build GGUF calibrada | Top 10 general de AA-Omniscience |
|---|---|---|---|---|
| Parametros | 422B totales / 24B activos | 422B totales / 24B activos | 422B totales / 24B activos | no disponible |
| Tasa de alucinacion | 7,7 % | 49,2 % | no reportada por separado | minimo 8,5 % |
| Indice de omnisciencia | 20,8 (3.º en peso abierto) | 6,5 (6.º en peso abierto con 8,2 en la escala del leaderboard) | no reportada | no disponible |
| GSM8K | 199/200 | 198/200 | no reportada | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license | mistral-5-ecosystem-open-weight-license | mistral-5-ecosystem-open-weight-license | no disponible |
| Disponibilidad | DIAL de 1,4 MB + script | 258 GB en Hugging Face | GGUF con DIAL integrado | no disponible |

Nota: la model card indica que el indice 8,2 corresponde al modelo sin modificar en la escala del leaderboard y 6,5 a la medicion propia del base; no se dispone de detalles de modelos competidores individuales en la informacion proporcionada.

## Limitaciones y advertencias

- La ganancia se obtiene a costa de declinar mas: las respuestas correctas bajan del 37,3 % al 26,5 %, lo que no es aceptable en tareas que exigen cobertura.
- Solo se valido intensidad 0,75; intensidades mayores no estan soportadas.
- La mejora en preguntas faciles es pequena (+1,5 [−1,8, +4,8]) y no concluyente.
- No hay mediciones de tool calling, agentes, esfuerzo de razonamiento reducido ni de otros benchmarks; el efecto sobre esos usos es desconocido.
- Los resultados son una ejecucion propia del autor sobre 300 preguntas publicas, no una entrada oficial del leaderboard.
- Riesgo de alucinacion residual del 7,7 %; no es cero y el modelo puede seguir contestando con seguridad a preguntas fuera de su conocimiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- La licencia es mistral-5-ecosystem-open-weight-license, con una seccion 2 especifica sobre ofrecer el modelo como servicio; cualquier uso comercial como servicio debe revisarse contra ese texto.
- Un modelo con el DIAL aplicado es una obra derivada del modelo base y sigue bajo la misma licencia.
- El script modifica pesos en disco: sin respaldo (`dial_backup`) la aplicacion no es reversible; conviene conservar la copia y verificar el sha256 del fichero `dial/tune_gain.pt`.
- El modelo base requiere entorno de ejecucion de gran memoria (checkpoint de 258 GB) y la build GGUF exige llama.cpp b13448 o posterior.

## Enlaces

- Repositorio del DIAL: https://huggingface.co/abacusai/NemoChonk-Flash-422B-A24B-calibration-dial
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview (revision `5941d164b2d55751022d52304750b9878eafac29`)
- Build GGUF con el DIAL integrado: https://huggingface.co/abacusai/Smaug-NemoChonk-Flash-422B-A24B-calibrated-GGUF
- Sitio del autor: https://abacus.ai/
