# Flakily6416/Inkling-2-Mini-NInfer

## Resumen

Inkling-2-Mini-NInfer es un artefacto de cuantización e inferencia optimizado del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario Flakily6416 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión "training-free" (sin reentrenamiento) del checkpoint original a un formato propietario denominado NInfer v3, diseñado específicamente para ejecutarse en una GPU Turing (RTX 2080 Ti, 22 GB, `sm_75`). El resultado ocupa 15,25 GB en su variante de texto y alcanza 14,5 ms por token en decodificación batch-1 con CUDA graphs.

El modelo base es un transformer MoE con arquitectura "looped": 24 capas almacenadas que se ejecutan como 48 visitas (preludio, núcleo repetido tres veces y coda), con anchura 2304, atención completa en las capas 5/11/17/23 y ventana deslizante de 1024 en el resto, enrutado sigmoide top-8 sobre 128 expertos de anchura 1152 y un vocabulario de 200.058 tokens. La conversión preserva los expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23) mediante técnicas de repack sin pérdida y decodificación entera, evitando depender de hardware FP4.

La relevancia de esta ficha radica en que demuestra una vía para ejecutar un MoE de gran tamaño en GPUs consumer sin soporte nativo de FP4/FP8, manteniendo una perplejidad de corpus (6,3168) prácticamente idéntica a la referencia Q4_K_M GGUF (6,3112) con un artefacto 3,4 GB más pequeño. Incluye además un drafter especulativo (DSpark) y una torre de visión opcionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (24 capas almacenadas, 48 visitas: preludio 0-5, núcleo 6-17 x3, coda 18-23) |
| Parametros totales | no disponible (no se indica el recuento total en la información) |
| Parametros activos | no disponible (top-8 de 128 expertos, anchura 1152; recuento activo no indicado) |
| Longitud de contexto | no disponible explícitamente; benchmarks con contexto 4096 y ventana de atención de 1024 en la mayoría de capas |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 convertido a Q8_0 potencias de dos, Q4_K, Q4_0, Q5_0, Q8_0, Q6_G64, BF16/FP32 para tensores densos pequeños |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (formato propietario NInfer v3); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE "looped" en la que 24 capas físicas se recorren hasta 48 veces, reutilizando pesos de atención, router, controlador y cabeza en cada visita. La anchura es 2304 con 24 cabezas de consulta y 8 de clave/valor de dimensión 128. La atención es completa solo en las capas 5, 11, 17 y 23, mientras que el resto usa ventana deslizante de 1024. El enrutado es sigmoide top-8 sobre 128 expertos de anchura 1152, con vocabulario de 200.058 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La conversión a NInfer v3 es explícitamente "training-free" y parte del release pack oficial. La innovación técnica destacable es el repack sin pérdida de los expertos NVFP4 (permutación de bytes por grupo de 16 al orden `block_nvfp4` de ggml, de-intercalado gate/up por experto) y la decodificación entera mediante tabla de permutación de bytes más DP4A (IMMA para prefill), sin usar hardware FP4. Para las capas 20-23, al no haber ruta FP8 en Turing, se aplica una conversión MXFP8 a Q8_0 con escala potencia de dos (estilo MXINT8), con error relativo medido del 0,55% frente al 2,7% del propio redondeo E4M3.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de pensamiento (etiquetas think) y presupuesto de pensamiento configurable.
- Generación de código (validado en benchmarks con prompts de funciones Python).
- Decodificación especulativa opcional mediante el drafter DSpark (2 borradores por ronda por defecto), con salida idéntica token a token al decodificado plano en greedy y muestreo con semilla.
- Entrada de imagen opcional mediante torre de visión (422 objetos, matrices BF16 y vectores FP32, 0,64 GB).
- Soporte de parada por stop tokens, stop strings y presupuesto de pensamiento.
- Penalizaciones de presencia y frecuencia (en cuyo caso decodifica de forma plana, sin especulación).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información.

## Casos de uso

- Inferencia en GPU consumer Turing: el artefacto está dimensionado para una RTX 2080 Ti de 22 GB, con 15,3 GiB de memoria de dispositivo en contexto 4096, lo que permite ejecutar un MoE grande en hardware sin FP4 ni FP8 nativos.
- Despliegue de bajo presupuesto con `ninfer-serve`: el binario sirve el modelo con CUDA graphs y decodificación especulativa opcional, alcanzando 97,0 tokens/s con DSpark frente a 71,7 sin él en contexto 4096 y 256 tokens generados.
- Generación de código asistida: los benchmarks internos incluyen prompts de funciones Python y el modelo mantiene velocidad competitiva (110,4 tokens/s con dos borradores) en ese tipo de tarea.
- Razonamiento y resolución de puzzles: los prompts de prueba incluyen razonamiento tipo puzzle, con 99,2 tokens/s a dos borradores, adecuado para cadenas de pensamiento con presupuesto controlado.
- Explicaciones factuales e itinerarios: el motor destaca frente a la alternativa ggml en prompts factuales e itinerarios (99,2 y superiores), útil para asistentes conversacionales con contexto medio.
- Procesamiento de documentos con imagen: la torre de visión opcional permite entrada de imagen junto con texto, ampliando el uso a tareas multimodales ligeras.
- Evaluación comparativa de cuantizaciones: sirve como referencia reproducible para medir el impacto de NVFP4/MXFP8 frente a Q4_K_M GGUF en perplejidad (6,3168 vs 6,3112) y velocidad.

## Benchmarks y rendimiento

| Metrica | Q4_K_M GGUF ref. | NInfer 8-bit coda | NInfer liberado | NInfer + Q4_K attn |
|---|---|---|---|---|
| Tamano (GB) | 18,67 | 17,65 | 15,25 | 14,93 |
| Perplejidad (wikitext-2) | 6,3112 | 6,2972 | 6,3168 | 6,3566 |
| NLL | 1,84232 | 1,84011 | 1,84321 | 1,84950 |
| Decode (ms/token) | 14,3 | 15,2 | 14,5 | 13,3 |

Rendimiento de decodificación en RTX 2080 Ti, contexto 4096, 256 tokens, cuatro prompts: 97,0 tokens/s con DSpark frente a 71,7 sin drafter (rango por prompt 88,5-110,0 vs 71,5-71,9). Frente al motor ggml `ninfer-all` (release 2026-11-22.5) sobre su conversión Q4_K_M: 71,8 tokens/s plano (rango 71,6-71,9) frente a 69,5 (69,4-69,6); con DSpark 97,3 (88,8-110,7) a dos borradores y 96,5 (80,8-116,1) a tres, frente a 95,6 (80,2-116,3) del otro motor con tres borradores adaptativos y 92,0 con dos. Prefill de prompt de 2.099 tokens con chunk 2.048: 1,25k tokens/s frente a 1,28k del otro motor. Memoria de dispositivo pico a contexto 4096: 15,3 GiB plano y 15,8 GiB con DSpark, frente a 19,5 y 20,1 GiB del motor ggml. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,3 GiB en contexto 4096 sin drafter; 15,8 GiB con DSpark; el chunk de prefill de 512 cuesta 1,2 GiB de memoria planificada sobre el de 2048.
- GPU objetivo: una RTX 2080 Ti (22 GB, `sm_75`); el artefacto está compilado para Turing y no usa rutas FP4 ni FP8.
- Cabe en GPU consumer: sí, en RTX 2080 Ti de 22 GB; no se documenta compatibilidad con otras arquitecturas en la información disponible.
- Despliegue: binarios `ninfer` y `ninfer-serve` del ecosistema NInfer v3; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,5 ms/token batch-1 con CUDA graphs (13,97 ms tras optimización Q8_0 word-load a 512 tokens de contexto); 71,7 tokens/s plano y 97,0 tokens/s con DSpark; prefill 1,25k tokens/s con chunk 2.048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad | Decode | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-NInfer | no disponible | no disponible (eval. 4096) | 6,3168 | 14,5 ms/token; 97,0 tok/s con DSpark | apache-2.0 | Hugging Face (repo 16,3 GB) |
| Inkling-2-Mini Q4_K_M GGUF (motor ggml) | mismo base | no disponible | 6,3112 | 14,3 ms/token; 95,6 tok/s con 3 borradores | apache-2.0 (base) | Conversión de la comunidad |
| Inkling-2-Mini (base original) | no disponible | no disponible | no disponible | no disponible | apache-2.0 | thinkingmachines/Inkling-2-Mini |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El formato `.ninfer` es propietario y solo se ejecuta con los binarios NInfer v3; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La conversión está optimizada para `sm_75` (Turing); no se documenta funcionamiento en Ampere, Ada o Hopper, y las rutas de decodificación entera dependen de DP4A/IMMA disponibles en esa arquitectura.
- La perplejidad del artefacto liberado (6,3168) es ligeramente superior a la referencia Q4_K_M (6,3112), con una diferencia de 0,0011 en NLL; pequeña pero no nula.
- El modelo base es de diciembre de 2026 y el autor declara `inference: false` en los metadatos, lo que indica que el repositorio no está pensado para inferencia directa con la librería estándar.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base en la documentación proporcionada.
- El uso comercial está permitido por la licencia apache-2.0, pero conviene verificar la licencia del checkpoint base y de los componentes (drafter DSpark, torre de visión) por separado.
- El rendimiento reportado procede de benchmarks del propio autor sobre wikitext-2 y prompts internos, no de evaluaciones independientes ni de suites estándar (MMLU, HumanEval, GSM8K).
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Flakily6416/Inkling-2-Mini-NInfer
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
