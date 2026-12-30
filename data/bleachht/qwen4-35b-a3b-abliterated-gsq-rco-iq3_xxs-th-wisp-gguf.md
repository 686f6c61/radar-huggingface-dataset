# bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF

## Resumen

Qwen4-35B-A3B es un modelo mixto de mezcla de expertos (MoE) con capacidades de vision desarrollado por Qwen (Alibaba), y esta ficha corresponde a una variante GGUF cuantizada y modificada por el usuario bleachht. Concretamente, el modelo parte de la version "abliterated" de SC117 (eliminacion de la direccion de rechazo en los escritores residuales de las capas 8-33), cuantizada a IQ3_XXS con el metodo GSQ-RCO por ISTA-DASLab, y se le aplica un parche en el espacio de pesos llamado Wisp v3.7 que corrige la calidad de salida en tailandes.

El resultado es un shard unico de 15,54 GB (aprox. 3,25 bits por peso) que segun ISTA rinde al 100,2 % de la tarea media del modelo BF16 original. La modificacion de bleachht anade un guardian de escritura tailandesa que suprime tokens de escritura extranjera (Hanzi, vietnamita, malayo, cirilico), artefactos de BPE y fugas de cadena de pensamiento no etiquetada, ademas de un canal anti-bucle de rango 1 que ataca la repeticion dentro de las etiquetas think. Es relevante porque combina una cuantizacion agresiva de un MoE grande con un alineamiento linguistico especifico para tailandes, algo poco frecuente en el ecosistema GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con vision (pipeline image-text-to-text) |
| Parametros totales | 35B (35 mil millones, segun el nombre del modelo) |
| Parametros activos | 3B aproximados (A3B, segun el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO, 3,25 bpw); cabecera output.weight en Q6_K |
| Idiomas soportados | Tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shard 1 de 15,54 GB; falta el shard 2 de tabla n-gram, descargable aparte desde ISTA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token. La variante de la que deriva esta ficha ha sido cuantizada por ISTA-DASLab con su metodo GSQ-RCO en formato IQ3_XXS a 3,25 bits por peso, y posteriormente sometida a una ablacion de rehusamiento (rank-2 sobre los 78 escritores residuales de las capas 8-33) por SC117. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original.

La innovacion tecnica principal de esta ficha es el parche Wisp v3.7 aplicado unicamente sobre el tensor `output.weight` (la cabecera lm_head). Wisp es una herramienta de edicion en el espacio de pesos que recalcula sesgos de tokens: el guardian de escritura tailandesa penaliza tokens Han (`B[i,0] = -1.2`) y tokens de escritura duramente extranjera (`B[i,1] = -6.0`), mientras que el canal anti-bucle de rango 1 eleva la probabilidad de cierre de etiquetas think en 11 filas de `output.weight`. Los 78 tensores abliterated y los otros 832 tensores permanecen identicos byte a byte a los del archivo de SC117. El parche se calcula leyendo la cabecera `lm_head` en BF16 del modelo Qwen/Qwen4-35B-A3B original.

## Capacidades

- Generacion de texto en tailandes, ingles y chino, con supresion de fugas de escritura extranjera en salida tailandesa.
- Razonamiento con modo de cadena de pensamiento (etiquetas think), con parche anti-bucle para evitar repeticiones hasta llenar el contexto.
- Capacidades de vision: pipeline image-text-to-text, con el fichero mmproj incluido en el repositorio.
- Soporte de tool calling / function calling (se reportan 87/90 en la evaluacion mencionada por el autor).
- Generacion de codigo (se reportan 32/36 en la evaluacion mencionada por el autor).
- Uso en agentes multi-paso, verificado con una prueba de estres de agente de contexto largo.
- Comportamiento "uncensored": la ablacion reduce los rehusamientos (SC117 reporta ~5-10 % en su build UD; no se han re-testeado en esta variante).

## Casos de uso

- Atencion al cliente en tailandes: el modelo gestiona conversaciones multi-turno en tailandes con un guardian de escritura que evita que se cuelen caracteres chinos, vietnamitas o cirilicos en las respuestas, algo habitual en cuantizaciones agresivas de modelos multilingues.
- Despliegue en hardware limitado: con 15,54 GB de pesos a IQ3_XXS, puede ejecutarse en GPUs de consumo como una RTX 4090 de 24 GB, permitiendo inferencia local de un MoE de 35B con vision.
- Agentes automatizados de contexto largo: el canal anti-bucle de rango 1 mitiga la repeticion dentro de las etiquetas think, principal riesgo de degeneracion en tareas de agente que llenan la ventana de contexto.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text con el mmproj incluido, se puede usar para extraccion de texto o analisis de capturas y documentos escaneados, devolviendo descripciones en tailandes o ingles.
- Aplicaciones creativas o de investigacion sin fricciones de rehusamiento: la ablacion permite explorar generacion libre de contenido, util para investigacion de seguridad y alineamiento o para redaccion sin filtros.
- Asistentes de programacion en tailandes: con soporte de codigo (32/36) y tool calling (87/90), sirve para autocompletado y llamadas a herramientas en flujos de desarrollo localizados.
- Traduccion y armonizacion terminologica en contexto tailandes: el guardian mantiene terminos extranjeros intencionados dentro de parentesis, comillas, tablas y bloques de codigo, lo que facilita traducir documentacion tecnica sin destruir identificadores.

## Benchmarks y rendimiento

La informacion disponible no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). El autor reporta resultados propios en las siguientes dimensiones:

| Metrica | Resultado |
|---|---|
| Tarea media vs BF16 (segun ISTA-DASLab) | 100,2 % a 3,25 bits por peso |
| Guardian de escritura tailandesa (v3.7) | 459/500 completos, 93/120 fuzz, 76/100 think |
| Guardian de escritura tailandesa (v3.8, no adoptada) | 492/500 completos, 118/120 fuzz, 95/100 think |
| Tool calling | 87/90 |
| Generacion de codigo | 32/36 |
| Rehusamientos (segun SC117 en su build UD) | ~5-10 % (no re-testado en esta variante) |

El autor descarto la version v3.8 de Wisp porque, pese a mejorar el guardian de escritura, dejaba pasar mas palabras en ingles y malayo dentro de frases en tailandes; la v3.7 sigue siendo la adoptada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-17 GB con los 15,54 GB de pesos IQ3_XXS mas la KV cache y el mmproj.
- Cabe en GPUs de consumo de 24 GB como la RTX 4090 o la RTX 3090. En tarjetas de 16 GB puede requerir offload parcial o contexto reducido.
- GPUs de datacenter recomendadas: A100 40/80 GB, H100, o incluso L40S, aunque el modelo esta disenado para ser ligero.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF e IQ3_XXS. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Es necesario descargar aparte el shard 2 (tabla n-gram) desde ISTA-DASLab para obtener el comportamiento completo.
- Latencia y throughput: no disponibles de forma cuantitativa; el autor indica que la re-cabecera v3.7 se sometio a prueba de velocidad, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF | 35B totales / ~3B activos | No disponible | IQ3_XXS (3,25 bpw), 15,54 GB | Apache 2.0 | Parche tailandes Wisp v3.7, uncensored, con mmproj incluido |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B / ~3B activos | No disponible | IQ3_XXS | Apache 2.0 | Base directa sin parche tailandes; mismo tamano de archivo |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / ~3B activos | No disponible | IQ3_XXS | Apache 2.0 | Cuantizacion original sin ablacion ni parche; reporta 100,2 % vs BF16 |
| bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF | 35B / ~3B activos | No disponible | Q5_K_M, 43 GB | Apache 2.0 | Hermano mayor en calidad, mismo parche tailandes, mas grande |

## Limitaciones y advertencias

- Esta es una cuantizacion a 3,25 bits por peso; aunque ISTA reporta un 100,2 % de la tarea media, las cuantizaciones IQ3_XXS pueden degradar tareas de razonamiento matematico y codigo en casos limite.
- La ablacion reduce los rehusamientos pero no se ha re-testado en esta variante; el comportamiento de seguridad real puede variar respecto al reportado por SC117.
- El parche tailandes es selectivo: solo actua sobre la cabecera `output.weight` y esta disenado para salida en tailandes. En uso en ingles o chino puede introducir penalizaciones indeseadas sobre tokens Han que no conviene aplicar.
- El shard 2 (tabla n-gram) no esta incluido; sin el, el comportamiento del modelo no sera completo.
- El guardian de escritura puede suprimir terminos tecnicos legitimamente extranjeros si no estan delimitados en parentesis, comillas, tablas o bloques de codigo.
- La ventana de contexto no esta documentada en la ficha; no se puede planificar con garantias para tareas de contexto largo sin verificarla en el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo derivado hereda sesgos del modelo original y del proceso de ablacion, cuya auditoria no se ha publicado.
- La version v3.8 de Wisp se probo y se descarto por dejar pasar mas palabras extranjeras en frases tailandesas; quien necesite minimizar interferencias extranjeras debe usar esta v3.7.

## Enlaces

- [bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF](https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF)
- [SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF)
- [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF](https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF)
- [bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF](https://huggingface.co/bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF)
- [Repositorio de Wisp](https://github.com/centillex-labs/wisp)
- [Commit 219b7e2 de Wisp](https://github.com/centillex-labs/wisp/commit/219b7e2)
- [Commit ede6a40 de Wisp](https://github.com/centillex-labs/wisp/commit/ede6a40)
- [Discusion #1 de la ficha](https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF/discussions/1)
- [Evaluacion v3.8 no adoptada](https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF/blob/main/eval/v38-not-adopted.md)
