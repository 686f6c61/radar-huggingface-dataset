# BahamutRU/Qwen4-35B-A3B-Multilingual-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LoRA es un adaptador LoRA de muy reducido tamano (17,67 MiB, rango 37) publicado por BahamutRU sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token. El adaptador no anade conocimiento nuevo ni reentrena el modelo: su unico proposito es corregir las fugas multilingues del modelo base, es decir, la aparicion de caracteres chinos simplificados (Hanzi), mezclas de alfabetos y palabras sueltas en ingles dentro de respuestas generadas en mas de 60 idiomas de Asia, Europa y Oriente Medio.

La innovacion tecnica es notable por su planteamiento: en lugar de ajuste fino supervisado, el autor resuelve 37 vectores detectores de idioma mediante regresion Ridge sobre las activaciones ocultas finales del propio modelo base (la capa `result_norm`), sin descenso de gradiente ni datos de entrenamiento. Cada detector se multiplica por una mascara de tokens especifica de idioma que reduce suavemente el peso de alfabetos extranjeros y de palabras inglesas fortuitas justo antes del muestreo. El adaptador solo modifica la capa de salida (`output.weight`), por lo que la decomposicion `ΔW_out = B · A` se aplica exclusivamente ahi.

El modelo resulta relevante para desarrolladores que despliegan Qwen4-35B-A3B en produccion multilingue y necesitan respuestas limpias en idiomas como coreano, japones, tailandes, hindi, arabe o griego, sin sacrificar el rendimiento en ingles, en codigo o en chino simplificado cuando se solicita de forma intencionada. Se distribuye en dos formatos matematicamente equivalentes (GGUF f16 y PEFT bf16) y bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; solo modifica la capa de salida (`output.weight`) |
| Parametros totales | 9.263.616 (adaptador LoRA); modelo base: 35B (A3B) |
| Parametros activos | Modelo base: 3B activos por token (MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | GGUF f16 (adaptador); compatible con cualquier cuantizacion GGUF del modelo base; PEFT en bf16 |
| Idiomas soportados | 60+ idiomas: coreano, japones, chino tradicional (Taiwan, cantonés), vietnamita, tailandes, indonesio, malayo, tagalo, javanes, sundanés, cebuano, birmano, khmer, lao, hindi, nepalí, maratí, bengalí, asamés, tamil, telugu, malabar, canares, guyaratí, punyabí, oriya, cingalés, urdu, persa, mongol, kazajo, kirguís, tayiko, uzbeko, tibetano, georgiano, armenio, aleman, frances, espanol, portugues, italiano, neerlandes, polaco, checo, eslovaco, rumano, hungaro, turco, sueco, danes, noruego, finlandes, ruso, ucraniano, bielorruso, bulgaro, serbio, griego, arabe, hebreo e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, bf16) y GGUF (f16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 37 con `alpha = rank = 37` (escala efectiva 1.0), descompuesto en dos matrices: `A` de dimensiones 37 × 2048, que contiene los 37 detectores de idioma, y `B` de dimensiones 248.320 × 37, que contiene las mascaras de tokens. La matriz `A` se obtiene resolviendo por regresion Ridge los vectores de direccion sobre las activaciones ocultas finales del modelo base, de modo que cada detector se activa cuando el modelo esta generando en ese idioma. Los detectores se anclan a salida 0.0 sobre chino simplificado, prosa en ingles, codigo Python/C++ (240 anclas estrictamente disjuntas) y traducciones de la UE al ingles, garantizando que esas modalidades permanezcan intactas.

La matriz `B` aplica, por cada detector, una mascara que reduce suavemente el peso de tokens pertenecientes a alfabetos extranjeros y de palabras inglesas no intencionadas justo antes del muestreo. No hay entrenamiento supervisado, RLHF ni DPO: el ajuste es puramente analitico y en un solo paso. La version 3.1 incorpora supresion reforzada del ingles (-3,2 en minusculas / -2,4 en Titlecase) para ruso, ucraniano, bulgaro, kazajo y griego, la eliminacion de caracteres arcaicos eslavo-eclesiasticos del detector cirilico y el bloqueo de los 9 tokens de glifo roto (U+FFFD) en todos los idiomas. La version 3.0 habia anadido la correccion de fugas de ingles en 18+ idiomas de escritura latina mediante 8 detectores europeos dedicados y un rango latin compartido.

## Capacidades

- Correccion de fugas multilingues: elimina Hanzi simplificado espurio, empalmes entre alfabetos y palabras inglesas sueltas en mas de 60 idiomas.
- Deteccion de idioma por activacion: 36 detectores especificos mas 1 rango latin compartido, con AUROC fuera de muestra de 0,9999-1,0000 en los 8 grupos europeos latinos y 0,99966 en `pan_latin_en` frente a ingles/codigo.
- Preservacion de la lengua nativa: mantiene intactos los vocabularios y alfabetos nativos (Hangul, Hiragana/Katakana, Hanzi Big5, Devanagari, cirilico, griego, arabe, hebreo, etc.) con `Δ = 0.0`.
- Preservacion de prestamos y terminos tecnicos: mantiene prestamos ingleses intencionados, marcas y terminos tecnicos.
- Preservacion de codigo y de chino simplificado bajo peticion: el anclaje a 0.0 sobre codigo y chino simplificado evita degradar esas salidas.
- Compatibilidad con inferencia multimodal: el pipeline declarado es image-text-to-text, heredado del modelo base.
- Despliegue dual: funciona como `--lora` en llama.cpp con cualquier cuantizacion GGUF y como adaptador PEFT en transformers/vLLM.

## Casos de uso

- Atencion al cliente multilingue en Asia-Pacifico: el adaptador evita que respuestas en tailandes, vietnamita o tagalo se contaminen con Hanzi o palabras inglesas, mejorando la calidad percibida en conversaciones multi-turno sobre el modelo base.
- Localizacion de producto en 60+ idiomas: al preservar alfabetos nativos y vocabularios propios, se puede generar texto en hindi, bengali, tamil o cingales con menor riesgo de mezcla de escrituras, reduciendo la revision manual posterior.
- Generacion de contenido para mercados europeos: los detectores dedicados a aleman, frances, espanol, portugues, italiano, neerlandes, polaco, checo y turco reducen las fugas de ingles (en aleman, de 30,2% a 11,9% de respuestas) manteniendo marcas y terminos tecnicos.
- Traduccion y transcreacion: el anclaje a 0.0 sobre traducciones UE→EN y sobre prosa inglesa permite usar el adaptador en pipelines de traduccion sin degradar la salida cuando el destino es ingles.
- Asistentes para Oriente Medio: los detectores de arabe y hebreo preservan la escritura arabe y hebrea nativa y evitan inserciones de alfabetos ajenos en respuestas de soporte o documentacion.
- Despliegue en produccion con llama.cpp: al ser un GGUF f16 de 17,67 MiB, se puede aplicar como `--lora` sobre cualquier cuantizacion del modelo base sin reentrenar ni cambiar la infraestructura existente.
- Investigacion en interpretabilidad: los detectores lineales resueltos por Ridge sobre activaciones finales sirven como sonda interpretable del estado linguistico interno del modelo, util para estudiar representaciones multilingues.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| AUROC fuera de muestra (8 grupos europeos latinos) | 0,9999-1,0000 |
| AUROC `pan_latin_en` frente a ingles/codigo | 0,99966 |
| Fugas de ingles en aleman (v3.0) | 30,2% → 11,9% de respuestas (2,82 → 0,64 por 1k palabras) |
| Fugas de ingles en otros idiomas latinos europeos (v3.0) | 26,7% → 0/14 |
| Perplejidad en aleman (v3.0) | -0,84% (mejora) |
| Palabras inglesas sueltas en cirilico (v3.1) | 69 → 4 (-94%) |
| Empalmes entre escrituras en cirilico (v3.1) | 6 → 1 |
| Preservacion de ingles justificado (v3.0) | 38/38, 0 evasiones `_word`/`.word` |
| MMLU, GSM8K, MMLU-Pro | sin cambios segun el autor; no se publican cifras concretas |

No se han publicado resultados numericos detallados de MMLU, GSM8K o MMLU-Pro en la informacion disponible; el autor solo afirma que esas capacidades permanecen intactas.

## Requisitos de hardware

- El adaptador en si ocupa 17,67 MiB (GGUF f16 o PEFT bf16), por lo que su huella de memoria es despreciable.
- VRAM de inferencia: determinada por el modelo base Qwen4-35B-A3B (35B totales, 3B activos). No se dispone de cifras especificas de VRAM en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion; dependera de la cuantizacion elegida del modelo base.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion GGUF del modelo base (el adaptador no anade requisitos).
- Opciones de despliegue: llama.cpp (`--lora` con cualquier GGUF), transformers y vLLM (adaptador PEFT).
- Latencia y throughput: no disponibles; el adaptador solo modifica la capa de salida y no altera la arquitectura MoE del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (este) | 9,26M (adaptador) sobre 35B/A3B | no disponible | LoRA de correccion de fugas multilingues via detectores Ridge | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | MoE multimodal sin correccion de fugas | Apache 2.0 | Hugging Face |
| Ajuste fino multilingue convencional (SFT) | tipicamente mayor | depende | Reentrenamiento supervisado | variable | variable |

No se dispone de informacion sobre otros adaptadores comparables de correccion de fugas multilingues; la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- El adaptador solo corrige fugas de escritura y de ingles; no mejora la competencia linguistica real del modelo base en idiomas de bajos recursos.
- No modifica el conocimiento del modelo ni sus capacidades de razonamiento, codigo o matematicas; cualquier limitacion del modelo base persiste.
- La supresion de ingles puede amortiguar prestamos o terminos tecnicos en contextos donde el modelo base los generaria de forma justificada, aunque el autor afirma preservarlos.
- El anclaje a 0.0 sobre chino simplificado implica que la correccion no actua cuando se solicita explicitamente chino simplificado; la cobertura se centra en chino tradicional (Taiwan, cantonés).
- Riesgo de alucinacion: heredado del modelo base; el adaptador no lo mitiga.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B enlazada en la model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere validacion comunitaria limitada; conviene evaluar en el propio pipeline antes de produccion.
- El autor referencia una correccion de la comunidad (@AVTamara) en la version 3.1, lo que indica que versiones previas tenian defectos conocidos; usar siempre la version mas reciente.

## Enlaces

- Hugging Face: https://huggingface.co/BahamutRU/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Writeup y demo interactiva (ingles): https://lost.plus/qwen4-lora?lang=en
- Writeup y demo interactiva (coreano): https://lost.plus/qwen4-lora
- Discusion de la correccion v3.1: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
