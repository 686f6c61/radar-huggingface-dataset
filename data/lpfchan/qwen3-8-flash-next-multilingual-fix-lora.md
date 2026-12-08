# LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA

## Resumen

Qwen3.8-Flash-Next Multilingual Fix LoRA es un adaptador PEFT de tipo LoRA desarrollado por LPFchan que corrige el problema de filtracion multilingue del modelo base Qwen/Qwen3.8-Flash-Next. El modelo base tiende a introducir caracteres chinos simplificados (hanzi), empalmes entre sistemas de escritura y palabras en ingles sueltas dentro de respuestas generadas en mas de 60 idiomas de Asia, Europa y Oriente Medio. Este adaptador resuelve ese defecto sin reentrenar el modelo base.

La innovacion principal es el metodo de construccion: no requiere entrenamiento por descenso de gradiente ni datos de ajuste fino. El adaptador solo modifica la capa de salida final (`output.weight`) y los 37 vectores de deteccion de idioma se resuelven directamente mediante regresion Ridge sobre las activaciones ocultas del propio modelo. Cada detector aplica mascaras de tokens por idioma que reducen la probabilidad de escrituras extranas y palabras en ingles justo antes del muestreo.

El adaptador ocupa 17,71 MiB en formato f16 (GGUF) o bf16 (PEFT), con rango 37 y escala efectiva 1.0. Se distribuye en dos formatos matematicamente identicos: un fichero GGUF para llama.cpp y un adaptador PEFT estandar para transformers y vLLM. La version actual es la v3.2, que corrige 1.099 tokens de chino simplificado filtrados en chino tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer MoE del modelo base Qwen3.8-Flash-Next |
| Parametros totales | 9.282.560 (adaptador); modelo base no disponible |
| Parametros activos | no disponible (el modelo base es MoE segun tags, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (GGUF), bf16 (PEFT); compatible con cualquier cuantizacion GGUF del modelo base |
| Idiomas soportados | 60+ idiomas: coreano, japones, chino, chino tradicional, cantonés, vietnamita, tailandes, indonesio, malayo, tagalo, javanes, sondanes, cebuano, birmano, jemer, lao, hindi, nepalí, maratí, bengalí, asamés, tamil, télugu, malabar, canarés, guyaratí, punyabí, oriya, cingalés, urdu, persa, mongol, kazajo, kirguís, tayiko, uzbeko, tibetano, georgiano, armenio, aleman, frances, espanol, portugues, italiano, neerlandes, polaco, checo, eslovaco, rumano, hungaro, turco, sueco, danes, noruego, finlandes, ruso, ucraniano, bielorruso, bulgaro, serbio, griego, arabe, hebreo, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT bf16), GGUF (f16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 37 que modifica unicamente la capa de proyeccion de salida (`output.weight`) del modelo base. Qwen3.8-Flash-Next comparte con Qwen4-35B-A3B el mismo vocabulario de 248.320 tokens (0 discrepancias) y la misma ruta de proyeccion `result_norm -> output.weight`, con `hidden_size = 2560`. El adaptador se construye descomponiendo esa proyeccion en 37 vectores de deteccion de idioma, resueltos en un solo paso mediante regresion Ridge sobre las activaciones ocultas del propio modelo, sin descenso de gradiente ni corpus de ajuste fino.

Cada uno de los 36 detectores de idioma (mas un rango latin compartido) aplica mascaras de tokens especificas por idioma que reducen la ponderacion de escrituras extranas y de palabras en ingles sueltas inmediatamente antes del muestreo. La version v3.0 introdujo 8 detectores dedicados a lenguas latinas europeas y un rango latin compartido, eliminando las filtraciones de ingles en los 68 prompts de evaluacion latinos (0 fugas de hanzi, 0 evasiones, 8/8 controles limpios). La v3.1 reforzo la supresion de ingles (-3.2 en minusculas, -2.4 en Titlecase) para ruso, ucraniano, bulgaro, kazajo y griego, elimino caracteres arcaicos eslavonicos eclesiasticos del detector cirilico y bloqueo los 9 tokens de glifo roto (U+FFFD) en los 36 rangos. La v3.2 corrigio 1.099 tokens de chino simplificado filtrados en chino tradicional (rango 35), amortiguando 1.087 tokens simplificados de uso cotidiano y 12 tokens de kana y shinjitai que se colaban por variantes arcaicas de codigos Big5/HKSCS, manteniendo intactos `晒`, `庄`, `么` y `肴`/`菜肴`/`佳肴`.

## Capacidades

- Correccion de filtracion multilingue: elimina caracteres hanzi simplificados, empalmes entre sistemas de escritura y palabras en ingles sueltas en mas de 60 idiomas.
- Preservacion de escrituras nativas: mantiene hangul, hiragana/katakana con kanji JIS X 0213, hanzi tradicional Big5 y HK, devanagari, bengali, tamil, télugu, malabar, canarés, guyaratí, gurmukhi, oriya, cingalés, perso-arabe, cirilico, tibetano, georgiano, armenio, griego, arabe y hebreo.
- Preservacion de vocabulario nativo: protege todas las palabras nativas reales (proteccion `zipf_L`) y los prestamos y terminos tecnicos en ingles intencionados.
- Capacidad multimodal heredada del modelo base: el pipeline es image-text-to-text, por lo que el adaptador se aplica sobre un modelo que procesa imagen y texto.
- Compatibilidad con tool calling, razonamiento multietapa y generacion de codigo: se mantienen intactos el ingles y la salida de codigo del modelo base.
- Chino simplificado bajo demanda: el adaptador no elimina el chino simplificado cuando el usuario lo solicita explicitamente.
- Doble formato de despliegue: GGUF para llama.cpp con cualquier cuantizacion y PEFT para transformers y vLLM.

## Casos de uso

- Atencion al cliente multilingue en Asia-Pacifico: el adaptador evita que un modelo desplegado en tailandes, vietnamita o birmano introduzca caracteres hanzi o palabras en ingles sueltas, lo que es critico para la coherencia de respuestas automaticas en produccion.
- Localizacion de contenido para mercados europeos: para aleman, frances, espanol, portugues, italiano, neerlandes, polaco o checo, el adaptador amortigua las filtraciones de ingles en prosa (a -2.4) sin tocar los prestamos tecnicos legitimos, adecuado para generar documentacion y marketing localizados.
- Traduccion y transcripcion en indico: cubre hindi, nepalí, maratí, bengali, asamés, tamil, télugu, malabar, canarés, guyaratí, punyabí, oriya, cingalés y urdu con preservacion de escritura nativa, util para plataformas de soporte en India y Asia del Sur.
- Generacion de codigo y documentacion tecnica: al mantener intactos el ingles y la salida de codigo, el adaptador puede integrarse en pipelines de CI/CD y asistentes de programacion sin degradar la calidad del codigo generado.
- Chino tradicional para Taiwan y Hong Kong: la correccion v3.2 de 1.099 tokens simplificados filtrados en `zh_hant` lo hace adecuado para productos dirigidos a mercados que exigen escritura tradicional estricta (Big5/HKSCS).
- Procesamiento de documentos con imagen y texto: al heredar el pipeline image-text-to-text del modelo base, sirve para extraer y describir contenido de imagenes en idiomas de Oriente Medio (arabe, hebreo) o Asia Central (mongol, kazajo, tibetano) sin contaminacion de escrituras extranas.
- Despliegue en entornos con recursos limitados: el adaptador de 17,71 MiB se puede cargar como `--lora` en llama.cpp junto a cualquier cuantizacion GGUF del modelo base, sin necesidad de reentrenar ni duplicar pesos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coste de capacidad (KL) | 0,00467 (+0,43 % PPL) |
| Perplejidad en aleman | -0,17 % (mejora) |
| Perplejidad en coreano | -0,58 % (mejora) |
| Prompts latinos de evaluacion | 68 prompts, 0 fugas de hanzi, 0 evasiones, 8/8 controles limpios |
| Deriva en v3.2 | `lora_a` y los otros 36 rangos de idioma identicos bit a bit a v3.1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: 17,71 MiB en f16 o bf16; despreciable frente a los pesos del modelo base.
- VRAM total: determinada por el modelo base Qwen3.8-Flash-Next y su cuantizacion; no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles para el modelo base; el adaptador en si no impone requisitos adicionales.
- Compatibilidad con GPU de consumo: depende del modelo base; el adaptador GGUF de 17,71 MiB puede cargarse en llama.cpp con cualquier cuantizacion, incluidas las que caben en GPU de consumo.
- Opciones de despliegue: llama.cpp (fichero GGUF con `--lora`), transformers y vLLM (adaptador PEFT en `peft/`).
- Latencia y throughput: no disponibles; el coste de capacidad medido es KL 0,00467 (+0,43 % PPL), lo que sugiere un impacto minimo en calidad, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next Multilingual Fix LoRA (este) | 9.282.560 (adaptador) | no disponible | LoRA rango 37 sobre capa de salida, regresion Ridge | Apache 2.0 | Hugging Face, 326 descargas, 11 likes |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | no disponible | no disponible | Mismo metodo, re-probado sobre otro modelo base | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | MoE multimodal sin correccion multilingue | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del modelo base: el adaptador solo funciona sobre Qwen/Qwen3.8-Flash-Next; no es transferible a otros modelos.
- Alcance limitado a la capa de salida: solo modifica `output.weight`; no corrige problemas de razonamiento, conocimiento o alineacion del modelo base.
- Cobertura de 60+ idiomas pero no universal: los idiomas fuera de la lista de 36 detectores no reciben correccion.
- Riesgo de sobre-supresion: aunque la proteccion `zipf_L` preserva palabras nativas y prestamos tecnicos, la amortiguacion de ingles (-2.4 en Titlecase, -3.2 en minusculas para lenguas cirilicas y griego) podria afectar a terminos tecnicos en ingles no contemplados.
- Chino simplificado: se mantiene bajo demanda, pero en contextos donde el modelo base derive hacia simplificado sin peticion explicita, la correccion depende del detector `zh_hant`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.8-Flash-Next tiene su propia licencia que debe verificarse por separado.
- Sin benchmarks estandar publicados: no hay datos de MMLU, HumanEval o GSM8K para evaluar el impacto en capacidades generales mas alla del KL medido.
- Riesgo de alucinacion: heredado del modelo base; el adaptador no lo mitiga.

## Enlaces

- Hugging Face: https://huggingface.co/LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Writeup y demo interactiva (ingles): https://lost.plus/qwen4-lora?lang=en
- Writeup y demo interactiva (coreano): https://lost.plus/qwen4-lora
- Adaptador hermano Qwen4-35B-A3B: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusion v3.1 (credito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Discusion v3.2 (credito a @StevenFace): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/7
