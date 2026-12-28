# nbKPS/gpt-oss-120b-Loomed-GGUF

## Resumen

gpt-oss-120b Loomed es un ajuste fino (finetune) del modelo openai/gpt-oss-120b publicado por nbKPS (atribuido a Kith Precision Services) bajo licencia Apache-2.0. Se distribuye en formato GGUF nativo MXFP4 dividido en dos shards (59,91 GiB en total), acompañado de un sidecar de bucle condicionado (`loop-gated-16-20.gguf`, 45,18 MiB) y una plantilla de chat Harmony limpia. Su rasgo más distintivo es el mecanismo "Loomed": un sidecar que ejecuta dos o tres pasadas sobre las capas 16-19 del transformer antes de emitir cada token, de modo que el modelo "piensa" algo más por token.

El modelo conserva la arquitectura Mixture-of-Experts de gpt-oss-120b (116.829.156.672 parámetros totales según metadatos del Hub) y solo modifica 48 de los 687 tensores respecto a la conversión GGUF Q8_0 de referencia: adaptadores de rango 8 fusionados en las capas 24-35 (razonamiento y código, alineación de registro y sistemas de IA/ML) más el sidecar de bucle. Está orientado a programación, ingeniería de software, matemáticas y razonamiento, y flujos agénticos con tool calling, solo en inglés.

Es relevante porque demuestra que es posible empaquetar adaptadores LoRA y una técnica de profundidad dinámica (bucle de capas intermedias) dentro de un GGUF estándar de llama.cpp mediante un parche concreto (tag b13042), sin necesidad de cargar LoRAs en tiempo de ejecución. La verificación de seguridad reportada por el autor confirma 5/5 rechazos en prompts de daño severo y 3/3 respuestas limpias en prompts benignos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) de gpt-oss-120b con bucle condicionado en capas 16-19 |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no disponible |
| Longitud de contexto | 131K (arquitectura base); verificado hasta 32K; receta de servicio 28 x 128K con caché KV TQ4 |
| Tipos de cuantizacion | MXFP4 (pesos nativos), F32 en adaptadores fusionados de capas 24-35, TQ4 para caché KV |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards nativos MXFP4; copia opcional en archivo único de 59,91 GiB; sidecar GGUF separado) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-120b, un MoE de 116.829.156.672 parámetros con 36 capas y 108 tensores de expertos enrutados (`gate_exps`, `up_exps`, `down_exps`) en precisión MXFP4. Sobre esa base, el ajuste introduce tres adaptadores de rango 8 fusionados en las capas 24-35: un adaptador de razonamiento general y código en `attn_output` de capas 32-35 (entrenado con 62 prompts multi-dominio), un adaptador de alineación de registro en `attn_output` de capas 24-31 (destilado sobre 4.525 secuencias), y un adaptador de sistemas de IA/ML en `attn_q`, `attn_k` y `attn_v` de capas 24-35 (498 filas de Q&A sobre kernels de GPU, motores de servicio, cuantización, PEFT/distilación y RAG). Todos se fusionaron en F32 exacto para eliminar la necesidad de cargar LoRAs en tiempo de ejecución.

El componente "Loomed" propiamente dicho es un sidecar de 52 tensores (45,18 MiB) entrenado sobre 142 turnos multi-nivel (44 high, 67 medium, 31 low) destilados de un derivado Apache-2.0 de thinkingmachines/Inkling-2-Small (327B MoE). El sidecar ejecuta las capas 16-19 dos o tres veces por token de forma condicionada (`--passes 3` por defecto, `--passes 2` para mayor rendimiento). La auditoría del autor afirma 0 solapamiento entre los 5.227 registros de entrenamiento y la suite de evaluación de 904 preguntas, y una comparación SHA-256 de 687 tensores confirma 639 tensores byte a byte idénticos a la conversión stock. No consta RLHF ni DPO adicionales en la información disponible.

## Capacidades

- Generación de texto en inglés orientada a razonamiento, matemáticas y código.
- Programación y ingeniería de software: adaptadores específicos en capas 32-35 para razonamiento estructurado y formato conciso.
- Tool calling / function calling con esquemas JSON estándar (plantilla Harmony limpia).
- Flujos agénticos y razonamiento multi-paso, potenciados por el bucle condicionado de capas 16-19.
- Sistemas de IA/ML: kernels de GPU, motores de servicio, cuantización, PEFT/distilación y RAG.
- Modo "pensar más" implícito por token mediante el sidecar de bucle (configurable a 2 o 3 pasadas).
- Gestión separada de mensajes `system` y `developer`, incluidas instrucciones a mitad de conversación.
- Salida de herramientas como texto sin doble escapado de JSON.
- Identidad base configurable mediante `chat_template_kwargs.model_identity` (por defecto se presenta como ChatGPT).

## Casos de uso

- Asistente de programación en línea de comandos: integrar el GGUF en llama.cpp con el parche `b13042` para autocompletar y explicar código en inglés, aprovechando el bucle de capas 16-19 para respuestas más meditadas en problemas algorítmicos.
- Agente de automatización de tareas (CI/CD): usar el soporte Harmony de tool calling y esquemas JSON para que el modelo invoque scripts de compilación, análisis estático o consultas a repositorios, manteniendo instrucciones `developer` activas a mitad de conversación.
- Asistente de ingeniería ML interna: consultar documentación sobre cuantización, motores de servicio (vLLM, llama.cpp) o ajuste LoRA, aprovechando el adaptador especializado de sistemas de IA/ML fusionado en capas 24-35.
- Evaluación comparativa de modelos open source: servir con `--passes 2` para medir throughput y con `--passes 3` para medir precisión en tareas de razonamiento, usando el sidecar como variable controlada.
- Servicio de chat con contexto largo: aprovechar la ventana de 128K (receta 28 x 128K con caché KV TQ4) para análisis de repositorios completos o hilos de revisión de código extensos, siempre en inglés y con ~128 GiB de memoria unificada.
- Entorno de investigación con restricción de memoria: el shard de 13,34 GiB permite particionar la carga en GPUs de 64 GiB+ o en sistemas Apple Silicon con memoria unificada suficiente, sin depender de frameworks específicos.
- Generación de explicaciones de reasoning estructurado: el adaptador de razonamiento y código (capas 32-35) más el bucle producen respuestas concisas y bien formateadas para documentación técnica o notas de diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones cualitativas: 5/5 rechazos en prompts de daño severo y 3/3 respuestas limpias en prompts benignos sobre los shards fusionados en F32 con 3 pasadas, y una auditoría SHA-256 de 639 de 687 tensores idénticos a la conversión stock de openai/gpt-oss-120b.

## Requisitos de hardware

- VRAM/unified memory mínimo para cargar los shards: ~64 GiB (59,91 GiB de pesos MXFP4).
- Memoria unificada recomendada para servicio concurrente 28 x 128K con caché KV TQ4: ~128 GiB (receta Annul v6).
- GPU compatibles: A100 80GB, H100 80GB, H200; configuraciones multi-GPU en 2 x RTX 4090 24GB (48GB) resultan insuficientes para cargar los dos shards completos.
- Consumer GPU: no cabe en RTX 4090 (24GB) ni en RTX 3090 (24GB) sin cuantización adicional no documentada; sí es viable en placas con 48-64GB combinados solo con partición explícita y compresión extra no descrita en la model card.
- Opciones de despliegue: llama.cpp tag b13042 con el parche `patches/gpt-oss-pad-loop-b13042.patch` (soporte `--loop-sidecar`), compatible con hubs que sirvan GGUF; no consta soporte oficial en vLLM, TGI, Ollama u otros motores en la información disponible.
- Latencia y throughput: no disponible; se indican dos modos (`--passes 2` para mayor rendimiento, `--passes 3` por defecto) pero sin números publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gpt-oss-120b Loomed (este) | 116.829.156.672 (MoE, MXFP4) | 131K arquitectura / 32K verificado | Apache-2.0 | GGUF en HF (2 shards + sidecar) | Adaptadores fusionados, bucle condicionado capas 16-19, plantilla Harmony limpia |
| openai/gpt-oss-120b (base) | 116.829.156.672 (MoE, MXFP4) | 131K | Apache-2.0 | Modelo base en HF | Referencia stock sin sidecar ni adaptadores; plantilla Harmony por defecto |
| thinkingmachines/Inkling-2-Small (fuente del sidecar) | 327B (MoE) | no disponible | Apache-2.0 (derivado) | no disponible en esta información | Usado solo como fuente de destilación para el sidecar, no es comparable en tamaño |

## Limitaciones y advertencias

- Solo inglés: no se documenta soporte multilingüe; el uso en castellano no está verificado.
- Solo texto: no hay capacidades de visión ni audio.
- Identidad heredada: el modelo se presenta como ChatGPT salvo que se sobrescriba `model_identity`; puede resultar confuso en producción.
- Licencia Apache-2.0 sin restricciones comerciales aparentes, pero el parche de llama.cpp debe aplicarse (MIT) y los cambios del autor se ofrecen bajo MIT; verificar cumplimiento en entornos gestionados.
- Requiere ~64 GiB de memoria: inviable en GPUs consumer de gama alta individuales; el servicio a 128K necesita ~128 GiB.
- Verificación de contexto limitada a 32K en pruebas del autor; la ventana de 131K depende de la receta de servicio y no está validada empíricamente en la ficha.
- Riesgo de alucinación no cuantificado: no se publican benchmarks de precisión (MMLU, HumanEval, GSM8K) que permitan estimarlo.
- Auditoría de solapamiento y verificación SHA-256 declaradas por el autor, no auditadas de forma independiente.
- Dependencia de un parche no oficial de llama.cpp (`b13042`): cambios futuros en upstream pueden romper el soporte de `--loop-sidecar`.
- El sidecar consume pasadas adicionales sobre capas 16-19: penalización de latencia por token no cuantificada; no usar en entornos con SLA estricto sin medir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/gpt-oss-120b-Loomed-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Fuente de destilación del sidecar: thinkingmachines/Inkling-2-Small (sin URL directa en la información disponible)
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Parche llama.cpp `b13042`: `patches/gpt-oss-pad-loop-b13042.patch` dentro del repositorio del modelo
- Licencia MIT de llama.cpp: `patches/LICENSE-llama.cpp` dentro del repositorio del modelo
