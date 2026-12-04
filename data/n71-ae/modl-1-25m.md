# N71-AE/MODL-1-25M

## Resumen

MODL-1-25M es un modelo de lenguaje de tipo transformer con mecanismo de profundidad en bucle (looped transformer), desarrollado por N71-AE y publicado bajo licencia GPL-3.0. Se trata de una prueba de concepto de 25,8M de parametros activos (mas 16,8M en memoria "flash" offloaded) entrenada desde inicializacion aleatoria sobre 2.000 millones de tokens, con soporte para ingles y arabe (incluido dialecto emirati). Su proposito es validar una arquitectura modular disenada para operar dentro de los estrictos limites de RAM de dispositivos moviles, concretamente verificada en un entorno Android 14 con 4 GB de RAM.

La propuesta tecnica combina cuatro pilares: profundidad en bucle (reutilizacion de capas para aumentar la profundidad efectiva sin aumentar parametros), offloading de memoria tipo Engram (tablas de memoria que residen en almacenamiento flash en lugar de RAM), anchos dinamicos (Matformer) y adaptadores multi-LoRA intercambiables en caliente. El modelo se distribuye con pesos en safetensors y cuantizacion INT4 (11,4-14,3 MiB), y el autor proporciona un runtime propio en Rust con soporte AVX2/NEON y una aplicacion Android.

Es relevante ahora porque demuestra que es posible entrenar y desplegar un modelo funcional desde cero en hardware movil de gama media, con latencias declaradas de 41-75 ms en Android 14. El autor plantea la arquitectura como un diseno invariante a escala, con la hipotesis de que escalar a 150M-1B de parametros activos permitiria cerrar la brecha con modelos densos mucho mayores dentro de presupuestos de RAM movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad en bucle (looped), Matformer de anchos dinamicos, memoria Engram offloaded, adaptadores multi-LoRA |
| Parametros totales | 42.607.873 (25,8M activos + 16,8M en flash offloaded) |
| Parametros activos | 25,8M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (11,4-14,3 MiB); pesos tambien en bf16 para evaluacion |
| Idiomas soportados | Ingles y arabe (incluye dialecto emirati) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MODL combina una arquitectura transformer con profundidad en bucle, en la que las capas se reutilizan iterativamente para incrementar la profundidad efectiva sin incrementar el numero de parametros. Sobre esta base se anaden tres mecanismos: memoria Engram con offloading a flash (tablas de memoria que no residen en RAM), anchos dinamicos tipo Matformer (el modelo puede ejecutarse con distintos anchos de capa segun el presupuesto de computo) y adaptadores multi-LoRA intercambiables en caliente para especializar el modelo en tareas concretas sin recargar los pesos base.

El entrenamiento parte de inicializacion aleatoria y consume 2.000 millones de tokens procedentes de un dataset curado que incluye FineWeb-Edu, Jais-3-Data (arabe), OpenCodeInstruct (codigo), Finemath (matematicas) y Aqua-Rat (razonamiento). El autor indica que las ganancias observadas en benchmarks reflejan la receta completa de entrenamiento (arquitectura, optimizador y datos curados) y no solo la arquitectura. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF o DPO, ni el desglose exacto de tokens por fuente.

## Capacidades

- Generacion de texto en ingles y arabe, con cobertura especifica del dialecto emirati.
- Razonamiento basico y respuesta a preguntas de conocimiento general (evaluado en PIQA, ARC, SciQ, HellaSwag, WinoGrande, BoolQ y MMLU).
- Generacion de codigo, entrenado con OpenCodeInstruct.
- Razonamiento matematico, entrenado con Finemath y Aqua-Rat.
- Adaptadores multi-LoRA intercambiables en caliente para especializacion por tarea (incluye un adaptador "Shield" orientado a tareas de seguridad en dispositivo).
- Ejecucion nativa en Android mediante runtime propio en Rust con soporte AVX2/NEON.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes de texto en dispositivo movil: el modelo cabe en 11,4-14,3 MiB en INT4 y se ejecuta en Android 14 con 4 GB de RAM, lo que permite integrarlo en aplicaciones de teclado predictivo o asistencia de escritura sin conexion.
- Clasificacion y moderacion de contenido local: el adaptador Shield esta fine-tuneado para tareas de seguridad en dispositivo, adecuado para filtrado de texto en el propio terminal sin enviar datos a la nube.
- Procesamiento de texto en arabe emirati: el modelo cubre MSA y dialecto emirati, util para aplicaciones de atencion al ciudadano o servicios localizados en los Emiratos.
- Generacion de codigo asistida en entornos con recursos limitados: entrenado con OpenCodeInstruct, puede emplearse para autocompletado de fragmentos cortos en IDE moviles o embebidos.
- Razonamiento matematico basico en aplicaciones educativas: con entrenamiento en Finemath y Aqua-Rat, sirve para resolver problemas aritmeticos simples en apps de aprendizaje offline.
- Investigacion en arquitecturas eficientes: como prueba de concepto de transformer con profundidad en bucle y offloading Engram, es util para experimentar con tecnicas de reduccion de huella de memoria en modelos pequenos.
- Despliegue en sistemas embebidos con Rust: el runtime zero-dependency del autor permite integrar el modelo en firmware o servicios Rust con AVX2/NEON sin dependencias externas.

## Benchmarks y rendimiento

Resultados publicados por el autor con `lm-evaluation-harness 0.4.13` (0-shot, splits completos, bf16):

| Modelo | Parametros | Tokens | PIQA | ARC-Easy | SciQ | HellaSwag | WinoGrande | ARC-Chal | BoolQ | MMLU |
|---|---|---|---|---|---|---|---|---|---|---|
| MODL Base (25M) | 25,8M (+16,8M flash) | 2,0B | 57,5 | 41,8 | 62,6 | 27,4 | 50,9 | 21,6 | 44,6 | 23,7 |
| MODL (25M) Shield | 25,8M (+16,8M flash) | 2,0B | 57,8 | 36,9 | 57,7 | 27,1 | 51,0 | 25,4 | 46,7 | 25,3 |
| Pythia (31M) | 30,5M | 2,1B | 53,8 | 30,2 | 26,1 | 25,5 | 49,9 | 21,0 | 37,9 | 22,9 |
| Pythia (70M) | 70,4M | 2,1B | 56,3 | 30,8 | 44,7 | 25,8 | 50,0 | 21,1 | 41,0 | 23,0 |
| Pythia (160M) | 162,3M | 2,1B | 55,0 | 30,7 | 42,1 | 26,5 | 50,5 | 21,5 | 60,4 | 23,0 |
| Ettin (32M) | 32,1M | 8,5B | 57,6 | 29,8 | no disponible | 26,7 | 52,1 | 24,7 | 37,8 | 22,9 |
| Ettin (32M) | 32,1M | 2T | 57,4 | 33,2 | no disponible | 28,4 | 51,5 | 23,8 | 37,8 | 22,9 |
| SmolLM2 (135M) | 134,5M | 2T | 68,4 | 64,5 | 84,3 | 43,2 | 52,0 | 29,4 | 60,5 | 24,3 |

Resultados de bits-per-byte (BPB, menor es mejor, 150 documentos no vistos + UAE-32):

| Modelo | Tokens | EN-Edu | Code | Math | TechQA | 4D EN/Tech Avg | AR-MSA | Emirati | 6D Avg | UAE-32 |
|---|---|---|---|---|---|---|---|---|---|---|
| MODL Base (25M) | 2,0B | 0,992 | 0,219 | 1,102 | 1,186 | 0,875 | 0,675 | 1,209 | 0,897 | 1,778 |
| MODL (25M) Shield | 2,0B | 1,407 | 0,434 | 1,724 | 1,676 | 1,310 | 0,825 | 1,480 | 1,258 | 2,451 |
| Pythia (31M) | 2,1B | 1,593 | 1,690 | 2,013 | 1,592 | 1,722 | no disponible | no disponible | no disponible | no disponible |

El autor declara latencias de 41-75 ms en Android 14. No se proporcionan datos de throughput en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en INT4 ocupa 11,4-14,3 MiB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en RAM de movil.
- GPU recomendadas: no requiere GPU dedicada; el autor lo verifica en Android 14 con 4 GB de RAM. En escritorio puede ejecutarse en CPU con AVX2 o NEON.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en dispositivos moviles de gama media.
- Opciones de despliegue: runtime propio en Rust del autor (zero-dependency, AVX2/NEON) y aplicacion Android oficial. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia: 41-75 ms declarados en Android 14. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de entrenamiento | Contexto | MMLU | PIQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| MODL (25M) | 25,8M activos (+16,8M flash) | 2,0B | no disponible | 25,3 | 57,8 | GPL-3.0 | Hugging Face + GitHub |
| Pythia (31M) | 30,5M | 2,1B | 2.048 | 22,9 | 53,8 | Apache-2.0 | Hugging Face |
| Ettin (32M) | 32,1M | 8,5B / 2T | no disponible | 22,9 | 57,6 | Apache-2.0 | Hugging Face |
| SmolLM2 (135M) | 134,5M | 2T | 8.192 | 24,3 | 68,4 | Apache-2.0 | Hugging Face |

MODL (25M) supera a Pythia (31M) y Ettin (32M) en MMLU y PIQA con menos tokens de entrenamiento, y se acerca a SmolLM2 (135M) en MMLU pese a tener cinco veces menos parametros, aunque queda muy por detras en PIQA, ARC-Easy, SciQ y HellaSwag. La ventaja principal de MODL es su huella de memoria (11,4-14,3 MiB en INT4) y su runtime movil nativo, frente a alternativas que requieren frameworks de inferencia convencionales.

## Limitaciones y advertencias

- Modelo de 25,8M de parametros activos: su capacidad de razonamiento y conocimiento factual es muy limitada; los resultados en HellaSwag (27,4) y ARC-Challenge (21,6) estan cerca del azar.
- Riesgo elevado de alucinacion y de respuestas incoherentes en tareas complejas, dado el reducido numero de tokens de entrenamiento (2,0B) y el tamano del modelo.
- Cobertura linguistica limitada a ingles y arabe (incluido emirati); no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no especificada en la informacion disponible; no se recomienda su uso en conversaciones multi-turno largas.
- Licencia GPL-3.0: impone obligaciones de copyleft sobre obras derivadas, lo que puede ser incompatible con productos comerciales propietarios. Verificar con asesoria legal antes de uso comercial.
- El adaptador Shield muestra peor BPB que el modelo base en todos los dominios evaluados, lo que sugiere un posible olvido catastrofico tras el fine-tuning.
- Es una prueba de concepto; el autor no garantiza el comportamiento en produccion ni en hardware distinto del Android 14 verificado.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su integracion en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/N71-AE/MODL-1-25M
- Repositorio GitHub (codigo, runtime Rust y app Android): https://github.com/N71-AE/MODL-1-25M
- Evaluaciones held-out: https://github.com/N71-AE/MODL-1-25M/tree/main/data/eval
- Perfil del autor en Hugging Face: https://huggingface.co/N71-AE
