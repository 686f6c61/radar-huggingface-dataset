# montycrypto/unread-atlas-cuneiform-atf-qwen3-4b-lora

## Resumen

`unread-atlas-cuneiform-atf-qwen3-4b-lora` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3-4B-Base` especializado en traduccion automatica de transliteraciones cuneiformes en formato CDLI-ASCII ATF (sumerio y acadio) al ingles. Lo publica el usuario `montycrypto` en Hugging Face y esta pensado para el procesamiento de tablillas cuneiformes digitalizadas, un dominio donde los corpus paralelos son escasos y los modelos generalistas fallan por falta de cobertura linguistica.

El adaptador tiene rango 32 y 66 millones de parametros entrenables sobre las proyecciones de atencion y MLP del transformer Qwen3-4B, con un total de 444.303 filas de entrenamiento procedentes principalmente de ORACC, CDLI y el proyecto CuneiformTranslators. El repositorio ocupa 0,3 GB y se distribuye como adaptador PEFT en safetensors, no como pesos fusionados.

Su relevancia radica en que aplica un modelo de lenguaje moderno de 4.000 millones de parametros a un problema filologico de nicho, con resultados medidos en chrF y BLEU sobre conjuntos de validacion y test, y con recetas de decodificacion documentadas para equilibrar velocidad y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | 4.000 millones (modelo base) + 66.060.288 parametros LoRA entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en float32; el modelo base puede cuantizarse por separado) |
| Idiomas soportados | sumerio (sux), acadio (akk), ingles (en) |
| Licencia | cc-by-sa-4.0 (adaptador); modelo base Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

Detalles adicionales del adaptador: LoRA r=32, alpha=64, dropout 0,0, aplicado a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (504 tensores LoRA). Tamano del archivo de pesos: 264.308.896 bytes. SHA-256: `2ff11317f51263600ca6f5fd98d28360a7b19e83d99b5a5742843bf4d3efe489`.

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3-4B-Base` (revision `906bfd4b4dc7f14ee4320094d8b41684abff8539`, bf16), un transformer decoder-only de 4.000 millones de parametros. La adaptacion LoRA se aplica a las siete proyecciones lineales principales de cada bloque (atencion y MLP) con rango 32, alpha 64 y dropout 0,0, entrenada con PEFT 0.22.0. El tokenizador es el de Qwen3 sin modificaciones: no se anadieron tokens nuevos.

El entrenamiento consta de dos epocas: una primera de 12.500 pasos desde el modelo base y una segunda de 13.885 pasos continuando desde el mejor checkpoint de la primera. Se uso learning rate 5e-5 con warmup de 200 pasos y decaimiento coseno hasta 5e-6, con batch efectivo de 32. El conjunto de entrenamiento (`train.json`, 444.303 filas) procede de ORACC (289.999 filas), CDLI (64.711), CuneiformTranslators (46.362) y 77.357 variantes sinteticas generadas a partir de esas fuentes. Cada fila lleva un registro de procedencia con estado de verificacion (CLEAR, GREY_AUDIT_CLEAN, SAAO_BYSA, etc.). Se eliminaron 652 filas AkkLove (CC BY-NC-ND) y 376 filas de la lista strict-drop v1; el autor reporta cero filas con etiqueta no comercial tras la verificacion.

Una decision tecnica destacable es que el artefacto canonico es el adaptador PEFT, no los pesos fusionados. El autor documenta que un merge en bf16 reproduce 24/32 salidas exactas frente a 32/32 del adaptador (chrF 48,64 frente a 50,17 en esas filas), porque el redondeo a bf16 introduce diferencias de logits de ~0,1 que la busqueda por haces amplifica. Un merge en fp16 se descarto por el riesgo de desbordamiento en activaciones atipicas.

## Capacidades

- Traduccion de transliteraciones ATF de sumerio y acadio al ingles, a nivel de linea.
- Uso opcional de contexto de lineas vecinas mediante prefijos ` =P= ` (linea anterior) y ` =N= ` (linea siguiente).
- Soporte de pistas de glosa en ingles con prefijo ` =G= `.
- Tarea auxiliar de transliteracion de nombres propios: prompt `transliterate name to English:`.
- Normalizacion de entrada mediante el pipeline `tokfix`: conversion de Unicode ATF a CDLI-ASCII (`š`→`sz`, `ṣ`→`s,`, `ṭ`→`t,`, `⸢x⸣`→`x#`) y eliminacion de etiquetas de protocolo linguistico (`%sux`, etc.).
- Generacion de texto en ingles como salida, terminada en `<|endoftext|>` (id 151643).
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Traduccion masiva de corpus CDLI: procesar lotes de tablillas digitalizadas en ATF y obtener traducciones al ingles linea a linea, aprovechando la receta `greedy_nr0` (2,0–2,4 veces mas rapida que beam search) para volumentes altos.
- Asistencia a filologos en edicion de textos: generar una primera traduccion de lineas dificiles o literarias con `beam4_snr3` (busqueda por haces con `no_repeat_ngram_size=3` solo en la sufijo generado) para reducir bucles en lineas oscuras.
- Reconstruccion de contexto en tablillas fragmentadas: usar los prefijos ` =P= ` y ` =N= ` para condicionar la traduccion de una linea con las lineas adyacentes, mejorando la coherencia en pasajes danados.
- Transliteracion de antroponimos y toponimos: aplicar la tarea auxiliar `transliterate name to English:` sobre nombres propios sumerios y acadios, util en indexacion onomastica de archivos administrativos.
- Normalizacion de corpus heterogeneos: usar `tokfix` como paso previo para convertir ediciones en Unicode ATF a CDLI-ASCII y unificar el formato antes de la traduccion o el analisis.
- Investigacion en traduccion de lenguas de bajos recursos: emplear el adaptador como linea base reproducible (con recetas de decodificacion y metricas publicadas) para comparar tecnicas de adaptacion LoRA en dominios historicos.
- Integracion en pipelines de humanidades digitales: cargar el adaptador con PEFT sobre el modelo base en bf16 y ejecutar inferencia por lotes con padding a la izquierda, tal como documenta el autor.

## Benchmarks y rendimiento

| Conjunto | Receta | chrF | BLEU | Numeros |
|---|---|---|---|---|
| `test_site_final` | `greedy_nr0` | 60,91 | 45,61 | 95,15 % |
| `val_site` | `beam4_snr3` | 54,53 | no disponible | no disponible |
| `gate_965` | `beam4_snr3` | 37,98 | no disponible | no disponible |
| `gate_965` (subconjunto de 167 filas con nombres) | `beam4_snr3` | +2,65 frente a B2c [+0,73, +4,39] | no disponible | no disponible |

Notas de rendimiento adicionales: `greedy_nr0` es 2,02 veces mas rapido que `beam4_snr3` en dev (val_site + val_mix_dedup, 3.949 filas: 1.482 s frente a 2.992 s) y 2,39 veces mas rapido en held-out (gate_965 + test_site_final, 2.974 filas: 591 s frente a 1.411 s). Salidas sin EOS: `greedy_nr0` tiene 0 en val_site, test_site_final y gate_965, y 10 en val_mix_dedup (1.942 filas); `beam4_snr3` tiene 0 en los cuatro conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 4.000 millones de parametros en bf16 requiere aproximadamente 8 GB de VRAM para pesos, mas memoria para KV cache y activaciones. El adaptador anade ~66 millones de parametros en float32 (~264 MB).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, cabria en GPU consumer de gama alta (RTX 4090, 24 GB) y en GPU de datacenter (A100, H100).
- Cabe en GPU consumer: si, segun el tamano del modelo base, aunque el autor no lo confirma explicitamente.
- Opciones de despliegue: PEFT sobre transformers (formato canonico); para GGUF, el autor indica que las herramientas de conversion de `llama.cpp` pueden leer el adaptador PEFT y aplicarlo en fp32 durante la conversion. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; se documentan ratios relativos entre recetas de decodificacion (ver seccion de benchmarks).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El unico punto de comparacion mencionado es "B2c" en el subconjunto de 167 filas con nombres de `gate_965`, pero no se describe que modelo o variante es. Tampoco se conocen modelos publicos equivalentes de traduccion cuneiforme ATF→ingles en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo traduce transliteraciones ATF de sumerio y acadio al ingles; no es un modelo generalista ni multilingue fuera de sux, akk y en.
- Riesgo de alucinacion en lineas danadas o literarias: el autor recomienda `beam4_snr3` como modo anti-bucle para lineas dificiles, lo que sugiere que la decodificacion voraz puede producir repeticiones o salidas degeneradas en casos dificiles.
- Dependencia del preprocesado: la calidad depende de aplicar correctamente `tokfix` (conversion Unicode ATF a CDLI-ASCII y eliminacion de etiquetas de protocolo); entradas no normalizadas pueden degradar la traduccion.
- Sensibilidad al formato de prompt: los prefijos ` =P= `, ` =N= ` y ` =G= ` y las plantillas exactas (`translate Akkadian to English:` / `transliterate name to English:`) son parte del contrato de uso; desviarse puede afectar al rendimiento.
- Licencia del adaptador CC BY-SA 4.0: obliga a atribucion y a compartir bajo la misma licencia las obras derivadas; el modelo base es Apache-2.0, pero el adaptador impone condiciones adicionales.
- El adaptador no debe fusionarse en bf16 si se busca reproducir exactamente las metricas publicadas: el merge en bf16 reduce la fidelidad (24/32 salidas identicas frente a 32/32).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente por terceros.
- El conjunto de entrenamiento incluye 77.357 filas sinteticas (17,4 % del total) y filas con estados de procedencia GREY o UNMATCHED, lo que puede introducir ruido o sesgos de anotacion.
- No se documentan sesgos conocidos, limitaciones de longitud de contexto ni comportamiento fuera del dominio cuneiforme.

## Enlaces

- Hugging Face: https://huggingface.co/montycrypto/unread-atlas-cuneiform-atf-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- CDLI (Cuneiform Digital Library Initiative): no se proporciona URL en la informacion disponible
- ORACC: no se proporciona URL en la informacion disponible
- Proyecto CuneiformTranslators: no se proporciona URL en la informacion disponible
- ePSD2: no se proporciona URL en la informacion disponible
