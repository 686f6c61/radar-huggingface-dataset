# ai-mirror/Qwen4-35B-A3B-Multilingual-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LoRA es un adaptador LoRA de correccion multilingue para el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. El adaptador lo desarrollo originalmente LPFchan y este repositorio es un espejo publicado por ai-mirror. Resuelve un problema muy concreto: la fuga de caracteres chinos simplificados, mezclas de alfabetos y palabras sueltas en ingles que el modelo base introduce al generar en mas de 60 idiomas de Asia, Europa y Oriente Medio.

La innovacion tecnica es notable: el LoRA no se entrena con descenso de gradiente ni con datos de ajuste fino. Solo modifica la capa de salida (`output.weight`) y calcula directamente 37 vectores detectores de idioma mediante regresion Ridge sobre las activaciones ocultas del propio modelo. Cada detector aplica mascaras de tokens por idioma que reducen el peso de alfabetos extranos y de ingles espurio justo antes del muestreo. El adaptador pesa 17,67 MiB en rango 37, con escala efectiva 1,0 (`alpha = rank = 37`).

La relevancia actual esta en que permite corregir el sesgo multilingue de un modelo grande sin reentrenar ni degradar sus capacidades en MMLU, GSM8K o MMLU-Pro, y sin tocar la salida en ingles ni en codigo. Se distribuye en dos formatos matematicamente identicos: un GGUF f16 para llama.cpp y un adaptador PEFT en bf16 para transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 9.263.616 (adaptador); modelo base 35B |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF f16 (adaptador); compatible con cualquier cuantizacion GGUF del modelo base |
| Idiomas soportados | 60+ idiomas (36 detectores + 1 rango latin compartido): coreano, japones, chino tradicional, cantonés, vietnamita, tailandes, indonesio, malayo, tagalo, javanes, sundanés, cebuano, birmano, jemer, lao, hindi, nepalí, maratí, bengalí, asamés, tamil, telugu, malabar, canarés, guyaratí, punyabí, oriya, cingalés, urdú, persa, mongol, kazajo, kirguís, tayiko, uzbeko, tibetano, georgiano, armenio, aleman, frances, espanol, portugues, italiano, neerlandes, polaco, checo, eslovaco, rumano, hungaro, turco, sueco, danes, noruego, finlandes, ruso, ucraniano, bulgaro, serbio, bielorruso, griego, arabe, hebreo e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT bf16) y GGUF (f16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 37 que solo actua sobre la capa de salida del modelo base. No hay entrenamiento supervisado ni RLHF: los pesos se obtienen resolviendo un sistema de regresion Ridge sobre las activaciones ocultas del propio Qwen4-35B-A3B, de modo que cada uno de los 37 vectores funciona como un detector de idioma. En tiempo de inferencia, cada detector aplica una mascara de tokens que penaliza alfabetos ajenos y palabras en ingles no intencionadas antes del muestreo, con deltas calibrados por idioma (por ejemplo, `-4.8125` para los 1.099 tokens simplificados filtrados en chino tradicional).

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, con capacidades multimodales (pipeline image-text-to-text) y soporte de mas de 60 idiomas. El adaptador conserva intactas las capacidades del base en MMLU, GSM8K y MMLU-Pro, y mantiene sin cambios el ingles, el codigo, los prestamos linguisticos intencionados y el chino simplificado cuando se solicita explicitamente.

## Capacidades

- Correccion de fuga multilingue: elimina caracteres chinos simplificados sueltos, mezclas de alfabetos y palabras en ingles espurias en mas de 60 idiomas.
- Preservacion de vocabulario nativo: mantiene intactos hangul, hiragana/katakana, hanzi tradicional Big5/HKSCS, devanagari, alfabetos del sudeste asiatico, cirilico, perso-arabe, tibetano, georgiano y armenio.
- Supresion selectiva de ingles: reduce palabras en ingles no intencionadas en ruso, ucraniano, bulgaro, kazajo y griego un 94% (de 69 a 4 palabras por cada 1.000), y en aleman del 30,2% al 11,9% de respuestas.
- Capacidades heredadas del modelo base: generacion de texto, razonamiento, codigo, matematicas, vision (image-text-to-text) y tool calling.
- Soporte de agentes y razonamiento multi-paso a traves del modelo base.
- Compatibilidad con llama.cpp (via `--lora`) y con transformers/vLLM (via PEFT).
- Interpretabilidad: los detectores de idioma son vectores explicitos y auditables.

## Casos de uso

- Atencion al cliente multilingue en Asia-Pacifico: el adaptador evita que las respuestas en tailandes, vietnamita o indonesio se contaminen con hanzi o palabras en ingles, lo que mejora la calidad percibida en centros de contacto con clientes de multiples paises.
- Localizacion de productos en 60+ idiomas: util para pipelines de traduccion automatica donde el modelo base filtraba caracteres chinos simplificados en salidas en chino tradicional o japones, un error critico en entornos de Taiwan o Hong Kong.
- Generacion de contenido para mercados europeos: con la correccion v3.0, las respuestas en aleman, frances, espanol o italiano reducen las filtraciones de ingles sin perder terminos tecnicos ni marcas.
- Despliegue en produccion con llama.cpp: el GGUF de 17,67 MiB se carga como `--lora` sobre cualquier cuantizacion del modelo base, lo que permite corregir el sesgo multilingue sin reentrenar ni duplicar el modelo.
- Investigacion en interpretabilidad: los 37 vectores detectores son un caso de estudio de control de salida mediante regresion Ridge sobre activaciones, replicable en otros modelos.
- Sistemas de soporte tecnico en cirilico (ruso, ucraniano, kazajo): la supresion reforzada de ingles reduce las mezclas de alfabetos de 6 a 1 por respuesta, lo que mejora la legibilidad en documentacion tecnica.
- Traduccion de documentacion legal o medica en chino tradicional: la correccion de 1.099 tokens simplificados en Big5/HKSCS evita errores de registro en textos formales de Taiwan y Hong Kong.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el adaptador conserva las capacidades del modelo base en MMLU, GSM8K y MMLU-Pro, pero no aporta cifras concretas. Si se documentan metricas de reduccion de fugas: en cirilico, las palabras en ingles espurias bajan de 69 a 4 por cada 1.000 (94% de reduccion) y las mezclas de alfabetos de 6 a 1; en aleman, las respuestas con filtracion de ingles pasan del 30,2% al 11,9% (de 2,82 a 0,64 por cada 1.000 palabras); en otras lenguas latinas europeas, de 26,7% a 0 de 14 casos.

## Requisitos de hardware

- El adaptador en si ocupa 17,67 MiB, por lo que su VRAM adicional es despreciable.
- El modelo base Qwen4-35B-A3B (35B totales, 3B activos) requiere VRAM segun cuantizacion: aproximadamente 20-24 GB en 4 bits, 40-48 GB en 8 bits y 70 GB o mas en bf16.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU para bf16; en consumer, RTX 4090 (24 GB) puede ejecutar cuantizaciones de 4 bits del modelo base.
- Opciones de despliegue: llama.cpp con `--lora` (formato GGUF), transformers y vLLM con el adaptador PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | 9,26M (adaptador) sobre 35B | no disponible | LoRA de correccion | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | MoE multimodal | apache-2.0 | Hugging Face |
| Alternativas de correccion multilingue equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores de correccion multilingue en la informacion proporcionada.

## Limitaciones y advertencias

- La correccion se limita a la capa de salida; no modifica el razonamiento interno del modelo base, por lo que persisten los sesgos propios de Qwen4-35B-A3B.
- El adaptador esta disenado para el modelo base exacto Qwen/Qwen4-35B-A3B; no es portable a otras variantes sin recalcular los detectores.
- La supresion de ingles puede penalizar prestamos linguisticos no previstos en algunos dominios tecnicos, aunque la model card indica que se preservan marcas y terminos intencionados.
- Riesgo de alucinacion heredado del modelo base; el adaptador no lo mitiga.
- La licencia apache-2.0 se hereda del modelo base, pero conviene verificar la licencia del repositorio original de LPFchan antes de uso comercial.
- Este repositorio es un espejo con 0 descargas y 0 likes; la fuente autoritativa es LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA.
- No se han publicado datos de latencia, throughput ni benchmarks estandar en la informacion disponible.

## Enlaces

- Repositorio espejo: https://huggingface.co/ai-mirror/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorio original: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Writeup y demo interactivo: https://lost.plus/qwen4-lora?lang=en
- Version en coreano del writeup: https://lost.plus/qwen4-lora
- Discusion v3.1 (credito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Discusion v3.2 (credito a @StevenFace, PR #7): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/7
