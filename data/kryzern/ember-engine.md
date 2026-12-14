# Kryzern/ember-engine

## Resumen

Ember Engine es un motor de inferencia local para Windows con aceleración CUDA, desarrollado por el usuario Kryzern y distribuido a través de Hugging Face. No se trata de un modelo de lenguaje entrenado desde cero, sino de un runtime especializado que ejecuta modelos de terceros (Qwen4-35B-A3B en formato EXL3 e Inkling-2-Mini en GGUF) sobre GPUs de consumo con 16 GB de VRAM, un escenario tradicionalmente inviable para modelos de gran tamaño.

El repositorio `Kryzern/ember-engine` contiene los binarios, scripts de servicio y utilidades de validación del motor, con un tamaño de 0,4 GB y 287 descargas en el momento de la consulta. La relevancia actual reside en su enfoque: decodificación especulativa con verificación multi-token (MTP), atención dispersa sobre caché KV cuantizada y gestión híbrida de memoria (VRAM más memoria mapeada) para sostener contextos de hasta 128K tokens en hardware de gama consumer.

La ficha describe el motor y los modelos que soporta, dado que la model card proporcionada detalla ambos componentes. Los pesos completos reportados en los metadatos del Hub (494.983.424 parámetros) no coinciden con los modelos descritos en la model card (35B-A3B y Mini), por lo que se indica como dato del repositorio sin interpretación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de inferencia CUDA para Windows; soporta modelos MoE (Qwen4-35B-A3B, EXL3) y densos (Inkling-2-Mini, GGUF) |
| Parámetros totales | 494.983.424 (metadatos del Hub); modelos soportados: 35B-A3B (MoE) e Inkling-2-Mini (tamaño no especificado) |
| Parámetros activos | 3B aproximados en el modelo MoE Qwen4-35B-A3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 131.072 tokens (128K) con caché KV Q4 y QSA; 64K en anillo de dispositivo más archivo mapeado |
| Tipos de cuantización | EXL3 mixta (6-bit, 3.05 bpw, 3.17 bpw), GGUF IQ4_NL, KV cache Q4, mmproj Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | EXL3 (Qwen4), GGUF (Inkling-2-Mini), safetensors no confirmado |

## Arquitectura y entrenamiento

Ember Engine no entrena modelos; implementa kernels de inferencia. Para Qwen4-35B-A3B utiliza kernels EXL3 de precisión mixta sobre una arquitectura MoE, con enrutamiento de expertos paralelizado, decodificación especulativa MTP con `M_VER=3` (hasta 2,60-2,67 tokens aceptados por paso) y atención dispersa QSA sobre caché KV cuantizada a Q4. El worker muestrea el primer token, aplica penalizaciones antes de la selección top-k y conserva el top 32 real incluso cuando varios ganadores comparten bloque CUDA; emplea replay recurrente en FP32 y verificación histórica por token para evitar que borradores posteriores elijan contexto de atención de tokens anteriores.

Para Inkling-2-Mini (GGUF) emplea decodificación especulativa DFlash2 con cuantización IQ4_NL, contexto estático de 128K sin spill de VRAM y visión nativa con `mmproj` Q8_0. El motor incluye una tabla n-gram de 14,60 GiB en 6 bits que requiere 32 GB de RAM de sistema. No se dispone de información sobre datasets de entrenamiento, número de tokens, RLHF o DPO, ya que el artefacto es un runtime y no un modelo preentrenado.

## Capacidades

- Generación de texto y razonamiento a través de los modelos subyacentes (Qwen4-35B-A3B e Inkling-2-Mini).
- Decodificación especulativa MTP (multi-token prediction) con verificación independiente, con override `mtp6` para Qwen `1207`.
- Visión nativa en Ember-2-Mini con latencia de 0,31 s para imágenes de 800×450 y caché LRU de 128 imágenes; visión lazy en Ember-4.
- Soporte de contexto largo: 128K estático en 16 GB para Mini; hasta 131.072 tokens en Qwen4 con caché KV mapeada.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:19124/v1`, integrable con Pi, Open WebUI, Continue, Cline y curl.
- Tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Asistencia de código en local: el motor sostiene decodificación de 197 tok/s en código estructurado (Python con tests) sobre una RTX 5070 Ti, lo que permite integrar un asistente tipo Continue o Cline sin enviar código a la nube.
- Análisis de repositorios completos: con 128K de contexto estático en 16 GB, se puede cargar un árbol de proyecto mediano y hacer preguntas cruzadas sobre múltiples ficheros en una sola sesión.
- Procesamiento de documentación técnica extensa: la ventana de 131.072 tokens de Qwen4 permite resumir manuales o especificaciones largas manteniendo coherencia entre secciones.
- Visión para capturas y diagramas: la visión nativa de Ember-2-Mini (0,31 s por imagen, sin VRAM permanente) sirve para transcribir diagramas de arquitectura o capturas de error en flujos de soporte.
- Despliegue de agentes locales con API OpenAI: al exponer un endpoint compatible, se pueden conectar frameworks de agentes existentes sin adaptadores, manteniendo los datos en la máquina.
- Evaluación de cuantizaciones: las utilidades de validación (KL, top-1, PPL frente a un teacher de 6,05 bpw) permiten comparar variantes EXL3 y GGUF antes de fijar una configuración de producción.
- Inferencia offline en estaciones de trabajo con RTX 50: útil en entornos con requisitos de privacidad donde no se permite tráfico a APIs externas.

## Benchmarks y rendimiento

Rendimiento de Ember-4-35B-A3B en RTX 5070 Ti (16 GB, Windows), contexto máximo 131.072, KV mapeada, prompts fríos, 256 tokens greedy, mediana de tres ejecuciones hasta 16K:

| Tokens de prompt | Primer token v2.0.0 → v2.0.1 | Decode tok/s v2.0.0 → v2.0.1 |
|---:|---:|---:|
| 64 | 226 → 70 ms | 298,3 → 319,9 |
| 1.024 | 739 → 492 ms | 253,5 → 309,3 |
| 4.096 | 2.376 → 1.904 ms | 266,2 → 301,2 |
| 8.192 | 4.576 → 3.879 ms | 247,9 → 272,7 |
| 16.384 | 9.043 → 7.629 ms | 249,2 → 300,7 |
| 49.152 | 27.049 → 23.515 ms | 237,4 → 251,2 |
| 98.304 | 54.729 → 49.626 ms | 230,8 → 176,1 |
| 130.560 | 73.410 → 67.019 ms | 191,2 → 173,8 |

Benchmarks históricos v2.0.0 (Qwen4-35B-A3B):

| Contexto | Prefill | Decode MTP | Decode plano | Aceptados medios |
|---|---:|---:|---:|---:|
| ~1K | — | 321,7 tok/s | 117,7 tok/s | 2,60 |
| 16K | 1.867 tok/s | 281,4 tok/s | 117,7 tok/s | 2,67 |
| 48K (0 PCIe) | 1.898 tok/s | 269,1 tok/s | 117,7 tok/s | 2,59 |
| 96K | 1.884 tok/s | 209,6 tok/s | 117,7 tok/s | 2,27 |

Calidad frente a teacher de 6,05 bpw (24.675 tokens retenidos, 6 dominios): Ember-4-35B-A3B (13,00 GiB) alcanza KL 0,02332, top-1 96,24% y PPL 1,9894, superando a ProCreations 3,05bpw (KL 0,02345 @ 13,91 GiB), turboderp 3,17bpw (KL 0,03133 @ 13,28 GiB) y Mia-AiLab 16GB (KL 0,05578 @ 11,79 GiB). Ejecución serial SCORE: KL 0,0234417, 96,14% top-1, PPL 1,9883.

Ember-2-Mini (Inkling-2-Mini, GGUF 14,0 GB) frente a llama.cpp b12681 en RTX 5070 Ti:

| Métrica | Ember | llama.cpp |
|---|---|---|
| Decode código estructurado | 197 tok/s | 68 tok/s |
| Decode escena 3D creativa | 113 tok/s | 68 tok/s |
| Prefill frío 3K / 12K / 50K | 2.100 / 1.980 / 1.480 tok/s | N/A |
| Contexto en 16 GB Windows | 128K estático, 0 spill | offload parcial |
| Visión nativa (Q8_0, 800×450) | 0,31 s, 0 MiB VRAM permanente | 3,57 s (BF16 CPU) |

## Requisitos de hardware

- VRAM: 16 GB o más para ejecutar los modelos de referencia; Ember-4-35B-A3B ocupa 13,00 GiB en EXL3 y Ember-2-Mini 14,0 GB en GGUF.
- GPU: NVIDIA RTX 50 series con `sm_120a` y driver CUDA 13; el autor valida sobre RTX 5070 Ti. No se confirma soporte para A100, H100 ni generaciones anteriores.
- RAM de sistema: 32 GB o más, necesarios para la tabla n-gram de 14,60 GiB en 6 bits.
- Software: Windows 10/11, Python 3.10+ (solo stdlib; `pillow` opcional para visión), Visual Studio 2022+ y CUDA 13 toolkit para compilar desde fuente.
- Despliegue: binarios precompilados (`qwen4_worker.exe`, `ember_qwen4_serve.py`, `ember_qwen4.bat`, `ember-serve.exe`, `ember.bat`) y servidor compatible OpenAI en el puerto 19124. No se mencionan vLLM, llama.cpp, Ollama ni TGI como backends de este motor.
- Latencia y throughput: primer token entre 70 ms (64 tokens) y 67 s (130.560 tokens); decode entre 173,8 y 319,9 tok/s según longitud de contexto en Qwen4; 197 tok/s en código y 113 tok/s en creativo para Mini.

## Comparativa con modelos similares

| Motor / runtime | Modelos soportados | Contexto máx. | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ember Engine | Qwen4-35B-A3B (EXL3), Inkling-2-Mini (GGUF) | 131.072 tokens | RTX 50, 16 GB VRAM, Windows | other | Hugging Face + GitHub |
| llama.cpp (b12681) | Amplio catálogo GGUF | Depende del modelo | CPU/GPU variado | MIT | GitHub, ampliamente adoptado |
| vLLM | Safetensors, FP16/AWQ/GPTQ | Depende del modelo | A100/H100, servidor | Apache 2.0 | GitHub, producción |
| Ollama | GGUF | Depende del modelo | Consumer GPU/CPU | MIT | Descarga directa |

La comparativa con llama.cpp aparece cuantificada en la propia model card (197 frente a 68 tok/s en código estructurado, 128K estático frente a offload parcial). No se dispone de comparación directa con vLLM u Ollama en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican términos de uso comercial; es necesario consultar el repositorio antes de desplegar en producción.
- Plataforma restringida: solo Windows 10/11 y GPUs RTX 50 series (`sm_120a`) con CUDA 13; no hay soporte documentado para Linux, macOS ni GPUs anteriores.
- Más allá de 64K tokens, la verificación independiente puede ralentizar la decodificación en la ruta de KV mapeada; el propio autor lo advierte.
- Muestreo sin límite (`top_k <= 0`) y `top_k > 32` usan un fallback de CPU más lento.
- Calidad medida frente a un teacher de 6,05 bpw en secuencias cortas; el autor indica que estas pruebas no ejercitan la atención dispersa.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; dependen del modelo subyacente.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe.
- Tool calling, function calling y modo thinking no confirmados explícitamente.
- Los parámetros reportados por el Hub (494.983.424) no coinciden con los modelos descritos en la model card; posible discrepancia de metadatos.
- Dependencia de binarios precompilados con verificación SHA256; auditar antes de ejecutar en entornos sensibles.

## Enlaces

- Repositorio del motor en Hugging Face: https://huggingface.co/Kryzern/ember-engine
- Modelo Ember-4-35B-A3B: https://huggingface.co/Kryzern/Ember-4-35B-A3B
- Modelo Ember-2-Mini-GGUF: https://huggingface.co/Kryzern/Ember-2-Mini-GGUF
- Repositorio GitHub: https://github.com/Kryzern/ember-engine
- Instrucciones de validación: https://github.com/Kryzern/ember-engine/blob/main/src/qwen4/VALIDATION.md
- Binarios v2.0.0: https://github.com/Kryzern/ember-engine/releases/tag/v2.0.0
- Últimas releases: https://github.com/Kryzern/ember-engine/releases/latest
- Descarga directa de ficheros: https://huggingface.co/Kryzern/ember-engine/tree/main
