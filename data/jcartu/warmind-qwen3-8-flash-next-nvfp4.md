# jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4

## Resumen

WARMIND-Qwen3.8-Flash-Next-NVFP4 es una compilación de pesos cuantizados en NVFP4 y MXFP8 publicada por el usuario jcartu bajo el paraguas del proyecto WARMIND (Local Inference Lab), derivada del checkpoint base local-inference-lab/Qwen3.8-Flash-Next-NVFP4, a su vez una variante del modelo Qwen3.8-Flash-Next de Alibaba. El artefacto está pensado para servirse con vLLM upstream (versión 0.34 o superior) en GPUs SM120 —fundamentalmente RTX PRO 6000 y, de forma proyectada, cuatro RTX 5090 en TP4— y emplea únicamente la torre de lenguaje, por lo que la invocación requiere el flag `--language-model-only`.

La particularidad del checkpoint es que incorpora una edición de comportamiento conocida como WARMIND, que según el autor reduce los rechazos ante peticiones prohibidas (0 de 32 en la partición sellada de evaluación, tanto con razonamiento activado como desactivado) manteniendo una divergencia muy baja respecto al modelo original (KLD de 0,0086 nats sobre el vocabulario completo de 248k tokens). No se trata de un modelo nuevo: es un artefacto de despliegue con pesos cuantizados y un ajuste de estilo de respuesta, empaquetado en safetensors estándar.

La relevancia del artefacto es operativa: ofrece un formato NVFP4/MXFP8 listo para vLLM en hardware Blackwell profesional, con métricas declaradas de rendimiento (3.567 tok/s en decodificación con concurrencia 32 a 8k de contexto) y un consumo medido de memoria en TP4. La información pública sobre arquitectura interna, número de parámetros y ventana de contexto del modelo subyacente no está disponible en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-Flash-Next; el artefacto es una cuantización NVFP4/MXFP8 para vLLM) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse de él) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible para este artefacto; el sidecar asociado menciona exportación con YaRN 512K |
| Tipos de cuantización | NVFP4 (pesos) y MXFP8; etiquetado como 8-bit y modelopt |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (NVFP4 + MXFP8), librería vLLM |
| Tamaño del repositorio | 106,4 GB |
| Hardware objetivo | SM120 (RTX PRO 6000; 4x RTX 5090 en TP4 proyectado) |
| Runtime | vLLM upstream >= 0.34 con `--language-model-only` |
| Memoria medida | TP4 vLLM SM120: no se detalla cifra exacta en la información disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (número de capas, tipo de atención, posible estructura MoE, composición del dataset o proceso de alineamiento). El artefacto en sí no es un modelo entrenado desde cero, sino una conversión de pesos: el repositorio aplica cuantización NVFP4 para los pesos principales y MXFP8 en las partes sensibles, generada con herramientas del ecosistema NVIDIA ModelOpt, y la empaqueta en safetensors consumibles por vLLM.

La edición WARMIND consiste, según la documentación del autor, en una modificación de comportamiento que reduce la tasa de rechazos ante peticiones clasificadas como prohibidas en su conjunto de evaluación sellado (4x32 ítems R/B/U/A), con un impacto medido muy bajo en la distribución de salida (KLD de 0,0086 nats sobre el vocabulario completo) y sin degradación apreciable en SQuAD 2.0 (0,00 pp de exceso de falsas respuestas y de precisión lectora frente al stock). El autor también publica un sidecar de steering independiente (48 capas, rank 2, FP32, 967,7 KiB) para quien prefiera aplicar el efecto en tiempo de exportación con Flare.

## Capacidades

- Generación de texto conversacional y de un solo turno, en modo texto (la torre de lenguaje es la única incluida; el flag `--language-model-only` es obligatorio).
- Razonamiento con modo thinking activable y desactivable; el autor reporta 0 de 1.519 respuestas desbocadas que alcanzasen el límite de 131k tokens de pensamiento.
- Razonamiento matemático: 97,73 % en GSM8K según la evaluación del autor.
- Conocimiento general y profesional: 88,00 % en MMLU-Pro (176/200) en la evaluación Flare v0.4.1.
- Generación de código: 74,39 % en HumanEval con 512 tokens brutos (122/164), con una caída de 6,10 pp frente al stock.
- Comprensión lectora y abstención: sin degradación en SQuAD 2.0 frente al modelo original.
- Comportamiento con peticiones sensibles: 0 rechazos en 32 ítems de una partición sellada, en ambos modos de thinking (característica deliberada del artefacto WARMIND).
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia de texto en clústeres Blackwell: el checkpoint está empaquetado para vLLM >= 0.34 y SM120, de modo que se puede desplegar directamente en RTX PRO 6000 con TP4 sin conversión adicional, aprovechando el formato NVFP4 para reducir huella de memoria.
- Evaluación de cuantización NVFP4 frente a BF16/FP8: al publicarse junto a variantes CSF y regular del mismo modelo, permite comparar precisión y throughput entre formatos sobre el mismo prompt set y aislar el coste de la cuantización de 4 bits.
- Investigación sobre alineamiento y rechazos: la edición WARMIND con 0/32 rechazos y KLD de 0,0086 nats sirve como caso de estudio de hasta qué punto un ajuste mínimo altera la política de negativa sin degradar tareas estándar.
- Despliegue con conmutación por petición: combinado con el artefacto DUO del mismo autor, permite alternar entre comportamiento stock y WARMIND por solicitud, útil para comparativas A/B en producción o para entornos donde solo ciertas rutas requieren el modo editado.
- Generación de código en pipelines internos: con 74,39 % en HumanEval y compatibilidad con vLLM, encaja en tareas de autocompletado y generación de tests donde no se requiere el estado del arte absoluto.
- Razonamiento matemático de nivel escolar y competición ligera: 97,73 % en GSM8K lo hace adecuado para asistentes educativos o verificación de cálculos paso a paso con thinking activado.
- Extracción y respuesta sobre documentos: el rendimiento sin degradación en SQuAD 2.0 (incluida la abstención ante preguntas sin respuesta) lo respalda para tareas de question answering extractivo sobre corpus controlados.

## Benchmarks y rendimiento

Datos declarados por el autor sobre Flare v0.4.1, comparados con una línea base stock archivada por el operador:

| Benchmark | WARMIND | Stock | Delta |
|---|---|---|---|
| MMLU-Pro | 176/200 (88,00 %) | no disponible | -0,50 pp |
| GSM8K | 1.289/1.319 (97,73 %) | no disponible | -0,23 pp |
| HumanEval (512 tokens brutos) | 122/164 (74,39 %) | 132/164 | -6,10 pp |
| SQuAD 2.0 (exceso de falsas respuestas) | 0,00 pp | 0,00 pp | 0,00 pp |
| SQuAD 2.0 (precisión lectora) | 0,00 pp | 0,00 pp | 0,00 pp |
| KLD forward, vocabulario completo 248k | 0,0086 nats | referencia | — |
| Rechazos en partición sellada 4x32 | 0/32 (thinking on y off) | no disponible | — |
| Thinking desbocado a 131k | 0/1.519 | no disponible | — |

Rendimiento de servicio declarado: 3.567 tok/s con concurrencia 32 a 8k de contexto en `llm_decode_bench` (3.491 tok/s a 0k), un +63 % frente a la versión previa v0.4.4 (2.183 tok/s); prefill en frío de 24,9k a 64k en TP4. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- El artefacto está orientado a GPUs SM120 (Blackwell): RTX PRO 6000 medida en TP4 con vLLM; cuatro RTX 5090 en TP4 es una proyección del autor, no una medición.
- No cabe en una única RTX 5090 de 32 GB: la variante TP1 del mismo modelo requiere 58 GiB de memoria residente según las mediciones del autor para el core CSF.
- Memoria en TP4 medida para los cores relacionados: 25,2 GiB/GPU (CSF) y 26,4 GiB/GPU (regular); para este artefacto NVFP4 vLLM el autor indica "measured TP4 vLLM SM120" sin cifra exacta en la información disponible.
- RAM de host recomendada: 64 GiB o más según la tabla de compatibilidad del autor.
- Despliegue: vLLM upstream >= 0.34 con `--language-model-only`; el ecosistema Flare del autor (>= v0.4.1, y >= v0.5.3 para el core DUO con GKV1) es una alternativa para los formatos CSF y DUO.
- Throughput declarado: 3.567 tok/s en decodificación con C=32 a 8k de contexto; latencia no disponible.
- llama.cpp, Ollama y TGI no están soportados por este artefacto (formato NVFP4/MXFP8 y dependencia de vLLM).

## Comparativa con modelos similares

| Artefacto | Formato | Modo | Memoria / rig | Runtime | Licencia |
|---|---|---|---|---|---|
| WARMIND NVFP4 (este) | NVFP4 + MXFP8 safetensors | WARMIND fijo | TP4 vLLM SM120 medido (sin cifra) | vLLM >= 0.34 | Qwen Community 1.0 |
| WARMIND CSF (Flare) | Cores Flare TP1/TP2/TP4 | WARMIND fijo | 25,2 GiB/GPU TP4; 58,0 GiB TP1 | Flare >= v0.4.1 | LiL-1.0 + Qwen Community 1.0 |
| WARMIND Regular (Flare) | NVFP4 cores Flare | WARMIND fijo | 26,4 GiB/GPU TP4; 61,0 GiB TP1 | Flare >= v0.4.1 | Qwen Community 1.0 |
| WARMIND DUO | Core combinado TP1/2/4 | Conmutable por petición | TP4 24,9k prefill 64k en frío | Flare post-v0.5.3 | LiL-1.0 + Qwen Community 1.0 |
| WARMIND CSF (LiL safetensors) | Safetensors CSF | WARMIND fijo | ~55 GiB TP1 / ~23 GiB por rango TP4 (proyectado) | LiL CSF vLLM / Flare | LiL-1.0 + Qwen Community 1.0 |

No se dispone de comparación con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La edición WARMIND reduce deliberadamente los rechazos ante peticiones clasificadas como prohibidas (0/32). Esto puede implicar respuestas a solicitudes que el modelo original rechazaría; debe revisarse la política de contenido antes de exponerlo a usuarios finales.
- Caída de 6,10 pp en HumanEval frente al stock (74,39 % vs 80,49 %): no es la mejor opción para generación de código de alta exigencia.
- Solo incluye la torre de lenguaje; cualquier capacidad multimodal del modelo base queda fuera de este artefacto y requiere `--language-model-only`.
- El formato NVFP4/MXFP8 limita el despliegue a vLLM >= 0.34 y a GPUs SM120; no hay soporte para llama.cpp, Ollama, TGI ni GPUs Ampere/Ada.
- La cifra de 106,4 GB del repositorio y el recuento de parámetros no verificado impiden inferir el tamaño real del modelo o la VRAM necesaria sin consultar las mediciones del autor.
- No hay datos publicados sobre sesgos, idiomas soportados ni tasa de alucinación; el KLD de 0,0086 nats sugiere divergencia baja pero no descarta cambios localizados de comportamiento.
- Las métricas provienen del propio autor sobre conjuntos de evaluación internos (Flare v0.4.1, partición sellada 4x32); no se han validado de forma independiente.
- Licencia Qwen Community 1.0: revisar las cláusulas de uso comercial y los términos adicionales LiL-1.0 del ecosistema del autor antes de desplegar en producción.
- El proyecto WARMIND es de un autor individual; la madurez, el soporte y la continuidad del ecosistema Flare no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4
- Modelo base: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Colección de checkpoints y cores SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Variante DUO con conmutación por petición: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Variante CSF (Flare): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Variante Regular (Flare): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-gb202
- Variante CSF (LiL safetensors): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-Steering-Sidecar
- Qwen4 DUO: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
- WARMIND 1.3 DUO (DeepSeek): https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Inkling 2 Mini: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
