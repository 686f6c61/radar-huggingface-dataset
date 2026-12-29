# 1bit-MONSTER/ZAYA1-VL-8B-GGUF

## Resumen

ZAYA1-VL-8B-GGUF es la conversion a formato GGUF de ZAYA1-VL-8B, un modelo multimodal vision-lenguaje de Zyphra que combina un modelo de lenguaje ZAYA1 de 8B con un tower de vision Qwen2.5-VL y un LoRA aplicado exclusivamente a los tokens de imagen. La conversion la mantiene el usuario 1bit-MONSTER y se distribuye bajo licencia Apache 2.0. Su relevancia principal es que, segun la model card, no existia una version GGUF de este modelo antes de este port, lo que impedia ejecutarlo en llama.cpp y en el motor 1bit.

El repositorio agrupa varios niveles de cuantizacion del modelo de lenguaje (F16, Q8_0, Q6_K y Q4_K_M) junto con un archivo mmproj para el tower de vision. El autor recomienda Q8_0 como la opcion con mejor relacion calidad-tamano: 9,71 GB con un 96,81 % de agreement en top-1 frente a la referencia F16. Q6_K (92,75 %) y Q4_K_M (84,51 %) quedan por debajo del umbral de calidad del autor (95 %), y la propia model card lo advierte explicitamente.

Con 9.054.048.760 parametros en los pesos completos y un repo de 66,4 GB, el modelo esta orientado a despliegue local en hardware de consumo o estaciones de trabajo con GPU integrada, con mediciones sobre Strix Halo que alcanzan 141 tok/s en decodificacion con Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: LLM ZAYA1 + tower de vision Qwen2.5-VL + LoRA solo para vision con atencion bidireccional dentro de cada imagen |
| Parametros totales | 9.054.048.760 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0 (recomendada), Q6_K, Q4_K_M; mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo combina el backbone de lenguaje ZAYA1 (el modelo base Zyphra/ZAYA1-VL-8B) con un tower de vision Qwen2.5-VL y un adaptador LoRA aplicado unicamente a los tokens de imagen. Un detalle tecnico relevante es que la atencion sobre los tokens de imagen es bidireccional (no causal), reflejando como fue entrenado el modelo; el archivo mmproj activa `clip.vision.decode_non_causal` para que el motor atienda cada imagen de forma bidireccional. El port esta realizado sobre un fork de llama.cpp del autor (PR #18).

No se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens, si hubo RLHF o DPO, ni sobre innovaciones adicionales de decodificacion. La model card solo documenta la validacion de la conversion, no el proceso de entrenamiento del modelo original. Si se documenta que anadir la ruta de vision no altera el comportamiento solo-texto del ZAYA1-8B (misma perplejidad en wikitext), lo que indica que el LoRA de vision no degrada la parte linguistica.

## Capacidades

- Generacion de texto en modo conversacional (etiqueta `conversational` en el Hub).
- Comprension de imagenes: describir contenido, colores, formas y texto en imagenes.
- Razonamiento multimodal ligero: la model card muestra respuestas correctas a preguntas sobre imagenes sinteticas (formas y texto "HELLO 42").
- Procesamiento de texto e imagen conjuntamente mediante el tower Qwen2.5-VL y el mmproj dedicado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Descripcion y etiquetado de imagenes en lotes locales: el modelo puede analizar imagenes y generar descripciones textuales usando el mmproj de Qwen2.5-VL, con la ventaja de ejecutarse en GGUF sobre llama.cpp sin depender de APIs externas.
- Preguntas y respuestas sobre capturas de pantalla o diagramas: util para extraer texto visible (como "HELLO 42") y describir elementos graficos, tal como se valida en la model card.
- Chat conversacional multimodal en escritorio: integrable en aplicaciones locales de escritorio que necesiten responder preguntas sobre imagenes adjuntas, gracias al formato conversacional y a la licencia Apache 2.0.
- Prototipado de pipelines de vision-lenguaje: adecuado para desarrolladores que quieran evaluar un modelo VL de ~9B en formato GGUF antes de comprometerse con despliegues mayores.
- Asistencia en accesibilidad: generar descripciones textuales de imagenes para usuarios con discapacidad visual en entornos sin conexion.
- Evaluacion y comparacion de cuantizaciones: el repositorio incluye mediciones de KLD y top-1 por cuantizacion, lo que permite elegir el compromiso tamano-fidelidad segun el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La model card aporta mediciones de fidelidad de cuantizacion y de velocidad:

| Archivo | Tamano | KLD medio vs F16 | Same top-1 |
|---|---|---|---|
| ZAYA1-VL-8B-F16.gguf (referencia) | 18,17 GB | 0,0000 | 100,00 % |
| ZAYA1-VL-8B-Q8_0.gguf (recomendada) | 9,71 GB | 0,0065 | 96,81 % |
| ZAYA1-VL-8B-Q6_K.gguf | 7,56 GB | 0,0194 | 92,75 % |
| ZAYA1-VL-8B-Q4_K_M.gguf | 5,71 GB | 0,0955 | 84,51 % |

Perplejidad de referencia F16: 14,6208 +/- 0,9983 en wikitext-2 (8 ventanas de 512, CPU). Rendimiento medido en Strix Halo (Radeon 8060S, Vulkan/HRX) con Q4_K_M: prefill pp512 = 2.814 +/- 371 tok/s; decode tg128 = 141 +/- 13,8 tok/s. Con F16 en Strix Halo (Vulkan): 38-51 tok/s en decodificacion.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5,71 GB; Q6_K, 7,56 GB; Q8_0, 9,71 GB; F16, 18,17 GB; el mmproj en F16 anade su propio tamano (no desglosado en la informacion).
- Cabe en GPU de consumo: Q4_K_M y Q6_K en GPUs de 8 GB; Q8_0 en GPUs de 12 GB o superiores; F16 requiere ~20 GB o mas.
- GPU recomendadas: Strix Halo (Radeon 8060S) con Vulkan/HRX, con rendimiento medido; en el resto de GPU no hay datos de la model card.
- Rutas de despliegue: llama.cpp (fork de 1bit-MONSTER) y el motor 1bit (`1bit serve`). Atencion: en la version 1bit OS v2026.49-rc1, las peticiones de imagen abortan en el tower de vision sobre HRX GPU; funcionan por la ruta CPU (`--device cpu`).
- Para imagenes en llama.cpp: decodificar cada imagen en un unico ubatch con `-b 4096 -ub 4096` (cubre el tower Qwen2.5-VL).
- Latencia y throughput: ver tabla de rendimiento; no hay mediciones de la ruta HRX para Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZAYA1-VL-8B (Zyphra, original) | 9,05B | no disponible | Apache 2.0 | Pesos safetensors; rama transformers `zaya1-vl` |
| ZAYA1-VL-8B-GGUF (este repo) | 9,05B | no disponible | Apache 2.0 | GGUF en Hugging Face (F16/Q8_0/Q6_K/Q4_K_M + mmproj) |
| Alternativas VL de ~8-9B en GGUF | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento con terceros.

## Limitaciones y advertencias

- La model card declara explicitamente que Q6_K y Q4_K_M estan por debajo del umbral de calidad del autor (95 % same top-1) y que solo deberian usarse cuando el tamano importe mas que la fidelidad. La opcion recomendada es Q8_0.
- En 1bit OS v2026.49-rc1, las peticiones de imagen abortan en el tower de vision sobre HRX GPU (issue engine#3549); las imagenes requieren la ruta CPU. El texto no se ve afectado.
- Riesgo de alucinacion en vision: la validacion se limita a tres preguntas de imagen (101 tokens) y un test sintetico; la cobertura de dominio es limitada.
- El soporte de tool calling, agentes, multilingue y contexto largo no esta documentado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Zyphra/ZAYA1-VL-8B y del tower Qwen2.5-VL.
- No hay resultados de benchmarks estandar, por lo que el rendimiento real en tareas complejas (razonamiento, matematicas, codigo) no esta cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-VL-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-VL-8B
- Fork de llama.cpp (PR #18): https://github.com/1bit-MONSTER/llama.cpp/pull/18
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Issue de vision en HRX: https://github.com/1bit-MONSTER/engine/issues/3549
- Issue de port ZAYA1 en engine: engine#3741 (no disponible URL directa)
