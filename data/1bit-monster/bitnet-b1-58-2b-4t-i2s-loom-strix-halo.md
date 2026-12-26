# 1bit-MONSTER/BitNet-b1.58-2B-4T-I2S-Loom-Strix-Halo

## Resumen

BitNet-b1.58-2B-4T-I2S-Loom-Strix-Halo es un release de runtime de 1bit-MONSTER sobre el modelo BitNet b1.58 2B-4T de Microsoft en formato I2_S. Incluye los pesos GGUF sin modificar junto a un conjunto de kernels de computo escritos en AMD Loom para GPUs IG de AMD Radeon 8060S (Strix Halo) con gfx1151 y Radeon RX 9070 XT con gfx1201. El modelo base es un transformer de 2.4 mil millones de parametros con pesos ternarios {-1, 0, +1} y cuantizacion de 1.58 bits, disenado para inferencia eficiente en memoria.

El decoder de 1bit-MONSTER desempaqueta los pesos ternarios dentro de los kernels de proyeccion y fusiona las proyecciones gate, squared ReLU y up en una unica lanzada de GPU. Segun las mediciones del autor, alcanza 152.34 tok/s en Strix Halo y 306.34 tok/s en RX 9070 XT. La relevancia radica en demostrar que un modelo de 2B con cuantizacion extrema puede ejecutarse en GPUs de consumo AMD con un runtime custom basado en HIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (BitNet b1.58) |
| Parametros totales | 2.412.820.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 en el modelo base; el decoder incluido limita a 512 tokens totales |
| Tipos de cuantizacion | I2_S (ternario, 1.58 bits por peso) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (pesos) y Apache-2.0 (runtime de 1bit-MONSTER) |
| Formato de pesos | GGUF (I2_S, layout custom) |

## Arquitectura y entrenamiento

El modelo base es BitNet b1.58 2B-4T de Microsoft, un transformer de 30 capas donde las matrices de proyeccion contienen 2.084.044.800 pesos ternarios. A 2 bits por codigo y antes de escalas, esos pesos ocupan 521.011.200 bytes. El GGUF completo de este release ocupa 1.187.801.280 bytes (1,2 GB). Microsoft entreno el modelo y este repositorio publica el GGUF y el tokenizer sin cambios, acompanados de 11 kernels de GPU en AMD Loom y scripts de compilacion para gfx1151 y gfx1201.

La innovacion tecnica de este release es el decoder: desempaca los pesos ternarios dentro de los kernels de proyeccion y combina gate, squared ReLU y up projection en una sola lanzada de GPU. El modelo no aporta datos sobre composicion del dataset de entrenamiento ni sobre uso de RLHF o DPO. El autor indica que 330 comparaciones de proyeccion y fusion y 17 comprobaciones auxiliares pasaron, pero advierte que esas comprobaciones numericas no miden la calidad general del modelo.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Descodificacion greedy y streaming SSE.
- Servidor HTTP local integrado en el runtime.
- Fusión de gate, squared ReLU y up projection en un solo launch de GPU (mecanismo de eficiencia del runtime, no del modelo).
- Soporte de una sola peticion simultanea (single stream).
- No soporte de tool calling ni function calling en este runtime.
- No soporte de agentes ni de razonamiento multi-paso.
- No soporte de vision, audio ni modo thinking.
- Multilingue: no, solo ingles.

## Casos de uso

- Inferencia de bajo coste en Strix Halo: el modelo ocupa 1,2 GB de GGUF y las mediciones del autor indican 152.34 tok/s en Ryzen AI Max+ 395 con Radeon 8060S, lo que permite generacion interactiva en un portatil sin GPU discreta.
- Prototipado de modelos ternarios en escritorio AMD: sobre Radeon RX 9070 XT el runtime alcanza 306.34 tok/s, util para validar pipeline de cuantizacion 1.58 bits antes de portar a otros tamanos.
- Evaluacion de kernels personalizados: el repositorio incluye build.sh y host.sh para compilar sobre gfx1151 o gfx1201, sirviendo de base para medir el impacto de fusionar proyecciones en la latencia de decodificacion.
- Generacion de texto en ingles de proposito general: chat basico, respuestas cortas y continuaciones, limitado a 512 tokens totales de contexto por el decoder incluido.
- Servidor HTTP local para demos: el runtime expone streaming SSE con una peticion a la vez, adecuado para demostraciones privadas en LAN sin necesidad de GPU NVIDIA.
- Experimentacion con cuantizacion I2_S: analisis de como un layout ternario custom afecta al rendimiento en GPU AMD frente a formatos estandar GGUF.
- Investigacion sobre eficiencia energetica y memoria: con ~1,2 GB de pesos, el modelo puede permanecer residente en GPUs integradas y servir pruebas academicas sobre modelos proporcionalmente energeticos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor del runtime en su model card:

| GPU | Loom target | Median decode | ms/token | Rango (tok/s) |
|---|---|---:|---:|---:|
| Strix Halo (Ryzen AI Max+ 395 / Radeon 8060S) | gfx1151 | 152.34 tok/s | 6.56 | 152.00-153.34 |
| Radeon RX 9070 XT | gfx1201 | 306.34 tok/s | 3.26 | 283.70-307.17 |

La RX 9070 XT decodifica 2.01x mas rapido que la Strix Halo en la misma peticion. Las 20 ejecuciones cronometradas produjeron los mismos 128 token IDs (SHA-256 prefijo 63486c9c1aee). Cada GPU ejecuto un warmup y diez continuaciones greedy del relato Arctic en bench.py, un stream, sin reutilizacion de prefijo. El tiempo incluye seleccion de token y transferencia host y excluye prefill y primer token. Son mediciones del decoder: HTTP y enrutado de Lemonade quedan fuera del contador.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Las 330 comparaciones de proyeccion y fusion y las 17 comprobaciones auxiliares citadas son verificaciones numericas, no evaluaciones de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para los pesos GGUF I2_S mas la memoria de trabajo de la ventana de 512 tokens; el autor no publica cifras de pico.
- GPUs soportadas por el runtime: AMD Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S, gfx1151) y AMD Radeon RX 9070 XT (gfx1201). El runtime no requiere tarjeta grafica discreta para Strix Halo.
- GPU de consumo: si cabe, en el iGPU Radeon 8060S integrado y en la RX 9070 XT. No se menciona soporte en tarjetas NVIDIA ni en otras AMD.
- Entorno: ROCm con SDK de desarrollo y cabeceras HIP, compilador C++17, Python y Hugging Face CLI; el Loom target se compila via build.sh.
- Opciones de despliegue: decoder standalone de 1bit-MONSTER (chat.py y servidor HTTP local con SSE). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en este repositorio, porque I2_S usa un layout GGUF custom.
- Latencia: 6.56 ms/token en Strix Halo y 3.26 ms/token en RX 9070 XT; throughput 152.34 y 306.34 tok/s respectivamente, en un unico stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/BitNet-b1.58-2B-4T-I2S-Loom-Strix-Halo | 2.412.820.480 | 512 tokens (decoder incluido) | 152.34 tok/s en Strix Halo; 306.34 tok/s en RX 9070 XT | MIT (pesos) / Apache-2.0 (runtime) | Hugging Face, descargas 0, likes 0 |
| microsoft/bitnet-b1.58-2B-4T-gguf | 2.412.820.480 | 4096 en el base | no disponible en la informacion | MIT | Hugging Face |
| microsoft/bitnet-b1.58-2B-4T-bf16 | 2.412.820.480 | no disponible | no disponible | MIT | Hugging Face (usado como fuente del tokenizer) |

No se dispone de resultados de benchmarks comparables publicados en la informacion para establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- Contexto efectivo muy corto en este release: 512 tokens totales en el decoder incluido, frente a los 4096 tokens del modelo base.
- Una sola peticion simultanea (single stream) y generacion greedy; no hay batching concurrente ni muestreo configurable.
- Sin soporte de tool calling, function calling ni agentes.
- Sin filtro de seguridad integrado; el autor advierte que la salida puede ser incorrecta o dañina.
- Solo ingles.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje de 2B; el autor remite a la model card de Microsoft para usos previstos y limitaciones.
- Licencia MIT para los pesos y Apache-2.0 para el runtime; cumplimiento de atribucion obligatorio.
- Acoplamiento a hardware: layout GGUF I2_S custom y kernels para gfx1151 y gfx1201; necesitan ROCm, cabeceras HIP y compilador C++17, y no son portables a vLLM, llama.cpp, Ollama ni TGI sin trabajo adicional.
- Repositorio recien creado (2026-12-26), 0 descargas y 0 likes; no hay evidencia externa ni historial de uso.
- Las verificaciones numericas publicadas (330 comparaciones de proyeccion y fusion, 17 auxiliares) no certifican calidad del modelo.
- Reproduccion del entorno: el autor indica revisar los scripts antes de ejecutar y fijar las revisiones de codigo fuente; la cross-compilacion y el servidor HTTP requieren seguir RUN.md.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/BitNet-b1.58-2B-4T-I2S-Loom-Strix-Halo
- Modelo base GGUF: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-gguf
- Modelo base BF16 (tokenizer): https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-bf16
- Codigo de kernels Loom: https://github.com/1bit-MONSTER/loom-kernels/tree/main/bitnet-i2s
- Revision de la model card upstream: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-gguf
- Revision fijada del GGUF: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-gguf/tree/a1f2f1c765812aa8af3f6eda4a313707064bba15
- Revision fijada del tokenizer: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-bf16/tree/276681394656abdadb8e80e5b2c3db5e5d7fcaff
