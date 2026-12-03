# keptn/ling-3.0-flash-sante-exl3

## Resumen

Ling-3.0-flash-Sante EXL3 es una cuantizacion de precision mixta del modelo base inclusionAI/Ling-3.0-flash-Sante, publicada por el usuario keptn. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos a formato EXL3-V3 (trellis con codebook `mad`) disenada especificamente para el motor de inferencia radiance sobre GPUs AMD RDNA4. El objetivo es hacer viable el despliegue de un modelo MoE de gran tamano en configuraciones de 2 a 4 tarjetas de 32 GB (Radeon AI PRO R9700), manteniendo una calidad cercana al modelo original en BF16.

El modelo base es un transformer MoE con 40 capas enrutadas y 512 expertos por capa, combinando atencion lineal KDA (35 capas) con atencion MLA comprimida (7 capas) y una capa MTP nativa para decodificacion especulativa. La cuantizacion preserva el trunk de atencion, las capas densas, el `lm_head` y el drafter MTP en K6.0/K4.0, mientras que las capas MoE usan entre 3.00 y 4.50 bits por peso segun la variante. Se distribuye en cuatro ficheros que van de 47.7 a 68.8 GiB, permitiendo elegir entre compacto, equilibrio diario, eficiencia maxima y calidad maxima.

La relevancia actual radica en que ofrece una via practica para ejecutar un MoE de contexto largo (262.144 tokens) en hardware AMD consumer/prosumer con ROCm, algo poco habitual en el ecosistema, donde la mayoria de cuantizaciones de alto rendimiento se centran en NVIDIA. La licencia MIT y el soporte de tool calling y modo thinking lo hacen candidato para despliegues de agentes en produccion sobre infraestructura AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 35 capas de atencion lineal KDA + 7 capas MLA comprimida, 40 capas MoE enrutadas (512 expertos/capa) + capa MTP nativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 512 expertos por capa enrutada) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 trellis, codebook `mad`, mixed-K por capa y proyeccion; variantes a 3.00, 3.50, 3.85 y 4.50 bpw promedio en expertos; trunk/attention/dense/lm_head en K6.0; MTP en K4.0; shared experts, routers, proyecciones KDA/MLA, norms y embeddings en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propietario del motor radiance), cuatro ficheros de 47.70 a 68.80 GiB |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-flash-Sante emplea una arquitectura MoE con 40 capas enrutadas (capas 2 a 41) y 512 expertos por capa, complementada por una atencion hibrida que combina 35 capas de atencion lineal KDA (Kimi Delta Attention) con 7 capas de atencion MLA (Multi-head Latent Attention) con KV comprimida. Esta mezcla reduce drasticamente el coste de memoria del KV cache: segun la model card, 128k tokens en BF16 ocupan solo ~1.20 GiB por tarjeta en TP2. Incluye ademas una capa MTP (Multi-Token Prediction) nativa (`blk.42` + `eh_proj`) que actua como drafter especulativo de una capa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card proporcionada se centra exclusivamente en el proceso de cuantizacion. La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion: los pesos de las capas MoE se optimizan mediante un knapsack DP de sensibilidad KL empírica sobre 80 bloques, asignando precision variable por capa y proyeccion (`gate_up` vs `down`). El resultado es que la variante `m385` supera en calidad a una cuantizacion uniforme K4.0 ocupando 1.5 GiB menos, y la `m450` reduce el KL un 52,3% respecto a `w4a8` con un top-1 del 96,2%.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Modo thinking (etiquetas think) activable y desactivable, segun las pruebas de validacion citadas en la model card.
- Tool calling y function calling multi-turno, verificado en el gate de pruebas en vivo.
- Soporte de rol de sistema (system role) en conversaciones.
- Decodificacion especulativa nativa mediante drafter MTP de una capa (`num-speculative-tokens: 3`, `draft-window: adaptive`), con ~1,95x de aceleracion en decode y 58-63% de tasa de aceptacion.
- Razonamiento de multiples pasos orientado a agentes (multi-step reasoning), implícito en el soporte de tool calls y contexto largo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes autonomos con tool calling: el modelo soporta function calling multi-turno y rol de sistema, lo que permite construir agentes que encadenan llamadas a APIs externas manteniendo el estado de la conversacion en ventanas de 128k-262k tokens sin desbordar la VRAM.
- Analisis de documentos extensos: con 262.144 tokens de contexto y un KV cache de ~1.20 GiB por tarjeta a 128k en TP2, es adecuado para resumir o consultar contratos, informes o bases de codigo completas en una sola pasada.
- Asistencia de codigo en produccion: el soporte de tool calling y el modo thinking permiten integrarlo en pipelines de CI/CD o asistentes de IDE que necesitan razonar sobre repositorios grandes y ejecutar acciones estructuradas.
- Despliegue en infraestructura AMD on-premise: al ejecutarse 100% en VRAM sobre 2x Radeon AI PRO R9700 con ROCm, encaja en organizaciones que ya tienen hardware AMD y quieren evitar el coste de migrar a NVIDIA.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y rol de sistema para mantener la persona y las politicas de la empresa, con throughput de ~221,8 tok/s en TP2 (`m350`) que soporta concurrencia moderada.
- Procesamiento por lotes de alto rendimiento: la variante `m450` en TP4 alcanza 993,0 tok/s con concurrencia 32, adecuada para clasificacion, extraccion o generacion masiva de contenido donde prima el throughput.
- Investigacion en cuantizacion: los cuatro niveles de bpw con metricas KL publicadas sobre wikitext-2 y eval160 sirven como referencia para estudiar el trade-off calidad/memoria en MoE con precision mixta.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos publicados son metricas de fidelidad de cuantizacion (KL divergence, top-1 agreement, PPL ratio) y de rendimiento del motor de inferencia.

Fidelidad de cuantizacion sobre `eval160` (160 documentos, 74.476 posiciones, referencia BF16, PPL ref 5.7294):

| Fichero | bpw expertos | GiB | KL mean | Top-1 | PPL ratio |
|---|---:|---:|---:|---:|---:|
| m300 | 3.00 | 47.70 | 0.04130 | 92.98% | 1.0153 |
| m350 | 3.50 | 54.73 | 0.02684 | 94.43% | 1.0050 |
| m385 | 3.85 | 59.66 | 0.02060 | no disponible en el extracto | no disponible |
| m450 | 4.50 | 68.80 | 0.01538 | no disponible en el extracto | no disponible |

Rendimiento del motor (BetterBench 0.6.1):

| Configuracion | Mediana tok/s | Pico tok/s |
|---|---:|---:|
| TP2 `m350` | 221.8 | no disponible |
| TP4 `m450` | 276.9 | 993.0 (c=32) |

## Requisitos de hardware

- VRAM estimada: 47,70 GiB (`m300`), 54,73 GiB (`m350`), 59,66 GiB (`m385`) y 68,80 GiB (`m450`) en disco; el KV cache a 128k BF16 ocupa ~1.0-2.0 GiB por tarjeta gracias a las 35 capas KDA lineales.
- GPUs recomendadas: AMD Radeon AI PRO R9700 (32 GB, RDNA4, gfx1201). Probado en configuraciones de 2x y 4x R9700.
- Consumer GPU: si, en GPUs AMD RDNA4 de 32 GB. `m300` y `m350` caben 100% en VRAM en 2x 32 GB con contexto de 128k-262k y MTP-3. `m385` requiere `host-pool-mib: 4096` en 2x 32 GB o VRAM pura en 4x 32 GB / 2x 48 GB. `m450` requiere 4x 32 GB o `expert_tiered` con `host-pool-mib: 16384`.
- Opciones de despliegue: exclusivamente el motor radiance v2.4.1 (stock) con el plugin out-of-tree `exl3-2.4.1-r3.1` (paquetes `exl3i` y `bailing_exl3`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 221,8 tok/s mediana en TP2 (`m350`), 276,9 tok/s mediana y 993,0 tok/s con concurrencia 32 en TP4 (`m450`). Aceleracion de decode de ~1,95x gracias al drafter MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ling-3.0-flash-Sante EXL3 (este) | MoE, 512 expertos/capa, total no disponible | 262.144 | `.rad` (EXL3-V3) | MIT | AMD RDNA4 (ROCm) |
| Ling-3.0-flash-Sante (base) | MoE, 512 expertos/capa, total no disponible | 262.144 | safetensors (BF16) | no disponible | GPU de datacenter con VRAM suficiente |
| Cuantizacion uniforme K4.0 (EXL3 baseline) | mismo modelo base | 262.144 | `.rad` | MIT | AMD RDNA4 |
| Formato `w4a8` (referencia de la model card) | mismo modelo base | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye modelos alternativos de otros autores. Frente a la cuantizacion uniforme K4.0, la variante `m385` ofrece mejor KL (0.01929 vs 0.01716 en wikitext-2, aunque con mejor top-1 y PPL) en 1,5 GiB menos. Frente a `w4a8`, `m450` reduce el KL un 52,3% y alcanza 96,2% de top-1.

## Limitaciones y advertencias

- Dependencia exclusiva del motor radiance v2.4.1 y del plugin `exl3-2.4.1-r3.1`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni otras herramientas estandar, lo que limita su portabilidad.
- Requiere hardware AMD RDNA4 (gfx1201) con ROCm; no se ha validado en NVIDIA ni en generaciones AMD anteriores.
- El formato `.rad` es propietario y no es convertible directamente a safetensors o GGUF con las herramientas habituales.
- Los benchmarks publicados son metricas de fidelidad de cuantizacion (KL, top-1, PPL ratio) y de throughput; no hay resultados en tareas estandar (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en tareas no esta documentado.
- La model card no especifica los idiomas soportados ni la composicion del dataset de entrenamiento del modelo base, lo que impide evaluar sesgos o cobertura linguistica.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- La variante `m300` presenta mayor degradacion (KL mean 0.04130 en eval160, top-1 92.98%) y puede no ser adecuada para tareas que requieran alta fidelidad.
- El uso comercial esta permitido por la licencia MIT, pero la responsabilidad sobre el modelo base y su licencia original (no verificada en esta informacion) recae en el usuario.
- El despliegue en 2x 32 GB con `m385` y `m450` requiere offload a host pool, lo que reduce el throughput respecto a la VRAM pura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/ling-3.0-flash-sante-exl3
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin EXL3 out-of-tree: https://codeberg.org/keptn42/radiance-exl3-oot/releases/tag/exl3-2.4.1-r3.1
