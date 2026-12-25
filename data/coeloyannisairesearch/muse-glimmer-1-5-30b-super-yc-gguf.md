# Coeloyannisairesearch/Muse-Glimmer-1.5-30B-Super-YC-GGUF

## Resumen

Muse Glimmer 1.5 30B Super-YC GGUF es un conjunto de cuantizaciones GGUF de precisión mixta del modelo base `meta-models/Muse-Glimmer-1.5-30B` (27.854.794.240 parámetros), publicadas por el usuario Coeloyannisairesearch. El paquete incluye dos pesos principales (`Super-YC-Glimmer-1.5-17G.gguf`, 14,37 GiB, y `Super-YC-Glimmer-1.5-15G.gguf`, 12,34 GiB) y un borrador de decodificación especulativa DFlash-2 de 1,41 GiB (`dflash-Super-YC-M5-Prime.gguf`). La propuesta es ejecutar el modelo con 65.536 tokens de contexto, KV cache `q8_0` y sin swap, en un Mac Apple Silicon de 24 GB con `llama.cpp` estándar.

El problema que resuelve es de ajuste de memoria y latencia: según la model card, el reparto por defecto de Glimmer 1.5 con razonamiento en `xhigh` tarda unos 137 s por tarea y las cuantizaciones Q4 convencionales con borradores de 1,88 GB superan el techo de Metal de macOS (unos 17,5 GiB). La combinación propuesta, con `reasoning_effort` en `low`, reporta 18,5 s por tarea y 7,4× de aceleración frente a `xhigh`, manteniendo o mejorando la puntuación en las pruebas incluidas.

La relevancia es práctica: demuestra que un modelo de casi 28.000 millones de parámetros puede operar con contexto de 65k en hardware de consumo Apple Silicon, con decodificación especulativa sin pérdida (paridad greedy 64/64 frente a la ejecución en solitario) y con soporte declarado en `llama.cpp` a partir de la build b13465. La cuantización está orientada exclusivamente a inglés y a decodificación de texto con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (es una cuantización GGUF; la arquitectura del modelo base no se detalla en la información) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; el nombre comercial es 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuración probada con KV `q8_0` y sin swap) |
| Tipos de cuantizacion | GGUF de precisión mixta en dos variantes (`17G` y `15G`); no se describen tipos de cuantización por tensor |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos principales y borrador DFlash); repo de 30,2 GB |

## Arquitectura y entrenamiento

La ficha corresponde a artefactos de inferencia, no a un entrenamiento propio: los GGUF se cuantizan directamente desde los pesos oficiales BF16 de Meta del modelo `Muse-Glimmer-1.5-30B`, con relación `base_model_relation: quantized` respecto a `meta-models/Muse-Glimmer-1.5-30B` y `meta-models/Muse-Glimmer-1.5-30B-assistant`, indicando este último que existe una variante ajustada como asistente. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable es el borrador de decodificación especulativa DFlash-2: un archivo de 1,41 GiB (1,51 GB) que se empareja con cualquiera de los GGUF de Glimmer 1.5 y que, según la model card, es 370 MB menor que los borradores de 1,88 GB de Meta, Unsloth e ISTA-DASLab, con mayor aceptación que los borradores `Q4_0` de `ggml-org` y `bartowski`. Se invoca con `--spec-type draft-dflash --spec-draft-n-max 7`; con `n` de 5 a 10, el rendimiento cae a la mitad a partir de `n >= 8` (de 19-25 tok/s a 11-14 tok/s). Los autores reportan paridad greedy 64/64 frente a la ejecución sin borrador en el 17G, el 15G y en `GSQ-RCO IQ3_XXS`.

El ajuste de memoria se logra combinando cuantización de precisión mixta, KV cache cuantizada en `q8_0` (claves y valores), atención Flash (`-fa on`) y batch/unbatch de 512 (`-b 512 -ub 512`). El modelo base exponen un parámetro de esfuerzo de razonamiento (`low`, `medium`, `xhigh`), seleccionable mediante `--chat-template-kwargs`; la model card no menciona etiquetas think de otro tipo.

## Capacidades

- Generación de texto conversacional e instructiva, orientada a tareas de codificación y razonamiento, con esfuerzo de razonamiento configurable (`low`, `medium`, `xhigh`).
- Llamada a herramientas y funciones: 195/210 (92,9%) en BFCL parallel tools en modo `low` y 360/400 (90,0%) en la variante de 15G en modo `xhigh`.
- Razonamiento multi-paso implícito en tareas de programación y matemáticas, con desempeño medido en HumanEval+, LiveCodeBench y MMLU-Pro.
- Recuperación en contexto largo: 6/6 en pruebas NIAH a 32K y 58K tokens en modo `xhigh`.
- Decodificación especulativa con borrador DFlash-2 lossless (paridad greedy 64/64), aplicable a cualquier GGUF de Glimmer 1.5.
- Capacidades multilingües: limitadas al inglés según el campo `language` del modelo.
- No se declaran capacidades de visión, audio ni modo agente autónomo fuera del uso de herramientas vía chat template.

## Casos de uso

- Asistente de programación local en un Mac de 24 GB: con el 15G y `reasoning_effort: low`, el modelo responde a 23-30 tok/s y 150/164 en HumanEval+ en modo `medium`, con unos 9 GB de margen para IDE y navegador; es adecuado para refactorizaciones y generación de tests integrándose en un servidor local compatible con API de estilo OpenAI (`llama-server` en `127.0.0.1:8080`).
- Automatización de agentes con herramientas (tool calling) en pipelines de CI/CD: los 360/400 en BFCL del 15G permiten orquestar llamadas a comandos, consultas a bases de datos o APIs HTTP desde un proceso de integración, manteniendo el contexto de 65k para logs y diffs largos.
- Análisis de repositorios grandes en un solo paso: con 65.536 tokens de ventana y `-ctk q8_0 -ctv q8_0`, cabe un módulo completo, un conjunto de archivos modificados o una revisión de pull request extensa sin trocear en exceso.
- Evaluación de calidad de código en entornos sin acceso a la nube: el despliegue local en `llama.cpp` evita enviar el código fuente a terceros, lo que es útil en entornos regulados o con datos propietarios.
- Prototipado de razonamiento de mayor coste bajo demanda: usar `low` en el día a día y cambiar a `medium` (359/400 BFCL, 51/60 MMLU-Pro) o `xhigh` (156/164 HE+, 54/60 MMLU-Pro, 48/60 LiveCodeBench) eliminando el parámetro `--chat-template-kwargs`, sin cambiar de archivo.
- Despliegue en estaciones de trabajo con GPU de clase 16 GB: el 15G con borrador ocupa 15.311 MiB con 65k de contexto y 0 swap, lo que permite ejecutar el modelo en máquinas compactas y consultar por API local desde scripts de análisis.
- Recuperación y verificación sobre documentos largos: las pruebas NIAH con 6/6 a 32K y 58K respaldan pipelines de extracción de datos o control de consistencia sobre normativas y especificaciones extensas.

## Benchmarks y rendimiento

Resultados reportados por la model card (no verificados de forma independiente). Las cifras son sobre conjuntos parciales en varios casos.

| Prueba | 17G + M5-Prime `xhigh` | 17G `medium` | 17G `low` | 15G `xhigh` | 15G `medium` |
|---|---:|---:|---:|---:|---:|
| HumanEval+ | 156/164 | 152/164 | 153/164 (18,5 s/tarea) | no disponible | 150/164 |
| MMLU-Pro | 54/60 | no disponible | no disponible | 52/60 | no disponible |
| LiveCodeBench | 48/60 | no disponible | no disponible | no disponible | no disponible |
| BFCL parallel tools | 193/210 | 196/210 | 195/210 | 360/400 | 359/400 |
| NIAH 32K y 58K | 6/6 | no disponible | no disponible | no disponible | no disponible |
| Aceptación de borrador | no disponible | no disponible | 54,3% | no disponible | no disponible |
| Velocidad | ~8-9 tok/s en solitario | ~49-51 s/tarea | 28,5-30,8 tok/s (picos) | 22,3 tok/s | no disponible |

Otras métricas declaradas: perplexity en código y WikiText-2 inferior a Unsloth `UD-Q3_K_XL` y a ISTA-DASLab `GSQ-RCO IQ3_XXS`; 64/64 de paridad greedy del borrador frente a la ejecución sin él en tres configuraciones.

## Requisitos de hardware

- VRAM/VRAM unificada estimada: 17.391 MiB con el 17G + borrador a 65k de contexto; 15.311 MiB con el 15G + borrador a 65k y 0 swap; techo práctico de Metal en macOS en torno a 17,5 GiB.
- GPU recomendadas: Apple Silicon de 24 GB (configuración objetivo de la model card, etiqueta `24gb-mac`) y clase de 16 GB de VRAM/unified. No se indican pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Mac de 24 GB con el 17G (dedicada) y el 15G (multitarea); se anuncia un build de 12G para Mac de 16 GB, aún no publicado.
- Opciones de despliegue: `llama.cpp` (build b13465 o superior) con `llama-server`, `--spec-type draft-dflash`, `-ngl 999 -ngld 999`, `-c 65536 -ctk q8_0 -ctv q8_0 -fa on`, `-b 512 -ub 512`; endpoints compatibles según la etiqueta `endpoints_compatible`.
- Latencia y throughput: 18,5 s/tarea en `low` en HumanEval+ (7,4× más rápido que `xhigh` con 137 s y 2,6× frente a `medium` con 49 s), 23-30 tok/s en modo `low` con borrador y 11-14 tok/s si se sube `--spec-draft-n-max` a 8 o más.
- Nota de convivencia con macOS: a 17,4 GiB de ocupación GPU, macOS puede bloquear `coreaudiod` o hacer swap si Chrome o un IDE retienen más de 2 GB.

## Comparativa con modelos similares

Datos tomados de la model card; no hay datos propios del resto de modelos.

| Aspecto | Muse-Glimmer 1.5 17G/15G Super-YC | Glimmer 1.5 cuantizaciones Q4 de Meta/Unsloth | Glimmer 1.5 `GSQ-RCO IQ3_XXS` (ISTA-DASLab) |
|---|---|---|---|
| Parámetros | 27.854.794.240 (cuantizado) | no disponible | no disponible |
| Contexto | 65.536 tokens con KV `q8_0` | 65.536 (con restricciones de memoria) | 65.536 (con restricciones de memoria) |
| Memoria con borrador | 17.391 MiB (17G) / 15.311 MiB (15G) | Excede el techo de ~17,5 GiB en Mac de 24 GB con borrador de 1,88 GB | no disponible |
| Perplexity en código y WikiText-2 | Inferior (mejor) | Superior a la variante Super-YC | Superior a la variante Super-YC |
| Borrador especulativo | 1,41 GiB, aceptación 54,3% | 1,88 GB | 1,88 GB |
| Licencia | Apache 2.0 | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: solo inglés (`en`); el rendimiento en castellano u otros idiomas no está evaluado.
- Sesgos: no se publica información sobre sesgos, datos de entrenamiento ni filtraciones de contenido.
- Alucinación: no hay datos de calibración o tasas de alucinación; el uso de herramientas debe validarse en producción con comprobación externa de argumentos y resultados.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan obligaciones de atribución adicionales ni la licencia del modelo base más allá de la declaración del repositorio.
- Los pesos son cuantizaciones realizadas por un tercero (`Coeloyannisairesearch`), no por el desarrollador del modelo base; la calidad y la fidelidad a los pesos oficiales dependen de ese proceso.
- Los benchmarks se han medido sobre subconjuntos parciales (por ejemplo, BFCL detenido en 210 de 400 tareas por el límite de memoria) y no de forma independiente.
- Configuración sensible: el ajuste `--spec-draft-n-max` por encima de 7 reduce el rendimiento a la mitad; cambiar `-b`/`-ub` o el tipo de KV puede exceder el techo de Metal en Mac de 24 GB.
- En 24 GB de RAM unificada, la variante 17G deja muy poco margen para otras aplicaciones; se recomienda la 15G para uso multitarea.
- No se declaran soporte para visión, audio, ni contextos superiores a 65.536 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Coeloyannisairesearch/Muse-Glimmer-1.5-30B-Super-YC-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante asistente del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Archivos del repositorio: `Super-YC-Glimmer-1.5-17G.gguf`, `Super-YC-Glimmer-1.5-15G.gguf`, `dflash-Super-YC-M5-Prime.gguf`
- Servidor local sugerido: http://127.0.0.1:8080 (según el comando `llama-server` de la model card)
