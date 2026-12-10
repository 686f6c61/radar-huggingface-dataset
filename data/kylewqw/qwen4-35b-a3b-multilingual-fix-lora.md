# Kylewqw/Qwen4-35B-A3B-Multilingual-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LoRA es un adaptador LoRA de pequeno tamano (17,67 MiB, rango 37) publicado por el usuario Kylewqw sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen-texto. El adaptador no anade conocimiento nuevo ni reentrena el modelo: su unico proposito es corregir la fuga multilingue del modelo base, es decir, la aparicion de caracteres chinos simplificados sueltos, empalmes entre sistemas de escritura y palabras en ingles infiltradas en respuestas generadas en mas de 60 idiomas de Asia, Europa y Oriente Medio.

La innovacion tecnica es notable: el adaptador solo modifica la capa de salida final (`output.weight`) y sus pesos se obtienen resolviendo directamente 37 vectores detectores de idioma mediante regresion Ridge sobre las activaciones ocultas del propio modelo, sin descenso de gradiente ni datos de entrenamiento adicionales. Cada detector aplica mascaras de tokens por idioma que reducen la probabilidad de scripts extranjeros y de ingles espurio justo antes del muestreo, preservando intactos el ingles legitimo, el codigo, los prestamos linguisticos intencionados y el rendimiento en MMLU, GSM8K y MMLU-Pro.

El modelo se distribuye en dos formatos matematicamente equivalentes (con alpha igual al rango, escala efectiva 1.0): un fichero GGUF en f16 para su uso como `--lora` en llama.cpp con cualquier cuantizacion, y un adaptador PEFT estandar en bf16 para transformers y vLLM. La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es image-text-to-text, lo que confirma que el modelo base conserva capacidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE multimodal Qwen4-35B-A3B |
| Parametros totales | no disponible (el adaptador pesa 17,67 MiB; el modelo base es 35B-A3B) |
| Parametros activos | no disponible en la informacion proporcionada (el nombre indica A3B, es decir, 3B activos en el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en bf16 (PEFT) y f16 (GGUF); compatible con cualquier cuantizacion GGUF del modelo base |
| Idiomas soportados | 60+ idiomas: coreano, japones, chino, chino tradicional, cantonés, vietnamita, tailandes, indonesio, malayo, tagalo, javanés, sundanés, cebuano, uzbeko, birmano, jemer, lao, hindi, nepalí, maratí, bengalí, asamés, tamil, telugu, malabar, kannada, guyaratí, punyabí, oriya, cingalés, urdu, persa, mongol, kazajo, kirguís, tayiko, tibetano, georgiano, armenio, aleman, frances, espanol, portugues, italiano, neerlandes, polaco, checo, eslovaco, rumano, hungaro, turco, sueco, danes, noruego, finlandes, ruso, ucraniano, bulgaro, serbio, bielorruso, griego, arabe, hebreo e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, bf16) y GGUF (f16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 37 que unicamente afecta a la capa de salida del modelo base (`output.weight`). No se entrena con descenso de gradiente ni con corpus anotado: los pesos se calculan en un solo paso resolviendo 37 vectores detectores de idioma mediante regresion Ridge sobre las activaciones ocultas que el propio modelo Qwen4-35B-A3B genera. Cada uno de esos detectores se asocia a un idioma o familia de escritura y aplica una mascara de tokens que penaliza los caracteres de scripts ajenos y las palabras en ingles no justificadas justo antes de la fase de muestreo.

La version 3.2 del adaptador corrige 1.099 tokens de chino simplificado que se colaban en el detector de chino tradicional (`zh_hant`, rango 35) a traves de variantes codificadas en Big5/HKSCS, penalizandolos ahora a -4,8125, y anade 12 tokens de kana y shinjitai con la misma penalizacion. Al mismo tiempo preserva el uso valido de caracteres tradicionales y cantonéses sueltos (por ejemplo `晒`, `庄`, `么`, `肴`) a 0,0, penalizando solo los compuestos simplificados. La version 3.1 habia reforzado la supresion de ingles en ruso, ucraniano, bulgaro, kazajo y griego (reduccion del 94% de palabras inglesas sueltas en cirilico, de 69 a 4), eliminado caracteres arcaicos eslavonicos del detector cirilico y bloqueado los 9 tokens de glifo roto (U+FFFD) en todos los idiomas. La version 3.0 introdujo la correccion de fugas de ingles en 18+ idiomas de escritura latina mediante 8 detectores europeos dedicados mas un rango latino compartido, reduciendo las fugas en aleman del 30,2% al 11,9% de respuestas (de 2,82 a 0,64 por cada 1.000 palabras) y mejorando la perplejidad del aleman un 0,84%.

## Capacidades

- Correccion de fuga multilingue: elimina caracteres chinos simplificados sueltos, empalmes entre sistemas de escritura y palabras en ingles infiltradas en mas de 60 idiomas.
- Deteccion por idioma y escritura: 36 detectores especificos mas un rango latino compartido que cubren Asia Oriental, Sudeste Asiatico, Asia Meridional, Asia Central y Occidental, Europa latina, Europa cirilica y griega, y Oriente Medio.
- Preservacion de capacidades del modelo base: mantiene intacto el rendimiento en MMLU, GSM8K y MMLU-Pro segun la model card.
- Preservacion de ingles y codigo: el ingles legitimo, los terminos tecnicos, los prestamos linguisticos intencionados y el codigo generado no se ven afectados.
- Soporte multimodal heredado: el pipeline declarado es image-text-to-text, por lo que conserva las capacidades de vision del modelo base.
- Compatibilidad con tool calling y agentes: heredada del modelo base Qwen4-35B-A3B, no modificada por el adaptador.
- Integracion con llama.cpp: el fichero GGUF funciona como `--lora` sobre cualquier cuantizacion GGUF del modelo base.
- Integracion con transformers y vLLM: el adaptador PEFT en bf16 se carga de forma estandar.

## Casos de uso

- Atencion al cliente multilingue en produccion: el adaptador elimina las fugas de caracteres chinos y de ingles espurio en respuestas generadas en tailandes, vietnamita, arabe o polaco, lo que reduce las quejas por respuestas con mezcla de escrituras y mejora la percepcion de calidad en mercados no angloparlantes.
- Localizacion de producto en 60+ idiomas: al preservar el vocabulario nativo y penalizar solo el ingles no justificado, el modelo resulta adecuado para generar textos de interfaz, correos y documentacion en idiomas de Asia y Europa sin que aparezcan terminos en ingles no deseados.
- Generacion de contenido para comunidades de chino tradicional y cantonés: el detector `zh_hant` corregido en v3.2 evita que se cuelen compuestos simplificados como `手机` o `网站` en textos destinados a Taiwan o Hong Kong, manteniendo el uso valido de caracteres tradicionales y expresiones cantonesas.
- Traduccion y postedicion automatica: el adaptador reduce los empalmes entre sistemas de escritura en cirilico (ruso, ucraniano, bulgaro) y en escrituras indicas, lo que disminuye la necesidad de reglas de limpieza posteriores en pipelines de traduccion automatica.
- Asistentes conversacionales para mercados emergentes: idiomas como birmano, jemer, lao, cingalés o tibetano tienen pocos modelos que los cubran con calidad; este adaptador corrige las fugas que el modelo base presenta en esas escrituras, lo que lo hace util para desplegar asistentes en dichos mercados.
- Investigacion en interpretabilidad: al estar construido con regresion Ridge sobre activaciones ocultas, el adaptador sirve como caso de estudio de control de la capa de salida mediante vectores detectores, util para investigar como se representan los idiomas en el espacio latente de un MoE.
- Despliegue en entornos con recursos limitados: al pesar solo 17,67 MiB, el adaptador se puede anadir a cualquier despliegue existente de Qwen4-35B-A3B sin incrementar de forma apreciable los requisitos de VRAM ni la latencia.

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks para el adaptador. Indica cualitativamente que el rendimiento en MMLU, GSM8K y MMLU-Pro se mantiene intacto, y aporta metricas de eficacia de la correccion: reduccion de fugas de ingles en aleman del 30,2% al 11,9% de respuestas (de 2,82 a 0,64 por cada 1.000 palabras), reduccion del 94% de palabras inglesas sueltas en cirilico (de 69 a 4) y mejora de la perplejidad del aleman del 0,84%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 17,67 MiB, por lo que el requisito real de VRAM lo determina el modelo base Qwen4-35B-A3B, no el LoRA.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; depende de la cuantizacion elegida y del numero de parametros activos (3B segun el nombre).
- GPU recomendadas: no disponible en la informacion proporcionada; al ser un MoE con 3B activos, es probable que quepa en GPUs de consumo con cuantizacion agresiva, pero no se confirma en la model card.
- Despliegue: llama.cpp (fichero GGUF como `--lora` sobre cualquier cuantizacion), transformers y vLLM (adaptador PEFT en bf16).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador de 17,67 MiB sobre 35B-A3B | no disponible | LoRA correctivo | Apache 2.0 | Corrige fugas multilingues sin reentrenar |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | MoE multimodal | Apache 2.0 | Modelo base sin correccion de fugas |
| Adaptadores LoRA multilingues convencionales | Variable | no disponible | LoRA entrenado | Variable | Requieren datos de entrenamiento y descenso de gradiente |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador solo corrige la fuga multilingue en la capa de salida; no mejora el conocimiento, el razonamiento ni la calidad linguistica del modelo base.
- La correccion se basa en mascaras de tokens por idioma, por lo que puede penalizar ocasionalmente prestamos linguisticos legitimos o terminos tecnicos en ingles que el detector considere no justificados.
- Los detectores cubren 60+ idiomas, pero la cobertura no es universal: idiomas fuera de la lista no se benefician de la correccion.
- El modelo base puede presentar sesgos y alucinaciones propios de un LLM de gran escala; el adaptador no los mitiga.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un particular, no el equipo oficial de Qwen; conviene validar el comportamiento en el dominio concreto antes de usarlo en produccion.
- No se han publicado resultados de benchmarks estandar del adaptador, solo metricas internas de reduccion de fugas.
- El modelo base es multimodal (image-text-to-text), pero la model card no detalla el impacto del adaptador en tareas de vision.

## Enlaces

- Hugging Face: https://huggingface.co/Kylewqw/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Writeup y demo interactiva: https://lost.plus/qwen4-lora?lang=en
- Writeup en coreano: https://lost.plus/qwen4-lora
- Discusion con creditos a @StevenFace (v3.2): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/7
- Discusion con creditos a @AVTamara (v3.1): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
