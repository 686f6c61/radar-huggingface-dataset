# mradermacher/Qwen3.6-Candid-Coder-V1.1-35B-A3B-i1-GGUF

## Resumen

Qwen3.6-Candid-Coder-V1.1-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 35.505.251.456 parametros totales, derivado del modelo base DarkKitsune/Qwen3.6-Candid-Coder-V1.1-35B-A3B. La ficha que nos ocupa corresponde a la cuantizacion GGUF publicada por mradermacher bajo el identificador i1-GGUF, generada con tecnicas de imatrix y pesos ponderados para llama.cpp. El modelo original se presenta como una variante "abliterated" y "uncensored" orientada a tareas de programacion, razonamiento con etiquetas think, uso de herramientas (tool-use) y flujos de agentes.

La relevancia de esta publicacion radica en que pone a disposicion de la comunidad una version cuantizada en multiples niveles (desde i1-Q2_K de 13,3 GB hasta i1-Q6_K de 29,3 GB) de un modelo de 35B con arquitectura MoE, lo que permite desplegarlo en hardware de consumo con perdida controlada de calidad. El repositorio ocupa 279,4 GB e incluye 15 variantes de cuantizacion mas el fichero imatrix.

Conviene senalar que la informacion disponible es limitada: la model card del cuantizador no detalla arquitectura interna, contexto, licencia ni idiomas del modelo original, y no se han publicado resultados de benchmarks en la informacion proporcionada. Los tags sugieren una base Qwen3.5 con modificaciones de "abliteration" y especializacion en codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) segun el nombre A3B; detalles internos no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (segun la model card del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 35.505.251.456 parametros totales, tal y como confirman los tensores safetensors del repositorio original. El sufijo A3B del nombre sugiere aproximadamente 3.000 millones de parametros activos por token, aunque este dato no se confirma en la informacion disponible. Los tags del repositorio indican una base Qwen3.5 con modificaciones etiquetadas como "abliterated" y "uncensored", lo que implica un proceso de ajuste fino orientado a eliminar mecanismos de rechazo en las respuestas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Los tags mencionan capacidades de razonamiento con etiquetas think, tool-use, agentes y especializacion en codigo (kat-coder, ornith, sage, apex), lo que sugiere un entrenamiento orientado a tareas de programacion y uso de herramientas. La cuantizacion i1 de mradermacher emplea un fichero imatrix (0,5 GB) y pesos ponderados para preservar la calidad en niveles bajos de bits.

## Capacidades

- Generacion de texto y codigo, con especializacion declarada en tareas de programacion (tags coding, code, kat-coder).
- Razonamiento con etiquetas think, segun los tags reasoning del repositorio.
- Uso de herramientas y function calling (tag tool-use).
- Flujos de agentes y razonamiento multi-paso (tag agent).
- Capacidad de vision: la model card del cuantizador indica explicitamente "This is a vision model", con ficheros mmproj en el repositorio estatico.
- Modo "uncensored" y "abliterated": el modelo ha sido modificado para reducir rechazos, lo que afecta a su comportamiento en contenido sensible.
- Capacidades multilingues: la model card declara unicamente ingles (en); no se confirman otros idiomas.

## Casos de uso

- Generacion de codigo en produccion: el modelo esta especializado en tareas de programacion y soporta tool-use, por lo que puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches, con la ventaja de su bajo numero de parametros activos (MoE) que reduce el coste de inferencia.
- Asistentes de programacion en local: las cuantizaciones i1-Q4_K_M (21,8 GB) e i1-Q4_K_S (20,5 GB) permiten ejecutar el modelo en una GPU de consumo de 24 GB, habilitando un copiloto de codigo sin dependencia de la nube.
- Agentes autonomos de refactorizacion: gracias a los tags agent y tool-use, el modelo puede encadenar llamadas a herramientas (compilador, linter, tests) para tareas de refactorizacion multi-paso.
- Analisis de capturas y diagramas tecnicos: al ser un modelo de vision, puede procesar imagenes junto con texto, util para interpretar diagramas de arquitectura o capturas de errores en flujos de depuracion.
- Razonamiento con etiquetas think en entornos controlados: el modo de razonamiento explicito permite auditar la cadena de pensamiento en tareas de matematicas o logica, aunque el caracter "uncensored" exige supervision humana.
- Despliegue en estaciones de trabajo con llama.cpp: las cuantizaciones i1-Q3 y i1-IQ3 (15-19 GB) permiten ejecutar el modelo en GPUs de 16-24 GB o en CPU con RAM suficiente, util para prototipado y evaluacion interna.
- Generacion de documentacion tecnica y docstrings: el modelo puede producir explicaciones de codigo a partir de fragmentos, aprovechando su especializacion en codigo y su ventana de contexto (no confirmada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-Q2_K ~13,3 GB; i1-IQ3_S ~15,7 GB; i1-Q4_K_M ~21,8 GB; i1-Q5_K_M ~25,4 GB; i1-Q6_K ~29,3 GB. Anadir margen para el contexto KV cache (no cuantificado en estos calculos).
- GPU recomendadas: RTX 4090 (24 GB) para i1-Q4_K_M e inferiores; RTX 3090 (24 GB) similar; A100 40/80 GB y H100 para las cuantizaciones superiores y contextos largos.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con i1-Q4_K_M o inferiores; en GPUs de 16 GB solo con i1-Q2_K o i1-IQ3_S con contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y servidores compatibles con la API de llama.cpp; el modelo base en safetensors puede servirse con vLLM o TGI, pero esta cuantizacion concreta esta pensada para llama.cpp.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B parametros activos (segun el sufijo A3B, sin confirmar), se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-Candid-Coder-V1.1-35B-A3B (i1-GGUF, este) | 35,5B totales (MoE) | no disponible | no disponible | GGUF | Vision, uncensored, tool-use |
| Qwen3.6-Candid-Coder-V1.1-35B-A3B (GGUF estatico, mradermacher) | 35,5B totales (MoE) | no disponible | no disponible | GGUF | Misma base, cuantizacion estatica |
| Qwen3.6-Candid-Coder-V1.1-35B-A3B (base, DarkKitsune) | 35,5B totales (MoE) | no disponible | no disponible | safetensors | Pesos originales sin cuantizar |

No se dispone de informacion suficiente para comparar con alternativas de otros autores (rendimiento, contexto o licencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como "not-for-all-audiences" y "uncensored": puede generar contenido sensible, ofensivo o inapropiado; requiere filtros externos en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de errores facticos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; verificar la licencia del modelo base DarkKitsune/Qwen3.6-Candid-Coder-V1.1-35B-A3B antes de desplegar.
- Idiomas: la model card declara unicamente ingles; el rendimiento en castellano no esta verificado.
- Contexto: no se ha publicado la longitud de contexto, lo que impide garantizar tareas de contexto largo.
- Cuantizaciones bajas (i1-Q2_K, i1-Q3_K_S) degradan la calidad; la propia model card recomienda IQ3_XXS o IQ3_XS frente a Q3_K en esos tamanos.
- El proceso de "abliteration" puede degradar capacidades de razonamiento o coherencia en tareas que requieren matices; evaluar antes de usar en produccion.
- Modelo de vision: los ficheros mmproj no estan en este repositorio, sino en el estatico; verificar su disponibilidad antes de asumir multimodalidad.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Qwen3.6-Candid-Coder-V1.1-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/DarkKitsune/Qwen3.6-Candid-Coder-V1.1-35B-A3B
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Qwen3.6-Candid-Coder-V1.1-35B-A3B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.6-Candid-Coder-V1.1-35B-A3B-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
