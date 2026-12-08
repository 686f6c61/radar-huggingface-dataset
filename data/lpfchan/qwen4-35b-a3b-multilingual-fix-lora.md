# LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA

## Resumen

El Qwen4-35B-A3B Multilingual Fix LoRA es un adaptador PEFT de bajo rango desarrollado por el usuario LPFchan que corrige los problemas de fuga multilingue del modelo base Qwen/Qwen4-35B-A3B. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para tareas multimodales de imagen-texto. El adaptador resuelve un problema concreto y bien delimitado: la aparicion de caracteres chinos simplificados espurios, mezclas de alfabetos y palabras en ingles aleatorias en las respuestas generadas en mas de 60 idiomas de Asia, Europa y Oriente Medio.

La innovacion principal del adaptador es que no requiere entrenamiento por descenso de gradiente. El LoRA solo modifica la capa de salida final (`output.weight`) y los vectores de deteccion de idioma se resuelven directamente mediante regresion Ridge sobre las activaciones ocultas del propio modelo. Esto da como resultado un adaptador extremadamente compacto de 17,67 MiB con rango 37, que se puede aplicar tanto en formato PEFT (bf16) para transformers y vLLM como en formato GGUF (f16) para llama.cpp.

El adaptador es relevante porque aborda un fallo sistemico de los modelos multilingues de gran escala: la contaminacion cruzada entre idiomas en la generacion. Al preservar intactas las capacidades en ingles, codigo y chino simplificado cuando se solicita, y mantener el rendimiento en MMLU, GSM8K y MMLU-Pro, ofrece una solucion quirurgica sin degradar las capacidades generales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer MoE multimodal |
| Parametros totales | 9.263.616 (adaptador LoRA); modelo base: 35.000 millones |
| Parametros activos | 3.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (GGUF), bf16 (PEFT); compatible con cualquier cuantizacion GGUF del modelo base |
| Idiomas soportados | 60+ idiomas: coreano, japones, chino, cantonés, vietnamita, tailandes, indonesio, malayo, tagalo, javanes, sundanés, cebuano, uzbeco, birmano, jemer, lao, hindi, nepalí, maratí, bengalí, asamés, tamil, telugu, malayalam, kannada, guyaratí, punyabí, oriya, cingalés, urdu, persa, mongol, kazajo, kirguís, tayiko, tibetano, georgiano, armenio, aleman, frances, espanol, portugues, italiano, neerlandes, polaco, checo, eslovaco, rumano, hungaro, turco, sueco, danes, noruego, fines, ruso, ucraniano, bulgaro, serbio, bielorruso, griego, arabe, hebreo, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, bf16), GGUF (f16, 17,67 MiB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 37 que se descompone en dos matrices: A (37 × 2048) y B (248.320 × 37). La matriz A contiene 37 vectores de deteccion de idioma resueltos mediante regresion Ridge sobre las activaciones ocultas finales del modelo base (`result_norm`). Cada vector detector se activa cuando el modelo esta generando texto en un idioma concreto, con valores AUROC fuera de muestra de 0,9999 a 1,0000 para los ocho grupos de lenguas latinas europeas y de 0,99966 para el detector compartido latin-ingles frente a ingles y codigo. La matriz B contiene mascaras de tokens que reducen suavemente el peso de tokens de alfabetos extranos y palabras en ingles espurias justo antes del muestreo.

El entrenamiento no utiliza descenso de gradiente ni datos de ajuste fino. Los detectores se anclan a salida 0,0 en chino simplificado, prosa en ingles, codigo Python y C++ (240 anclas estrictamente disjuntas) y traducciones de la UE al ingles, de modo que esas categorias permanecen inalteradas. La version 3.1 del adaptador incorpora supresion mas fuerte del ingles en ruso, ucraniano, bulgaro, kazajo y griego, eliminando caracteres arcaicos eslavonicos eclesiasticos del detector cirilico y bloqueando los 9 tokens de glifo roto (U+FFFD) en todos los idiomas. La version 3.0 anadio la correccion de fugas de ingles en mas de 18 idiomas de escritura latina mediante ocho detectores europeos dedicados y un rango latin compartido.

## Capacidades

- Correccion de fuga multilingue: elimina caracteres chinos simplificados espurios, mezclas de alfabetos y palabras en ingles aleatorias en las respuestas generadas en mas de 60 idiomas.
- Preservacion de escrituras nativas: mantiene intactos hangul, hiragana/katakana, kanji JIS X 0213, hanzi tradicional Big5 y de Hong Kong, asi como las escrituras y vocabularios nativos de las lenguas cubiertas.
- Preservacion del ingles y codigo: el texto en ingles, el codigo Python y C++ y las traducciones de la UE al ingles permanecen sin modificar.
- Preservacion del chino simplificado: el chino simplificado se genera correctamente cuando se solicita, sin que el adaptador lo suprima.
- Preservacion de prestamos linguisticos: los prestamos del ingles intencionados y los terminos tecnicos se mantienen, incluyendo nombres de marcas.
- Capacidades multimodales heredadas del modelo base: pipeline image-text-to-text, con soporte para entrada de imagen y texto.
- Capacidades de razonamiento y matematicas heredadas: el adaptador declara mantener el rendimiento en MMLU, GSM8K y MMLU-Pro.
- Soporte de tool calling y agentes: heredado del modelo base Qwen4-35B-A3B (no detallado en la informacion disponible).
- Modo de pensamiento (thinking): heredado del modelo base (no detallado en la informacion disponible).

## Casos de uso

- Atencion al cliente multilingue en produccion: el adaptador permite desplegar el modelo base en centros de contacto que atienden en decenas de idiomas sin que las respuestas en aleman, ruso o hindi se contaminen con caracteres chinos o palabras en ingles, manteniendo la coherencia linguistica en conversaciones multi-turno.
- Generacion de contenido editorial en lenguas europeas: redaccion de articulos y materiales de marketing en polaco, checo, rumano o hungaro con la garantia de que no apareceran fugas de ingles no intencionadas, gracias a la reduccion de fugas del 30,2% al 11,9% en aleman y del 26,7% a 0 en otras lenguas latinas.
- Traduccion y localizacion automatica: uso del modelo para traducir documentacion tecnica a idiomas del sudeste asiatico (tailandes, vietnamita, indonesio, malayo) preservando los vocabularios latinos nativos y evitando mezclas de escrituras.
- Procesamiento de documentacion en cirilico: generacion de respuestas en ruso, ucraniano, bulgaro, kazajo y griego con supresion reforzada del ingles espurio (reduccion del 94% en palabras en minusculas, de 69 a 4 por cada 1.000 palabras).
- Asistentes conversacionales para mercados de Oriente Medio: atencion en arabe y hebreo con preservacion de las escrituras nativas y sin contaminacion por caracteres de otros alfabetos.
- Investigacion en interpretabilidad de modelos: el diseno del adaptador, basado en detectores de idioma resueltos por regresion Ridge sobre activaciones ocultas, sirve como herramienta para estudiar como codifican los modelos de lenguaje la identidad linguistica en sus capas finales.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 17,67 MiB, se puede aplicar sobre cualquier cuantizacion GGUF del modelo base en llama.cpp sin incrementar significativamente los requisitos de memoria, lo que facilita su uso en infraestructuras ya existentes.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| AUROC detector `pan_latin_en` vs ingles/codigo | 0,99966 |
| AUROC detectores europeos latinos (8 grupos) | 0,9999 - 1,0000 |
| Fugas de ingles en aleman (v3.0) | 30,2% → 11,9% de respuestas (2,82 → 0,64 por 1.000 palabras) |
| Fugas de ingles en otras lenguas latinas europeas (v3.0) | 26,7% → 0 de 14 |
| Fugas de ingles en cirilico (v3.1) | 69 → 4 palabras por 1.000 (reduccion del 94%) |
| Mezclas de escritura en cirilico (v3.1) | 6 → 1 |
| Perplejidad en aleman (v3.0) | -0,84% (mejora) |
| Preservacion de ingles justificado (v3.0) | 38 de 38 casos preservados |
| Rendimiento en MMLU, GSM8K, MMLU-Pro | declarado intacto (sin cifras concretas) |

No se han publicado resultados numericos detallados de MMLU, GSM8K o MMLU-Pro en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion del modelo base Qwen4-35B-A3B. El adaptador anade solo 17,67 MiB, por lo que no altera sustancialmente los requisitos del modelo base.
- GPU recomendadas: el modelo base MoE de 35.000 millones de parametros requiere GPUs de clase profesional (A100, H100) para inferencia en precision completa o bf16. En cuantizaciones GGUF de 4 bits podria caber en GPUs consumer de gama alta con 24 GB de VRAM (RTX 3090, RTX 4090), aunque no se dispone de datos confirmados en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (formato GGUF con `--lora`), transformers y vLLM (formato PEFT).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Multilingual Fix LoRA (este) | 9,26 M (adaptador) sobre 35.000 M | no disponible | Correccion de fuga multilingue via LoRA de rango 37 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35.000 M totales, 3.000 M activos | no disponible | MoE multimodal sin correccion de fuga | Apache 2.0 | Hugging Face |
| Adaptadores multilingues convencionales | variable | no disponible | Ajuste fino supervisado con datos etiquetados | variable | variable |

No se dispone de informacion sobre otros adaptadores especificos de correccion de fuga multilingue para comparar directamente.

## Limitaciones y advertencias

- El adaptador solo modifica la capa de salida final; no corrige problemas de fuga que se originen en capas internas del modelo base.
- La informacion sobre el rendimiento en MMLU, GSM8K y MMLU-Pro se declara intacta pero no se aportan cifras concretas que lo verifiquen.
- Los detectores de idioma estan disenados para los 36 idiomas cubiertos; idiomas no incluidos en la lista pueden no beneficiarse de la correccion o verse afectados de forma no prevista.
- La supresion del ingles espurio podria, en casos limite, atenuar prestamos linguisticos o terminos tecnicos que el detector no reconozca como justificados, aunque el autor declara que los prestamos intencionados se preservan.
- El adaptador no ha sido validado de forma independiente segun la informacion disponible; los resultados reportados provienen del propio autor.
- Riesgo de alucinacion: heredado del modelo base; el adaptador no lo aborda.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- La fecha de creacion del repositorio (2026-12-04) y la referencia a un modelo base Qwen4-35B-A3B sugieren que parte de la informacion podria corresponder a un modelo no publicado publicamente o a datos sinteticos; se recomienda verificar la disponibilidad real del modelo base antes de su uso en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Writeup y demo interactiva: https://lost.plus/qwen4-lora?lang=en
- Writeup en coreano: https://lost.plus/qwen4-lora
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Discusion sobre la correccion v3.1: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
