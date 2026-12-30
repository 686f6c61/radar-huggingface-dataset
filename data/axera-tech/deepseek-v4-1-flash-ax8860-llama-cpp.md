# AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp

## Resumen

DeepSeek-V4.1-Flash-AX8860-llama.cpp es un paquete de despliegue distribuido por AXERA-TECH para ejecutar el modelo DeepSeek-V4.1-Flash (en su variante oficial ModelOpt NVFP4) sobre 4 aceleradores NPU AX8860 en configuración PCIe multi-tarjeta. No contiene pesos: el repositorio, de solo 3,1 GB, aloja binarios estáticos de llama.cpp con el backend ggml-axera, un paquete de kernels Strict-AOT en formato `.axmodel` y una interfaz web de chat.

El modelo de partida es un transformer MoE de DeepSeek en variante "Flash", con arquitectura de compartición de KV entre capas (20L CED: las 20 primeras capas codifican y escriben en una KV compartida; las capas 20-39 generan los logits del primer token) y ventana de contexto de hasta 262.144 tokens. AXERA implementa además EP4/SP4 en cuatro NPU, decodificación especulativa MTP DSpark de 3 capas con beam Markov de tamaño 4 y un bucle NeuLink C2C con memoria compartida AXSHMEM sin `libaxccl`.

Resulta relevante porque demuestra inferencia de un modelo de varios cientos de GB en hardware NPU de bajo consumo mediante cuantización NVFP4, alcanzando 67,04 tok/s de media en decodificación con especulación activa y prefill en frío de hasta 5.230 tok/s en 32K. La licencia MIT y el soporte para GGUF lo hacen apto para integración tanto en borde como en servidores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con compartición de KV entre capas (20L CED-L20); pesos del modelo base en formato NVFP4 |
| Parámetros totales | No disponible (según la card, los pesos oficiales NVFP4 ocupan 476 GB) |
| Parámetros activos | No disponible (MoE; ratio de activación no indicado) |
| Longitud de contexto | Hasta 262.144 tokens (4K-256K en pruebas; ajuste dinámico de KV pool) |
| Tipos de cuantización | NVFP4 (pesos del modelo base), MXFP8/BF16 en el LM-Head Top-256; GGUF para el contenedor |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio: zero-tensor GGUF tokenizer shell; kernels `.axmodel` Strict-AOT); pesos reales en `nvidia/DeepSeek-V4.1-Flash-NVFP4` |

## Arquitectura y entrenamiento

El modelo subyacente DeepSeek-V4.1-Flash emplea un transformer denso de mezcla de expertos con compartición de claves y valores entre capas ("cross-layer KV sharing" o CED): las 20 primeras capas realizan un prefill completo que escribe una KV compartida, y solo las capas 20 a 39 se ejecutan para producir los logits del primer token. Esta reducción de trabajo de prefill es la que permite las cifras de más de 5.000 tok/s en contexto largo. La card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

AXERA añade sobre el modelo una capa de optimización de inferencia: decodificación especulativa multipaso (MTP DSpark) de 3 capas con búsqueda de prefijo esperado por beam Markov de tamaño 4 y selección dinámica de buckets de verificación `K∈{3,5,7}`, más un LM-Head Top-256 en MXFP8/BF16 en chip. El despliegue usa particionado EP4/SP4 sobre cuatro NPU AX8860 enlazadas mediante NeuLink C2C con AXSHMEM, sin `libaxccl`, y la versión multi-contexto (`-np 1..8`) está documentada con KV pool redimensionable sin recompilación.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento matemático y derivaciones paso a paso (escenario `MATH` medido a 77,57 tok/s).
- Generación y edición de código, incluidas tareas de renombrado literal (`VERBATIM` a 85,31 tok/s) y refactorización (`CODE_EDIT`).
- Decodificación especulativa integrada (MTP DSpark con beam Markov de 4) activada por defecto.
- Contexto largo hasta 256K tokens con ajuste dinámico de pool KV y prefijado caché (la card reporta TTFT de 599,1 ms en petición caliente a 161K).
- Interfaz web con renderizado de LaTeX, resaltado de código multi-lenguaje y parseo de documentos.
- Soporte multi-concurrencia (`-np 1..8`) con memoria compartida sin fugas medidas (`ΔCMM = 0 B`).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de programación en local: con soporte de edición de código y renombrado verificado a 85,31 tok/s, puede integrarse en un IDE o servidor de autocompletado para edición de archivos largos sin enviar el código fuera de la red.
- Refactorización en pipelines de código: los escenarios `CODE_EDIT` y `PYTHON` (69,04 y 54,04 tok/s) permiten llamadas a un servicio local desde un pipeline de revisión o CI/CD con control total del contenido del repositorio.
- Análisis de documentos largos: el contexto de 256K con prefill en frío de 4.515 tok/s (256K) y 4.781 tok/s (128K) permite resumir o consultar manuales y contratos completos en una sola pasada.
- Chat multi-turno con memoria persistente: la caché de prefijo reduce el TTFT a 290,8 ms en peticiones calientes, adecuada para interfaz conversacional con historial reciente.
- Despliegue en borde o entornos sin GPU: los cuatro NPU AX8860 con LPDDR5X y 239,9 GB/s por chip (959,5 GB/s agregados) permiten ejecutar un modelo de 476 GB en cuantización NVFP4 sin H100/A100, con 79,4 GiB de CMM de pico a 256K.
- Servicio multi-usuario: con `-np 8` agregado a 98,31 tok/s y 91,80 tok/s en peticiones calientes, es viable un servidor interno para un pequeño equipo con presupuesto energético bajo.
- Evaluación e investigación en modelos MoE: la decodificación especulativa DSpark y el ajuste dinámico del pool KV sin recompilación permiten experimentar con distintos ratios de心眼 ahorro (16K/1s reduce 7,00 GiB) en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni datos equivalentes en la model card). Los únicos datos son mediciones propias de inferencia:

| Métrica | Resultado |
|---|---|
| Decode sin especulación (`-np 1 -c 262144`) | 31,60 tok/s de media (pico 34,48; 1 s pico 34,88) |
| Decode con DSpark MTP Beam-4 (5 escenarios, 192 tokens) | 67,04 tok/s de media; HTTP 67,25; TPOT 15,58 ms/tok; pico 85,31 tok/s |
| Escenarios individuales | VERBATIM 85,31; MATH 77,57; CODE_EDIT 69,04; PYTHON 54,04; CN_QA 49,26 tok/s |
| Aceptación de draft | 53,99 % global (677/1.254); E[τ] = 4,13 |
| Estabilidad (20 rondas, 2.560 tokens) | 20/20 OK; 62,86 tok/s de media; pico 87,86; sin degradación |
| Conversación multi-turno caliente | 72,03 tok/s de media; pico 94,70; 1 s deslizante 133,66 tok/s |
| Concurrencia `-np 8` | 88,00 tok/s de media; pico 91,80; E2E pico 58,44 |
| Prefill en frío 20L CED-L20 (256K) | 4.515,0 tok/s |
| Prefill en frío 20L CED-L20 (32K) | 5.124,0-5.230,0 tok/s |
| Memoria pico a 256K | 79,4 GiB CMM; liberación ΔCMM = 0 MiB |

## Requisitos de hardware

- Hardware objetivo: 4×AXERA AX8860 (NPU PCIe Gen4×4, reloj 1000 MHz, C2C/SHARE_OCM 1000 MHz, LPDDR5X 7.496 Mbps con 239,9 GB/s por chip y 959,5 GB/s agregados).
- El paquete de kernels `.axmodel` ocupa 332,9 MiB (251 archivos) y el repositorio completo 3,1 GB.
- Los pesos del modelo base NVFP4 ocupan 476 GB; no caben en GPU de consumo (RTX 4090/A6000) ni en NPU únicas.
- Consumo/VRAM: 79,4 GiB de CMM de pico con contexto 256K; 16K/1s ahorra 7,00 GiB con el ajuste dinámico `GGML_AXERA_DSV41_KV_CTX`/`GGML_AXERA_DSV41_KV_SLOTS`.
- Requisitos de software: AXCL 3.1.0/3.2.0, ggml-axera, binarios estáticos de llama.cpp; no requiere `libaxccl`.
- No hay datos de despliegue con vLLM, Ollama, TGI ni llama.cpp estándar sobre GPU; la información disponible solo cubre el backend ggml-axera.
- Latencia: TPOT 11,72 ms/tok (VERBATIM, mejor caso) a 20,30 ms/tok (CN_QA); TTFT en petición caliente de 161K: 599,1 ms.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye resultados de modelos comparables en benchmarks de calidad ni de despliegue equivalente sobre NPU. Los únicos modelos relacionados mencionados en la card son el propio DeepSeek-V4.1-Flash base y su versión oficial `nvidia/DeepSeek-V4.1-Flash-NVFP4`, de los que este repositorio es una adaptación de despliegue, no una alternativa.

| Modelo | Relación | Licencia | Notas |
|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash | Modelo base oficial | MIT | Requiere pesos originales (no incluidos en este repo) |
| nvidia/DeepSeek-V4.1-Flash-NVFP4 | Versión NVFP4 del modelo base | MIT | Citada como recomendada para cargar con esta build |
| AXERA-TECH (este repo) | Paquete de inferencia para 4×AX8860 | MIT | 3,1 GB; kernels AOT y binarios llama.cpp |

## Limitaciones y advertencias

- El repositorio no incluye los pesos del modelo (476 GB); es obligatorio descargarlos de `nvidia/DeepSeek-V4.1-Flash-NVFP4`.
- Idiomas documentados: chino e inglés. No hay evidencia de calidad en otros idiomas, incluido el castellano, y los benchmarks de calidad (MMLU, HumanEval, GSM8K) no se han publicado.
- Sesgos: la información disponible no documenta sesgos del modelo base ni de su cuantización.
- La cuantización NVFP4 introduce imprecisión numérica en contextos largos; la card no reporta comparativa frente al modelo en BF16.
- El despliegue está limitado a 4×AX8860 con AXCL 3.1/3.2; no es portable a GPU de consumo ni a otros backend.
- La decodificación especulativa MTP depende de hardware específico; las cifras de 67 tok/s y superiores no se replicarán fuera de este stack.
- La memoria pico documentada es de 79,4 GiB con contexto 256K, lo que puede exceder el presupuesto de memoria de un nodo de borde si se eleva la concurrencia.
- No hay evidencia de soporte de tool calling, agentes o multimodal; asumir estas capacidades requeriría validación adicional.
- La licencia MIT aplica al paquete y al modelo base, pero el uso comercial debe verificar además las condiciones de los binarios de AXCL y del SDK NPU, no detalladas en la card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Pesos NVFP4 recomendados: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-NVFP4
- README en inglés (enlazado en la card): `./README_EN.md` (dentro del repositorio)
