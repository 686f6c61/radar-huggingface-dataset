# 1bit-MONSTER/qwen2.5-omni-7b-loom

## Resumen
Este repositorio publica un paquete Loom (`.loom` y `model.json`) construido sobre el checkpoint GGUF `Qwen2.5-Omni-7B-Q8_0.gguf` de `ggml-org`, sin recuantizar, destinado a ejecutar el modelo en GPUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante `loom-serve`. El autor, 1bit-MONSTER, selecciona Q8_0 como compromiso entre calidad y tamano: es la cuantizacion mas pequena que supera el umbral del 95 % de coincidencia en el top-1 respecto a F16 (98,33 ± 0,20 %), frente al 92,28 % de Q4_K_M.

El modelo subyacente es Qwen2.5-Omni-7B, con 7.615.616.512 parametros de pesos y licencia Apache 2.0. En esta integracion con Loom la inferencia es solo de texto: el paquete no soporta entrada de imagen ni de audio (aunque el modelo original si las tiene), no implementa tool calling ni modo de razonamiento, y expone una API compatible con OpenAI (`/v1/chat/completions`) con 32 768 tokens de contexto y 4 peticiones concurrentes.

Es relevante ahora porque valida un camino alternativo de despliegue local sobre hardware AMD integrado (APU), con mediciones reproducibles de calidad (KLD, coincidencia top-1), rendimiento (28,18 tok/s en decodificacion sobre Q8_0) y pruebas de equivalencia frente a llama.cpp, en un momento en que el ecosistema GGUF se concentra en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo Omni de Qwen2.5, ejecutado como GGUF en Loom) |
| Parametros totales | 7.615.616.512 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32 768 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (paquete publicado); otras variantes del modelo base: F16, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen2.5-Omni-7B-Q8_0.gguf`, 8,10 GB) dentro de paquete Loom |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna ni del proceso de entrenamiento de Qwen2.5-Omni-7B en los materiales proporcionados. Se sabe que el modelo base es multimodal (imagen y audio) y que esta integracion con Loom solo expone la rama de texto: las capacidades de vision y audio se marcan como no soportadas en el paquete.

El aporte tecnico del repositorio es el empaquetado y la validacion de la cuantizacion. El fichero `Qwen2.5-Omni-7B-Q8_0.gguf` es el GGUF upstream sin modificar (sha256 `2cb12eb6…`), generado con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395. La evaluacion de calidad se hizo con `llama-perplexity --kl-divergence` de un fork de llama.cpp (`345dbad3c`), en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de `wikitext-2-raw`, usando como referencia `Qwen2.5-Omni-7B-f16.gguf` (PPL 10,1032 ± 0,43017). Resultados: F16 0,0000 KLD / 100,00 %; Q8_0 0,0008 KLD / 98,33 ± 0,20 %; Q4_K_M 0,0227 KLD / 92,28 ± 0,42 %; Q3_K_M local 0,0767 KLD / 84,95 ± 0,56 %. Ademas se ejecutaron pruebas `golden` y `compare` contra la referencia de llama.cpp con 23 prompts de 1k a 32k tokens (full_match 14, desviacion maxima 0,025 nats, 0 casos `bad`).

## Capacidades
- Generacion de texto conversacional multi-turno con API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32 768 tokens por peticion y hasta 4 peticiones concurrentes.
- Muestreo configurable: temperature, top_p, top_k, seed, min_p, presence_penalty, frequency_penalty y repeat_penalty.
- Limite de salida de 4 096 tokens por defecto (preset `max_tokens`).
- Tool calling / function calling: no aplicable en este paquete (la plantilla de chat no incluye formato de herramientas y la puerta de agente se omite).
- Razonamiento o modo thinking: no aplicable (`thinking: never`); no hay esfuerzo de razonamiento configurable.
- Decodificacion especulativa: no aplicable (no hay bloque de drafter en `llm_config.json`).
- Entrada de imagen: no soportada por Loom (el modelo original si la tiene).
- Entrada y salida de audio: no soportadas por Loom (el modelo original si las tiene).
- Capacidades multilingues: no disponible.

## Casos de uso
- Asistente de chat local en un portatil o mini-PC con Ryzen AI Max+ 395: se despliega con `loom-serve` y se consume desde cualquier cliente compatible con la API de OpenAI, sin GPU dedicada y con un unico paquete de 8,1 GB.
- Resumen y analisis de documentos largos de hasta 32k tokens: la ventana de contexto permite procesar informes, contratos o transcripciones extensas en una sola peticion; las pruebas `golden`/`compare` cubren documentos de 1k a 32k tokens, lo que da confianza en la fidelidad en ese rango.
- Prototipado de aplicaciones conversacionales con API OpenAI: los parametros de muestreo soportados (temperature, top_p, top_k, min_p, penalizaciones) permiten reproducir configuraciones habituales de clientes OpenAI y cambiar de proveedor local sin reescribir codigo.
- Servicio de chat interno con concurrencia moderada: 4 peticiones simultaneas y una decodificacion medida de 28,18 tok/s (27,20 tok/s tras un prompt de ~2k tokens) lo hacen apto para equipos pequenos o entornos de desarrollo con poca carga.
- Evaluacion de cuantizaciones y motores de inferencia: el paquete incluye datos reproducibles (KLD, coincidencia top-1, hashes, instrumentos) utiles para comparar Q8_0 frente a Q4_K_M o Q3_K_M en tareas de analisis de la perdida de calidad por cuantizacion.
- Chat con procesamiento por lotes de prompts largos: el prefill medido es de 1938,7 tok/s para ~1,1k tokens y 1975,0 tok/s para ~2,2k tokens, lo que favorece escenarios con entradas largas y salidas cortas (clasificacion, extraccion, preguntas y respuestas sobre documentos).
- Integracion en pipelines de texto sin herramientas: para tareas de generacion y reescritura donde no se requiere function calling ni vision, el paquete ofrece una ruta estable y verificada contra llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Si hay mediciones propias de cuantizacion y de rendimiento:

| Paquete (.gguf) | Tamano | KLD medio vs F16 | Top-1 coincidente |
|---|---|---|---|
| Qwen2.5-Omni-7B-f16 (referencia) | 15,24 GB | 0,0000 | 100,00 % |
| Qwen2.5-Omni-7B-Q8_0 (este paquete) | 8,10 GB | 0,0008 | 98,33 ± 0,20 % |
| Qwen2.5-Omni-7B-Q4_K_M | 4,68 GB | 0,0227 | 92,28 ± 0,42 % |
| Qwen2.5-Omni-7B-local-Q3_K_M | 3,80 GB | 0,0767 | 84,95 ± 0,56 % |

| Metrica (Q8_0, AMD Ryzen AI Max+ 395) | Valor |
|---|---|
| Decodificacion, 300 tokens | 28,18 tok/s |
| Decodificacion tras prompt de ~2k tokens (256 tokens) | 27,20 tok/s |
| Prefill a ~1,1k tokens | 1938,7 tok/s |
| Prefill a ~2,2k tokens | 1975,0 tok/s |

Las mediciones se realizaron con `loom-benchmark perf.py` (`--kind loom`, mediana de 5 repeticiones de prefill, hrx-loom 0.3.0, preset `chat`) el 2026-12-22 sobre una maquina compartida, por lo que se presentan como suelo de rendimiento. No hay fila comparativa con llama.cpp para este paquete Q8_0. La correccion frente a llama.cpp se valida con pruebas `golden` y `compare` (PASS en nivel full, 23 prompts, 0 divergencias graves), mientras que `kernel_tests` figura como sin evidencia.

## Requisitos de hardware
- VRAM/memoria estimada: el fichero Q8_0 ocupa 8,10 GB, por lo que se requieren al menos ~8,5-9 GB de memoria utilizable para elI modelo, mas overhead de la pool fija y del contexto de 32k tokens.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 (gfx1151, "Strix Halo"), dispositivo `amdgpu://` en `loom-serve`.
- GPU NVIDIA (A100, H100, RTX 4090) o Apple Silicon: no disponible como ruta soportada en la informacion proporcionada; el paquete Loom esta generado y medido específicamente sobre Strix Halo.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo con memoria unificada; no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: `hrx-loom` 0.3.0 con `loom-fetch` y `loom-serve`; llama.cpp no se usa como motor en este paquete, solo como referencia de validacion.
- Rendimiento estimado: 28,18 tok/s de decodificacion y ~1,94-1,98k tok/s de prefill en AMD Ryzen AI Max+ 395; con 4 peticiones concurrentes y contexto de 32 768 tokens.
- Parametros de ejecucion recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Omni-7B Q8_0 (Loom, este repo) | 7,62B | 32 768 tokens | 98,33 % top-1 vs F16; 28,18 tok/s decod. | Apache 2.0 | Paquete Loom (`.loom`) |
| Qwen2.5-Omni-7B Q4_K_M (tarjeta anterior) | 7,62B | no disponible | 92,28 % top-1 vs F16 | Apache 2.0 | GGUF (4,68 GB) |
| Qwen2.5-Omni-7B F16 (referencia `ggml-org`) | 7,62B | no disponible | 100 % top-1 (autoreferencia); PPL 10,1032 | Apache 2.0 | GGUF (15,24 GB) |
| Qwen2.5-Omni-7B local Q3_K_M | 7,62B | no disponible | 84,95 % top-1 vs F16 | Apache 2.0 | GGUF (3,80 GB) |

El paquete Loom no añade parametros ni cambios en los pesos; la diferencia frente a las otras variantes es la cuantizacion elegida y el motor de ejecucion (Loom sobre AMD frente a llama.cpp/GGUF generico). No se dispone de datos de modelos de otro proveedor para comparar cualidades como MMLU o HumanEval.

## Limitaciones y advertencias
- Este paquete es solo de texto: no admite entrada de imagen ni de audio, pese a que el modelo Qwen2.5-Omni-7B original si las soporta.
- No hay soporte de tool calling ni de modo de razonamiento/thinking; no sirve para agentes con herramientas ni para flujos que dependan de esfuerzo de razonamiento.
- No hay decodificacion especulativa configurada, lo que limita la velocidad en comparacion con configuraciones con drafter.
- La cuantizacion Q8_0 introduce una perdida pequena pero medible: 98,33 % de coincidencia top-1 frente a F16 y KLD 0,0008; no es identica al modelo en precision completa.
- El contexto esta limitado a 32 768 tokens por peticion y la salida a 4 096 tokens por defecto, muy por debajo de la ventana de modelos de texto de gama similar.
- Las mediciones de rendimiento se obtuvieron en una maquina compartida y se declaran como suelo, no como cifra optima.
- No se informa de sesgos conocidos ni de riesgo de alucinacion en la informacion disponible, pero al tratarse de un modelo generativo de 7B en aplicaciones sensibles debe validarse con evaluaciones propias.
- La ruta de ejecucion es específica de AMD Strix Halo (gfx1151) con hrx-loom 0.3.0; la portabilidad a otras GPU no esta documentada.
- La prueba `kernel_tests` figura como sin evidencia; la confianza en la correccion se sustenta en `golden` y `compare`.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `ggml-org/Qwen2.5-Omni-7B-GGUF` y del modelo Qwen2.5-Omni-7B original.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-7b-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-Omni-7B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo `loom-skills`: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Referencia de commit del modelo base: `89b785438c8901d4635e42f50480ba5985a1bbf1` (ggml-org/Qwen2.5-Omni-7B-GGUF)
- Hash sha256 del fichero Q8_0 publicado: `2cb12eb661bc8db5536463dd2dadd4a25c8bd42a2346bc1cefddd2e2245f641a`
