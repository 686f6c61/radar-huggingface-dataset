# HadrianLabs/Muse-Glimmer-1.5-30B-Aether

## Resumen

Muse-Glimmer-1.5-30B-Aether es una cuantización NVFP4 del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por HadrianLabs el 24 de diciembre de 2026. El modelo tiene 30.000 millones de parámetros y se distribuye en un único archivo de 15,90 GB (14,81 GiB) que empaqueta el modelo y un drafter de decodificación especulativa DFlash 2, de modo que cabe completo en una GPU de 16 GB de la familia Blackwell (RTX 50-series o RTX PRO).

La propuesta es ejecutar un modelo de 30B en una sola tarjeta de consumo sin renunciar a precisión: el autor declara una media del 86,7% en sus pruebas frente al 87,2% de la versión de 8 bits de 29,6 GB, con un rendimiento de 43 a 128 tokens por segundo en una RTX 5060 Ti. La integración de decodificación especulativa reduce la latencia de generación, y el formato admite tool calling y modo de razonamiento configurable mediante el parámetro `reasoning_effort`.

Es relevante porque demuestra que la cuantización NVFP4 en hardware Blackwell permite servir un modelo de razonamiento de 30B en 16 GB con contexto de hasta 131.072 tokens, aunque con una dependencia fuerte de un motor propietario: el formato `.aether` solo se abre en el motor Aether, no en llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; cuantización NVFP4 con drafter DFlash 2 para decodificación especulativa) |
| Parametros totales | 30.000 millones |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens en placas de 16 GB sin pantalla (32.768 y 49.152 documentados con pantalla activa) |
| Tipos de cuantizacion | NVFP4 (formato `.aether`); el autor ofrece además GGUF en HadrianLabs/Muse-Glimmer-1.5-30B-Hadrian-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (archivo único de 15,90 GB con modelo y drafter); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo deriva de meta-models/Muse-Glimmer-1.5-30B y emplea cuantización NVFP4, el formato de punto flotante de 4 bits nativo de NVIDIA Blackwell, que comprime los pesos hasta un archivo de 15,90 GB. El archivo empaqueta el modelo y un borrador (drafter) DFlash 2 dedicado a decodificación especulativa, técnica que propone varios tokens candidatos y los valida en una sola pasada para reducir el coste por token. El tag `stq-pair1` apunta a un esquema de cuantización emparejada entre el modelo y su drafter, asistido por el segundo modelo base declarado, meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos corresponde buscarlos en la documentación del modelo base. El modelo admite un modo de razonamiento controlable mediante `reasoning_effort` (valores `low`, `medium`, `high` y `xhigh`, más `none` para desactivarlo en conversaciones normales) y sus resultados publicados se midieron con `effort=low`. Según el autor, la decodificación especulativa integrada eleva el rendimiento a entre 43 y 128 tokens por segundo en una RTX 5060 Ti.

## Capacidades

- Generación de texto en inglés y otros idiomas no especificados (los idiomas soportados figuran como no disponibles).
- Razonamiento matemático y científico de alto nivel, con modo de esfuerzo configurable.
- Generación de código con soporte declarado por el autor para el estado del arte en HumanEval.
- Tool calling y function calling, con compatibilidad con las API de OpenAI y Anthropic expuestas por el servidor Aether.
- Razonamiento multi-paso y uso con agentes, con aviso del autor de que con herramientas activas el modelo puede seguir pensando brevemente aunque se pida `none`.
- Modo de pensamiento (etiquetas think) con cuatro niveles de esfuerzo: `low`, `medium`, `high` y `xhigh`, siendo `xhigh` el valor por defecto en aplicaciones y el más lento.
- Contexto muy largo, validado por el autor hasta 124.187 tokens de prompt con recuperación de tres hechos ocultos.
- Procesamiento exclusivamente de texto: no admite imágenes en este formato, para lo cual se remite a los GGUF.

## Casos de uso

- Asistentes de razonamiento científico o técnico en local: la puntuación declarada de 81,12 en GPQA Diamond con esfuerzo bajo lo sitúa como opción para análisis técnico privado sin conexión, ejecutando el modelo completo en una RTX 5060 Ti de 16 GB.
- Generación y revisión de código en estación de trabajo: con 98,78 de pass@1 en HumanEval y 93,90 en HumanEval+, el modelo sirve para autocompletado y parcheo en IDE local integrado vía API compatible con OpenAI.
- Agentes con uso de herramientas: el soporte nativo de tool calling y el parámetro `reasoning_effort` permiten controlar el presupuesto de pensamiento por llamada, ajustando latencia frente a precisión según la tarea.
- Análisis de documentos largos en 16 GB: el contexto validado de hasta 124.187 tokens permite resúmenes y localización de datos en contratos, informes o repositorios extensos en una máquina de escritorio.
- Atención al cliente automatizada en entornos controlados: conversaciones multi-turno con hasta 32.768 tokens de contexto en una placa con pantalla activa, con sampling recomendado por Meta (`temperature=1.0`, `top-p=0.95`, `top-k=64`).
- Evaluación e investigación de cuantización: el archivo es un caso de estudio reproducible de NVFP4 con decodificación especulativa, útil para medir la pérdida de calidad frente al modelo de 8 bits (86,7% frente a 87,2% según el autor en los mismos tests).
- Procesamiento por lotes de instrucciones en una sola GPU: la instrucción del autor `--max-running 1` y una única tarjeta de 16 GB sugieren despliegues de un solo flujo, más adecuados a productividad que a inferencia masiva.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), ejecutados con `temperature=0`, `seed=42`, `reasoning_effort=low` y hasta 4.096 tokens de respuesta, en una RTX 5060 Ti de 16 GB con Aether:

| Benchmark | Metrica | Valor |
|---|---|---|
| GPQA Diamond (n=196) | Accuracy (effort=low) | 81,12 |
| MATH-500 | Accuracy (effort=low) | 88,60 |
| MMLU-Pro (muestreo estratificado n=700, 50/asignatura × 14, seed=42) | Accuracy (effort=low) | 81,57 |
| IFEval | Prompt-Level Strict Accuracy (effort=low) | 91,13 |
| HumanEval | pass@1 (effort=low) | 98,78 |
| HumanEval+ (EvalPlus) | pass@1 (effort=low) | 93,90 |
| MBPP+ (EvalPlus) | pass@1 (effort=low) | 81,48 |

Resumen del autor: media del 86,7% en sus pruebas frente al 87,2% de la versión de 8 bits de 29,6 GB. Cada puntuación procede de una sola ejecución y la comparación entre formatos incluye diferencias de motor: el archivo NVFP4 corrió en Aether sobre una tarjeta, mientras que la versión de 8 bits se ejecutó con un build propio de llama.cpp sobre dos tarjetas y con ocho preguntas simultáneas.

## Requisitos de hardware

- VRAM: 16 GB mínimos en tarjetas Blackwel; las variantes de la RTX 5060 Ti con 8 GB no son compatibles.
- GPU recomendadas: cualquier RTX 50-series o RTX PRO Blackwell con al menos 16 GB. El rendimiento medido es de 43 a 128 tokens por segundo en una RTX 5060 Ti de 16 GB.
- Espacio en disco: unos 16 GB libres para el archivo `.aether` de 15,90 GB.
- Contexto practico: 32.768 y 49.152 tokens funcionaron con la pantalla conectada; 65.536 no cabía. Sin pantalla conectada se alcanzaron 131.072 tokens, y el autor reporta un prompt de 124.187 tokens procesado correctamente.
- Software: motor Aether v1.0.4 o superior, Python 3.12 o superior y cuBLAS de NVIDIA (CUDA Toolkit 13). No funciona en llama.cpp, Ollama ni LM Studio; para esos motores existen los GGUF de HadrianLabs.
- Arranque: `./bin/aether serve Muse-Glimmer-1.5-30B.aether --alias Muse-Glimmer-1.5-30B --gpu 0 --kv int8 --max-context 32768 --max-running 1 --temperature 1.0 --top-p 0.95 --top-k 64`, con servidor HTTP en el puerto 8090 y compatibilidad OpenAI/Anthropic.
- Si no cabe, el autor recomienda cerrar otros programas que usen la GPU o reducir `--max-context`; la opción `--kv int8` cuantiza la caché KV a 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Aether (NVFP4, 15,90 GB) | 30B | hasta 131.072 tokens | Media 86,7% en tests del autor | Apache 2.0 | Requiere Aether v1.0.4+ y GPU Blackwell de 16 GB |
| Muse-Glimmer-1.5-30B en 8 bits (29,6 GB) | 30B | no disponible | Media 87,2% en tests del autor | Apache 2.0 | llama.cpp propio sobre dos GPU; no cabe en una tarjeta de 16 GB |
| Muse-Glimmer-1.5-30B-Hadrian-GGUF | 30B | no disponible | no disponible | Apache 2.0 | llama.cpp, Ollama y LM Studio; admite entrada de imágenes |

La información disponible no permite comparar con modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- Dependencia de infraestructura: el archivo solo se abre en Aether v1.0.4 o posterior y requiere GPU Blackwell de 16 GB o más; no es portable a motores estándar ni a tarjetas Ampere o Ada.
- Solo texto: pese a que los GGUF del autor admiten imágenes, este archivo no procesa visión.
- Riesgo de alucinación: como cualquier modelo de lenguaje, no hay datos sobre tasas de alucinación ni sobre calibración de confianza en la información disponible.
- Resultados no verificados: todos los benchmarks proceden de model-index y del README del autor, con una única ejecución por prueba y sin verificación independiente; el propio autor señala que la comparación con la versión de 8 bits mezcla diferencias de motor.
- Evaluación restringida a esfuerzo bajo: las puntuaciones publicadas usan `reasoning_effort=low`; el comportamiento en `high` o `xhigh` no está cuantificado.
- Sesgos: no se documentan análisis de sesgo, toxicidad ni idiomas soportados, lo que dificulta evaluar su uso en producción multilingüe.
- Sampling obligatorio: sin los parámetros `temperature`, `top-p` y `top-k` recomendados por Meta, el motor Aether selecciona siempre el token más probable, lo que puede degradar la calidad en tareas abiertas.
- Concurrencia limitada: la configuración sugerida es `--max-running 1`, y el contexto máximo depende de que no haya pantalla conectada; con pantalla activa hay que bajar a 49.152 tokens o menos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del motor Aether, del que el autor indica que es un fork de Basalt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Muse-Glimmer-1.5-30B-Aether
- Repositorio GGUF del autor: https://huggingface.co/HadrianLabs/Muse-Glimmer-1.5-30B-Hadrian-GGUF
- Motor Aether: https://github.com/hadrian-labs/aether
- Releases de Aether (v1.0.4 y posteriores): https://github.com/hadrian-labs/aether/releases
- Motor Basalt: https://github.com/jesdga95/basalt
- Suite de evaluación del autor: https://github.com/hadrian-labs/evals
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (no disponible una URL completa en la información proporcionada)
- Modelo asistente del drafter: meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant (no disponible una URL completa en la información proporcionada)
