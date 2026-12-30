# Lemonbuds/Muse-Glimmer-1.5-30B-INT4-CPU-LLMs

## Resumen

Muse Glimmer 1.5 30B INT4 CPU-LLMs es un repositorio de Lemonbuds que no contiene pesos propios, sino la documentación y utilidades de un motor de inferencia en C++ (CPU-LLMs) capaz de ejecutar los pesos cuantizados a 4 bits publicados por Meta de Muse Glimmer 1.5 30B, junto con su modelo borrador (*drafter*) para decodificación especulativa, sin necesidad de GPU. El objetivo es permitir la ejecución de un modelo de 30.000 millones de parámetros en equipos con 16-24 GB de memoria RAM, algo inviable con el fichero GGUF de 4 bits de Meta (15,7 GB) en máquinas de 16 GB.

El motor aprovecha instrucciones AVX-512 VBMI (Intel desde Ice Lake, AMD desde Zen 4) y AMX en procesadores Xeon, y ofrece alternativas con pesos de 3 bits propios (Lemon Zest y Lemon Drop) para equipos más modestos. La propuesta resulta relevante porque demuestra que un modelo de razonamiento de 30B con contexto de 131.072 tokens puede servir con latencias utilizables (10-13 tokens/s en un solo usuario, 52 tokens/s en 32 peticiones concurrentes) sobre hardware sin acelerador gráfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificacion especulativa mediante modelo drafter (no se detalla si es denso o MoE) |
| Parametros totales | 30.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | INT4 (pesos oficiales de Meta), 3 bits (variantes Lemon Zest y Lemon Drop), 2 bits (GGUF UD-IQ2_XXS con parche) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos INT4 de Meta descargados por el script de setup; no se distribuyen pesos en este repositorio |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base (Muse Glimmer 1.5 30B, desarrollado por Meta), más allá de que emplea decodificación especulativa con un modelo borrador que propone un árbol de candidatos y el modelo principal los verifica, produciendo aproximadamente cinco tokens por pasada. El motor CPU-LLMs está escrito en C++ y reordena los pesos INT4 de Meta en el formato que espera, sin aplicar cuantización adicional, de modo que la calidad numérica es la del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El motor incluye una función de reparación de caché (*cache repair*) que, tras una edición en un texto largo, permite reconstruir el estado en lugar de reprocesar todo el contexto: una frase insertada en medio de 126.000 tokens obtiene primera respuesta en 3,5 segundos frente a 8 minutos, según mediciones del autor con pesos de 3 bits.

## Capacidades

- Generación de texto en inglés con razonamiento de bajo nivel (según la referencia a un desarrollador que publicó resultados con "low reasoning").
- Generación de código: HumanEval+ 92,7 %, LiveCodeBench v6 66,9 % según la fuente citada.
- Razonamiento matemático: AIME 2026 80,0 % según la misma fuente.
- Contexto largo de hasta 131.072 tokens, con soporte de reparación de caché tras ediciones.
- Decodificación especulativa con drafter para acelerar la generación en CPU.
- Ejecución multiusuario: 32 peticiones concurrentes con prompts cortos a 52,4 tokens/s en 4 núcleos virtuales de Xeon con AMX.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Ejecución local de un modelo de 30B en estaciones de trabajo sin GPU: el motor permite cargar los pesos INT4 de Meta en 16-24 GB de RAM y conversar con hasta 131.072 tokens de contexto, útil para entornos con restricciones de hardware o de privacidad.
- Análisis de documentos largos en local: con 127.377 tokens de contexto el motor mantiene 10,2 tokens/s y respondió correctamente 26 de 26 preguntas sobre el documento en las pruebas del autor.
- Asistencia de código en CPU: con 92,7 % en HumanEval+ y 66,9 % en LiveCodeBench v6, puede emplearse para autocompletado y revisión de código en máquinas sin acelerador, integrándose en editores o pipelines locales.
- Servicio multiusuario de bajo coste: 52,4 tokens/s con 32 peticiones concurrentes en un Xeon con AMX lo hace apto para prototipos de atención al cliente o asistentes internos en infraestructura CPU existente.
- Flujos de edición sobre textos extensos: la reparación de caché reduce de 8 minutos a 3,5 segundos la primera respuesta tras insertar una frase en un contexto de 126.000 tokens, adecuado para revisión iterativa de documentos.
- Evaluación e investigación de cuantización: el repositorio publica divergencias KL frente al original de 16 bits (67,8 en texto, 40,5 en respuestas del modelo) y comparativas con Lemon Drop, útil para estudiar el impacto de INT4 frente a 3 bits.
- Despliegue en Apple Silicon: en un M1 Max de 32 GB se midieron aproximadamente 14 tokens/s en código y 6-8 en prosa, con caídas a 1-3 tokens/s bajo presión de memoria, lo que permite uso en portátiles Mac.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tokens/s, un usuario, 4 nucleos virtuales Xeon con AMX, 16 GB (40 tareas, palabra mas probable) | 13,2 |
| Tokens/s, mismas tareas con muestreo | 10,7 |
| Tokens/s tras 127.377 tokens de contexto | 10,2 |
| Tokens/s con 32 peticiones concurrentes, prompts cortos | 52,4 |
| HumanEval+ (pesos INT4, fuente externa citada) | 92,7 % |
| AIME 2026 (misma fuente) | 80,0 % |
| LiveCodeBench v6 (misma fuente) | 66,9 % |
| Divergencia KL x1000 frente a 16 bits (texto / respuestas) | 67,8 / 40,5 |
| Divergencia KL x1000 de Lemon Drop 3 bits (texto / respuestas) | 57,3 / 43,4 |
| Tareas verificables correctas con prompts cortos | 17 de 19 (2 alcanzaron el limite de 768 tokens) |
| Tareas verificables correctas tras 127.377 tokens | 18 de 19, y 26 de 26 preguntas sobre el documento |

Comparativa del parche para llama.cpp con GGUF UD-IQ2_XXS y drafter (tokens/s):

| Escenario | llama.cpp | Con parche |
|---|---:|---:|
| Texto corto, pesos desde fichero | 1,15 | 2,84 |
| Texto corto, pesos en memoria (+1,7 GB) | 1,22 | 4,56 |
| Codigo tras 127.377 tokens | 0,56 | 3,28 |
| Relato tras 127.377 tokens | 0,53 | 2,64 |

## Requisitos de hardware

- Memoria: 24 GB de RAM recomendados para el motor con pesos INT4 de Meta; 16 GB funcionan con las variantes de 3 bits (Lemon Zest para AVX-512 VBMI, Lemon Drop para el resto), aunque tras documentos largos 1,2 GB se leen de disco en cada pasada.
- Disco: 17 GB para los pesos INT4 de Meta.
- CPU: x86 con AVX-512 VBMI (Intel Ice Lake o posterior, AMD Zen 4 o posterior) para el máximo rendimiento; AVX-512 y AVX2 funcionan con los mismos bits; AMX en Xeon acelera las mediciones publicadas.
- Apple Silicon: probado en M1 Max de 32 GB (14 tokens/s en código, 6-8 en prosa, 1-3 bajo presión de memoria).
- GPU: no se requiere ni se menciona soporte GPU; el motor es exclusivamente CPU.
- Despliegue: clonar el repositorio CPU-llms y ejecutar `python3 CPU-llms/engines/glimmer/src/setup.py ~/glimmer`; también existe un parche para llama.cpp con GGUF de 2 y 3 bits que requiere AVX-512 tipo Ice Lake o Zen 4 para la mejora.
- Latencia: primera respuesta tras edición en contexto de 126.000 tokens en 3,5 segundos (frente a 8 minutos sin reparación de caché); respuestas largas tras texto largo a 2,9 y 2,1 tokens/s en llama.cpp parcheado.
- Nota: en máquinas compartidas de día el rendimiento puede caer hasta un tercio.

## Comparativa con modelos similares

| Modelo / solucion | Parametros | Contexto | Rendimiento CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B INT4 con CPU-LLMs | 30B | 131.072 | 13,2 tokens/s (Xeon AMX, 16 GB) | Apache 2.0 | Repositorio de motor, pesos en Meta |
| Muse Glimmer 1.5 30B GGUF con llama.cpp | 30B | 131.072 | 1,15-1,22 tokens/s en 2 bits; 4 bits no cabe en 16 GB | Apache 2.0 | GGUF de Unsloth |
| Lemon Drop 30B 3-bit | 30B | 131.072 | 15,5 tokens/s en 10 prompts de codigo con drafter (frente a 2,06 de llama.cpp) | Apache 2.0 | Pesos disponibles en Lemonbuds |
| Lemon Zest 30B 3-bit | 30B | 131.072 | no disponible | Apache 2.0 | Pesos disponibles en Lemonbuds |

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es un motor y una guía de instalación; el modelo se descarga desde Meta.
- El modelo solo soporta inglés según la model card.
- Meta no ha creado ni aprobado el motor; se trata de un proyecto de terceros.
- La cuantización INT4 introduce divergencia respecto al original de 16 bits (KL x1000 de 67,8 en texto y 40,5 en respuestas), lo que puede degradar tareas sensibles.
- La reparación de caché es una aproximación con límites documentados por el autor.
- Con 16 GB de RAM y documentos largos, parte de los pesos se lee de disco en cada pasada, degradando la latencia.
- La aceleración del parche para llama.cpp requiere AVX-512 (Ice Lake o Zen 4); con AVX2 solo se midieron los kernels.
- No hay mediciones en procesadores de escritorio ni en GPUs.
- El rendimiento en máquinas compartidas puede reducirse hasta un tercio.
- Los benchmarks de HumanEval+, AIME y LiveCodeBench provienen de una fuente externa citada por el autor, no de mediciones propias del repositorio.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lemonbuds/Muse-Glimmer-1.5-30B-INT4-CPU-LLMs
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Documentación del motor Glimmer: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/glimmer
- Reparación de caché: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/cache-repair
- Parche para llama.cpp: https://github.com/Lemonbuds/CPU-llms/tree/main/patches/glimmer-x86
- Logs de ejecuciones: https://github.com/Lemonbuds/CPU-llms/tree/main/results/runs
- Notas para Apple: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/processors/apple.md
- Resultados y condiciones: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/result
- Dataset de benchmarks: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Lemon Zest 30B 3-bit: https://huggingface.co/Lemonbuds/Lemon-Zest-30B-3bit
- Lemon Drop 30B 3-bit: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Publicación externa con benchmarks INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
