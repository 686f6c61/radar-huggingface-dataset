# LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA

## Resumen

Qwen3.8-Flash-Next Multilingual Fix LoRA es un adaptador PEFT de rango 29 publicado por el usuario LPFchan sobre el modelo base Qwen/Qwen3.8-Flash-Next (familia `qwen4_exp` / `qwen4exp`, arquitectura MoE). No es un modelo completo: es un ajuste de la capa de salida (`lm_head` / `output.weight`) que corrige fugas de escritura entre idiomas, elimina la aparicion no deseada de hanzi simplificado en contextos de otras lenguas y reduce las filtraciones de palabras en ingles en generaciones que deberian estar integramente en el idioma solicitado.

El adaptador cubre 29 grupos de escritura que agrupan mas de 60 idiomas, desde Asia Oriental y Sudoriental hasta Asia Meridional, Europa (latin, cirilico y griego) y Oriente Medio (arabe y hebreo). Segun la model card, el ajuste se obtiene con un pipeline de regresion Ridge en forma cerrada sobre las activaciones de `result_norm` del modelo base, sin entrenamiento adicional por gradiente, y con un coste de latencia practicamente nulo en inferencia.

La relevancia actual del adaptador es doble: por un lado, aborda un problema recurrente en modelos multilingues grandes (la contaminacion cruzada de escrituras y el sesgo hacia el ingles); por otro, se distribuye en dos formatos (GGUF `f16` de 13,88 MiB para `llama.cpp` y adaptador PEFT `bf16` para `transformers`/`vLLM`), lo que facilita su integracion en despliegues existentes del modelo base sin reentrenar ni reempaquetar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre la capa de salida de un transformer MoE (modelo base Qwen3.8-Flash-Next) |
| Parametros totales | 7.275.520 (adaptador LoRA); el modelo base no declara su numero de parametros en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en `bf16` (PEFT) y `f16` (GGUF); compatible con cuantizaciones del base: `UD-IQ2_XS`, `UD-IQ3_XXS`, `UD-IQ4_XS`, `Q4_K_XL`, `Q8_0`, `BF16` |
| Idiomas soportados | 60+ idiomas en 29 grupos de escritura: coreano, japones, chino tradicional y cantonés, tailandes, vietnamita, indonesio, malayo, tagalo, javanes, sundanés, cebuano, uzbeko, birmano, jemer, lao, hindi, nepalí, maratí, bengalí, asamés, tamil, telugu, malayalam, canarés, guyaratí, panyabí, oriya, cingalés, urdu, persa, mongol, kazajo, kirguís, tayiko, tibetano, georgiano, armenio, aleman, frances, espanol, portugues, italiano, neerlandes, polaco, checo, rumano, hungaro, turco, sueco, danes, noruego, fines, ruso, ucraniano, bulgaro, serbio, bielorruso, griego, arabe, hebreo e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (PEFT, `bf16`) y `GGUF` (`f16`) |

## Arquitectura y entrenamiento

El adaptador modifica exclusivamente la proyeccion de salida del modelo base (`result_norm -> output.weight`), con `hidden_size = 2560` y un vocabulario de 248.320 tokens. La actualizacion de pesos se define como ΔW_out = B·A, donde A es una matriz de 29 × 2560 obtenida mediante regresion Ridge multiclase en forma cerrada (λ = 3000, N = 2.133) sobre activaciones de `result_norm` de Qwen3.8-Flash-Next, y B es una matriz de 248.320 × 29 que aplica mascaras de logits por grupo de escritura. El rango y el alpha son ambos 29, por lo que la escala efectiva es 1.0.

El entrenamiento no usa descenso de gradiente: la matriz A se calcula analiticamente y las mascaras de B son deterministas. Las validaciones cruzadas de 5 pliegues reportan AUROC OOF entre 0,99967 y 1,00000 en los 29 grupos. Los controles de anclaje a cero muestran activacion media maxima de 0,0064 para `ctrl_zh_cn` (chino simplificado) y de 0,0271 para `ctrl_en_code` (ingles y codigo), lo que segun el autor preserva ambos dominios. Las mascaras aplican penalizaciones de -4,8 logits a hanzi ajenos y bytes UTF-8 invalidos, -3,6 a letras y marcas Unicode no nativas, y -1,8 a palabras en minuscula en ingles como amortiguacion suave.

## Capacidades

- Correccion de fuga entre escrituras: evita que el modelo base emita hanzi simplificado en respuestas en japones, chino tradicional, cantonés u otros idiomas no CJK.
- Preservacion de la escritura nativa en 29 grupos: hangul, hiragana y katakana, JIS X 0213, Big5 y hanzi tradicional de Hong Kong, tailandes, vietnamita con diacriticos, escrituras indias, cirilico, griego, arabe, hebreo, entre otras.
- Reduccion de filtraciones de palabras en ingles en generaciones que deberian ser integramente en el idioma solicitado.
- Preservacion de ingles y codigo: el control `ctrl_en_code` se pondera 6× para evitar degradacion en esos dominios.
- Compatibilidad con el pipeline `image-text-to-text` del modelo base (segun el campo `pipeline_tag`).
- Integracion con `llama.cpp` mediante `--lora` sobre cualquier cuantizacion GGUF del base.
- Integracion con `transformers` y `vLLM` mediante el adaptador PEFT estandar.
- Sin latencia adicional en inferencia: el adaptador solo altera la capa de salida.
- Soporte de tool calling, agentes y razonamiento multi-paso: heredado del modelo base, no documentado de forma especifica en la informacion disponible.

## Casos de uso

- Atencion al cliente multilingue en Asia Oriental: el adaptador evita que respuestas en japones o chino tradicional incluyan caracteres simplificados, lo que resulta critico para la percepcion de calidad en mercados de Taiwan, Hong Kong y Japon.
- Localizacion de productos para el sudeste asiatico: despliegue sobre Qwen3.8-Flash-Next con cuantizacion `Q4_K_XL` en `llama.cpp` para generar contenido en tailandes, vietnamita, indonesio, malayo y tagalo sin contaminacion de escrituras vecinas.
- Generacion de documentacion tecnica en hindi, bengali, tamil y otras lenguas indias: el adaptador mantiene la escritura nativa (devanagari, bengali, tamil, etc.) y reduce la aparicion de terminos en ingles no deseados.
- Traduccion y transcripcion para mercados europeos: cubre latin extendido, cirilico y griego, adecuado para pipelines de traduccion automatica en aleman, frances, espanol, portugues, italiano, polaco, ruso, ucraniano, griego, entre otros.
- Asistentes conversacionales en arabe y hebreo: la preservacion de escrituras perso-arabiga y hebrea evita mezclas con caracteres latinos o de otras tradiciones.
- Investigacion en interpretabilidad multilingue: el diseno del adaptador (regresion Ridge en forma cerrada sobre `result_norm`) permite estudiar como se codifican las escrituras en la capa de salida de un MoE de gran escala.
- Despliegue en produccion sobre `vLLM`: el adaptador PEFT `bf16` se carga como LoRA estandar sobre el modelo base sin reempaquetar pesos, lo que simplifica la actualizacion de un servicio ya en marcha.
- Sistemas de moderacion y filtrado linguistico: las mascaras de logits documentadas pueden servir de referencia para construir clasificadores de escritura o detectores de fuga entre idiomas.

## Benchmarks y rendimiento

La model card no reporta benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos cuantitativos publicados son las metricas internas del adaptador:

| Metrica | Resultado |
|---|---|
| AUROC OOF (5 pliegues), 29 grupos | 0,99967 – 1,00000 |
| AUROC `eu_latin` | 0,99998 |
| AUROC `eu_cyrl` | 1,00000 |
| AUROC `el` | 0,99991 |
| AUROC `ar` | 0,99996 |
| AUROC `he` | 1,00000 |
| AUROC `ko` | 0,99967 |
| AUROC `ja` | 0,99999 |
| AUROC `zh_hant` | 1,00000 |
| AUROC `th` | 1,00000 |
| Activacion media maxima `ctrl_zh_cn` | 0,0064 |
| Activacion media maxima `ctrl_en_code` | 0,0271 |
| Tamano del adaptador | 13,88 MiB |
| Rango LoRA | 29 |
| Alpha | 29 (escala efectiva 1.0) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: despreciable (13,88 MiB en `bf16` o `f16`); el requisito dominante es el del modelo base Qwen3.8-Flash-Next, no documentado en la informacion disponible.
- GPU recomendadas: dependen del modelo base; para un MoE de gran escala se requeririan A100, H100 o H200, aunque la informacion disponible no confirma el tamano del base.
- GPU de consumo: el adaptador en si cabe en cualquier GPU; la viabilidad de ejecutar el base en una RTX 4090 u otra GPU de consumo depende de la cuantizacion elegida (`UD-IQ2_XS` es la mas agresiva documentada) y del tamano real del modelo base, no disponible.
- Opciones de despliegue: `llama.cpp` (con `--lora` sobre cualquier GGUF del base), `transformers` con PEFT, `vLLM` con soporte LoRA. No se documenta soporte explicito para Ollama ni TGI en la informacion disponible.
- Latencia: el autor afirma latencia adicional nula, ya que el adaptador solo modifica la capa de salida. No se publican cifras de throughput.
- Almacenamiento: el repositorio ocupa 0,0 GB segun Hugging Face; el adaptador pesa 13,88 MiB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA | LoRA sobre `lm_head` | 7.275.520 (adaptador) | no disponible | Apache 2.0 | Corrige fugas entre 29 grupos de escritura; 13,88 MiB |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre `lm_head` | no disponible | no disponible | no disponible | Mismo pipeline Ridge; base Qwen4-35B-A3B; vocabulario identico (248.320 tokens) |
| Qwen/Qwen3.8-Flash-Next | Modelo base MoE | no disponible | no disponible | no disponible | Sin correccion de fuga entre escrituras |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar Qwen3.8-Flash-Next como base; no puede usarse por si solo.
- La correccion se limita a la capa de salida (`lm_head`); no modifica el razonamiento interno ni las representaciones intermedias, por lo que no corrige errores semanticos, factuales o de estilo.
- Las metricas AUROC reportadas son internas del autor y no han sido verificadas de forma independiente; deben tratarse con cautela hasta que existan evaluaciones externas.
- El adaptador esta disenado para forzar la escritura nativa; en contextos mixtos (por ejemplo, citas textuales en otro idioma o codigo con identificadores no ASCII) podria penalizar caracteres legitimos, aunque la amortiguacion de ASCII y el control `ctrl_en_code` mitigan este riesgo.
- No se documentan sesgos especificos del adaptador; los sesgos del modelo base no se abordan en la informacion disponible.
- Riesgo de alucinacion: inherente al modelo base; el adaptador no lo reduce.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales que deben verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan limitaciones de longitud de contexto ni de idiomas concretos mas alla de los 29 grupos cubiertos; los idiomas fuera de esa lista no reciben correccion.

## Enlaces

- Hugging Face: https://huggingface.co/LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Adaptador precedente: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Write-up del pipeline: https://lost.plus/qwen4-lora
