# lackonendes/PAW-125B-FLASH-NEXT-X3

## Resumen

PAW-125B-FLASH-NEXT-X3 es una compilación cuantizada en formato GGUF del modelo denso Qwen/Qwen3.8-27B, publicada por el usuario lackonendes. El autor la presenta como una variante "Flash-Next MoE" en la que el banco de expertos se codifica con un códec trellis propietario (PAW X3) a 2.631 bits por peso, mientras que el decodificador se mantiene en Q8_0. El resultado son dos shards GGUF de 90,36 GiB en total, con un objetivo de contexto de 256k tokens.

La relevancia de esta ficha es doble. Por un lado, ilustra una técnica de cuantización agresiva (2.631 bpw) aplicada a un modelo base de 27B parámetros declarados, con el objetivo de reducir el espacio en disco y la VRAM necesaria para servir contexto largo. Por otro, el artefacto no es un GGUF estándar: requiere motores específicos (`llama-paw` o `TRUSS`) y no puede cargarse con llama.cpp de serie, lo que limita su portabilidad.

El modelo se distribuye bajo licencia Apache 2.0 y declara 76.330.416.512 parámetros reales en safetensors, un dato que no coincide con el nombre comercial "125B" ni con el modelo base de 27B, por lo que conviene tratar las cifras de tamaño con cautela. La información disponible sobre arquitectura y entrenamiento es escasa y procede únicamente de la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.8-27B) con banco de expertos codificado en trellis (PAW X3); decodificador en Q8_0 |
| Parámetros totales | 76.330.416.512 (dato real en safetensors); el nombre comercial indica "125B"; el modelo base declara 27B |
| Parámetros activos | no disponible (la model card menciona "MoE" pero no detalla el reparto de expertos) |
| Longitud de contexto | 256k tokens (objetivo de diseño); 81.920 tokens medidos con offload completo en 2x RTX 3090 |
| Tipos de cuantización | Banco de expertos a 2.631 bpw (PAW X3 trellis, asignación mixta K1-K4 por capa); decodificador Q8_0; tabla PLE en q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards, `split.count=2`); no compatible con llama.cpp estándar |

## Arquitectura y entrenamiento

La model card describe el artefacto como una compilación "Flash-Next MoE" del modelo denso Qwen/Qwen3.8-27B. El decodificador se conserva en Q8_0 (5,07 GiB) y el banco de expertos se codifica con un códec trellis propietario a 2.631 bits por peso (37,00 GiB), con una asignación mixta K1-K4 por capa. El segundo shard contiene una tabla de embeddings por capa (PLE, *per-layer embedding*) de 48,28 GiB en q8. No se documenta el proceso de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO: todo indica que se trata de una recuantización del modelo base, no de un entrenamiento desde cero.

La innovación técnica principal es el formato PAW X3 con codificación trellis, que permite comprimir el banco de expertos a una tasa de bits muy baja sin colapsar el modelo, según los resultados del arnés de evaluación del autor. El precio es la incompatibilidad con el ecosistema GGUF estándar: se requieren los motores `llama-paw` (offload completo en 2x RTX 3090) o `TRUSS` (híbrido 1x RTX 3090 + CPU), ambos del mismo autor. Además, el motor TRUSS usa una cabeza MTP (*multi-token prediction*) de ~1,1 GiB que no se incluye en el repositorio y debe generarse con las herramientas del propio repositorio TRUSS.

## Capacidades

- Generación de texto conversacional y razonamiento general, evaluado en MMLU-Pro y GPQA.
- Generación de código: HumanEval, HumanEval+, MBPP y MBPP+ con tasas de acierto altas en modo *no-think*.
- Razonamiento matemático: GSM8K con 97,0% en el arnés del autor.
- Generación de código gráfico y de simulación: los demos de la model card muestran escenas voxel-art en three.js/WebGL y simulación de cuerpo blando en WebGPU/WGSL generadas en un solo paso.
- Modo *thinking* disponible en el modelo base, aunque el autor indica que no se ha ejecutado una pasada de rescate en modo *thinking* para este artefacto concreto.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el contexto de 256k lo hace viable en principio, pero no hay evaluación específica.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de código en producción con contexto largo: el modelo mantiene un 97,0% en HumanEval y un 93,9% en HumanEval+ en modo *no-think*, lo que permite integrarlo en pipelines de revisión o generación de parches donde se necesite arrastrar un repositorio grande en el prompt gracias a los 256k tokens de contexto.
- Asistentes de programación gráfica: los demos de la model card (escena three.js y simulación WebGPU/WGSL) muestran que puede generar código de renderizado y física en un solo paso, útil para prototipado rápido de demos interactivas.
- Análisis de documentos extensos: con 256k tokens de contexto y una tabla PLE que se lee en la ruta caliente durante el decode, el modelo puede procesar contratos, informes o bases de código completas en una sola pasada, siempre que se disponga de NVMe para los shards.
- Evaluación de razonamiento científico: el 59,1% en GPQA (117/198) en modo *no-think* lo sitúa como una opción razonable para tareas de filtrado y primera pasada en dominios de ciencia, con revisión humana posterior.
- Servicio de chat multi-turno con contexto largo: el motor TRUSS reporta 54-68 tok/s servidos con muestreo en 1x RTX 3090 + CPU, lo que permite mantener conversaciones con historial extenso en hardware de gama alta de consumo.
- Investigación en cuantización: el artefacto es un caso de estudio útil para medir el impacto de 2.631 bpw en un banco de expertos, comparando los resultados del arnés *fastgate* con el modelo base sin cuantizar.
- Despliegue en entornos con VRAM limitada: el modo híbrido 1x RTX 3090 + CPU de TRUSS permite servir el modelo completo con una sola GPU de 24 GB, a costa de latencia de prefill y de depender de almacenamiento NVMe.

## Benchmarks y rendimiento

Resultados del arnés *fastgate* del autor, decodificación greedy, `--reasoning off` (pensamiento suprimido a nivel de plantilla), sobre este GGUF concreto:

| Benchmark | Ítems | max_tokens | Resultado |
|---|---:|---:|---:|
| MMLU-Pro | 500 | 128 | 327/500 (65,4%) |
| GPQA | 198 | 4096 (2048 en la pasada inicial) | 117/198 (59,1%) |
| IFBench-64 | 64 | 2048 | estricto 15/64 (23,4%), laxo 21/64 (32,8%) |
| HumanEval (EvalPlus) | 164 | 2048 | pass@1 97,0% |
| HumanEval+ | 164 | 2048 | pass@1 93,9% |
| MBPP | 378 | 2048 | pass@1 96,3% |
| MBPP+ | 378 | 2048 | pass@1 80,7% |
| GSM8K | 100 | 4096 (techo 8192) | 97/100 (97,0%) |

Rendimiento de servicio medido por el autor con el motor TRUSS en 1x RTX 3090 + CPU híbrido:

| Métrica | Valor |
|---|---|
| Decode (256k, banco de 9 prompts) | 84,8 tok/s greedy; 54-68 tok/s servidos con muestreo |
| Prefill (256k, prompt de 21,7k tokens) | 2.146 tok/s en bench; 1.964-2.163 tok/s servidos |
| VRAM con offload completo en 2x RTX 3090 | 45,5 GiB a 81.920 tokens de contexto |

No hay datos de benchmarks con modo *thinking* para este artefacto. El autor advierte que la tabla es el suelo en modo *no-think*, no el techo.

## Requisitos de hardware

- VRAM estimada: 45,5 GiB con offload completo en 2x RTX 3090 a 81.920 tokens de contexto (motor `llama-paw`). El modo híbrido de TRUSS usa 1x RTX 3090 (24 GB) más CPU y memoria del sistema.
- GPU recomendadas: 2x RTX 3090 para offload completo; 1x RTX 3090 para el modo híbrido con TRUSS. No hay datos publicados para A100, H100 ni otras GPU de datacenter.
- ¿Cabe en GPU de consumo? Sí, en 2x RTX 3090 con offload completo, o en 1x RTX 3090 con el motor TRUSS en modo híbrido.
- Almacenamiento: los dos shards suman 90,36 GiB y deben residir en NVMe, no en disco mecánico, porque la tabla PLE del shard 2 se lee en la ruta caliente durante el decode.
- Opciones de despliegue: `llama-paw` (https://github.com/irawanw/llama-paw) o `TRUSS` (https://github.com/irawanw/truss). llama.cpp estándar, Ollama, vLLM y TGI no pueden cargar este formato.
- Cabeza MTP: ~1,1 GiB adicionales, no incluidas en el repositorio; deben generarse con las herramientas del repositorio TRUSS.
- Latencia y throughput: ver la tabla de la sección anterior; el autor no publica cifras para `llama-paw` en este artefacto ("not yet verified for this artifact").

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motores | Notas |
|---|---|---|---|---|---|
| PAW-125B-FLASH-NEXT-X3 | 76.330.416.512 reales (nombre comercial 125B; base 27B) | 256k objetivo; 81.920 medidos con offload | Apache 2.0 | GGUF PAW X3; solo `llama-paw` y `TRUSS` | Cuantización trellis a 2.631 bpw del banco de expertos |
| Qwen/Qwen3.8-27B (modelo base) | 27B declarados | no disponible en la información proporcionada | no disponible en la información proporcionada | safetensors estándar | Referencia sin cuantizar; sin datos de benchmarks en esta ficha |
| Cuantizaciones GGUF estándar de Qwen (Q4_K_M, Q8_0, etc.) | según variante | según variante | según variante | GGUF estándar; llama.cpp, Ollama, etc. | Compatibilidad amplia, pero sin la compresión trellis del banco de expertos |

No se dispone de datos de benchmarks del modelo base ni de otras cuantizaciones en la información proporcionada, por lo que no es posible establecer una comparación numérica directa.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estándar: el formato PAW X3 requiere motores específicos del autor (`llama-paw` o `TRUSS`), lo que reduce la portabilidad y aumenta el riesgo de dependencia de un proyecto pequeño.
- Discrepancia de cifras: el nombre comercial indica "125B", el modelo base declara 27B y los safetensors reportan 76.330.416.512 parámetros. Conviene verificar el tamaño real antes de planificar el despliegue.
- Dependencia de la cabeza MTP: el motor TRUSS necesita una cabeza MTP de ~1,1 GiB que no está en el repositorio y debe generarse con herramientas externas.
- Almacenamiento en NVMe obligatorio: la tabla PLE del shard 2 se lee en la ruta caliente del decode; usar disco mecánico degradará gravemente el rendimiento.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Resultados de benchmarks limitados: el arnés *fastgate* usa muestras pequeñas (100 ítems en GSM8K, 64 en IFBench, 198 en GPQA) y modo *no-think*; no debe interpretarse como una evaluación completa.
- IFBench bajo: 23,4% estricto y 32,8% laxo, lo que sugiere dificultades para seguir instrucciones verificables con precisión.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el artefacto ni sobre los motores de inferencia asociados.
- Soporte de tool calling y agentes no documentado: no hay evidencia de que el artefacto conserve estas capacidades del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lackonendes/PAW-125B-FLASH-NEXT-X3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor `llama-paw`: https://github.com/irawanw/llama-paw
- Motor `TRUSS`: https://github.com/irawanw/truss
- Instrucciones de servicio (SERVING.md): https://huggingface.co/lackonendes/PAW-125B-FLASH-NEXT-X3/blob/main/SERVING.md
- Demo escena Eiffel Tower: https://huggingface.co/lackonendes/PAW-125B-FLASH-NEXT-X3/resolve/main/assets/eiffel_tower_flashnext.mp4
- Demo Watermelon Jelly: https://huggingface.co/lackonendes/PAW-125B-FLASH-NEXT-X3/resolve/main/assets/watermelon-jelly.mp4
- Perfil del autor en X: https://x.com/nawariokra
- Ko-fi del autor: https://ko-fi.com/lackonendes
