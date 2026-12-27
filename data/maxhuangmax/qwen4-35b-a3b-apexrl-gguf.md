# maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF

## Resumen

Qwen4-35B-A3B-ApexRL-GGUF es la version cuantizada en formato GGUF del checkpoint maxhuangmax/Qwen4-35B-A3B-ApexRL, un modelo multimodal de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.800 millones activos por token, derivado del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario maxhuangmax en Hugging Face bajo licencia Apache-2.0 e incluye tanto pesos cuantizados para llama.cpp, Ollama y LM Studio como el proyector visual (mmproj) en BF16 para habilitar la comprension de imagenes.

El modelo esta ajustado con tecnicas de reinforcement learning (etiquetado como RLVR, reinforcement learning with verifiable rewards) y anade un control nativo de razonamiento en cuatro niveles: instant, fast, default y deep, implementado mediante etiquetas think y parametros del chat template. La model card declara una ventana de contexto de 1 millon de tokens, soporte de tool calling, generacion de codigo, matematicas y vision.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de razonamiento de 35B en hardware de consumo (Apple Silicon de 32-64 GB de memoria unificada, GPU de 24 GB o configuraciones hibridas CPU/GPU), algo que el checkpoint BF16 original no permite de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) multimodal, arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.800 millones (3.8B) |
| Longitud de contexto | 1 millon de tokens (1m-context, declarado en tags) |
| Tipos de cuantizacion | GGUF: Q4_K_M (~34 GB), Q8_0 (~60 GB, sharded en 8 partes de 8.5 GB); proyector visual mmproj en BF16 (861 MB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), sharded para Q8_0 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer dispersa de tipo mixture-of-experts: 35B parametros totales de los que solo 3.8B se activan por token, lo cual reduce el coste computacional por inferencia en mas de un orden de magnitud respecto a un denso del mismo tamano. Incluye un modulo de proyeccion visual (mmproj, 861 MB en BF16) que se acopla al LLM para tareas image-text-to-text. llama.cpp lo soporta de forma nativa mediante la arquitectura `qwen4exp`.

El entrenamiento posterior al base Qwen4-35B-A3B incluye una fase de refuerzo (RLVR, reinforcement learning with verifiable rewards) segun las etiquetas de la model card, orientada a mejorar tool calling, HumanEval y MATH-500. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso concreto de RLHF o DPO. La model card menciona un control nativo de razonamiento en cuatro niveles (off, low, high, xhigh) gestionado mediante `--reasoning-budget` y un mensaje de sistema con el nivel de esfuerzo, y declara una mejora de inferencia del 37.5% en velocidad frente al base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento controlable en cuatro niveles (off, low, high, xhigh) mediante etiquetas think y parametros del chat template.
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj en BF16.
- Generacion y depuracion de codigo; la model card declara 100% en HumanEval en el checkpoint padre.
- Matematicas y ciencia: la model card declara 100% en MATH-500 en el checkpoint padre.
- Tool calling y function calling, con 96% declarado en la metrica ToolCall del checkpoint padre.
- Ejecucion de agentes y razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de contexto largo de hasta 1 millon de tokens (segun tags; la configuracion de ejemplo de llama-server usa `-c 65536`).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto muy largo (hasta 1M tokens segun la ficha) para mantener el historial de clientes y documentos de referencia, con el nivel de razonamiento en modo fast o default para reducir latencia.
- Generacion de codigo en produccion: integracion via `llama-server` en un pipeline con tool calling para autocompletar, generar tests o corregir errores, usando temperaturas bajas (0.2-0.6) recomendadas por el autor para ejecucion sin rodeos.
- Analisis de documentos e imagenes: la combinacion del LLM con el proyector mmproj BF16 permite transcribir y razonar sobre capturas, diagramas o PDF paginados convertidos a imagen, sin depender de un OCR externo.
- Agentes locales con ejecucion de herramientas: el modelo puede orquestar llamadas a funciones (96% declarado en ToolCall) en flujos de automatizacion del hogar o de escritorio en Apple Silicon con 48-64 GB de memoria unificada.
- Asistente de investigacion y matematicas: activando los niveles high/xhigh de razonamiento y temperatura 0.6, para resolver problemas de MATH-500 y ciencia en un portatil con GPU de 24 GB mediante Q4_K_M.
- Despliegue privado on-premise: al tener licencia Apache-2.0 y cuantizacion Q4_K_M de 34 GB, se puede servir en una estacion con 2x24 GB o en un Mac con 48 GB sin enviar datos a la nube.
- Resumen y Q&A sobre repositorios o bases de codigo extensas: aprovechando la ventana de contexto declarada de 1M tokens para ingerir documentos largos y responder preguntas con citas.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint padre BF16 (maxhuangmax/Qwen4-35B-A3B-ApexRL), no a las cuantizaciones GGUF:

| Metrica | Base | ApexRL (padre BF16) |
|---|---|---|
| Precision global | 80.1% | 88.0% (+7.9%) |
| ToolCall | no disponible | 96.0% (+36%) |
| HumanEval | no disponible | 100% |
| MATH-500 | no disponible | 100% |
| Velocidad de inferencia | linea base | +37.5% |

No se han publicado resultados especificos de los ficheros Q4_K_M ni Q8_0 en la informacion disponible; la model card solo advierte que Q8_0 es "near-lossless" y Q4_K_M ofrece el mejor equilibrio velocidad-calidad.

## Requisitos de hardware

- VRAM/memoria estimada: Q4_K_M ~34 GB; Q8_0 ~60 GB; proyector mmproj BF16 861 MB adicionales.
- GPU recomendadas: 2x24 GB (por ejemplo 2xRTX 4090/3090) para Q4_K_M; 96 GB de GPU o estacion de trabajo de alta RAM para Q8_0.
- Apple Silicon: 48 GB+ de memoria unificada para Q4_K_M; 96 GB+ para Q8_0.
- Configuraciones hibridas CPU+GPU validas (la model card las menciona explicitamente).
- Consumer GPU: si cabe en GPU de 24 GB solo en configuracion hibrida (parte en VRAM, parte en RAM) o en Apple Silicon de 32-64 GB con Q4_K_M; no cabe completo en una unica GPU de 24 GB.
- Despliegue: `llama.cpp` (build reciente con soporte `qwen4exp`), `llama-server` como servidor compatible con OpenAI, `llama-mtmd-cli`, Ollama y LM Studio (segun tags); vLLM solo para la variante FP8 del checkpoint padre.
- Configuracion recomendada de servidor: `-c 65536 -ngl 99 --jinja --flash-attn on` segun la model card.
- Latencia y throughput: no disponibles de forma numerica; solo se declara un +37.5% de velocidad en el checkpoint padre frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL-GGUF (este) | 35B MoE | 3.8B | 1M (tag) | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B-ApexRL (padre BF16) | 35B MoE | 3.8B | 1M (tag) | Apache-2.0 | BF16 en HF |
| Qwen4-35B-A3B-ApexRL-FP8 | 35B MoE | 3.8B | 1M (tag) | Apache-2.0 | FP8 en HF, orientado a vLLM mono-GPU |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE | 3.8B | no disponible | Apache-2.0 | no disponible |

No se han incluido en la informacion disponible otros modelos comparables de terceros (por ejemplo Mixtral, DeepSeek o Llama de tamano similar); los datos de la comparativa frente a modelos frontier solo aparecen como imagenes en la model card, sin cifras textuales.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion propio de modelos de razonamiento y de cuantizaciones agresivas; Q4_K_M puede degradar precision respecto al BF16 original.
- El proyector visual (mmproj) es BF16 (861 MB) y no se cuantiza en esta publicacion, lo que incrementa la huella de memoria.
- Los benchmarks publicados corresponden al checkpoint padre y no a los ficheros GGUF concretos; deben tomarse como orientativos.
- El contexto de 1M tokens es un tag de la model card; la configuracion recomendada de `llama-server` usa 65536 tokens y no se detalla soporte real de atencion a 1M en GGUF.
- El repositorio es de un autor individual (maxhuangmax) sin validacion externa declarada; el modelo base Qwen4-35B-A3B no tiene URL verificada en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial sin restricciones de atribucion mas alla de las estandar, pero conviene revisar los terminos del modelo base original.
- Necesita una build reciente de llama.cpp con soporte `qwen4exp`; versiones antiguas no cargaran los pesos.
- Para Q8_0 con archivos sharded, es obligatorio pasar el primer shard (`-00001-of-00008.gguf`); no se deben cargar los shards individualmente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF
- Checkpoint padre BF16: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL
- Variante FP8: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referencia citada en la licencia; no verificada en la informacion disponible)
