# atrezonator/Qwen4-35B-A3B-Multilingual-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LoRA es un adaptador LoRA de bajo rango (rank 37, 17,67 MiB) desarrollado por el usuario atrezonator sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos. Su proposito no es mejorar capacidades generales, sino corregir un problema especifico de fuga multilingue: la aparicion de caracteres chinos simplificados, empalmes entre sistemas de escritura y palabras en ingles sueltas dentro de respuestas generadas en mas de 60 idiomas de Asia, Europa y Oriente Medio.

La innovacion tecnica clave es que el adaptador no se entrena con gradiente descendente ni con datos de ajuste fino. Solo modifica la capa de salida final (`output.weight`), de modo que los 37 vectores detectores de idioma se resuelven de forma analitica mediante regresion Ridge sobre las activaciones ocultas del propio modelo. Cada detector aplica mascaras de tokens por idioma que reducen ligeramente el peso de escrituras extranas y de ingles no deseado justo antes del muestreo.

El adaptador se distribuye en dos formatos matematicamente equivalentes (alpha = rank = 37, escala efectiva 1.0): un GGUF f16 de 17,67 MiB para llama.cpp y un adaptador PEFT en bf16 para transformers. Es relevante ahora porque ofrece una solucion ligera, sin reentrenamiento y sin degradacion apreciable en MMLU, GSM8K o MMLU-Pro para un problema de calidad que afecta a despliegues multilingues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base MoE Qwen4-35B-A3B; solo modifica la capa de salida (`output.weight`) |
| Parametros totales | No disponible para el adaptador (el modelo base se denomina 35B-A3B, pero el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (el modelo base es MoE, segun la denominacion A3B del autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF f16 (17,67 MiB) compatible con cualquier cuantizacion GGUF del modelo base; PEFT en bf16 |
| Idiomas soportados | 60+ idiomas: coreano, japones, chino tradicional, cantonés, vietnamita, tailandes, indonesio, malayo, tagalo, javanes, sundanés, cebuano, uzbeko, birmano, khmer, lao, hindi, nepalí, maratí, bengalí, asamés, tamil, telugu, malayalam, kannada, guyaratí, punyabí, odia, cingalés, urdu, persa, mongol, kazajo, kirguís, tayiko, tibetano, georgiano, armenio, aleman, frances, espanol, portugues, italiano, neerlandes, polaco, checo, eslovaco, rumano, hungaro, turco, sueco, danes, noruego, finlandes, ruso, ucraniano, bulgaro, serbio, bielorruso, griego, arabe, hebreo e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (f16) y PEFT (bf16, safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 37 con alpha igual a 37, lo que da una escala efectiva de 1.0 y hace que las versiones GGUF y PEFT sean matematicamente identicas. A diferencia de un LoRA convencional, no se obtiene mediante entrenamiento supervisado ni RLHF: el autor resuelve directamente 37 vectores detectores de idioma con regresion Ridge sobre las activaciones ocultas del modelo base, en un unico paso y sin datos de ajuste fino. El adaptador solo toca `output.weight`, la capa de proyeccion final hacia el vocabulario, por lo que el resto de pesos del modelo base permanece intacto.

Cada uno de los 36 detectores de idioma (mas un rango latino compartido) aplica mascaras de tokens especificas que reducen el peso de escrituras extranas y de palabras inglesas sueltas antes del muestreo, mientras protegen el vocabulario nativo de cada idioma. La version v3.2 corrige 1.099 tokens de chino simplificado que se colaban en chino tradicional a traves de variantes Big5/HKSCS (caracteres como `体`, `机`, `气`, `与`, `网`, `并`, `复`, `优`, `离`, `构`, `异`, `听`, `惊`, `触`, `怀`), todos ellos amortiguados ahora a -4,8125, preservando usos validos en cantonés y chino tradicional. La v3.1 refuerzo la supresion de ingles en ruso, ucraniano, bulgaro, kazajo y griego (reduccion del 94% en palabras inglesas sueltas en cirilico, de 69 a 4), elimino caracteres arcaicos de cirilico eclesial eslavo y bloqueo los 9 tokens de glifo roto (U+FFFD). La v3.0 anadio correccion de fugas de ingles en 18+ idiomas de escritura latina mediante 8 detectores europeos dedicados y un rango latino compartido, reduciendo las fugas en aleman del 30,2% al 11,9% de las respuestas.

## Capacidades

- Generacion de texto multilingue en mas de 60 idiomas de Asia, Europa y Oriente Medio, con supresion de fugas de chino simplificado, empalmes entre sistemas de escritura y palabras inglesas no deseadas.
- Preserva intacta la salida en ingles y codigo, el chino simplificado cuando se solicita, los prestamos linguisticos y terminos tecnicos intencionados.
- Mantiene las capacidades del modelo base en MMLU, GSM8K y MMLU-Pro, segun el autor.
- Pipeline declarado `image-text-to-text`, lo que indica soporte de entrada multimodal imagen-texto heredado del modelo base.
- Capacidades de razonamiento, codigo y matematicas heredadas del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad de interpretabilidad: los detectores de idioma actuan como vectores interpretables sobre las activaciones ocultas.

## Casos de uso

- Atencion al cliente multilingue en Asia y Europa: el adaptador evita que respuestas en coreano, japones, tailandes o aleman contengan caracteres chinos simplificados o palabras inglesas sueltas, lo que mejora la percepcion de calidad en conversaciones multi-turno con clientes nativos.
- Localizacion de productos y documentacion: al generar contenido en chino tradicional o cantonés, la correccion v3.2 impide que se cuelen caracteres simplificados como `手机` o `网站` en textos destinados a Taiwan o Hong Kong.
- Despliegue en llama.cpp con cuantizaciones GGUF: el archivo GGUF f16 de 17,67 MiB se carga con `--lora` sobre cualquier cuantizacion del modelo base, ideal para entornos con recursos limitados que ya usan llama.cpp.
- Integracion en pipelines de transformers y vLLM: el adaptador PEFT en bf16 se fusiona en `lm_head` antes de servir con vLLM, permitiendo corregir la fuga multilingue sin cambiar la infraestructura de inferencia.
- Generacion de codigo y documentacion tecnica en idiomas no ingleses: el adaptador protege el codigo y los terminos tecnicos en ingles mientras elimina palabras inglesas accidentales en el texto en prosa, util para equipos que documentan en cirilico, arabe o indic.
- Investigacion en interpretabilidad: los 37 vectores detectores resueltos por regresion Ridge sobre activaciones ocultas sirven como caso de estudio de control de salida sin entrenamiento, replicable en otros modelos MoE.
- Sistemas de traduccion y resumen multilingue: al reducir empalmes entre sistemas de escritura (por ejemplo, cirilico con latin o hanzi simplificado con kana), mejora la coherencia de traducciones automaticas en idiomas de Asia Central y del Sur.

## Benchmarks y rendimiento

El autor indica que el adaptador preserva las capacidades del modelo base en MMLU, GSM8K y MMLU-Pro, pero no se publican cifras concretas de estos benchmarks en la informacion disponible. Los unicos datos cuantitativos aportados son metricas internas de fuga multilingue:

| Metrica | Antes | Despues |
|---|---|---|
| Fugas de ingles en aleman (% de respuestas) | 30,2% | 11,9% |
| Fugas de ingles en aleman (por 1k palabras) | 2,82 | 0,64 |
| Fugas de ingles en otras lenguas latinas europeas | 26,7% | 0/14 |
| Palabras inglesas sueltas en cirilico (ruso, ucraniano, bulgaro, kazajo, griego) | 69 | 4 |
| Empalmes de escritura mixta en cirilico | 6 | 1 |
| Tokens de chino simplificado filtrados en chino tradicional (v3.2) | 1.099 | 0 (amortiguados a -4,8125) |
| Perplejidad en aleman | linea base | -0,84% (mejora) |
| Preservacion de ingles intencionado | 38/38 | 38/38 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) con cifras numericas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B (35B totales, 3B activos) y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el adaptador GGUF anade solo 17,67 MiB sobre el modelo base cuantizado.
- Opciones de despliegue: llama.cpp (formato GGUF con `--lora` sobre cualquier cuantizacion), transformers con PEFT (formato bf16) y vLLM (fusionando el adaptador en `lm_head` antes de servir).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es especifico del modelo base Qwen/Qwen4-35B-A3B y no se han publicado comparativas con otros adaptadores o modelos de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA rank 37 (17,67 MiB) sobre base 35B-A3B | No disponible | No disponible (cifras de fuga multilingue en tabla anterior) | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador solo modifica la capa de salida (`output.weight`); no corrige problemas de razonamiento, conocimiento o generacion de codigo del modelo base.
- Las cifras de mejora en fugas multilingue son metricas internas del autor y no han sido verificadas de forma independiente.
- El recuento de parametros del modelo base no esta verificado, segun la propia informacion de Hugging Face; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de la denominacion 35B-A3B.
- La cobertura de idiomas depende de los 36 detectores y del rango latino compartido; los idiomas no listados en la tabla de cobertura no estan protegidos.
- El adaptador puede amortiguar tokens validos en casos limite; la v3.2 corrige especificamente usos validos en cantonés y chino tradicional, pero no hay garantia para todos los idiomas.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; heredado del modelo base.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales conocidas para uso comercial.
- Para vLLM es necesario fusionar el adaptador en `lm_head` antes de servir; no se describe el procedimiento exacto en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/atrezonator/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Writeup y demo interactiva (ingles): https://lost.plus/qwen4-lora?lang=en
- Writeup y demo interactiva (coreano): https://lost.plus/qwen4-lora
- Discusion sobre la correccion Big5/HKSCS (v3.2): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/7
- Discusion sobre la correccion de cirilico (v3.1): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
