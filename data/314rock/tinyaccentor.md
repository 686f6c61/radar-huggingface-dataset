# 314rock/TinyAccentor

## Resumen

TinyAccentor es un modelo neuronal de prediccion de acento lexico en ucraniano desarrollado por el usuario 314rock. Su tarea es determinar la silaba tonica de cada palabra en texto ucraniano, incluyendo la desambiguacion de heteronimos (palabras con la misma grafia pero distinta silaba tonica segun el significado), un problema relevante para la sintesis de voz (TTS) en ucraniano, donde la pronunciacion correcta depende del acento.

El modelo se distribuye empaquetado dentro del motor TinyAccent 0.6.1, escrito en Rust seguro con soporte opcional de SIMD, y se ejecuta en CPU en un entorno de 9,6 MiB por archivo. Cada archivo `.tacc` incluye los lexicos y 8,53 millones de parametros neuronales. El autor publica dos variantes v5: Extended v5 (la predeterminada) y Standard v5, con distinto conjunto de datos de entrenamiento.

Es relevante porque ofrece inferencia completamente offline en CPU con un tamano de menos de 10 MiB, adecuada para integrarse en pipelines de TTS o aplicaciones Rust/WASM sin GPU, y con resultados competitivos segun el benchmark propio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de prediccion de acento con etapa CNN (Stage 2) y mecanismo de atencion (Stage 3) sobre hasta 64 tokens |
| Parametros totales | 8,53 millones (neuronales; los archivos `.tacc` incluyen ademas lexicos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 64 tokens en la etapa de atencion (Stage 3) |
| Tipos de cuantizacion | Int8 (etiqueta `int8` del repositorio); no se detallan otros formatos |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | `apache-2.0-engine-mixed-model-provenance` (motor Apache-2.0, datos de modelo con procedencia mixta) |
| Formato de pesos | `.tacc` (archivo empaquetado del motor TinyAccent con lexicos y pesos neuronales) |

## Arquitectura y entrenamiento

El modelo se describe como una red neuronal ligera entrenada desde cero. La model card menciona una "Stage 2 CNN" y una "Stage 3" que atiende sobre hasta 64 tokens, lo que sugiere una arquitectura por etapas con una red convolucional y una capa de atencion limitada a frases o fragmentos cortos. No se especifican el numero de capas, dimensiones de embeddings ni el mecanismo exacto de atencion.

En cuanto al entrenamiento, Extended v5 incorpora en la Stage 3 el conjunto `uk-stress-dataset` v1.1, mientras que Standard v5 excluye ese conjunto y usa recursos derivados de ULIF y UberText. Ambas ediciones comparten el lexico de Extended v4 y la Stage 2 CNN. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF, DPO u otras. El motor esta escrito en Rust seguro con SIMD opcional, y los archivos v5 son compatibles con los runtimes 0.5.0, 0.6.0 y 0.6.1.

## Capacidades

- Prediccion de acento lexico en texto ucraniano: marca la silaba tonica de cada palabra.
- Desambiguacion de heteronimos ucranianos (por ejemplo, formas como "гори" con distinto acento segun el contexto sintactico o semantico).
- Integracion con sistemas TTS para mejorar la pronunciacion del ucraniano.
- Formatos de salida configurables: `acute` (por defecto, `го́ри`), `plus-after` (`го+ри`), `plus-before` (`г+ори`) e `ipa` (`гˈори`).
- Ejecucion offline en CPU tras la descarga, sin necesidad de GPU.
- Librerias de cliente en Python (`tinyaccent` en PyPI) y Rust (`tinyaccent` crate).
- Integracion con `huggingface_hub` para descarga de los archivos `.tacc`.
- No se describen capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Sintesis de voz (TTS) en ucraniano: el modelo proporciona la silaba tonica necesaria para generar prosodia correcta en motores TTS; su salida en formato `ipa` o `acute` puede alimentar directamente la capa de fonemizacion.
- Aplicaciones Rust y WASM en navegador: al pesar 9,6 MiB y ejecutarse en CPU, el modelo cabe en un entorno WASM para resaltar acentos en textos ucranianos del lado del cliente.
- Diccionarios y herramientas linguisticas: puede anotar automaticamente corpus ucranianos con marcas de acento para lexicografia o investigacion linguistica.
- Aplicaciones educativas para aprendizaje de ucraniano: mostrar la silaba tonica de forma automatica en ejercicios de lectura y pronunciacion.
- Procesamiento de audio en servidores sin GPU: al ejecutarse offline en CPU con 8,53 M de parametros, es viable en entornos de bajo recursos para pipelines batch de transcripcion o doblaje.
- Desambiguacion de homografos en analisis morfologico: la atencion sobre hasta 64 tokens permite usar contexto de frase para resolver heteronimos como "гори" (montanas frente a verbo "quemar").
- Preprocesado de audiolibros: el autor menciona comparaciones con audiolibros en sus benchmarks, lo que indica uso en la lectura automatizada de textos extensos fragmentados en frases.

## Benchmarks y rendimiento

| Modelo | Tamano | UK-StressBench composite | UNLP Official macro-F1 |
|---|---:|---:|---:|
| tinyAccent Extended v5 (predeterminado) | 9,6 MiB | 91,55 % | 79,27 % |
| tinyAccent Standard v5 | 9,6 MiB | 83,69 % | 73,24 % |

Los resultados de UK-StressBench y UNLP Official macro-F1 provienen de la model card del autor. No se han publicado en la informacion disponible resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K, etc.) ni comparativas con modelos de terceros.

## Requisitos de hardware

- Inferencia en CPU: el modelo se disena para ejecutarse en CPU sin GPU; el repositorio usa etiquetas `cpu` e `int8`.
- Memoria: los archivos `.tacc` ocupan 9,6 MiB cada uno; no se especifica VRAM ni RAM adicional necesaria para el runtime.
- GPU recomendadas: no aplica ni disponible; el modelo no esta pensado para GPU y no se listan GPU compatibles.
- Cabe en cualquier consumer GPU e incluso en CPU; no se detallan requisitos de VRAM porque la ejecucion es en CPU.
- Opciones de despliegue: runtime propio TinyAccent (Rust crate `tinyaccent`, paquete Python `tinyaccent` en PyPI), con soporte WASM y SIMD opcional. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. La model card compara unicamente las dos variantes v5 de TinyAccent (Extended y Standard). No se dispone de datos de otros modelos de prediccion de acento lexico en ucraniano para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La Stage 3 atiende sobre hasta 64 tokens; los parrafos largos deben dividirse en frases para un procesamiento correcto.
- Los monosilabos se dejan sin marcar por defecto.
- Los sentidos de heteronimos raros, arcaicos, dialectales o altamente especializados que no esten en los datos de entrenamiento pueden fallar.
- Solo soporta ucraniano (`uk`); no se documenta soporte multilingue.
- La licencia es `apache-2.0-engine-mixed-model-provenance`: el motor es Apache-2.0, pero los datos del modelo tienen procedencia mixta y redistribucion sujeta a los terceros especificados en `THIRD_PARTY_NOTICES.md`. Es necesario revisar ese archivo antes de un uso comercial o de redistribucion.
- El modelo es un predictor de acento, no un generador de texto; no admite chat, agentes ni tool calling.
- Los benchmarks reportados son del autor y no se ha publicado una evaluacion independiente.
- El proyecto tiene descargas bajas (115) y sin likes, lo que puede indicar una adopcion limitada y menor validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/314rock/TinyAccentor
- Archivo Extended v5: https://huggingface.co/314rock/TinyAccentor/resolve/main/tinyaccent-extended-v5.tacc
- Archivo Standard v5: https://huggingface.co/314rock/TinyAccentor/resolve/main/tinyaccent-standard-v5.tacc
- Checksums: https://huggingface.co/314rock/TinyAccentor/blob/main/SHA256SUMS.txt
- Avisos de terceros: https://huggingface.co/314rock/TinyAccentor/blob/main/THIRD_PARTY_NOTICES.md
- Repositorio del motor TinyAccent: https://github.com/314rock/TinyAccentor
- Release v0.6.1: https://github.com/314rock/TinyAccentor/releases/tag/v0.6.1
- Model card del repositorio: https://github.com/314rock/TinyAccentor/blob/v0.6.0/MODEL_CARD.md
- Benchmarks completos: https://github.com/314rock/TinyAccentor/blob/v0.6.0/BENCHMARKS.md
- Paquete Python en PyPI: https://pypi.org/project/tinyaccent/
