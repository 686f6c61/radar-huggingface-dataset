# Malte-Code/Swift-1.5-Qwen3.8-Flash-Next-DGX-Spark-vLLM-recipe

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-DGX-Spark-vLLM-recipe es una receta de despliegue (no un modelo con pesos propios) publicada por Malte-Code para servir el modelo Swift 1.5 (derivado de Qwen3.8 Flash-Next) sobre vLLM en una DGX Spark con GB10. El repositorio contiene configuraciones (`recipe.toml`, `config.toml`, `manual-vllm-0.31/`) que fijan todos los flags del motor, los pesos exactos (NVFP4 con KV en FP8) y la imagen de contenedor, permitiendo reproducir el despliegue sin depender de la herramienta privada ai-stack.

El modelo subyacente es un agente de programación con entrada de imagen y vídeo, 262.144 tokens de contexto y Multi-Token Prediction (MTP) como decodificación especulativa. La receta destaca por incluir mediciones reales de 11 días de uso con agentes de código y clientes RAG en una única GB10 de 128 GB, así como por optimizaciones concretas (prefix caching masivo, grafos CUDA completos, kernel Humming MoE) que hacen viable agentes locales con prompts de más de 100.000 tokens.

La relevancia es práctica: documenta rendimiento sostenido, aceptación de MTP y comportamiento térmico/memoria en hardware de consumo profesional (GB10), con la tabla de n-gramas residente en NVMe en lugar de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con MoE y Multi-Token Prediction (MTP) para decodificacion especulativa (detalles exactos de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE confirmada por el uso de kernel Humming MoE y backend CUTLASS MoE, pero sin cifra publicada) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 en pesos, KV en FP8 (pesos base: NVFP4-FP8PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos en formato NVFP4 (los pesos no se alojan en este repositorio; se referencian desde `d0xin/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-FP8PLE`) |

## Arquitectura y entrenamiento

No hay información sobre el entrenamiento del modelo base en la información disponible. La receta describe una arquitectura Qwen 3.8 Flash-Next con Mixture of Experts (se ejecuta con backend CUTLASS MoE y kernel Humming MoE) y Multi-Token Prediction con hasta 3 borradores, lo que permite decodificación especulativa verificada por el propio modelo. En la configuración medida con vLLM 0.31 se usan grafos CUDA completos (full CUDA graphs), un pool de KV de 12 GiB y 200k de contexto, mientras que la ficha del repositorio indica 262.144 tokens de contexto máximo y los grafos CUDA "piecewise" en configuraciones anteriores.

Las innovaciones destacables de la receta son de ingeniería de inferencia: prefix caching con hit rate del 91 % sobre 2.000 millones de tokens de prompt, MTP con 3 borradores (2,84 tokens aceptados por ronda en uso real, con 77,5 % de aceptación en la posición 1 y 46,2 % en la posición 3), y la decisión de mantener la tabla de n-gramas en disco NVMe en lugar de en memoria de GPU. No se documentan datos de entrenamiento, dataset ni etapas de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento de tipo agente, orientado a tareas de programación.
- Entrada multimodal: imagen y vídeo (según la descripción del modelo: "coding agent with image and video input").
- Razonamiento de varios pasos y uso de herramientas (los agentes de código envían tool calls; la receta incluye una tarea de agente con herramientas medida).
- Modo de "thinking effort" configurable (el servidor expone un valor por defecto; los benchmarks usan el valor por defecto o no lo fijan).
- Contexto extremadamente largo: 262.144 tokens, con prompts reales de p50 104k y p90 163k tokens en uso con agentes.
- Decodificación especulativa MTP integrada en el motor (no requiere modelo borrador externo).
- Prefix caching agresivo: en uso real, el 97 % de cada prompt ya estaba en caché.
- No se documentan capacidades multilingües ni de audio en la información disponible.

## Casos de uso

- Agentes de programación locales: con 262k de contexto y prefix caching del 91 %, el modelo puede mantener sesiones largas de agente sobre un repositorio completo; en uso real, las peticiones de agente tenían p50 104k tokens de prompt y p50 300 tokens de salida en 14 s. Adecuado porque el TTFT depende solo de la parte no cacheada (p50 1,1 s con menos de 1k tokens nuevos).
- Asistente de revisión de código con imágenes: al aceptar imagen y vídeo, puede analizar capturas de errores, diagramas de arquitectura o grabaciones de reproducción de bugs junto con el código fuente.
- RAG local con documentos largos: el hit rate de caché del 91 % sobre 2.000 millones de tokens de prompt reduce drásticamente el coste por consulta cuando los documentos base son estables; los clientes RAG forman parte del uso medido durante 11 días.
- Servicio multiusuario pequeño (hasta 8 flujos): el throughput total con 8 peticiones paralelas es de 104 tok/s (config vLLM 0.33) y satura alrededor de 85 tok/s a partir de 4 flujos en la config vLLM 0.31, suficiente para un equipo de desarrollo de uno a cinco usuarios.
- Automatización de tareas de agente con herramientas (CI/CD, refactorizaciones acotadas): la tarea de agente medida (pequeñas tareas de código con herramientas) se resolvió en 147 s con temperatura 1,0; el modelo es viable para tareas de pocos minutos que no requieren latencia interactiva estricta.
- Prototipado y evaluación en hardware único (DGX Spark, GB10 de 128 GB): la receta documenta imagen, flags y pesos exactos, lo que permite reproducir resultados y comparar configuraciones (MTP 2 vs 3, grafos CUDA completos vs piecewise) sin infraestructura de clúster.
- Despliegue sin ai-stack: la carpeta `manual-vllm-0.31/` incluye `BUILD.md` y `launch.sh` con el `docker run` completo para vLLM 0.31, pensado para equipos que quieran usar el modelo sin la herramienta privada del autor.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (DGX Spark GB10, 128 GB, config vLLM 0.33, 2026-12-22):

| Metrica | Valor |
|---|---|
| Tokens/s, 1 peticion | 35,9 |
| Tokens/s, 8 peticiones (total) | 104 |
| Time to first token, prompt en frio (8k tokens) | 2,87 s |
| Tarea de agente, tiempo hasta la solucion | 147 s |
| Fidelidad a los pesos | no medida |

Condiciones: prompt sintetico de 8192 tokens, hasta 400 tokens de respuesta, temperatura por defecto del servidor, thinking effort por defecto.

Uso real de 11 días (vLLM 0.31, configuracion manual; no comparable directamente con la tabla anterior):

| Flujos paralelos | Tokens/s por flujo, mediana (p25-p75) | Tokens/s totales | Tiempo observado |
|---:|---:|---:|---:|
| 1 | 42,8 (33,6-48,0) | 42,8 | 47 h |
| 2 | 30,3 (26,6-33,9) | 60,6 | 34 h |
| 3 | 24,3 (20,9-26,7) | 72,8 | 19 h |
| 4 | 20,9 (17,2-23,1) | 83,4 | 7 h |
| 5 | 17,3 (12,6-19,1) | 86,4 | 2,6 h |

Otros datos de uso real (aproximadamente 17.500 peticiones de agente):
- Prompt p50 104k tokens (p90 163k), con el 97 % ya en prefix cache; salida p50 300 tokens; TTFT p50 1,9 s (p90 4,0 s).
- TTFT segun la parte no cacheada: menos de 1k tokens nuevos, p50 1,1 s; 8-32k nuevos, 6,3 s; mas de 32k nuevos, 44 s. Un prompt de 64k+ con >=98 % de aciertos de cache arranca en 1,5 s.
- MTP (7,5 M rondas de borrador): aceptacion acumulada del 77,5 % (pos. 1), 60,0 % (pos. 2) y 46,2 % (pos. 3); 2,84 tokens por ronda. Aceptacion estable con carga (0,59-0,63 de 1 a 6 flujos).
- Termica y memoria: GPU 60 °C mediana (max 74 °C), reloj SM 2515 MHz mediano, 38,5 W medianos (p99 73 W), sin throttling en 249 h; memoria libre bajo carga, mediana 9,7 GiB (minimo 6,9 GiB).

Resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros): no se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el modelo se sirve en una DGX Spark con 128 GB de memoria unificada (GB10); la configuracion medida usa un pool de KV de 12 GiB. Memoria del sistema requerida: MemTotal de al menos 115 GiB.
- GPU recomendadas: exclusivamente GB10 (DGX Spark, aarch64, un nodo). No hay datos de despliegue en A100, H100 ni otras GPU.
- GPU de consumo: no cabe en una RTX 4090 ni similar; los pesos estan en NVFP4 y el requisito de memoria del sistema es de 115 GiB.
- Disco: 230 GiB requeridos (incluye pesos e imagen de contenedor).
- Despliegue: vLLM 0.33 via ai-stack 0.1.0 o superior, o vLLM 0.31 siguiendo `manual-vllm-0.31/` (`BUILD.md` y `launch.sh` con `docker run` completo). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35,9 tok/s con 1 peticion y 104 tok/s totales con 8 peticiones (vLLM 0.33); TTFT en frio de 2,87 s con 8k tokens. En uso real con vLLM 0.31, 42,8 tok/s por flujo con 1 flujo y saturacion de alrededor de 85 tok/s desde 4 flujos.
- Optimizaciones recomendadas por el autor: MTP 3 no aporto mejoras en un flujo frente a MTP 2 en uso diario; los grafos CUDA completos mas el kernel Humming MoE dieron +18 % a 1 flujo y +7-12 % a 2-4 flujos (comparacion indicativa, no A/B controlado).

## Comparativa con modelos similares

No se dispone de datos comparativos publicados sobre modelos comparables dentro de la información proporcionada. Las únicas referencias en la model card son comparaciones internas entre configuraciones de la misma máquina (config vLLM 0.31 frente a configuraciones anteriores D y A: config D, misma imagen con MTP 3, KV pool de 12 GiB, piecewise CUDA graphs y backend CUTLASS MoE por defecto, con 36,2 tok/s por flujo a 1 flujo y 54 h observadas; config A, imagen vLLM 0.30, MTP 2, 200k de contexto, con 37,6 tok/s por flujo a 1 flujo y 19 h observadas).

| Aspecto | No disponible |
|---|---|
| Modelos comparables |
| Parametros y contexto de alternativas |
| Licencias de alternativas |
| Disponibilidad de alternativas |

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo receta, `config.toml` y la carpeta `manual-vllm-0.31/`. El modelo real se obtiene de `d0xin/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-FP8PLE`.
- ai-stack es una herramienta privada no publicada; sin ella, la ejecución manual con vLLM 0.31 es la única ruta alternativa documentada.
- Las cifras de la tabla principal (vLLM 0.33) y las de los 11 días de uso real (vLLM 0.31) no son comparables entre sí; la model card lo advierte explícitamente.
- La "fidelidad a los pesos" no se ha medido: la cuantización NVFP4 con KV en FP8 puede degradar la calidad respecto a los pesos originales, sin datos que lo cuantifiquen.
- Plataforma única: solo GB10 (DGX Spark, aarch64); el repositorio no documenta otras GPU ni arquitecturas x86.
- Capacidades multilingües, sesgos y tasas de alucinación: no disponibles en la información proporcionada.
- Riesgo de alucinación no medido; en tareas de agente con herramientas debe validarse la salida antes de aplicarla en producción.
- El TTFT se degrada notablemente con prompts largos sin cache hit (44 s para más de 32k tokens nuevos), por lo que la experiencia depende de mantener el prefix cache.
- El throughput total satura alrededor de 85 tok/s desde 4 flujos; una mayor concurrencia no aumenta la capacidad total.
- Licencia Apache-2.0 tanto en la receta como en el modelo referenciado, sin restricciones comerciales documentadas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Malte-Code/Swift-1.5-Qwen3.8-Flash-Next-DGX-Spark-vLLM-recipe
- Modelo base: https://huggingface.co/d0xin/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-FP8PLE
- Carpeta de despliegue manual (vLLM 0.31): https://huggingface.co/Malte-Code/Swift-1.5-Qwen3.8-Flash-Next-DGX-Spark-vLLM-recipe/tree/main/manual-vllm-0.31
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
