# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF es un checkpoint experimental en formato GGUF derivado del modelo base Qwen/Qwen4-35B-A3B, publicado por AnyuLabs. Consiste en un ajuste fino mediante aprendizaje por refuerzo online continuo (3.273 pasos, 52.368 trayectorias on-policy) orientado al idioma japones, con el objetivo de reducir la mezcla de caracteres no japoneses, mejorar la adherencia a formato y mantener el estado en conversaciones multiturno, todo ello preservando las capacidades originales del modelo base en codigo, matematicas, tool use y vision.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B (35.896.231.808 parametros totales segun los metadatos del Hub, con parametros activos no disponibles en la informacion proporcionada) y se distribuye cuantizado según el esquema propietario AnyuLabs-KLC (calibracion por divergencia KL), en dos variantes de pesos principales: KLC-Ultra IQ3_S (17,2 GiB) e IQ2_XS (13,1 GiB), mas un archivo PLE obligatorio (10,7 GiB) y un proyector multimodal opcional (861 MiB).

El repositorio esta marcado como archivado: la pista de validacion "canary" ha finalizado su ciclo y ha sido sustituida por la coleccion Preview-JA1.0. Sigue siendo descargable para reproducibilidad e historico, pero no recibe mantenimiento ni nuevas instantaneas. Su relevancia actual es mas documental (metodologia de RL online y calibracion KLC) que de uso en produccion, ambito que el propio autor desaconseja explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen/Qwen4-35B-A3B, con capa PLE (Per-Layer Embeddings) de tipo Layer-2 N-gram de aproximadamente 20B parametros |
| Parametros totales | 35.896.231.808 (metadatos del Hub); PLE adicional de ~20B aparte |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la documentacion de despliegue menciona `-c 32768` como ejemplo de configuracion) |
| Tipos de cuantizacion | KLC-Ultra IQ3_S, KLC-Ultra IQ2_XS; PLE en IQ4_NL; proyector multimodal en BF16; referencia BF16 del modelo base (~106 GiB en conjunto) |
| Idiomas soportados | japones (ja) declarado; capacidades multilingues heredadas del base no detalladas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); variante hermana MLX-3bit para Apple Silicon |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformador de mezcla de expertos con unos 35,9 mil millones de parametros totales. A esta arquitectura se le anade una capa PLE (Per-Layer Embeddings) basada en n-gramas de orden 2 con un orden de magnitud de ~20B parametros, que en GGUF se distribuye como archivo separado de 10,7 GiB y debe cargarse de forma obligatoria. El ajuste realizado por AnyuLabs es un post-entrenamiento con aprendizaje por refuerzo online continuo ejecutado sobre su pipeline interno AnyuSDK: el snapshot final `canary-20261213` acumula 3.273 pasos y 52.368 trayectorias on-policy partiendo del modelo base oficial.

La cuantizacion emplea el esquema AnyuLabs-KLC (Kullback-Leibler Calibration), disenado para preservar la precision de rutas de inferencia criticas y mitigar la degradacion tipica de los esquemas uniformes de baja precision. La validacion reportada por el autor es interna (verificador determinista dentro del bucle de RL y suite fija en japones), no un leaderboard externo. En la informacion disponible solo aparecen resultados del intervalo inicial (pasos 1-212): 94,6% de aprobacion en verificacion de codigo, matematicas y formato, 90,5% de retencion de estado multiturno y 99,9% de cumplimiento de criterios objetivos de seguridad; el resto de la tabla de seguimiento esta truncado. No se detallan la composicion del dataset de RL ni el uso de tecnicas como DPO o RLHF clasico.

## Capacidades

- Generacion de texto conversacional en japones, con enfasis declarado en reducir la contaminacion con caracteres no japoneses.
- Razonamiento, generacion de codigo, matematicas y adherencia a formato (evaluados por verificadores automaticos durante el entrenamiento).
- Tool use / function calling, segun las etiquetas del repositorio (`tool-use`).
- Capacidades multimodales de imagen a texto (`image-text-to-text`), mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Retencion de estado en conversaciones multiturno (90,5% medido en el intervalo inicial de RL).
- Ejecucion compatible con llama.cpp y con `endpoints_compatible` segun las etiquetas del Hub.
- Capacidades heredadas del base Qwen4-35B-A3B no documentadas explicitamente en la ficha (por ejemplo, modo de razonamiento o agentes multi-paso).

## Casos de uso

- Evaluacion de metodologias de RL online: el checkpoint permite reproducir el efecto de 3.273 pasos de RL sobre un MoE de 35B y comparar con el base; es su uso primario como archivo experimental.
- Investigacion en cuantizacion KLC: las variantes IQ3_S e IQ2_XS con calibracion KL permiten medir la degradacion a 3 y 2 bits frente al BF16 del modelo base en tareas de codigo y formato.
- Procesamiento de texto en japones en entornos con VRAM limitada: con IQ2_XS (13,1 GiB de nucleo) y PLE descargado a CPU, cabe en GPUs de 16-24 GB para tareas de generacion y resumen.
- Asistentes conversacionales multiturno en japones: la retencion de estado medida (90,5% en el intervalo inicial) lo hace apto para prototipos de dialogo encadenado, no para produccion.
- Pipelines de vision-lenguaje para prototipado: anadiendo el proyector mmproj (861 MiB) se obtiene descripcion de imagenes y QA visual en japones, util para validar integraciones de llama.cpp con entrada multimodal.
- Generacion de codigo asistida en entornos de desarrollo: las etiquetas `coding` y `tool-use` y el 94,6% de aprobacion en verificadores sugieren uso en prototipos de autocompletado o generacion de funciones, siempre con revision humana.
- Referencia historica y auditoria de seguridad: el autor documenta el cumplimiento de criterios objetivos de seguridad (99,9%) y las advertencias de uso, lo que permite estudiar el comportamiento de checkpoints canary antes de su retirada.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son validaciones internas del bucle de RL (no leaderboards externos) para el intervalo inicial (pasos 1-212):

| Metrica | Valor (intervalo inicial, Step 1-212) |
|---|---|
| Trayectorias acumuladas | 3.392 |
| Aprobacion en codigo, matematicas y formato | 94,6% |
| Retencion de estado multiturno | 90,5% |
| Cumplimiento de criterios objetivos de seguridad | 99,9% |
| Indice de mezcla de caracteres no japoneses | no disponible para el intervalo inicial |

El resto de intervalos (por ejemplo, pasos 1.244-1.715 con 27.440 trayectorias, 97,0% de aprobacion y +2,4 puntos) aparece parcialmente en la model card, pero la tabla esta truncada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el nucleo: IQ3_S ocupa 17,2 GiB; IQ2_XS ocupa 13,1 GiB. El archivo PLE (10,7 GiB) es obligatorio y puede descargarse a CPU con `-ot per_layer_token_embd.weight=CPU`, reduciendo su consumo de VRAM a 0 MB.
- Memoria total: con PLE incluida, 27,9 GiB (IQ3_S) o 23,8 GiB (IQ2_XS); el proyector mmproj anade 861 MiB cuando se usa vision. El BF16 completo del base ronda 106 GiB.
- GPU recomendadas: el autor indica VRAM de 24 GB o mas para IQ3_S (mas 24 GB de RAM, 32 GB recomendados) y de 16-24 GB para IQ2_XS. En GPUs de consumo, encaja en RTX 4090 (24 GB) con IQ2_XS o IQ3_S con PLE en CPU; con IQ3_S y PLE en CPU queda margen ajustado para KV cache.
- Memoria unificada (Apple Silicon): IQ2_XS requiere 32 GB o mas (recomendado para contexto corto o medio); IQ3_S requiere 36 GB o mas, y 48 GB o mas con `-c 32768` o `--mmproj`. Existe una variante MLX-3bit hermana para Metal/MLX.
- Opciones de despliegue: llama.cpp (formato GGUF, con flags `--ple` y `-ot per_layer_token_embd.weight=CPU`), endpoints compatibles segun las etiquetas del Hub. No se documenta soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Este modelo (Canary-JA-GGUF) | 35,9B totales (MoE) + ~20B PLE | no disponible | Apache 2.0 | GGUF | Archivado, solo descarga |
| AnyuLabsEdition1.0-GGUF (Mainline) | 35,9B totales (MoE) + ~20B PLE | no disponible | Apache 2.0 | GGUF | Version estable recomendada por el autor |
| Preview-JA1.0-GGUF | 35,9B totales (MoE) + ~20B PLE | no disponible | Apache 2.0 | GGUF (Q8_0, Q4_K_M, IQ3_S, IQ2_XS + PLE + mmproj) | Pista sucesora activa |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales (MoE) + ~20B PLE | no disponible | Apache 2.0 | BF16 | Modelo base oficial |
| Canary-KO-GGUF y Canary-JA-MLX-3bit | 35,9B totales (MoE) | no disponible | Apache 2.0 | GGUF / MLX-3bit | Archivados, variantes linguisticas y de plataforma |

La diferencia principal entre este canary y sus sucesores es el estado de mantenimiento: el canary es un snapshot congelado con 3.273 pasos de RL, mientras que Preview-JA1.0 ofrece cuantizaciones adicionales (Q8_0, Q4_K_M) y variantes MLX de 8, 4, 3 y 2 bits. El rendimiento comparado entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint archivado: no recibe nuevas instantaneas ni mantenimiento; el autor recomienda Edition1.0 o Preview-JA1.0 para uso general.
- Uso previsto exclusivamente experimental y de evaluacion; el autor desaconseja expresamente produccion, ambitos medico, legal, financiero o de seguridad critica y sistemas automatizados sin verificacion humana.
- Riesgo de alucinacion y de generacion de codigo defectuoso o vulnerable, reconocido en la clausula de descargo del autor.
- La validacion se basa en verificadores internos y una suite fija propia, no en benchmarks externos auditados; los porcentajes publicados corresponden a intervalos parciales del entrenamiento.
- Idiomas: solo japones declarado; el comportamiento y la calidad en otros idiomas no estan documentados.
- La licencia Apache 2.0 no impone restricciones adicionales de uso comercial, pero el descargo del autor establece que el modelo no esta pensado para produccion; el propio texto aclara que dicha advertencia es tecnica y no una limitacion legal anadida a la licencia.
- Complejidad de despliegue: requiere cargar dos archivos (nucleo y PLE), con flags especificos de descarga a CPU; omitir el PLE impide la ejecucion.
- Consumo de memoria elevado para su tamano nominal: la suma de nucleo, PLE y proyector supera los 23-27 GiB en los esquemas de menor precision.
- El snapshot concreto es `canary-20261213`; las etiquetas Git `canary-20261210` y `canary-20261213` pueden corresponder a pesos ligeramente distintos.

## Enlaces

- Repositorio principal: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Mainline GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Preview-JA1.0-GGUF (sucesor): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF
- Preview-JA1.0 MLX-8bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit
- Preview-JA1.0 MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-4bit
- Preview-JA1.0 MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-3bit
- Preview-JA1.0 MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-2bit-24GB
- Coleccion Preview Spins: https://huggingface.co/collections/AnyuLabs/qwen4-35b-a3b-anyulabs-preview-spins-6b302a840999d687a0243d63
- Canary-JA-MLX-3bit (archivado): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit
- Canary-KO-GGUF (archivado): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Perfil del autor: https://huggingface.co/AnyuLabs
