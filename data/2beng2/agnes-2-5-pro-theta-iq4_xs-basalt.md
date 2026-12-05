# 2beng2/Agnes-2.5-Pro-Theta-IQ4_XS-Basalt

## Resumen

Agnes 2.5 Pro Theta es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Agnes AI, distribuido originalmente en Hugging Face bajo el identificador Agnes-AI/Agnes-2.5-Pro-Theta. El repositorio aqui descrito es una conversion comunitaria realizada por el usuario 2beng2, que empaqueta la ruta de texto del modelo para inferencia nativa con el motor Basalt 0.4.0, empleando cuantizacion mixta centrada en IQ4_XS con la tabla PLE en IQ4_NL. El pack resultante ocupa 90,08 GiB y anade decodificacion especulativa mediante un drafter MTP (Flash-Next), lo que mejora el throughput de decodificacion.

La relevancia de esta ficha radica en que documenta una de las pocas conversiones publicas de un MoE de gran tamano orientada a ejecucion en hardware de consumo (RTX 5090 con 32 GB de VRAM) mediante streaming de expertos desde SSD. El modelo base no dispone de model card publica en la informacion proporcionada, por lo que muchos datos de arquitectura, entrenamiento y benchmarks no estan disponibles. La licencia combinada apache-2.0-and-qwen-community-1.0 sugiere herencia parcial de la familia Qwen, aunque no se confirma en la documentacion.

Se trata, por tanto, de un artefacto de despliegue mas que de un modelo nuevo: los pesos son los del checkpoint de Agnes AI, y lo que aporta el repositorio es el formato Basalt, el perfil de colocacion de expertos theta-blend.prof y las configuraciones listas para servir con ventana de contexto de 32.768 tokens (ampliable a 131.072 con ajustes de linea de comandos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, con decodificacion especulativa MTP (Flash-Next drafter) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por configuracion; hasta 131.072 con `--max-context 133120` |
| Tipos de cuantizacion | IQ4_XS mixta para pesos del target; IQ4_NL para la tabla PLE; KV cache en INT8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | `.basalt` (pack nativo de Basalt 0.4.0), con archivo `.prof` opcional |
| Tamano del repositorio | 96,7 GB |
| Tamano del pack principal | 90,08 GiB (`Theta-IQ4_XS-MTP.basalt`) |
| Tamano de la tabla PLE | 26,82 GiB (embebida en el pack) |
| Overhead del drafter MTP | ~812 MiB |
| Modalidad | solo texto |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo base es un mixture-of-experts con una tabla PLE (probablemente "Per-Layer Embedding" o similar) de gran tamano, 26,82 GiB en cuantizacion IQ4_NL, lo que sugiere una componente de embedding o lookup muy voluminosa respecto al total del checkpoint. El motor Basalt gestiona esta tabla y los expertos no residentes mediante streaming desde SSD, lo que implica que el modelo no cabe completo en VRAM ni en RAM del sistema de referencia (32 GB instalados). No se dispone de datos sobre numero de parametros totales o activos, numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares.

La innovacion tecnica destacable de este empaquetado es la inclusion de un drafter MTP (multi-token prediction) basado en Qwen3.8 Flash-Next, que actua como modelo especulativo verificado contra el target Theta. El pack permite alternar entre modo MTP activo y desactivado (`--spec 0`). Ademas, se incluye un perfil de colocacion de expertos (`theta-blend.prof`) que combina un 60% de ranking de routing aprendido sobre seis prompts con un 40% del ranking stock de Basalt, modificando que expertos se precargan en GPU sin alterar los pesos. El cache de expertos en decodificacion pasa de una tasa de acierto del 76,9% (stock) a 83,5-84,5% (blend).

## Capacidades

- Generacion de texto en modo solo texto; no se documentan capacidades multimodales.
- Razonamiento y calculo: los benchmarks incluidos cubren prompts de calculo de costes de envio y revision de codigo Python, lo que evidencia uso funcional en matematicas aplicadas y analisis de codigo.
- Generacion de codigo: el benchmark de "Python code review" sugiere competencia en comprension y produccion de codigo, aunque no se aportan resultados de HumanEval ni similares.
- Redaccion de prosa: el benchmark de "handover email" indica uso para generacion de texto profesional multi-parrafo.
- Decodificacion especulativa MTP: acelera la generacion verificando propuestas de un drafter contra el target, con mejora medida del 31,4% en throughput de decodificacion agregado.
- Contexto largo: soporta prompts de hasta 131.072 tokens con configuracion adecuada (`--max-context 133120 --prefill 32768`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Modo thinking: no disponible.

## Casos de uso

- Revision de codigo en pipelines de CI: el modelo procesa prompts de revision de codigo Python con prefill de ~236 tok/s y decodificacion de ~66 tok/s en RTX 5090 con MTP activo, lo que permite integrarlo en un paso de analisis estatico asistido antes del merge, siempre que el contexto del diff quepa en la ventana configurada.
- Generacion de documentacion tecnica y correos de traspaso: el benchmark de "handover email" muestra decodificacion de 52,33 tok/s con MTP, suficiente para redactar documentos de varias paginas en tiempos interactivos (~11 s para 192 tokens en el test).
- Analisis de documentos largos: con 131.072 tokens de contexto y prefill de ~2.340 tok/s, es viable ingerir contratos, informes o bases de codigo extensas y formular preguntas sobre ellas, aunque el TTFT ronda los 56 s para un prompt completo.
- Asistente de calculo y estimaciones: el escenario de calculo de costes de envio demuestra uso en tareas de aritmetica aplicada con pasos intermedios, adecuado para herramientas internas de presupuestacion.
- Despliegue en estacion de trabajo con GPU de consumo: al emitir los expertos no residentes desde SSD, el modelo corre en una RTX 5090 (32 GB) con un working set de proceso de 10,65-11,63 GiB y al menos 4,90 GiB de RAM libre, lo que lo hace viable en equipos de desarrollo de gama alta sin cluster.
- Prototipado e investigacion de tecnicas de inferencia: el pack sirve como banco de pruebas para decodificacion especulativa MTP, perfiles de colocacion de expertos y streaming desde SSD, con configuraciones reproducibles (`config.json`, `basalt-no-mtp.json`, `theta-blend.prof`).
- Servicio local de generacion de texto: Basalt expone un endpoint HTTP en `127.0.0.1:8080`, lo que permite montar un servidor local para pruebas de integracion o demos sin depender de la nube.

## Benchmarks y rendimiento

Los datos proceden de pruebas del autor en Windows nativo con RTX 5090 (32 GB), Ryzen 9 9950X3D, 32 GB de RAM, SSD, Basalt 0.4.0 y KV en INT8. Tres prompts independientes de 4.096 tokens, 192 tokens generados con muestreo greedy:

| Peticion | Prefill off/on (tok/s) | Decode off/on (tok/s) | TTFT off/on (s) | Total off/on (s) |
|---|---:|---:|---:|---:|
| Revision de codigo Python | 225,93 / 235,33 | 53,10 / 66,35 | 18,20 / 17,48 | 21,75 / 20,31 |
| Correo de traspaso | 552,39 / 541,64 | 42,49 / 52,33 | 7,49 / 7,63 | 11,95 / 11,24 |
| Calculo de coste de envio | 587,49 / 600,34 | 24,31 / 34,04 | 7,05 / 6,89 | 14,88 / 12,47 |
| Agregado | 377,90 / 386,53 | 35,93 / 47,20 | 10,91 / 10,66 | 16,19 / 14,67 |

MTP mejoro el throughput de decodificacion agregado un 31,4%, con secuencias de tokens identicas entre las tres ejecuciones emparejadas.

Prompt completo de 131.072 tokens, 256 tokens generados (`--spec 8 --suffix-draft 3`):

| Colocacion de expertos | Prefill (tok/s) | Decode (tok/s) | TTFT |
|---|---:|---:|---:|
| Basalt stock | 2.340 | 37,39 | 56,13 s |
| Theta Blend, dos ejecuciones | 2.305-2.370 | 43,42-46,18 | 55,41-56,98 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack pesa 90,08 GiB, de los cuales 26,82 GiB son la tabla PLE; el modelo no cabe completo en VRAM. Con streaming desde SSD, el working set de proceso medido es de 10,65-11,63 GiB, con al menos 4,90 GiB de RAM de sistema libre.
- GPU recomendadas: el autor solo valida GPUs NVIDIA Blackwell, citando explicitamente la RTX 5090 (32 GB). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: si, en RTX 5090 con 32 GB y CUDA 13 en el PATH. No hay datos para GPUs de 24 GB o menos.
- Almacenamiento: SSD obligatorio para el streaming de expertos y la tabla PLE; el rendimiento varia con la unidad.
- Sistema operativo: Windows x64 con el archivo de Basalt 0.4.0; el autor indica que el modelo y el perfil pueden usarse con una build compatible de Linux, aunque los benchmarks se midieron en Windows.
- Opciones de despliegue: exclusivamente Basalt 0.4.0 (servidor HTTP en el puerto 8080). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill agregado de 377,90 tok/s (sin MTP) a 386,53 tok/s (con MTP) en prompts de 4.096 tokens; decodificacion de 35,93 a 47,20 tok/s; TTFT medio de 10,66-10,91 s. Para 128K tokens, prefill de ~2.340 tok/s y TTFT de ~56 s.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE de gran tamano cuantizados para inferencia local), ni parametros del modelo base que permitan establecer una comparacion rigurosa con alternativas como otros MoE de la familia Qwen o packs comunitarios similares.

## Limitaciones y advertencias

- El repositorio es una conversion comunitaria, no oficial; el autor del modelo base es Agnes AI y este pack no ha sido validado por ellos.
- El modelo base carece de model card publica en la informacion disponible: se desconocen parametros, datos de entrenamiento, idiomas y sesgos.
- La licencia es `other` con nombre apache-2.0-and-qwen-community-1.0; antes de uso comercial debe revisarse la compatibilidad con la licencia Qwen Community 1.0, que impone condiciones adicionales.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de factualidad ni de calibracion.
- Solo texto: no admite entrada multimodal ni audio.
- Idiomas no declarados: no se puede asumir buen rendimiento en castellano sin evaluacion previa.
- Dependencia fuerte del hardware y del SSD: el rendimiento varia con la unidad y con la memoria disponible, y el autor advierte de variacion entre ejecuciones (43,42-46,18 tok/s en decodificacion para el mismo prompt).
- Requiere CUDA 13 y una GPU Blackwell; no hay soporte documentado para GPUs mas antiguas ni para backends alternativos.
- El perfil `theta-blend.prof` se aprendio sobre seis prompts, lo que puede sobreajustar la colocacion de expertos a ese tipo de cargas.
- El modo MTP usa un drafter de un tercero (Qwen3.8 Flash-Next Uncensored); sus caracteristicas y licencia deben verificarse por separado.
- Los benchmarks excluyen el tiempo de arranque del modelo y se midieron en una unica configuracion de hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/2beng2/Agnes-2.5-Pro-Theta-IQ4_XS-Basalt
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-2.5-Pro-Theta/tree/6c06a374dd7f0b0ce254544aebadcf0a4f992b7c
- Drafter donante: https://huggingface.co/klee100/Qwen3.8-Flash-Next-Uncensored-Basalt/tree/946f814d5e4152433186af4aacb3ad4d497691f4
- Basalt 0.4.0 (release): https://github.com/jesdga95/basalt/releases/tag/v0.4.0
- Requisitos de plataforma: https://github.com/jesdga95/basalt/blob/v0.4.0/docs/platforms.md#release-archives
- Referencia de configuracion de Basalt: https://github.com/jesdga95/basalt/blob/v0.4.0/docs/configuration/index.md
