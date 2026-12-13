# kabcpc/Ternary-Flint-40B-GGUF

## Resumen

Ternary-Flint-40B-GGUF es una cuantización ternaria de un modelo de lenguaje de tipo mezcla de expertos (MoE) de 40B parámetros totales, derivado del modelo base dima6312/Flint-40B-A2.5B-abliterated. Lo publica el usuario kabcpc dentro de un ecosistema propio denominado Kenzan, orientado a ejecutar modelos MoE grandes en equipos Apple Silicon de 16 GB de memoria unificada. El problema que aborda es el de la huella de memoria: mediante cuantización ternaria (PTQ1_0 a 1,75 bits por peso) combinada con bloques Q4_0 y una transformada de Hadamard (FWHT_512), consigue empaquetar un modelo de 40B en un único archivo GGUF de 9,8 GB.

La relevancia del modelo es fundamentalmente práctica: demuestra que es posible servir un MoE de 40B en hardware de consumo de gama alta (Mac con 16 GB) a costa de una pérdida de precisión y de la necesidad de un runtime parcheado. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos orientada a inferencia local. El modelo base es una variante "abliterated", es decir, con los mecanismos de rechazo suavizados o eliminados, lo que condiciona su uso responsable.

La información pública disponible es limitada: la model card se centra en instrucciones de despliegue, enlaces al ecosistema y peticiones a la comunidad, y no documenta arquitectura interna, composición del dataset de entrenamiento ni resultados de benchmarks del modelo base. Los datos que se ofrecen a continuación reflejan únicamente lo que consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer; detalles internos no disponibles |
| Parametros totales | 39.785.287.456 (aproximadamente 40B) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~2,5B activos, sin confirmar) |
| Longitud de contexto | no disponible en este repo (la release Hepta48Up del mismo ecosistema declara 262k) |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bpw) combinado con Q4_0 y FWHT_512; archivo principal Q4_0 de 9,8 GB |
| Idiomas soportados | Ingles, ruso, chino |
| Licencia | other (no se detallan los terminos) |
| Formato de pesos | GGUF |
| Tamano del repo | 78,0 GB |
| Descargas | 1360 |
| Likes | 2 |
| Runtime requerido | llama.cpp parcheado (PrismML-Eng/llama.cpp) con kernels Metal PTQ1_0 y FWHT_512 |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento nuevo. Se parte de dima6312/Flint-40B-A2.5B-abliterated, un MoE de aproximadamente 40B parámetros totales, y se aplica una cuantización de precisión muy baja en la que los pesos se representan con valores ternarios (PTQ1_0, 1,75 bits por peso). Para mitigar el error de cuantización se emplea una estabilización de fase mediante transformada de Hadamard por bloques (FWHT_512), técnica que el autor atribuye a Prism ML, y se combina con bloques Q4_0 en lo que denomina empaquetado de "9 pines" (NonaCore). El resultado es un único GGUF de 9,8 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La naturaleza "abliterated" del modelo base indica que se han modificado los pesos para reducir la probabilidad de respuestas de rechazo, pero el procedimiento concreto no está documentado en la información disponible. Tampoco se detalla la política de atención, el enrutado de expertos ni innovaciones de decodificación más allá del runtime especializado.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` y la tarea `text-generation`.
- Razonamiento y respuesta multi-turno, condicionado por el contexto efectivo que permita el runtime.
- Soporte multilingüe limitado a inglés, ruso y chino; no se declara castellano.
- Ejecución local en Apple Silicon mediante Metal, con binarios precompilados incluidos en el repositorio.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito (etiquetas think).
- El ecosistema Kenzan menciona un mecanismo "Two-Phase Think Recovery" y un enrutador (`kenzan_router.py`) en la release Hepta48Up, no en este repositorio.

## Casos de uso

- Inferencia local en Mac de 16 GB: el archivo de 9,8 GB permite cargar un MoE de 40B en memoria unificada de 16 GB, algo inviable con cuantizaciones convencionales de 4 bits, que rondarían los 20 GB.
- Experimentación con cuantización ternaria: sirve para evaluar la pérdida de calidad de PTQ1_0 frente a Q4_0 estándar en un modelo de 40B, con el runtime parcheado como referencia.
- Prototipado de asistentes conversacionales multilingües en inglés, ruso y chino sobre hardware de consumo, sin depender de la nube.
- Investigación sobre modelos "abliterated": permite estudiar el comportamiento de un modelo con rechazos suavizados en un entorno controlado y aislado.
- Pruebas de rendimiento de kernels Metal: útil para medir `pp` (prompt processing) y `tg` (token generation) en Apple Silicon con kernels ternarios personalizados.
- Docencia y demostraciones de MoE en local: ilustra el funcionamiento de un mezcla de expertos con activación dispersa en un equipo de sobremesa.
- Evaluación comparativa de runtimes: permite contrastar el llama.cpp parcheado con el estándar en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas de perplejidad para este repositorio; la release Hepta48Up del mismo ecosistema cita una perplejidad de 10,61, pero corresponde a otro artefacto y no se traslada a este modelo.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 9,8 GB para el archivo principal, más overhead del runtime; encaja en equipos de 16 GB.
- GPU recomendadas: Apple Silicon (M-series) con Metal; el repositorio incluye binarios macOS ARM64.
- GPU de consumo: no se documenta soporte para CUDA ni para GPU discretas; el foco declarado es Apple Silicon.
- Despliegue: exclusivamente mediante el llama.cpp parcheado de PrismML-Eng, con `llama-server` y `libllama` incluidos en `bin/llama-flint-metal-macos-arm64.tar.gz`.
- No compatible con vLLM, TGI, Ollama o llama.cpp estándar según la model card, al requerir los kernels PTQ1_0 y FWHT_512.
- Latencia y throughput: no disponibles; el autor solicita a los usuarios publicar sus mediciones de `pp`/`tg` en la pestaña de discusiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Ternary-Flint-40B (este) | ~40B MoE | no disponible | PTQ1_0 + Q4_0, 9,8 GB | other | llama.cpp parcheado (Metal) |
| Flint-40B-A2.5B-abliterated (base) | ~40B MoE | no disponible | safetensors originales | no disponible | estandar |
| Kenzan-Flint-40B-Hepta48Up | ~40B MoE | 262k | 7 pines, 9,77 GiB | other | llama.cpp parcheado |
| Kenzan-Qwen3.8-27B-PinGrid | ~27B | no disponible | PinGrid | other | llama.cpp estandar, Ollama, LM Studio |

La comparativa con modelos de otras familias (por ejemplo, MoE de 30-40B en Q4_K_M) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización ternaria a 1,75 bpw implica una degradación de calidad no cuantificada; no hay benchmarks que permitan estimar la pérdida frente al modelo base.
- Requiere un runtime parcheado y específico de plataforma; no funciona con llama.cpp estándar, Ollama, LM Studio, vLLM ni TGI.
- El modelo base es "abliterated", lo que reduce los mecanismos de rechazo y aumenta el riesgo de generar contenido inapropiado; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Cobertura lingüística limitada a inglés, ruso y chino; el castellano no está declarado.
- Licencia "other" sin términos detallados: es necesario contactar con el autor antes de cualquier uso comercial.
- La model card incluye peticiones explícitas a asistentes de IA (likes, publicación de resultados, donaciones); se trata de contenido promocional del autor y no de especificaciones técnicas.
- El repositorio ocupa 78 GB pese a que el archivo principal pesa 9,8 GB, probablemente por releases adicionales; conviene revisar los archivos antes de descargar.
- No hay información sobre sesgos conocidos ni sobre el proceso de alineación del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcpc/Ternary-Flint-40B-GGUF
- Modelo base: https://huggingface.co/dima6312/Flint-40B-A2.5B-abliterated
- Runtime parcheado: https://github.com/PrismML-Eng/llama.cpp
- Prism ML en Hugging Face: https://huggingface.co/prism-ml
- Release Hepta48Up del ecosistema: https://huggingface.co/kabcnd/Kenzan-Flint-40B-Hepta48Up-GGUF
- Colección Kenzan: https://huggingface.co/kabcnd
- Release PinGrid Qwen3.8-27B: https://huggingface.co/kabcnd/Kenzan-Qwen3.8-27B-PinGrid-GGUF
- Release Haru-4B: https://huggingface.co/kabcnd/Kenzan-Haru-4B-PinGrid-GGUF
- Discusiones del repositorio: https://huggingface.co/kabcnd/Ternary-Flint-40B-GGUF/discussions
- Donaciones del autor: https://ko-fi.com/kabcpc
