# 0x5446/Velora-Polish-4B-v8-OSS

## Resumen

Velora-Polish-4B-v8-OSS es un modelo de 4.000 millones de parametros desarrollado por 0x5446, especializado en el pulido de dictado por voz (dictation cleanup), formateo de texto, post-procesamiento de ASR y traduccion para el asistente Velora v2.5+. Parte de la base Velora-Polish-4B-v7.2-OSS y se distribuye bajo licencia Apache-2.0 con pesos en safetensors para la libreria transformers.

La version v8 introduce un sistema de doble estilo: un modo `Clean` por defecto (identico en su prompt al de v7.2) que corrige duplicados orales residuales, listas ordinales implicitas y clausulas en ingles al final de discursos en chino; y un modo `Concise` opcional que comprime monologos en chino e ingles en prosa escrita estructurada y listas numeradas, preservando cifras, URL, flags de CLI e identificadores de codigo.

Es relevante porque apunta a inferencia local en dispositivos Apple Silicon mediante pesos MLX de 6 bits, con una separacion de estilo 6,9 veces mayor que la version anterior en el benchmark interno v8_concise_holdout, y mejora el CER de EnviousWispr EN de 1,70% a 1,65% en modo `Clean`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (fine-tuning QLoRA sobre Velora-Polish-4B-v7.2-OSS, que a su vez deriva de Qwen3) |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; durante el entrenamiento se uso `max_len=1536` |
| Tipos de cuantizacion | Pesos MLX de 6 bits publicados en el repo `0x5446/Velora-Polish-4B-v8-OSS-mlx-6bit`; referencia BF16; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles, chino, japones y coreano (etiquetas `en`, `zh`, `ja`, `ko`); los benchmarks publicados cubren principalmente EN y ZH |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 8,2 GB), adaptador LoRA incluido en `adapter/`; pesos MLX 6-bit en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de tipo Qwen3 (etiqueta `qwen3` en la model card) afinado con un QLoRA quirurgico de un solo salto sobre `0x5446/Velora-Polish-4B-v7.2-OSS`. El adaptador tiene rango `r=16`, `alpha=32`, se aplica a las 7 proyecciones lineales, se entrena durante 2 epocas con `lr=3.5e-5`, perdida enmascarada solo en tokens del asistente y `max_len=1536`, y los pesos resultantes se fusionan en BF16 sin perdida en CPU. El adaptador LoRA se distribuye en `adapter/` para reproducibilidad.

El dataset de entrenamiento contiene 1.785 filas de entrenamiento y 199 de desarrollo auditadas: 1.333 filas de replay del backbone `v7.4` auditadas y 651 filas nuevas para `v8` (`Clean+` y `Concise`). Todo el material es 100% sintetico, sin datos personales de usuarios, y paso un control anti-contaminacion `PASSED_ZERO_LEAKS` frente a los 6.637 textos de benchmarks y holdouts. El formato de cableado es `v8` (`velora_format.txt`), retrocompatible al 100% con el modo `Clean` por defecto.

Las innovaciones destacadas son el control de estilo por etiquetas XML propias (por ejemplo `concise` y `<app>email</app>`), la compresion estructurada con listas numeradas `1. / 2. / 3.` sin perdida de hechos, numeros, URL, flags de CLI ni identificadores de codigo, y la preservacion de palabras fijas como `aha moment`. La model card indica 0 fugas de etiquetas think en los benchmarks publicados.

## Capacidades

- Generacion de texto y post-procesamiento de dictado por voz: corrige duplicados orales, puntuacion, mayusculas y estructura de transcripciones ASR.
- Doble estilo de salida: modo `Clean` por defecto y modo `Concise` opcional global o por aplicacion mediante `concise`.
- Compresion de monologos largos en prosa escrita con listas numeradas equilibradas, preservando hechos, cifras, URL, flags de CLI e identificadores de codigo.
- Formateo condicionado por aplicacion, por ejemplo `<app>email</app>` para dar formato de correo.
- Traduccion de voz/escritura entre los idiomas soportados (etiquetas `en`, `zh`, `ja`, `ko`).
- Soporte de comandos por voz y pulsacion de texto (voice-command) dentro de Velora.
- Multilingue: EN, ZH, JA y KO a nivel de etiqueta; benchmarks publicados se centran en EN y ZH.
- Soporte de tool calling y function calling: no disponible.
- Modo thinking o etiquetas think: la model card menciona fugas de etiquetas think; el modelo no documenta un modo de razonamiento explicito.

## Casos de uso

- Pulido de dictado por voz en escritorio: el modelo recibe transcripciones ASR y devuelve texto bien formateado en modo `Clean`; en EnviousWispr EN logra 1,65% de CER sin listas y 7,11% en autocorreccion, lo que lo hace apto para dictado diario sobre Apple Silicon.
- Redaccion por voz en correo y mensajes: usando `<app>email</app>` obtiene 18/18 (100%) en el holdout de sobre de correo; ideal para dictar correos en movil o escritorio con formato automatico.
- Notas de reunion por voz: el modo `Concise` comprime monologos largos en listas numeradas con 30/30 de recall en listas multipunto y 30/30 de recall de hechos y distractores, util para resumen tras una reunion grabada.
- Post-procesamiento de ASR en pipelines de transcripcion: su baja tasa de falsos positivos no-lista (0,07% en EnviousWispr EN) permite encadenarlo como paso de limpieza tras un modelo ASR sin introducir listas espurias.
- Asistente de voz integrado en Velora v2.5+: comandos por voz y dictado en aplicaciones de terceros con control de estilo por aplicacion, al estar disenado para ese asistente y ser retrocompatible con el formato `v8`.
- Traduccion y limpieza en soporte multilingue EN/ZH/JA/KO: puede limpiar dictado en ingles y chino (EnviousWispr ZH CER 2,56%) y manejar clausulas en ingles al final de frases en chino, adecuado para usuarios bilingues.
- Dictado de ordenes y flags tecnicos: preserva flags de CLI, URL e identificadores de codigo en modo `Concise`, util para dictar comandos o referencias tecnicas sin romper literales.

## Benchmarks y rendimiento

Resultados de referencia en BF16, `temp=0.0`, segun la model card:

| Benchmark / Metrica | 4B-v7.4-OSS | 4B-v8-OSS | Notas |
|---|---:|---:|---|
| EnviousWispr EN CER sin listas (1.462) | 1,70% | 1,65% | Mejor resultado; autocorreccion 7,11%; FP no-lista 0,07% (1/1.348) |
| EnviousWispr ZH CER sin listas (270) | 2,26% | 2,56% | 100% / 100% listas; 0,00% FP no-lista; 0,00% citados |
| Kanso Formatting WER / EM / Punct F1 (1.200 EN) | 0,23% / 68,8% / 82,0% | 0,26% / 69,0% / 82,7% | WER de preservacion 0,11%; 0 truncamientos; 0 guardas |
| Email-Envelope Holdout (40) | 90,0% (36/40) | 87,5% (35/40) | 18/18 (100%) con `<app>email</app>`; 15/15 (0% FP) |
| v8 Concise Holdout: separacion de estilo (30 largos) | 1,004 a 0,970 (3,4%) | 0,975 a 0,744 (23,2%) | 6,9 veces mas separacion en las mismas entradas |
| v8 Concise Holdout: listas multipunto / FP cortos | 30/30 y 0/10 | 30/30 (100%) y 0/10 (0%) | Listas limpias en multipunto; cero listas falsas en frases cortas |
| v8 Concise Holdout: hechos/distractores / preguntas / fixed+TailEN | 30/30, 0 fugas, 1/2 | 30/30, 0 fugas, 2/2 (100%) | 0 fugas de think; 100% de guardas `.concise` |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El tamano del repo es de 8,2 GB (pesos en safetensors, referencia BF16), lo que da una orientacion de huella en memoria en ese orden de magnitud, sin datos oficiales de VRAM.
- Pesos optimizados para Apple Silicon: existe un repo oficial MLX de 6 bits (`0x5446/Velora-Polish-4B-v8-OSS-mlx-6bit`) pensado para inferencia en dispositivos Apple Silicon, por lo que Mac con chip serie M es el escenario nativo.
- GPU recommandadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers, Text Generation Inference (`text-generation-inference` en tags), endpoints compatibles, MLX (pesos 6 bits publicados). Otras (vLLM, llama.cpp, Ollama) no disponibles en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Velora-Polish-4B-v8-OSS | 4B | No disponible | CER EN 1,65%; separation style 23,2% | Apache-2.0 | Hugging Face + MLX 6-bit |
| Velora-Polish-4B-v7.4-OSS | 4B | No disponible | CER EN 1,70%; separation style 3,4% | Apache-2.0 | Hugging Face |
| Velora-Polish-4B-v7.2-OSS | 4B | No disponible | No disponible (base de v8) | Apache-2.0 (heredada) | Hugging Face |

No se dispone de modelos directamente comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Datos de contexto no publicados: no se indica la longitud de contexto efectiva aunque el entrenamiento uso `max_len=1536`; conviene verificar el limite real antes de pasar entradas mas largas.
- Cobertura linguistica desigual: los benchmarks publicados estan centrados en EN y ZH; para JA y KO hay etiquetas pero no evidencia de rendimiento, lo que supone riesgo en esos idiomas.
- Regresion parcial en algunas metricas respecto a v7.4: CER ZH sube de 2,26% a 2,56%, WER Kanso de 0,23% a 0,26% y Email-Envelope Holdout baja de 90,0% a 87,5%; conviene validar segun el caso de uso.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion; el modelo esta disenado para transformar texto existente y puede introducir cambios no verificados en entradas fuera de distribucion.
- Uso exclusivo en tareas de pulido, traduccion y comandos: no hay documentacion de capacidades de razonamiento general, tool calling ni agentes, por lo que no conviene usarlo fuera de su dominio.
- Etiquetas especiales de estilo: depende de la cadena exacta `concise` y `<app>...` dentro del formato `v8`; usar otro prompt puede alterar la separacion de estilos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo deriva de una base con Qwen3 y conviene revisar las licencias de la cadena ante redistribucion.
- Datos de uso y benchmarks suenan a conjuntos internos del autor; los resultados provienen de su model card y no de evaluaciones independientes, por lo que deben tratarse como autoinformados.

## Enlaces

- Hugging Face: https://huggingface.co/0x5446/Velora-Polish-4B-v8-OSS
- Modelo base: https://huggingface.co/0x5446/Velora-Polish-4B-v7.2-OSS
- Pesos MLX 6 bits: https://huggingface.co/0x5446/Velora-Polish-4B-v8-OSS-mlx-6bit
- Codigo fuente: https://github.com/0x5446/velora
- Sitio web: https://velora.novabox.ai
