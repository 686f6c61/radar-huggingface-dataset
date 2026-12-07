# jamespetts/yue2-1980s-two-tone-ska-lora

## Resumen

`jamespetts/yue2-1980s-two-tone-ska-lora` es un adaptador LoRA de tipo NAR (non-autoregressive, es decir, la etapa de renderizado acústico) para el modelo de generacion musical YuE2, desarrollado por el usuario jamespetts. Su objetivo declarado era empujar el renderizador de YuE2 hacia la textura de produccion del ska britanico de dos tonos de principios de los anos 80 (The Specials, The Selecter, The Beat, Madness): guitarra en contratiempo, organo burbujeante, bajo caminante, seccion de metales, bateria seca y ajustada con rimshot, y voces britanicas con eco slapback.

El modelo es relevante hoy principalmente como caso de estudio negativo: el propio autor lo ha marcado como **deprecated** en la model card. Tras pruebas A/B controladas con semilla fija y prompt identico, concluyo que los adaptadores NAR entrenados con `ComfyUI-YuE2-Trainer` no producen cambio audible de estilo ni de timbre en escalas 1.0-2.0, y que cualquier desplazamiento de genero observado proviene del prompt que guia la etapa AR de YuE2, no de estos pesos. La causa es arquitectonica: la etapa AR de YuE2 fija melodia, armonia, ritmo y aproximadamente el 95% de la identidad instrumental y vocal antes de que se ejecute la etapa NAR.

El repositorio ocupa 0.2 GB y contiene pesos en dos formatos (unfused para el motor audio.cpp y fused para ComfyUI), ademas del workflow de entrenamiento exacto. Se distribuye bajo licencia CC BY-NC 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre la etapa NAR (decoder acustico) de YuE2; el modelo base YuE2 combina una etapa AR (generacion de score ABC opcional y stream de tokens semanticos MERT-v2 a 25 Hz con vocabulario de 32.768 codigos) y una etapa NAR de renderizado |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es YuE2-3B, ~3.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; el base se reparte como BF16) |
| Idiomas soportados | No disponible como campo estructurado; el entrenamiento uso caption en ingles y voces britanicas |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors en dos variantes: `yue2_1980s_two_tone_ska_unfused.safetensors` (layout del motor audio.cpp) y `yue2_1980s_two_tone_ska_comfy-fused.safetensors` (fused nativo de ComfyUI) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente a la etapa NAR de YuE2, que es la que convierte el stream de tokens semanticos generado por la etapa AR en audio. Segun la model card, la etapa AR produce primero el score ABC opcional y una secuencia de tokens semanticos MERT-v2 a 25 Hz (vocabulario de 32.768 codigos); esos tokens ya fijan melodia, armonia, ritmo, fraseo, arreglo y aproximadamente el 95% de la identidad instrumental y vocal. Un LoRA NAR solo puede modificar el renderizado (timbre, textura, sensacion de produccion), no el plan compositivo.

El entrenamiento se realizo con `ComfyUI-YuE2-Trainer` (preset `nar_attn_mlp`) sobre `yue2_3b_bf16.safetensors`, el repack de Comfy-Org del modelo `m-a-p/YuE2-3B`. El corpus fueron 19 tomas (~54 minutos) de ska de dos tonos generado por IA por el propio autor (6 canciones y 13 tomas alternativas; se excluyo una cancion por ser salida de Suno v6 que no lograba el estilo y se elimino un duplicado byte a byte). Configuracion: clips de 8 segundos, rank/alpha 16, `adamw_8bit`, scheduler coseno, warmup 50, 2000 pasos, caption_dropout 0.1, `t_sampling=uniform`, semilla 20261107, guardado cada 200 pasos. Tiempo de pared: 27:02 en una RTX 2080 Ti de 11 GB (0.77 s/it). La conversion de fused a unfused se hizo con un un-fuse de bloques sin perdida y plegado alpha/rank, con round-trip verificado byte a byte (392/392 tensores).

La innovacion tecnica mas destacable es, ironicamente, el diagnostico del fallo: el trainer usaba 100% de codec dropout (solo caption de estilo, letras vacias, cero tokens semanticos), mientras que la inferencia de YuE2 en todos los modos, incluido `cot=off`, alimenta el stream completo de tokens semanticos AR a la etapa NAR (`cot=off` solo suprime la notacion ABC). Esa discrepancia entre regimen de entrenamiento e inferencia explica la ausencia de efecto audible.

## Capacidades

- Generacion de audio musical condicionada por prompt de estilo y letra, heredada del modelo base YuE2.
- El adaptador pretendia aportar textura de produccion de ska britanico de dos tonos de los anos 80 (guitarra skank, organo shuffle, bajo caminante, stabs de metales, bateria seca con rimshot, voces con slapback).
- Trigger word `twotone`, pensada para colocarse al inicio del prompt de estilo.
- Dos formatos de pesos para dos motores distintos: audio.cpp (unfused) y ComfyUI (fused).
- Capacidad de tool calling, function calling, agentes, vision, audio de entrada o modo thinking: no disponible (es un adaptador de generacion musical, no un LLM).
- Capacidades multilingues: no disponibles como tales; el caption de entrenamiento esta en ingles.

## Casos de uso

- Estudio de caso sobre limites arquitectonicos de LoRA en pipelines AR+NAR: sirve para documentar por que un adaptador NAR-only no puede transferir estilo en YuE2 y por que hace falta un LoRA AR o AR+NAR conjunto.
- Auditoria de herramientas de entrenamiento: el repositorio incluye el workflow exacto (`yue2-nar-lora-train-ska.json`) y el diagnostico del defecto del trainer (codec dropout al 100% frente a inferencia con tokens semanticos), util para revisar otros adaptadores del mismo ecosistema.
- Reproduccion de experimentos: con semilla, configuracion y corpus documentados, permite replicar el entrenamiento en una GPU de 11 GB y verificar la ausencia de efecto audible.
- Referencia de conversion de formatos: el round-trip fused a unfused verificado byte a byte (392/392 tensores) sirve como ejemplo de conversion sin perdida entre ComfyUI y audio.cpp.
- Generacion de ska de dos tonos con YuE2: el resultado practico recomendado por el autor es omitir estos pesos y poner `twotone` y descriptores de ska britanico de principios de los 80 directamente en el prompt de estilo.
- Docencia sobre evaluacion de adaptadores: la escalera de evaluacion con semilla fija y score anclado (diferencias de energia de senal del 17,4%, 9,4% y 3,0% entre pasos 600/1200/1800 y el EMA final) es un ejemplo metodologico de A/B controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card incluye unicamente una evaluacion subjetiva y una escalera de diferencia de senal:

| Medicion | Resultado |
|---|---|
| Diferencia de energia de senal frente al EMA final, paso 600 | 17,4% (correlacion 0,985) |
| Diferencia de energia de senal frente al EMA final, paso 1200 | 9,4% (correlacion 0,9955) |
| Diferencia de energia de senal frente al EMA final, paso 1800 | 3,0% |
| Cambio audible de estilo a escala 1.0-2.0 | Ninguno (segun pruebas A/B controladas) |
| Cambio a escala 4.0 | Tinte leve de reverb/EQ |
| Cambio a escala 8.0 | Colapso en ruido |
| Tiempo de entrenamiento | 27:02 en RTX 2080 Ti 11 GB (0,77 s/it) |
| Tiempo de merge en audio.cpp | ~55 s al inicio de sesion (196 tensores) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; el modelo base YuE2-3B en BF16 requiere del orden de 6-8 GB solo para pesos, mas overhead de activaciones y del pipeline AR+NAR.
- GPU recomendadas: el autor entreno en una RTX 2080 Ti de 11 GB; para inferencia del base conviene una GPU con al menos 11-12 GB de VRAM, como RTX 2080 Ti, RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, el adaptador en si ocupa 0,2 GB y el entrenamiento cupo en 11 GB; la inferencia del base depende del motor y la cuantizacion.
- Opciones de despliegue: motor audio.cpp (`yue2.nar_lora` y `yue2.nar_lora_scale` en `server.json`, o parametros `-NarLora`/`-NarScale` en `generate.ps1`) y ComfyUI con `LoraLoaderModelOnly` sobre el checkpoint nativo YuE2.
- Latencia y throughput: no disponibles; el unico dato medido es el merge de ~55 s al inicio de sesion en audio.cpp.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| jamespetts/yue2-1980s-two-tone-ska-lora | LoRA NAR sobre YuE2-3B | Adaptador (base ~3B) | No disponible | CC BY-NC 4.0 | Deprecated por el autor |
| jamespetts/yue2-1980s-eurodisco-lora | LoRA NAR sobre YuE2-3B | Adaptador (base ~3B) | No disponible | No disponible | Usado por el autor como control en las pruebas A/B |
| m-a-p/YuE2-3B | Modelo base AR+NAR de generacion musical | ~3B | No disponible | No disponible en la informacion | Activo, origen del repack Comfy-Org |
| Comfy-Org/YuE2 | Repack BF16 del base para ComfyUI | ~3B | No disponible | No disponible en la informacion | Activo, base de este adaptador |

## Limitaciones y advertencias

- **Modelo deprecated**: el autor desaconseja explicitamente su uso para transferencia de estilo; no produce cambio audible a escalas 1.0-2.0 y colapsa en ruido a 8.0.
- **Limitacion arquitectonica**: un LoRA NAR-only no puede reescribir los tokens semanticos de la etapa AR, que ya fijan melodia, armonia, ritmo y ~95% de la identidad instrumental y vocal. Para transferencia de estilo real en YuE2 hace falta un LoRA AR o AR+NAR conjunto.
- **Defecto del trainer**: `ComfyUI-YuE2-Trainer` entrena con 100% de codec dropout, mientras que la inferencia siempre alimenta tokens semanticos a la etapa NAR (`cot=off` solo suprime ABC), lo que invalida las afirmaciones de su README sobre aprendizaje de estilo, instrumentacion y timbre vocal.
- **Licencia no comercial**: CC BY-NC 4.0 restringe el uso comercial de los pesos y de las obras derivadas; revisar obligaciones de atribucion.
- **Sesgos**: no documentados; el corpus de entrenamiento son 19 tomas de musica generada por IA por un unico autor, lo que limita diversidad y puede introducir sesgos de estilo y produccion.
- **Riesgo de alucinacion**: no aplica en el sentido de LLM, pero si en cuanto a fidelidad estilistica: el modelo puede no reproducir el estilo prometido.
- **Idioma**: caption y evaluacion en ingles; no hay datos sobre comportamiento en otros idiomas.
- **Caveat de produccion**: el merge inicial de ~55 s en audio.cpp puede interpretarse erroneamente como un cuelgue; ademas, cargar los pesos sin el trigger `twotone` fusiona deltas que ninguna condicion guia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamespetts/yue2-1980s-two-tone-ska-lora
- LoRA de control 1980s Eurodisco: https://huggingface.co/jamespetts/yue2-1980s-eurodisco-lora
- Modelo base (repack Comfy-Org): https://huggingface.co/Comfy-Org/YuE2
- Modelo base original: https://huggingface.co/m-a-p/YuE2-3B
- Trainer utilizado: https://github.com/Starnodes2024/ComfyUI-YuE2-Trainer
- Paper referenciado en los tags (arXiv:2503.08638): https://arxiv.org/abs/2503.08638
