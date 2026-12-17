# hyukudan/DeepSeek-V4.1-Flash-1214-strix-k2k1-74g

## Resumen

DeepSeek-V4.1-Flash-1214-strix-k2k1-74g es un tier de cuantizacion ultracompacto de los pesos de expertos enrutados (routed experts) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario hyukudan. No es un modelo autonomo: se trata de un conjunto de matrices de expertos cuantizadas en formato EXL3 Trellis calibrado con codebooks mixtos de 2 bits (K2) y 1 bit (K1), con una tasa media de 1,1694 bits por peso (bpw) y un tamano total de 74,00 GiB (79,47 GB). Su proposito es permitir que el modelo completo quepa en un unico nodo o GPU: una maquina AMD Strix Halo de 128 GB de memoria unificada (UMA) o una NVIDIA RTX PRO 6000 Blackwell de 96 GB de VRAM.

El modelo base es un Mixture of Experts (MoE) con 40 capas, 384 expertos, dimension oculta de 5120 e intermedia de 2304. El repositorio contiene 46.080 matrices de expertos (7.340 en K2 y 38.740 en K1), con las capas 0 y 39 protegidas a K2 completo, y requiere dos archivos GGUF complementarios (slim-base y DSpark-MXFP4) de otro repositorio del mismo autor, ademas de un motor de inferencia especifico alojado en GitHub.

Es relevante ahora porque demuestra una via practica para servir modelos MoE de gran tamano en hardware de consumo profesional o estaciones de trabajo con memoria unificada, sacrificando fidelidad por capacidad: el propio autor advierte de que a 1,17 bpw se trata de un "tier de capacidad, no de fidelidad".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 40 capas, 384 expertos, hidden 5120, intermediate 2304 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (32.768 tokens, configuracion de 4 slots reportada) |
| Tipos de cuantizacion | EXL3 Trellis calibrado con codebooks mixtos K2 (2 bits) + K1 (1 bit); tasa media 1,1694 bpw |
| Idiomas soportados | no disponible (se reportan pruebas en ingles y espanol) |
| Licencia | other (derivada de DeepSeek-V4.1-Flash; aplican los terminos del modelo original) |
| Formato de pesos | safetensors (42 archivos: `k21.L0` a `k21.L39.safetensors`, `k2k1.plan.json`, `source_revision.txt`) + GGUF complementarios |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente los pesos de los expertos enrutados del modelo DeepSeek-V4.1-Flash-1214, cuantizados con EXL3 Trellis calibrado. La asignacion de bits por matriz se registra en `k2k1.plan.json`, con un presupuesto de 74,0 GiB repartido entre 40 capas y 384 expertos. Del total de 46.080 matrices, 7.340 son K2 y 38.740 son K1; dentro de las K2, 2.547 corresponden a w1, 2.547 a w3 y 2.246 a w2. Las capas 0 y 39 se mantienen a K2 completo como capas protegidas. La calibracion emplea histograma de rutas (route histogram) y momentos, con `w2-priority=2`. La verificacion cubre las 40 capas, tambien en CUDA, con 0 errores reportados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. El motor de inferencia asociado es el repositorio `strix-halo-engine-lab` del mismo autor, y este tier necesita emparejarse con dos GGUF del repositorio `DeepSeek-V4.1-Flash-1214-strix-rotlut-S2`: `slim-base.gguf` y `DSpark-MXFP4.gguf`.

## Capacidades

- Generacion de texto y codigo en conversaciones reales, segun las mediciones del autor (pruebas C1 Code y C4 Prose).
- Razonamiento y generacion de prosa en espanol (se reporta una medicion especifica en espanol).
- Soporte multilingue: no disponible como lista oficial; solo se confirman pruebas en ingles y espanol.
- Servicio concurrente: configuracion verificada con 4 slots y contexto de 32K.
- Aceleracion mediante DSpark-MXFP4: el autor reporta incrementos de velocidad con este componente (123-268 tok/s en RTX PRO 6000 Blackwell).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estacion de trabajo AMD Strix Halo: el tier completo cabe en 128 GB de UMA con 23 GiB libres sirviendo 32K de contexto y 4 slots, lo que permite desplegar un MoE de gran tamano en una unica maquina sin GPU dedicada.
- Servicio en una unica GPU profesional: en una RTX PRO 6000 Blackwell de 96 GB los pesos quedan 100% residentes en VRAM con un pico de 91,2 GiB y 0 fallos de cache de expertos, adecuado para entornos donde solo se dispone de una GPU.
- Generacion de codigo interactiva: con 37,78 tok/s en C1 Code (Strix Halo) y 75,3 tok/s en C1 plano en Blackwell, es viable para asistentes de codigo en tiempo real en entornos de desarrollo locales.
- Procesamiento por lotes de prosa: la configuracion C4 Prose (4 x 256 tokens) a 35,71 tok/s en Strix Halo permite generar varios textos en paralelo con un unico modelo residente.
- Prefill de prompts largos: 317,4 tok/s con 8,4K tokens de prefill en Strix Halo lo hace util para tareas de resumen o analisis de documentos de longitud media dentro de la ventana de 32K.
- Entornos con restricciones de memoria: cuando el tier de mayor fidelidad (3,02 bpw rot-lut S2) no cabe en el hardware disponible, este tier de 74 GiB ofrece una alternativa funcional para chat y codigo, aceptando mayor verbosidad y menor fidelidad.
- Experimentacion e investigacion: al publicarse el plan de asignacion de bits (`k2k1.plan.json`) y la revision fuente, sirve como referencia reproducible para estudiar cuantizacion mixta K2/K1 en MoE.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Las unicas mediciones son de rendimiento y memoria en hardware real:

| Metrica | AMD Strix Halo 128 GB UMA | NVIDIA RTX PRO 6000 Blackwell 96 GB |
|---|---|---|
| Arranque | 59 s | no disponible |
| Memoria libre sirviendo | 23 GiB (32K ctx x 4 slots, con DSpark-MXFP4) | 100% residente en VRAM, pico 91,2 GiB |
| Cache de expertos | no disponible | 0 fallos / 0 lecturas de disco |
| C1 Code, 1024 tokens | 37,78 tok/s | no disponible |
| C1 espanol | 23,04 tok/s | no disponible |
| C4 Prose, 4 x 256 | 35,71 tok/s | no disponible |
| Prefill (8,4K tokens) | 317,4 tok/s | no disponible |
| C1 plano (sin `--timing`) | no disponible | 75,3 tok/s |
| Con DSpark-MXFP4 | no disponible | 123-268 tok/s |

El autor advierte de que son mediciones unicas en las configuraciones indicadas, no medias sobre una suite de benchmarks, y que las velocidades dependen del prompt, los ajustes y los drivers. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 74,00 GiB (79,47 GB) solo para los pesos de expertos, mas los GGUF complementarios; el pico medido en Blackwell es de 91,2 GiB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) con residencia 100% en VRAM; alternativa en AMD Strix Halo con 128 GB de memoria unificada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el tamano de 74 GiB supera la VRAM de GPUs de consumo habituales.
- Opciones de despliegue: motor propietario del autor en `github.com/hyukudan/strix-halo-engine-lab`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este tier.
- Latencia y throughput: 37,78 tok/s (C1 Code) y 317,4 tok/s de prefill en Strix Halo; 75,3 tok/s en C1 plano y 123-268 tok/s con DSpark-MXFP4 en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 strix k2k1 74 GiB (este) | MoE, 40 capas, 384 expertos (totales no disponibles) | 32K | EXL3 Trellis K2+K1, 1,1694 bpw | 37,78 tok/s C1 Code (Strix Halo); 75,3 tok/s C1 (Blackwell) | other (upstream DeepSeek-V4.1-Flash) |
| DeepSeek-V4.1-Flash-1214 rot-lut S2 (3,02 bpw) | no disponible | no disponible | rot-lut, 3,02 bpw | no disponible | other (upstream) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa documentada en la informacion disponible es el tier rot-lut S2 de 3,02 bpw del mismo modelo base, que el autor recomienda cuando el hardware puede alojarlo por su mayor fidelidad.

## Limitaciones y advertencias

- A 1,17 bpw es un tier de capacidad, no de fidelidad: las salidas tienden a ser mas verbosas y de menor fidelidad que el tier de 3,02 bpw.
- No es un modelo autonomo: requiere los GGUF `slim-base.gguf` y `DSpark-MXFP4.gguf` del repositorio rotlut S2 y un motor de inferencia especifico.
- Riesgo de alucinacion: no cuantificado por el autor; la cuantizacion agresiva a 1 bit en la mayoria de matrices puede degradar la precision factual.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: solo se confirman pruebas en ingles y espanol; el resto de idiomas no esta documentado.
- Licencia: "other", derivada de DeepSeek-V4.1-Flash; deben revisarse los terminos upstream antes de cualquier uso comercial.
- Las mediciones de rendimiento son puntuales y no promediadas sobre una suite; el throughput depende del prompt, los ajustes y los drivers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyukudan/DeepSeek-V4.1-Flash-1214-strix-k2k1-74g
- Repositorio de GGUF complementarios (rot-lut S2): https://huggingface.co/hyukudan/DeepSeek-V4.1-Flash-1214-strix-rotlut-S2
- Motor de inferencia: https://github.com/hyukudan/strix-halo-engine-lab
