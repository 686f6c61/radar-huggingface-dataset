# LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LoRA es un adaptador LoRA de bajo rango (rank 37, 17,67 MiB en bf16/f16) desarrollado por LPFchan sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos. El adaptador resuelve un problema concreto de "fuga multilingue": la aparicion de caracteres chinos simplificados, empalmes entre sistemas de escritura y palabras en ingles colandose en las respuestas generadas en mas de 60 idiomas de Asia, Europa y Oriente Medio.

La innovacion tecnica clave es que no requiere entrenamiento por descenso de gradiente. El LoRA solo modifica la capa de salida final (`output.weight`) y sus 37 vectores detectores de idioma se calculan directamente mediante regresion de Ridge sobre las activaciones ocultas del propio modelo. Cada detector aplica mascaras de tokens por idioma que reducen suavemente el peso de scripts extranjeros y de ingles no deseado justo antes del muestreo.

Su relevancia actual radica en que ofrece una correccion quirurgica y ligera (menos de 18 MiB) para un fallo muy visible en produccion multilingue, sin degradar capacidades generales como MMLU, GSM8K o MMLU-Pro, y con formatos listos para usar tanto en llama.cpp (GGUF) como en transformers/PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 37) sobre modelo base MoE Qwen4-35B-A3B; solo modifica `output.weight` |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de 17,67 MiB |
| Parametros activos | 3.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (f16 para el LoRA, compatible con cualquier cuantizacion del modelo base); bf16 en formato PEFT |
| Idiomas soportados | Mas de 60 idiomas: coreano, japones, chino (tradicional y cantonés), vietnamita, tailandes, indonesio, malayo, tagalo, javanes, sondanes, cebuano, uzbeco, birmano, jemer, lao, hindi, nepalí, maratí, bengalí, asamés, tamil, télugu, malabar, canarés, guyaratí, panyabí, odia, cingalés, urdu, persa, mongol, kazajo, kirguís, tayiko, tibetano, georgiano, armenio, aleman, frances, espanol, portugues, italiano, neerlandes, polaco, checo, eslovaco, rumano, hungaro, turco, sueco, danes, noruego, finlandes, ruso, ucraniano, bulgaro, serbio, bielorruso, griego, arabe, hebreo e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, bf16) y GGUF (f16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 37 con `alpha = rank = 37` (escala efectiva 1,0) que unicamente modifica la capa de salida (`output.weight`) del modelo base Qwen4-35B-A3B. La construccion de los pesos no emplea entrenamiento tradicional: los 37 vectores detectores de idioma se resuelven en un solo paso mediante regresion de Ridge sobre las activaciones ocultas del propio modelo, sin descenso de gradiente ni datos de ajuste fino. Cada detector aplica mascaras de tokens especificas por idioma que atenuan scripts extranjeros y palabras en ingles sueltas antes del muestreo.

La version 3.2 incorpora 36 detectores de idioma mas un rango latino compartido (`pan_latin_en`), cubriendo mas de 60 idiomas. Entre las mejoras destacadas: la correccion de 1.099 tokens de chino simplificado que se colaban en chino tradicional (variantes Big5/HKSCS con codepoints Kangxi arcaicos, atenuados a -4,8125), la supresion reforzada de ingles en ruso, ucraniano, bulgaro, kazajo y griego (-3,2 en minusculas / -2,4 en Titlecase, reduciendo las fugas de ingles en cirilico un 94%), y el bloqueo de los 9 tokens de glifo roto (U+FFFD) en todos los idiomas. Las dos versiones distribuidas (GGUF f16 y PEFT bf16) son matematicamente identicas.

## Capacidades

- Generacion de texto multilingue en mas de 60 idiomas con supresion de fugas de scripts extranjeros.
- Razonamiento y conocimiento general preservados (MMLU, GSM8K, MMLU-Pro sin degradacion segun el autor).
- Generacion de codigo intacta: el ingles tecnico, nombres de marca y terminos tecnicos se mantienen.
- Procesamiento image-text-to-text (heredado del pipeline del modelo base).
- Capacidad de interpretabilidad: los detectores de idioma son vectores explicitos derivados de activaciones, auditables.
- Preservacion de vocabulario nativo: palabras validas en chino tradicional, cantonés, latin con diacriticos y demas scripts se mantienen a delta 0,0.
- Compatibilidad con llama.cpp via `--lora` y con transformers/PEFT (requiere fusionar en `lm_head` para vLLM).

## Casos de uso

- Atencion al cliente multilingue en Asia y Europa: el adaptador elimina la fuga de caracteres chinos simplificados y palabras en ingles en respuestas en coreano, japones, tailandes o aleman, lo que mejora la percepcion de calidad en conversaciones multi-turno con usuarios nativos.
- Localizacion de contenido editorial: traduccion y redaccion en mas de 60 idiomas sin empalmes de scripts, adecuado para medios que publican en chino tradicional, cantonés, hindi o arabe y necesitan coherencia tipografica.
- Generacion de codigo en produccion: al preservar el ingles tecnico y el codigo sin alteraciones, el modelo puede integrarse en pipelines de CI/CD para generar documentacion o comentarios en el idioma del desarrollador sin mezclar terminos en ingles no deseados.
- Asistentes para mercados emergentes: cobertura de idiomas de Asia del Sur (devanagari, bengali, tamil, télugu) y Asia Central (kazajo, kirguís, tibetano) con scripts nativos preservados, util para despliegues en regiones con baja representacion en modelos generales.
- Sistemas de moderacion y clasificacion multilingue: la supresion de glifos rotos (U+FFFD) y de fugas de ingles reduce el ruido en pipelines de analisis de texto en produccion.
- Investigacion en interpretabilidad: los 37 vectores detectores derivados de activaciones sirven como caso de estudio para tecnicas de control de salida sin entrenamiento, replicables en otros modelos MoE.
- Traduccion automatica asistida: el modelo mantiene prestamos linguisticos intencionales y terminos tecnicos mientras elimina ingles accidental, lo que reduce la postedicion necesaria en flujos de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las capacidades en MMLU, GSM8K y MMLU-Pro se mantienen intactas, y reporta metricas internas de reduccion de fugas (por ejemplo, fugas de ingles en aleman de 30,2% a 11,9% de respuestas; fugas en cirilico reducidas un 94%, de 69 a 4 palabras), pero no se proporcionan puntuaciones numericas de benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B y de su cuantizacion (el adaptador anade solo 17,67 MiB).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: llama.cpp con `--lora` y cualquier cuantizacion GGUF del modelo base; transformers con PEFT (fusionar en `lm_head` antes de usar vLLM).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de correccion multilingue sobre modelos MoE de ~35B).

## Limitaciones y advertencias

- El adaptador solo corrige fugas de scripts y de ingles; no mejora la calidad linguistica intrinseca del modelo base en idiomas de baja representacion.
- La atenuacion de tokens puede afectar, en casos limite, a prestamos linguisticos legitimos o terminos tecnicos en ingles que el usuario desee conservar; el autor indica que el ingles intencional se preserva, pero conviene validar en el dominio concreto.
- El modelo base Qwen4-35B-A3B puede presentar sesgos y alucinaciones propios de los LLM; el LoRA no los mitiga.
- La longitud de contexto no esta documentada en la informacion disponible; debe consultarse la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen4-35B-A3B.
- El recuento de parametros del adaptador no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Para vLLM es necesario fusionar el adaptador en `lm_head` antes del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Writeup y demo interactiva: https://lost.plus/qwen4-lora?lang=en
- Version en coreano del writeup: https://lost.plus/qwen4-lora
- Discusion PR #7 (auditoria Big5/HKSCS): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/7
- Discusion #4 (fugas en cirilico): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
