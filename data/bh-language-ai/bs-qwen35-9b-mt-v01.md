# BH-Language-AI/bs-qwen35-9b-mt-v01

## Resumen

BS-QWEN35-9B-MT-v01 es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3.5-9B para traduccion bidireccional bosnio-ingles (en→bs y bs→en). Lo desarrolla BH-Language-AI como primer miembro de su coleccion BH-Translate y se publica con licencia Apache-2.0. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no un modelo fusionado ni ficheros GGUF, por lo que requiere descargar y cargar el base Qwen3.5-9B por separado.

El adaptador se entrena con 60.000 pares en↔bs extraidos de OPUS-100 (en concreto del subconjunto `bs-en` depurado de 895.000 pares). La evaluacion en el test held-out de OPUS-100 (1.966 frases) con modo thinking desactivado reporta chrF++ de 35,5 para en→bs y 19,3 para bs→en, cifras que el propio autor califica de cota inferior por el ruido de las referencias de subtitulos. No se publican BLEU porque la version de sacrebleu usada (2.6.0) devuelve 0.0 incluso con frases identicas.

Es relevante ahora por dos motivos: primero, cubre un par linguistico poco atendido (bosnio) con un adaptador ligero sobre un modelo moderno; segundo, el repositorio advierte explicitamente de que es un duplicado byte a byte de `BH-Language-AI/bh-translate-1-9b`, que es el canonico, y que los espejos en GitCode, AtomGit y CSDN pueden no estar actualizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre transformer Qwen/Qwen3.5-9B; el repo solo contiene el adaptador |
| Parametros totales | No disponible para el adaptador (0,1 GB en disco); el base Qwen3.5-9B tiene 9B |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada de Qwen3.5-9B; el autor no la indica) |
| Tipos de cuantizacion | No disponible; el autor indica que un merge + Q8 esta planificado ("merge + Q8 follow") |
| Idiomas soportados | bs (bosnio), en (ingles) |
| Licencia | Apache-2.0 (base y adaptador); datos de entrenamiento con licencias mixtas de OPUS, solo investigacion |
| Formato de pesos | safetensors (PEFT/LoRA); no hay GGUF ni modelo fusionado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 acoplado a Qwen/Qwen3.5-9B (revision `c20223623576`). El entrenamiento se hizo con learning rate 2e-5, 1 epoca, packing de secuencias y 7.500 pasos, en un nodo LUMI-G con GPU MI250X en aproximadamente 1,5 horas. Los datos provienen del dataset `BH-Language-AI/bs-lang-mt-enbs-v01`, construido a partir de OPUS-100 `bs-en` depurado (895k pares) y del que se usaron 60.000 pares. La perdida de entrenamiento fue 1,02 y la de validacion 1,10, con una brecha de 0,08 que el autor interpreta como ausencia de sobreajuste.

No se reporta RLHF ni DPO. El uso requiere dos ajustes criticos en inferencia: (1) desactivar el modo thinking con `enable_thinking=False`, porque en caso contrario el modelo razona en ingles en lugar de traducir; y (2) pasar las cadenas `\nuser\n` y `<|im_start|>` como `stop_strings`, porque sin ellas el modelo continua inventando turnos de dialogo. El autor menciona un "tokenizer de 2026-12-05" como correccion posterior, pero no detalla que cambio introduce.

## Capacidades

- Traduccion bidireccional bosnio↔ingles (en→bs y bs→en) en estilo conversacional.
- Generacion de texto y conversacion, heredadas del base Qwen3.5-9B.
- Integracion como modulo PEFT sobre el base, cargando el adaptador con `PeftModel.from_pretrained`.
- Uso con `AutoProcessor` y `AutoModelForImageTextToText` del base (segun el ejemplo de la model card).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multietapa para este adaptador.
- No se documenta soporte multilingue mas alla de bs y en.

## Casos de uso

- Traduccion de contenido de marketing y web en↔bs: el adaptador traduce frases cortas con decodificacion determinista (`do_sample=False`), adecuado para subtitulos y textos breves como los del corpus de entrenamiento.
- Subtitulado y localizacion de video: el entrenamiento sobre OPUS-100, de predominio subtitulos, encaja con este dominio; requiere fijar las cadenas de parada para no inventar turnos.
- Regionalizacion de interfaces y cadenas de aplicacion: pese a que el corpus es de subtitulos, el modelo puede traducir unidades cortas de UI en batches con prompts tipo "Prevedi sljedeći tekst...".
- Evaluacion interna de modelos: permite comparar chrF++ en un par poco cubierto y medir el efecto de LoRA r16 sobre Qwen3.5-9B.
- Investigacion linguistica sobre bosnio: util para generar borradores de traduccion que luego revisa un hablante nativo, dado que las referencias del test son ruidosas.
- Prototipos de chat bilingue en una aplicacion: combinado con el base y las cadenas de parada, sirve para demos conversacionales controladas.

## Benchmarks y rendimiento

Evaluacion en el test held-out de OPUS-100 (1.966 frases), con modo thinking OFF y corte por `\nuser`:

| Direccion | chrF++ |
|---|---|
| en→bs | 35,5 |
| bs→en | 19,3 |

El autor advierte que las referencias de subtitulos de OPUS-100 son ruidosas (desalineaciones y ekavica en las referencias en→bs mientras el modelo genera ijekavica), por lo que las cifras son una cota inferior y no una afirmacion de estado del arte. El BLEU no se reporta porque sacrebleu 2.6.0 devuelve 0,0 para `corpus_bleu` incluso con frases identicas (bug de esa version). La evaluacion externa limpia en Flores/Tatoeba esta bloqueada por un repositorio con acceso restringido en el Hub, y hay un conjunto dorado de bosnio planificado. No se publica comparativa contra el modelo base en el mismo test (tambien planificada).

## Requisitos de hardware

- El repositorio solo contiene el adaptador (0,1 GB); la VRAM real la determina el base Qwen3.5-9B, cuyos requisitos no se detallan en la informacion disponible.
- Con el base en bfloat16 se recomienda una GPU de 24 GB o superior (p. ej. RTX 4090/A6000) para carga completa; no es un dato del autor, sino una estimacion por tamano.
- No hay versiones GGUF ni cards cuantizadas: no es posible ejecutarlo en CPU con llama.cpp/Ollama sin fusionar el LoRA primero.
- Despliegue soportado: `transformers` + `peft` con `device_map="auto"`, `AutoProcessor` y decodificacion determinista. No se mencionan vLLM, TGI ni latencias/throughput medidos.
- El autor planifica un "merge + Q8 follow" que facilitaria despliegues ligeros; no hay fechas ni detalles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BS-QWEN35-9B-MT-v01 (este) | LoRA r16 sobre Qwen3.5-9B | 0,1 GB adaptador; base 9B | No disponible | chrF++ en→bs 35,5 / bs→en 19,3 (OPUS-100) | Apache-2.0 | HF, repo duplicado de `bh-translate-1-9b` |
| BH-Language-AI/bh-translate-1-9b | LoRA r16 sobre Qwen3.5-9B | No disponible | No disponible | El autor lo declara byte-identico a este | Apache-2.0 | HF, canonico |
| NLLB-200 / M2M-100 o modelos tipo OPUS-MT | Traduccion multilingue | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se han publicado en la informacion disponible resultados de comparativas frente a alternativas en el mismo test.

## Limitaciones y advertencias

- El repositorio es un duplicado byte a byte de `BH-Language-AI/bh-translate-1-9b`; el autor indica que el canonico es aquel y que este se mantiene solo por estabilidad de enlaces. Los espejos (GitCode, CSDN, etc.) pueden no reflejar correcciones como el tokenizer de 2026-12-05.
- Solo contiene adaptador LoRA: no hay modelo fusionado ni GGUF; es obligatorio cargar Qwen/Qwen3.5-9B.
- Si no se desactiva el modo thinking (`enable_thinking=False`), el modelo razona en ingles en vez de traducir.
- Si no se pasan las cadenas de parada `\nuser\n` y `<|im_start|>`, la generacion continua inventando turnos de dialogo.
- El dominio de subtitulos cortos domina el entrenamiento; los textos largos o especializados son mas debiles (el autor remite a una fase 2).
- No hay comparativa contra el base en el mismo test; la evaluacion externa limpia (Flores/Tatoeba) esta bloqueada.
- Los datos de entrenamiento tienen licencias mixtas de los corpora originales de OPUS y se marcan "for research only"; conviene revisar la card del dataset antes de uso comercial pese a que base y adaptador sean Apache-2.0.
- Cifras en→bs y bs→en fuertemente asimetricas (35,5 frente a 19,3); bs→en presenta un rendimiento bajo.
- La model card incluye referencias a benchmarks ajenos (ScreenSpot-Pro, `gama-mandate`) que no son de este adaptador y no deben atribuirse a el.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-mt-v01
- Repositorio canonico (declarado identico): https://huggingface.co/BH-Language-AI/bh-translate-1-9b
- Coleccion BH-Translate: https://huggingface.co/collections/BH-Language-AI/bh-translate
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/bs-lang-mt-enbs-v01
- Benchmark citado en la card (ScreenSpot-Pro, ajeno a este adaptador): DOI 10.5281/zenodo.24732632, repositorio https://github.com/gamai-io/cua
- Evidencia de acciones firmadas citada en la card (ajena): DOI 10.5281/zenodo.24732646
