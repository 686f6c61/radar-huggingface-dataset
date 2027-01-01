# barryallen16/futo-ml4-tanglish

## Resumen

`futo-ml4-tanglish` es un ajuste fino (LoRA) del modelo de lenguaje `ml4_q6_k.gguf` que FUTO Keyboard emplea para prediccion de siguiente palabra y autocorreccion en teclados Android. Lo publica el usuario `barryallen16` en Hugging Face y esta especializado en Tanglish (tamil escrito con alfabeto latino) e ingles, orientado a un uso personal. El problema que resuelve es doble: mejorar la prediccion en un dominio linguistico que el modelo base no cubre bien y mantener las capacidades de autocorreccion nativas del teclado FUTO.

Se distribuye en formato GGUF con dos variantes: `ml4_tanglish_q6_k.gguf` (30,7 MB, recomendada para importar en el movil) y `ml4_tanglish_f16.gguf` (73,5 MB, punto de control fusionado para reentrenar o recuantizar). El modelo base tiene 8 capas, dimension 512, FFN 1024, 8 cabezas y vocabulario de 15.008 tokens con SentencePiece en modo inverted-space. El ajuste se hizo con LoRA de rango 16 sobre capas de atencion y MLP, dejando congelados `embed_tokens` y `lm_head` para preservar el esquema de mezcla de pulsaciones `<CHAR_A..Z>` del teclado.

Es relevante porque muestra un flujo completo de personalizacion on-device de un modelo de teclado: la perplejidad de siguiente palabra baja de 1201,0 a 25,7 en el split de evaluacion y la de autocorreccion con error tipografico pasa de 66,9 a 7,3, conservando las claves de metadatos `keyboardlm.*` y el tokenizador extendido byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, 8 capas, dim 512, FFN 1024, 8 cabezas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K y F16 |
| Idiomas soportados | Tanglish (tamil romanizado) e ingles (segun la model card) |
| Licencia | other |
| Formato de pesos | GGUF (`ml4_tanglish_q6_k.gguf`, `ml4_tanglish_f16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 8 capas con dimension oculta 512, capas feed-forward de 1024, 8 cabezas de atencion y vocabulario de 15.008 tokens tokenizado con SentencePiece en modo inverted-space. Parte del modelo `futo-org/android-keyboard-ml4` de FUTO Keyboard y conserva intactos sus metadatos `keyboardlm.*` y el array `keyboardlm.ext_tokenizer_data` (474.468 bytes, `UINT8`).

El ajuste emplea LoRA con `r=16` y `lora_alpha=32` aplicado solo a capas de atencion y MLP; `embed_tokens` y `lm_head` quedan congelados para no alterar la mezcla de pulsaciones `<CHAR_A..Z>` que usa el teclado. El dataset consta de 24.162 ejemplos de chat personal y de autocorreccion sintetica con el formato `<XBU>/<CHAR_*>/<XBC>/<XEC>`, mas 2.500 ejemplos de replay en ingles de `Salesforce/wikitext`, entrenados durante 3 epocas. La evaluacion se hizo sobre una particion cronologica reservada del 10 % y el repo incluye `eval_metrics.json` con las metricas antes y despues.

## Capacidades

- Prediccion de siguiente palabra y de siguientes tres candidatos para tecleo predictivo.
- Autocorreccion con preservacion de la palabra correcta (`autocorrect preserve`) y correccion de errores tipograficos (`autocorrect typo`).
- Generacion de texto de dominio restringido al formato de teclado (etiquetas `<XBU>`, `<CHAR_*>`, `<XBC>`, `<XEC>`).
- Manejo de Tanglish (tamil romanizado) e ingles como idiomas principales.
- Compatibilidad con `endpoints_compatible` segun los tags del repo.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Teclado predictivo en Android con FUTO Keyboard: se copia `ml4_tanglish_q6_k.gguf` al telefono y se importa desde Ajustes -> Idiomas y modelos -> Gestor de modelos -> Importar; el modelo conserva exactamente las claves `keyboardlm.*` y el tokenizador extendido del base, por lo que el teclado lo carga sin cambios.
- Autocorreccion de mensajes en Tanglish: el modelo aprende a corregir errores tipograficos y a preservar palabras validas en una lengua romanizada que el modelo base apenas cubre, con perplejidad de 5,5 en preservacion y 7,3 en errores tipograficos tras el ajuste.
- Personalizacion de teclado para un usuario concreto: al entrenarse sobre 24.162 ejemplos de chat personal, reproduce vocabulario, muletillas y patrones de escritura del usuario, util para teclados accesibles o de nicho.
- Investigacion sobre ajuste LoRA de modelos de teclado: los pesos `f16` fusionados (73,5 MB) permiten reentrenar, recuantizar o estudiar tecnicas de adaptacion congelando `embed_tokens`/`lm_head`.
- Base para crear variantes idiomaticas: el pipeline seguido (LoRA r=16 sobre atencion y MLP, replay de `wikitext` en ingles, 3 epocas) sirve de plantilla para otros idiomas romanizados con el mismo modelo base.
- Evaluacion de cuantizacion Q6_K frente a F16 en despliegue movil: la model card ofrece una comparacion con 250 ejemplos por split donde la perdida Q6_K frente a F16 es inferior a 0,002 en todas las tareas, lo que permite validar la cuantizacion para produccion en el telefono.

## Benchmarks y rendimiento

Evaluacion completa sobre el checkpoint fusionado F32/F16 y particion cronologica reservada del 10 %:

| Split | Base Top-1 / Top-3 / ppl | Ajustado Top-1 / Top-3 / ppl |
|---|---|---|
| Siguiente palabra (`lm`, 19.562 tokens) | 16,8 % / 23,1 % / 1201,0 | 42,4 % / 57,2 % / 25,7 |
| Autocorreccion preservar (11.701 tokens) | 31,3 % / 47,3 % / 53,2 | 63,8 % / 78,8 % / 5,5 |
| Autocorreccion error tipografico (11.354 tokens) | 30,1 % / 45,2 % / 66,9 | 57,9 % / 74,4 % / 7,3 |
| Control en ingles (`wikitext-2`, 7.390 tokens) | 19,9 % / 38,0 % / 164,2 | 39,4 % / 52,9 % / 38,4 |

Comprobacion de cuantizacion F16 frente a Q6_K (250 ejemplos por split):

| Split | F16 loss / Top-1 / Top-3 | Q6_K loss / Top-1 / Top-3 |
|---|---|---|
| Siguiente palabra (`lm`) | 3,0569 / 45,12 % / 59,53 % | 3,0595 / 45,03 % / 59,56 % |
| Autocorreccion preservar | 1,6767 / 64,87 % / 79,02 % | 1,6778 / 64,45 % / 79,00 % |
| Autocorreccion error tipografico | 1,8833 / 60,07 % / 75,25 % | 1,8846 / 59,99 % / 75,35 % |

## Requisitos de hardware

- VRAM para inferencia: al tratarse de modelos GGUF de 30,7 MB (Q6_K) y 73,5 MB (F16) de pesos, el consumo en memoria es minimo; la cifra concreta de VRAM no esta disponible.
- GPU recomendadas: no disponible; el diseno esta pensado para ejecucion en CPU movil dentro de FUTO Keyboard, por lo que cualquier CPU ARM moderna basta y no requiere GPU.
- Cabe en GPU consumer: si, cualquier GPU consumer puede cargar estos pesos, aunque su uso previsto es on-device en un telefono.
- Opciones de despliegue: importacion directa en FUTO Keyboard (la via documentada); al ser un GGUF de familia llama deberia poder cargarse con runtimes compatibles con GGUF, aunque no esta documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `futo-ml4-tanglish` | no disponible (pesos Q6_K 30,7 MB, F16 73,5 MB) | no disponible | ppl 25,7 en siguiente palabra, 5,5 en autocorreccion preservar | other | Hugging Face, GGUF |
| `futo-org/android-keyboard-ml4` | no disponible (pesos Q6_K en torno a 30 MB) | no disponible | ppl 1201,0 en siguiente palabra; ppl 53,2 en preservar | no disponible | Hugging Face, GGUF |
| Otros teclados predictivos open source | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado sobre 24.162 ejemplos de chat personal y datos sinteticos; su dominio es estrecho y puede sobreajustarse al habla del usuario concreto, con riesgo de predicciones sesgadas hacia su vocabulario.
- El control en ingles (`wikitext-2`) mejora respecto al base pero parte de la perdida de capacidades generales del modelo original; su uso fuera de tareas de teclado es limitado.
- La licencia aparece como `other` sin texto de condiciones en la informacion disponible; antes de cualquier uso comercial o redistribucion debe revisarse la licencia tanto de este repo como la del modelo base `futo-org/android-keyboard-ml4`.
- El modelo conserva exactamente las claves `keyboardlm.*` y el `keyboardlm.ext_tokenizer_data` del base; modificar esos campos de forma inadvertida romperia la mezcla de pulsaciones `<CHAR_A..Z>` en FUTO Keyboard.
- Riesgo de alucinacion: no disponible, pero al ser un modelo de 8 capas y 512 de dimension con vocabulario de 15.008 tokens no debe emplearse como generador de texto generalista.
- No hay `pipeline_tag` declarado ni idiomas configurados en los metadatos del repo; la informacion de idiomas procede de la model card.
- Los recuentos de parametros del repo no estan verificados y no deben usarse para inferir el tamano real del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/barryallen16/futo-ml4-tanglish
- Modelo base: https://huggingface.co/futo-org/android-keyboard-ml4
- Dataset de replay: https://huggingface.co/datasets/Salesforce/wikitext
- FUTO Keyboard: no disponible
- Paper o blog del ajuste: no disponible
