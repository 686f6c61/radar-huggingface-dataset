# Eyesix/Muse-Glimmer-1.5-30B-eoc-min-GGUF

## Resumen

Eyesix/Muse-Glimmer-1.5-30B-eoc-min-GGUF es una compilación GGUF de cuantización agresiva del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario Eyesix dentro de su serie "EoC-Min". El propósito declarado de la serie es reducir el peso en memoria hasta el mínimo viable que mantenga generación coherente en varios dominios sobre hardware local con recursos limitados.

El archivo único `Muse-Glimmer-1.5-30B-eoc-min.gguf` ocupa 8,34 GB (8.344,0 MB) para un modelo con 27.854.794.240 parámetros (unos 27,85 mil millones), lo que equivale a 2,396 bits por peso (bpw) y una reducción del 85,0 % frente a BF16 de 16 bits. La cuantización se realizó directamente desde los pesos BF16 oficiales mediante llama.cpp con asignación de precisión mixta personalizada y cuantización calibrada.

La relevancia práctica es que permite ejecutar un modelo de ~28B en GPUs de consumo y en máquinas con poca VRAM, a costa de una pérdida de calidad que el autor no cuantifica. No se publican datos de idiomas, benchmarks ni evaluaciones de calidad en la información disponible, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con 2,396 bpw efectivos, precision mixta calibrada (un unico archivo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

Datos adicionales del repositorio: tamano del repo 8,3 GB; archivo `Muse-Glimmer-1.5-30B-eoc-min.gguf` de 8,34 GB (8.344,0 MB); pipeline text-generation; libreria gguf; etiqueta conversational; endpoints_compatible.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base meta-models/Muse-Glimmer-1.5-30B: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, cabezas de atencion o dimensiones. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones tecnicas concretas.

Lo unico documentado es el proceso de compresion: la cuantizacion se genero desde los pesos BF16 oficiales (via ggml-org/Muse-Glimmer-1.5-30B-GGUF) con llama.cpp y con un esquema de precision mixta calibrado, lo que sugiere que distintas capas o tensores reciben bits diferentes en lugar de un unico formato uniforme. El resultado declarado es 2,396 bpw efectivos, un regimen muy agresivo (por debajo de los 3 bpw tipicos de las cuantizaciones de baja precision usuales en GGUF). Existe un tier mayor en la misma serie, Muse-Glimmer-1.5-30B-eoc-GGUF, orientado a mayor fidelidad.

## Capacidades

- Generacion de texto conversacional y multimodalidad textual de dominio general, segun la etiqueta conversational y el pipeline text-generation del repositorio.
- Ejecucion local mediante llama.cpp y Ollama, lo que permite uso offline en hardware modesto.
- Compatibilidad con endpoints compatibles (etiqueta endpoints_compatible del Hub).
- Soporte de tool calling o function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible (el campo de idiomas esta vacio).
- Modo de pensamiento, vision o audio: no disponible en la informacion.
- Calidad por dominio tras la cuantizacion a 2,396 bpw: no cuantificada por el autor.

## Casos de uso

- Prototipado de aplicaciones conversacionales en portatil con GPU de 8-12 GB: el archivo de 8,34 GB cabe en VRAM de 12 GB dejando margen para la cache KV en contextos cortos, lo que permite iterar sobre prompts y evaluar comportamiento antes de subir a un tier de mayor precision.
- Investigacion sobre cuantizacion extrema: el modelo sirve como sujeto de estudio para medir el efecto de 2,396 bpw sobre tareas de generacion, comparando contra el tier eoc-GGUF y contra el modelo BF16 original.
- Demos offline y entornos sin conectividad: la distribucion en un unico archivo GGUF simplifica el despliegue en equipos aislados, ponencias y pruebas de campo mediante `ollama run hf.co/Eyesix/Muse-Glimmer-1.5-30B-eoc-min-GGUF`.
- Generacion de texto auxiliar en pipelines por lotes con presupuesto de memoria ajustado: al ocupar menos de 9 GB, el modelo puede coexistir con otros procesos en un nodo con GPU unica, siempre que las tareas toleren la degradacion de calidad propia de la cuantizacion.
- Banco de pruebas de servidores de inferencia: sirve para validar configuraciones de llama.cpp (`-ngl`, `-fa on`) y medir latencia y uso de memoria de un modelo de ~28B en regimen de baja precision.
- Educacion y formacion: con una licencia Apache-2.0 heredada del modelo base, el archivo es facil de redistribuir en talleres y entornos de aula para demostrar ejecucion local de modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8,4 GB solo para los pesos; en la practica se recomienda al menos 10-12 GB para incluir la cache KV y el overhead de llama.cpp, cuya magnitud depende de la longitud de contexto, dato no disponible.
- GPU recomendadas: RTX 3090, RTX 4080, RTX 4090 y RTX 5090 para uso de consumo; A100, H100 o L40S para despliegue en servidor. Tambien funciona en Apple Silicon con memoria unificada de 16 GB o mas.
- Cabe en GPU de consumo de 12 GB y, con contextos cortos y configuracion cuidadosa, es posible que en tarjetas de 10 GB; no es viable en GPU de 8 GB solo por VRAM porque los pesos ya ocupan 8,34 GB.
- Opciones de despliegue: llama.cpp (comando documentado `llama-cli -m Muse-Glimmer-1.5-30B-eoc-min.gguf -ngl 99 -fa on -p "Hello!"`), Ollama (`ollama run hf.co/Eyesix/Muse-Glimmer-1.5-30B-eoc-min-GGUF`) y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que no se recomiendan para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Licencia | Estado |
|---|---|---|---|---|---|
| Eyesix/Muse-Glimmer-1.5-30B-eoc-min-GGUF | ~27,85B | no disponible | GGUF 2,396 bpw, 8,34 GB | Apache-2.0 | publicado (0 descargas) |
| Eyesix/Muse-Glimmer-1.5-30B-eoc-GGUF | ~27,85B (modelo base) | no disponible | GGUF, tier mayor (tamano no disponible) | Apache-2.0 | publicado |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF | ~27,85B | no disponible | GGUF oficial de llama.cpp | no disponible | publicado |
| meta-models/Muse-Glimmer-1.5-30B | ~27,85B | no disponible | BF16 (pesos originales) | Apache-2.0 | publicado |

La comparacion se limita a variantes del mismo modelo base, porque no se dispone de datos de contexto ni de rendimiento que permitan contrastarlo con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- La cuantizacion a 2,396 bpw es muy agresiva: es esperable deterioro en razonamiento, seguimiento de instrucciones, codigo y hechos precisos, aunque el autor no aporta mediciones. El propio nombre "eoc-min" la presenta como tier minimo, no como opcion de uso general.
- No hay informacion sobre sesgos del modelo base ni si la cuantizacion los amplifica.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en regimenes por debajo de 3 bpw suele aumentar.
- Idiomas soportados y longitud de contexto no disponibles: no se debe asumir cobertura multilingue ni ventanas largas.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene verificar que el modelo base meta-models/Muse-Glimmer-1.5-30B efectivamente se distribuye bajo Apache-2.0 y revisar posibles terminos adicionales no transitivos.
- Repositorio sin descargas ni likes y creado el 2026-12-30: madurez y soporte de la cuantizacion no verificados por la comunidad.
- Arquitectura y procesamiento de plantillas de chat no documentados en la informacion: el flag conversational no detalla el formato de prompt, lo que puede requerir pruebas manuales al integrarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/Muse-Glimmer-1.5-30B-eoc-min-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Tier mayor de la serie: https://huggingface.co/Eyesix/Muse-Glimmer-1.5-30B-eoc-GGUF
- GGUF oficial de llama.cpp del modelo base: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
