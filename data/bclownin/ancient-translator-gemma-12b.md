# bclownin/ancient-translator-gemma-12b

## Resumen
`bclownin/ancient-translator-gemma-12b` (nombre interno `FT2-G12`) es un adaptador LoRA de PEFT montado sobre el modelo multimodal `google/gemma-4-12b-it` (revision `43c9d014b231474fa7212dbb48a762566c2b255d`), orientado a traduccion de lenguas antiguas: acadio, egipcio antiguo, griego antiguo, latin, copto y siraco clasico, con el ingles y el aleman como idiomas destino.

El adaptador se ha entrenado sobre un conjunto paralelo propio (`mix-v5`, 74.952 filas) repartido en seis direcciones de traduccion, con especial enfasis en `akk-en` (17.634 filas), `egy-de` (17.633), `grc-en` (25.109) y `lat-en` (13.624), y coberturas marginales para `cop-en` (944) y `syr-en` (8). Con 65.568.768 parametros entrenables en 328 proyecciones lineales del modelo de lenguaje, el adaptador ocupa 262,4 MB en FP32 y deja intactas las torres de vision y audio del modelo base.

Su relevancia para evaluacion rapida radica en que publica metricas chrF2 zero-shot con intervalos de confianza bootstrap y comparacion directa frente a los adaptadores hermanos `FT2-G8` (8B) y `FT1b` (3B) y frente al modelo base sin ajustar (`Gemma 4 31B`, zero-shot y k=3). El modelo se distribuye bajo arquitectura PEFT, no como pesos fusionados, y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con adaptador LoRA/PEFT sobre `google/gemma-4-12b-it`; torres de vision y audio sin congelar por el adaptador (no modificadas) |
| Parametros totales | 12B en el modelo base; adaptador de 65.568.768 parametros entrenables en 328 proyecciones lineales del LM |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en FP32; soporte de cuantizacion del base no especificado) |
| Idiomas soportados | akk, egy, grc, la, cop, syr, en, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT, 262,4 MB en FP32) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (libreria `peft`) sobre el checkpoint instructivo `google/gemma-4-12b-it` en una revision fijada (`43c9d014b231474fa7212dbb48a762566c2b255d`). El adaptador afecta a 328 proyecciones lineales del modelo de lenguaje y suma 65.568.768 parametros entrenables; las torres de vision y audio del modelo base permanecen sin tocar, de modo que el entrenamiento se concentra en la traduccion textual de lenguas antiguas transliteradas y en escritura nativa (griego, latin, copto, siraco).

El entrenamiento se realizo en SFT sobre el corpus mixto `mix-v5` con 74.952 filas paralelas: 17.634 `akk-en` (acadio transliterado a ingles), 17.633 `egy-de` (egipcio antiguo transliterado a aleman), 25.109 `grc-en`, 13.624 `lat-en`, 944 `cop-en` y 8 `syr-en`. No se detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO. El formato de prompt empleado en SFT y en evaluacion es la plantilla de chat de Gemma 4 con `enable_thinking=False`, cuyo prefijo exacto termina en `<|turn>model\n<|channel>thought\n<channel|>`. El autor indica que debe detenerse la generacion tanto en los EOS del `generation_config.json` del base (`[1, 106, 50]`) como en el token `<turn|>`. No se reportan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades
- Traduccion multimodal de lenguas antiguas en seis direcciones: `akk-en`, `egy-de`, `grc-en`, `lat-en`, `cop-en` y `syr-en`.
- Trabajo sobre transliteraciones (acadio y egipcio antiguo) y sobre escritura nativa (griego antiguo, latin, copto y siraco clasico).
- Generacion de traducciones con instrucciones formateadas mediante la plantilla de chat de Gemma 4, con modo thinking desactivado (`enable_thinking=False`).
- Salida de traduccion pura cuando se solicita "Output only the translation", con posible prefijo `Translation:` que el codigo de ejemplo elimina.
- Capacidades heredadas del modelo base `google/gemma-4-12b-it` en el modelo de lenguaje, si bien el adaptador no ha sido entrenado para ellas; el autor no documenta soporte especifico de tool calling, agentes o razonamiento multi-paso.
- Cobertura experimental muy limitada para siraco clasico (`syr-en`, solo 8 filas) y copto sin evaluar (`cop-en`, sin benchmark en `CE1`/`CE1b`).

## Casos de uso
- Transliteracion y traduccion de tablillas acadias para investigacion asiriologica: el adaptador muestra su mejor rendimiento en `akk-en` (43,98 chrF2 excluyendo coincidencias) y permite procesar transliteraciones por lotes con un pipeline `transformers` + `peft` como el que documenta el autor.
- Lectura asistida de papiros griegos: en `grc-en` sobre el conjunto descriptivo de papiros `CE1` obtiene 54,55 chrF2, por lo que es adecuado para flujos de investigacion donde se necesita una primera version en ingles antes de una revision filologica humana.
- Apoyo a la traduccion de textos literarios griegos y latinos (benchmarks `CE1b`): con 42,72 chrF2 en `grc-en` y 32,15 en `lat-en`, sirve como borrador inicial en proyectos editoriales o docentes que requieren revision posterior.
- Procesamiento de material egipcio transliterado hacia aleman: la direccion `egy-de` (35,03 chrF2 en `CE1`) encaja en equipos germanoparlantes de egiptologia que trabajen con transliteraciones en lugar de escritura jeroglifica.
- Traduccion de documentacion copta en contextos liturgicos o filologicos: el adaptador cubre `cop-en` aunque sin benchmark publicado, por lo que debe usarse con expectativas moderadas y verificacion manual.
- Evaluacion comparativa de modelos para lenguas antiguas: al publicar metricas chrF2 con intervalos de confianza bootstrap y comparativas frente a `FT2-G8`, `FT1b` y Gemma 4 31B, este adaptador sirve como referencia reproducible en estudios de machine translation de baja o nula presencia de recursos.
- Integracion en cuadernos y scripts de investigacion con `peft`: al ser un adaptador de 262,4 MB sobre un base congelado, permite intercambiar adaptadores entre experimentos sin duplicar el peso completo del modelo.

## Benchmarks y rendimiento
Metricas zero-shot (`k=0`) en chrF2 a nivel de corpus con `sacrebleu` (`char_order=6, word_order=0, beta=2`), intervalos de confianza al 95% obtenidos con 2.000 remuestreos bootstrap por conglomerados familiares (`seed=1729`).

| Benchmark y direccion | Items | FT2-G12 (12B) | FT2-G8 (8B) | FT1b (3B) | Gemma 4 31B stock (k=0 / k=3) |
|---|---:|---:|---:|---:|---:|
| CE1 `akk-en` (gated) | 300 | 45,73 [42,77; 49,10] | 46,26 | 42,66 | 24,5 / 28,29 |
| CE1 `akk-en` hits-excluded | 258 | 43,98 | no disponible | no disponible | no disponible |
| CE1 `egy-de` (gated) | 300 | 35,03 [32,18; 38,04] (34,89 hits-excluded) | 37,52 | 35,06 | 25,3 / 27,23 |
| CE1 `grc-en` (descriptive, papiros) | 44 | 54,55 [50,03; 58,70] | 53,59 | 49,96 | 49,4 / 49,94 |
| CE1b `grc-en` (gated) | 50 | 42,72 [40,84; 44,68] | 41,04 | 39,16 | 44,0 / 43,82 |
| CE1b `lat-en` (gated) | 52 | 32,15 [24,59; 40,31] | 30,79 | 29,35 | 33,0 / 33,01 (k=0) |

Ganancias pareadas de `FT2-G12` frente a `FT1b`: `akk-en` +3,07 [+1,52; +4,63]; `egy-de` -0,03 [-2,52; +2,46] (sin diferencia); `CE1 grc-en` +4,5 (el intervalo completo no aparece en la informacion proporcionada). El adaptador no tiene mediciones publicadas en `cop-en` ni en `syr-en` (`unbenchmarked in CE1/CE1b`).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el adaptador en FP32 ocupa 262,4 MB y el modelo base es de 12B; el propio autor ejecuta el ejemplo en `bfloat16` con `device_map="auto"`.
- GPU recomendadas: no disponible en la informacion proporcionada. El ejemplo de uso emplea `torch.bfloat16` y `device_map="auto"`, sin especificar modelos concretos de GPU.
- Encaje en GPU de consumo: no confirmado por el autor; los requisitos derivados del peso del base (12B) no se detallan.
- Opciones de despliegue: el unico flujo documentado es `transformers` + `peft` (`PeftModel.from_pretrained`) con la plantilla de chat de Gemma 4; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Reglas de parada obligatorias para despliegue: detener en los EOS del `generation_config.json` del base (`[1, 106, 50]`) y en el token `<turn|>`; el adaptador esta entrenado para `enable_thinking=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en lenguas antiguas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bclownin/ancient-translator-gemma-12b` (FT2-G12) | 12B (base) + 65,6M entrenables en adaptador | no disponible | `akk-en` 45,73; `grc-en` CE1 54,55; `grc-en` CE1b 42,72; `lat-en` CE1b 32,15; `egy-de` 35,03 | apache-2.0 | Hugging Face, adaptador PEFT |
| `FT2-G8` (adaptador hermano del mismo autor) | base de 8B (no se detalla el checkpoint) | no disponible | `akk-en` 46,26; `egy-de` 37,52; `grc-en` CE1 53,59; `grc-en` CE1b 41,04; `lat-en` CE1b 30,79 | no disponible | mencionado en la model card; ID de repo no disponible |
| `FT1b` (adaptador hermano del mismo autor) | base de 3B | no disponible | `akk-en` 42,66; `egy-de` 35,06; `grc-en` CE1 49,96; `grc-en` CE1b 39,16; `lat-en` CE1b 29,35 | no disponible | mencionado en la model card; ID de repo no disponible |
| Stock `Gemma 4 31B` (sin ajuste) | 31B | no disponible | `akk-en` 24,5 (k=0) / 28,29 (k=3); `egy-de` 25,3 / 27,23; `grc-en` CE1 49,4 / 49,94; `grc-en` CE1b 44,0 / 43,82; `lat-en` CE1b 33,0 / 33,01 | no disponible | modelo base de referencia |

Comparativamente, FT2-G12 lidera `CE1 grc-en` (papiros) y `CE1b grc-en` y `CE1b lat-en` entre los fine-tunes; el stock de 31B supera ligeramente a FT2-G12 en `CE1b grc-en` (44,0 frente a 42,72) y esta practicamente empatado en `CE1b lat-en` (33,0 frente a 32,15). En `akk-en` y `egy-de`, el adaptador de 8B (`FT2-G8`) supera al de 12B.

## Limitaciones y advertencias
- Cobertura muy desigual: `syr-en` cuenta con solo 8 filas de entrenamiento (experimental) y `cop-en` con 944 filas sin evaluacion en `CE1`/`CE1b`.
- El adaptador no esta fusionado con el base: hay que cargar `google/gemma-4-12b-it` en la revision `43c9d014b231474fa7212dbb48a762566c2b255d` y aplicar encima el LoRA; usar otra revision invalidaria el ajuste.
- El entrenamiento y la evaluacion usan `enable_thinking=False`; activar el modo thinking altera el formato de prompt esperado.
- Obligacion de detener en `<turn|>` ademas de los EOS del base (`[1, 106, 50]`): omitirlo provoca continuaciones tras la traduccion.
- El benchmark de `grc-en` en `CE1` (54,55) se mide sobre solo 44 items papirologicos y esta etiquetado como descriptivo; el de `CE1b` sobre 50 y 52 items, con intervalos de confianza amplios en `lat-en` ([24,59; 40,31]).
- No hay evaluaciones en `cop-en` ni `syr-en`; los resultados en esas direcciones no estan cuantificados.
- No se documentan sesgos, tasa de alucinacion ni comportamiento fuera de los dominios del corpus `mix-v5`.
- Licencia declarada Apache 2.0 en el adaptador, pero la licencia del modelo base (`google/gemma-4-12b-it`) no se detalla en la informacion proporcionada; conviene revisar los terminos del base antes de uso comercial.
- Las torres de vision y audio del modelo base no se entrenaron y no hay benchmarks multimodales; su uso para imagenes de inscripciones no esta validado.
- La model card menciona un estudio posterior (diciembre de 2026) con un checkpoint distinto (`bclownin/ancient-translator-minicpm5-2b-greco-roman`) y avisos de auditoria forense y filologica; leer el informe tecnico antes de reutilizar los numeros en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bclownin/ancient-translator-gemma-12b
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Checkpoint del estudio V11 (Greco-Roman): https://huggingface.co/bclownin/ancient-translator-minicpm5-2b-greco-roman
- Informe tecnico: https://huggingface.co/bclownin/ancient-corpus-technical-report
- Repositorio de investigacion: https://github.com/b-clown-code/ancient-text-research
