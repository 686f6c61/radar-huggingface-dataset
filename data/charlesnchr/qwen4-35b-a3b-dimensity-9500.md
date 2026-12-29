# charlesnchr/Qwen4-35B-A3B-Dimensity-9500

## Resumen

Qwen4-35B-A3B-Dimensity-9500 es una cuantizacion a ~2 bits de Qwen4 35B A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos, empaquetada para ejecutarse en la NPU del MediaTek Dimensity 9500 (MT6993). Publicada por el usuario charlesnchr bajo licencia Apache 2.0, los pesos no funcionan con transformers, llama.cpp ni otros telefonos: requieren el motor de inferencia Dimensity MoE (https://github.com/charlesnchr/dimensity-moe).

El interes principal es que demuestra inferencia de un MoE de 35B en un movil con 16 GB de RAM: en un OPPO Find X9 Pro sin modificar escribe entre 33 y 66 tokens por segundo segun la tarea, con 7-8 GB de memoria libre al inicio. El repo ocupa 27,2 GB e incluye pesos a 1,82-2,13 bits por peso, una tabla de embeddings de n-gramas a 2 bits, peso en INT8 para la tabla de vocabulario y un drafter especulativo DFlash2.

Es relevante ahora porque ofrece un formato de pesos alternativo (2 bits, desalineado para decodificador hardware de NPU) y datos medidos de calidad tras cuantizacion agresiva (loss 0,635 frente a 0,630 en 816 palabras, 38/47 en HumanEval), aunque con muestras pequenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), pesos en formato de decodificador hardware de NPU (2 bits) |
| Parametros totales | 35.000 millones (base Qwen4 35B A3B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ~2 bits por peso (1,82 bits en `small.bits`, 2,13 bits en `experts.bits`, 2 bits en `grams.records`), INT8 para la tabla de vocabulario |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); el compilador de MediaTek para los ficheros .net tiene su propia licencia |
| Formato de pesos | `.bits`, `.records`, `.net`, `.small`, `.wide`, `links.*` (formato propietario para Dimensity MoE; no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es Qwen4 35B A3B, un MoE con 35B de parametros totales y 3B activos por token. Esta publicacion no redistribuye el entrenamiento: aplica cuantizacion a ~2 bits, redondea los pesos y los reorganiza en el formato del decodificador de la NPU del Dimensity 9500. Mantiene una tabla de embeddings de n-gramas a 2 bits tomada de la version movil de Tarkh (Qwen4-35B-A3B-Tarkh-Mobile-v2) y un drafter especulativo DFlash2 (procedente de Qwen4-35B-A3B-Dflash2) para decodificacion especulativa.

Los pesos se reparten en ficheros especializados: `experts.bits` (los 48 expertos mas usados de cada capa, 1,7 GB), `small.bits` (los 256 expertos de cada capa, 7,8 GB), `grams.records` (5,5 GB), redes compiladas `*.net` (2,8 GB), pesos densos y tabla de palabras INT8 (1,7 GB) y tablas del drafter (0,1 GB). El modelo queda limitado a texto: la parte de Qwen4 para imagenes se ha eliminado. El redondeo y el orden de los expertos se ajustaron con textos propios del autor no incluidos.

## Capacidades

- Generacion de texto en modo conversacional (multi-turno) a traves del script `converse.py`.
- Capacidad de razonamiento y matematicas basicas: en las pruebas del autor, tareas de Python y sumas obtienen velocidades medidas (66 y 53 tokens/s respectivamente).
- Generacion de codigo Python: segun el autor resuelve 38 de 47 problemas de HumanEval.
- Sin soporte de vision: la parte de imagenes del modelo original ha sido eliminada.
- Sin soporte documentado de tool calling ni de function calling.
- Sin soporte documentado de agentes o razonamiento multi-paso.
- Idiomas: no disponible.
- Decodificacion especulativa con el drafter DFlash2 como capacidad de rendimiento.

## Casos de uso

- Asistentes offline en movil de gama alta: el modelo opera dentro del telefono sin conexion, con 16 GB de RAM y 20 GB de almacenamiento libres, ofreciendo 33-66 tokens/s en tareas cortas.
- Generacion de codigo Python local: para consultas breves de programacion (especialmente con el telefono conectado a bateria, 61 tokens/s a 18% de carga) el modelo puede servir como asistente de codigo sin salir del dispositivo.
- Automatizacion de tareas en Android via ADB: el flujo indicado en la model card (`python npu/converse.py ask 256 200 "..."`) permite lanzar prompts desde un host Linux x86-64 contra la NPU del telefono.
- Evaluacion de cuantizacion extrema: el repo y sus ficheros permiten estudiar el efecto de bajar de 2,2 bits por peso en un MoE de 35B con metricas de loss y HumanEval documentadas.
- Investigacion en NPUs moviles: sirve como referencia para desarrolladores que quieran probar el compilador de MediaTek y el formato `.net` en el Dimensity 9500.
- Prototipos de IA en el dispositivo para escenarios sin conectividad: chat, sumatorio de cifras y explicaciones generales ("Why is the sky blue?") dentro de un telefono concreto y sin servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible. El autor proporciona solo datos internos y de velocidad:

| Metrica | Valor | Contexto |
|---|---|---|
| Perdida de prediccion | 0,635 (cuantizado) frente a 0,630 (original) | 816 palabras |
| Coincidencia en primera eleccion | 81% | frente al original |
| HumanEval | 38 de 47 resueltos | muestra pequena |
| Velocidad, tareas Python cortas | 66 tokens/s | mediana de 3 rondas, OPPO Find X9 Pro, bateria |
| Velocidad, sumas | 53 tokens/s | misma configuracion |
| Velocidad, preguntas abiertas | 33 tokens/s | misma configuracion |
| Velocidad con el telefono cargando al 18% | 61 tokens/s (tareas Python) | misma configuracion |

## Requisitos de hardware

- NPU del MediaTek Dimensity 9500 (MT6993) exclusivamente; no funciona en CPU, GPU ni en otras NPUs.
- Telefono probado: OPPO Find X9 Pro (CPH2791, Android 17) con 16 GB de RAM; 20 GB de almacenamiento disponibles en el telefono y 7-8 GB libres al inicio de la ejecucion.
- Host de compilacion: Linux x86-64, `uv`, Android NDK (r30 en el ejemplo), `adb` y 27 GB de disco.
- No cabe en GPU consumer ni en entornos vLLM, llama.cpp, Ollama o TGI; el motor es Dimensity MoE.
- Consumo de memoria: "toma la mayor parte de la memoria del telefono", segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-Dimensity-9500 (este) | 35B / 3B activos | ~2 bits (1,82-2,13 bits/peso) | NPU Dimensity 9500 | Apache 2.0 |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | BF16/FP16 (no indicado) | GPU/servidor | Apache 2.0 |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B / 3B activos | no disponible | no disponible | Apache 2.0 |
| Qwen4-35B-A3B-Tarkh-Mobile-v2 (Rubén Torney) | 35B / 3B activos | no disponible | movil (Tarkh) | Apache 2.0 |

Los tres modelos referenciados comparten arquitectura y licencia; las diferencias principales son el formato y el hardware de destino, que en este caso excluye cualquier otro entorno de ejecucion.

## Limitaciones y advertencias

- Depende exclusivamente de la NPU del Dimensity 9500 y del motor Dimensity MoE; no hay soporte para transformers, llama.cpp ni otros telefonos.
- Los ficheros `.net` se generaron con el compilador de MediaTek, cuya licencia puede aplicar; ninguna libreria de MediaTek se redistribuye en el repo.
- Sin modalidad de vision: solo texto.
- La calidad se evalua con muestras muy pequenas (816 palabras, 47 problemas de HumanEval) y con textos de ajuste propios no incluidos, por lo que las metricas tienen alta incertidumbre.
- El redondeo a ~2 bits y el orden de los expertos pueden introducir sesgos no medidos; el proyecto no esta afiliado a MediaTek, OPPO ni Qwen.
- Consume casi toda la RAM del telefono; el propio autor pide leer la seccion "before you run it" del repositorio.
- No se documentan licencias de uso en produccion mas alla de Apache 2.0 sobre los pesos, ni soporte multilingue verificado.

## Enlaces

- Hugging Face: https://huggingface.co/charlesnchr/Qwen4-35B-A3B-Dimensity-9500
- Motor Dimensity MoE: https://github.com/charlesnchr/dimensity-moe
- Guia previa del repositorio: https://github.com/charlesnchr/dimensity-moe#before-you-run-it
- Documentacion de uv: https://docs.astral.sh/uv/
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Version movil de Tarkh: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
