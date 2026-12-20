# dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_4M

## Resumen

Muse-Glimmer-1.5-30B-UNCENSORED-JANG_4M es una cuantizacion de 4 bits del modelo multimodal Muse-Glimmer-1.5-30B-UNCENSORED en formato BF16, publicada por dealignai. El modelo base, de aproximadamente 29,78 mil millones de parametros, es un modelo vision-language (image-text-to-text) con capacidades de razonamiento configurable, tool calling y soporte multilingue en nueve idiomas. Esta version concreta aplica la familia de cuantizacion JANG con perfil JANG_4M, basada en GPTQ con calibracion de Hessian completa, y esta pensada para ejecutarse en Apple Silicon mediante MLX.

La relevancia de esta ficha radica en que comprime un modelo de casi 30B a 20,80 GB (5,59 bits por peso) manteniendo una fidelidad alta frente al BF16 de referencia: KL medio de 0,0122, acuerdo Top-1 del 96,52% y delta NLL de +0,0118 sobre un conjunto de evaluacion disjunto de 22.438 tokens. Ademas, incluye un drafter especulativo DFlash-2 pre-cuantizado en `dflash2/` (1,71 GB) para acelerar la decodificacion, lo que la convierte en una opcion practica para equipos que quieran ejecutar un modelo multimodal grande en local sin depender de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language); detalles internos no disponibles |
| Parametros totales | 29,78B (fuente BF16) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | JANG_4M: 4-bit affine g64 con GPTQ full-Hessian en proyecciones MLP; 8-bit affine g64 en atencion, embeddings y lm_head; 6-bit affine g64 en torre de vision; pesos de norma en BF16 |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 |
| Formato de pesos | safetensors (5 shards alineados a 4 KiB) + drafter `dflash2/` en MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo vision-language con pipeline `image-text-to-text`. La model card no detalla el numero de capas ni la composicion del dataset de entrenamiento, pero si indica que el modelo incorpora razonamiento con niveles de esfuerzo (`off`, `low`, `medium`, `high`, `xhigh`), soporte de tool calling y un modo agente denominado `atem`. Tambien se menciona un mecanismo de decodificacion especulativa DFlash-2 con taps en las capas `[1, 13, 25, 37, 49]`, lo que sugiere una arquitectura con al menos 50 capas.

La cuantizacion JANG_4M se calibro con Hessians `X^T X` acumulados en FP64 directamente sobre el BF16 de referencia. El layout resultante aplica 4 bits con grupo de 64 a las 52×3 proyecciones MLP, 8 bits a atencion, embeddings y `lm_head`, y 6 bits a 303 lineales de la torre de vision y adaptadores (con GPTQ full-Hessian en `vision_projection`). Los pesos de RMSNorm se conservan sin desplazar en BF16 y el runtime aplica el `+1` en la carga. El drafter DFlash-2 incluido usa proyecciones lineales `q4/g64`, con codebooks Markov de predecesor y sucesor en BF16 para kernels Metal fusionados.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`off`, `low`, `medium`, `high`, `xhigh`).
- Comprension de imagenes y texto (vision-language, pipeline image-text-to-text).
- Generacion de codigo y tareas de terminal, con fidelidad de cuantizacion medida especificamente en dominios `coding` y `terminal`.
- Tool calling y function calling, con dominio `agentic_atem` evaluado en la fidelidad de cuantizacion.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues en nueve idiomas (en, es, fr, de, ru, zh, ja, ko, th).
- Decodificacion especulativa mediante el drafter DFlash-2 incluido.
- Modo sin censura (UNCENSORED) segun la denominacion del autor.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo puede procesar imagenes y texto en equipos con memoria unificada suficiente, gracias a los 20,80 GB del paquete cuantizado y al soporte nativo de MLX.
- Generacion de codigo en entornos de desarrollo: el dominio `coding` muestra un KL medio de 0,0128 y un acuerdo Top-1 del 95,80% frente al BF16, lo que lo hace adecuado para autocompletado y generacion de funciones con tool calling integrado.
- Automatizacion de terminal y agentes de sistema: el dominio `terminal` obtiene KL 0,0136 y Top-1 96,59%, y el dominio `agentic_atem` alcanza KL 0,0022 y Top-1 98,94%, lo que respalda su uso en pipelines de agentes que ejecutan comandos.
- Razonamiento de largo contexto: el dominio `longctx_gt2048` presenta KL 0,0085 y delta NLL negativo (-0,0123), indicando que la cuantizacion no degrada el rendimiento en contextos largos.
- Atencion al cliente multilingue: con soporte para nueve idiomas y un KL medio de 0,0380 en el dominio multilingue (Top-1 92,69%), es viable para conversaciones multi-turno en varios idiomas.
- Diseno de interfaces y generacion de UI: el dominio `design_ui` obtiene KL 0,0211 y Top-1 94,36%, adecuado para prototipado asistido de interfaces.
- Despliegue en produccion con latencia reducida: el drafter DFlash-2 incluido permite decodificacion especulativa, con una similitud coseno minima de 0,9928 en los taps evaluados frente al BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona metricas de fidelidad de cuantizacion frente al BF16 de referencia:

| Metrica | Valor |
|---|---|
| KL medio (global) | 0,0122 |
| KL mediana | 0,0005 |
| KL p95 | 0,0558 |
| Acuerdo Top-1 | 96,52% |
| Delta NLL medio | +0,0118 |
| Similitud coseno minima en taps DFlash-2 | 0,9928 |
| Bits por peso | 5,59 |
| Tamano del paquete | 20,80 GB (modelo) + 1,71 GB (drafter) |

Fidelidad por dominio (JANG_4M):

| Dominio | Tokens | KL medio | Top-1 | Delta NLL |
|---|---:|---:|---:|---:|
| `agentic_atem` | 1223 | 0,0022 | 98,94% | +0,0018 |
| `coding` | 7452 | 0,0128 | 95,80% | +0,0126 |
| `design_ui` | 1792 | 0,0211 | 94,36% | +0,0208 |
| `longctx_gt2048` | 474 | 0,0085 | 95,78% | -0,0123 |
| `multilingual` | 1792 | 0,0380 | 92,69% | +0,0349 |
| `reasoning` | 8061 | 0,0054 | 98,19% | +0,0066 |
| `terminal` | 1644 | 0,0136 | 96,59% | +0,0124 |

## Requisitos de hardware

- VRAM/memoria estimada: 20,80 GB para los shards del modelo y 1,71 GB adicionales para el drafter DFlash-2, total 22,51 GB de descarga. En Apple Silicon se usa memoria unificada.
- GPU recomendadas: el modelo esta disenado para Apple Silicon con MLX; no se especifican GPU NVIDIA recomendadas en la informacion disponible.
- Compatibilidad con GPU de consumo: requiere al menos 24 GB de memoria unificada en Apple Silicon para cargar el modelo completo con el drafter; no se indica soporte para GPU de consumo NVIDIA en esta version concreta.
- Opciones de despliegue: MLX y `vmlx-swift` para Apple Silicon. Existe una suite GGUF separada (`dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF`) para llama.cpp, pero no forma parte de este repositorio.
- Latencia y throughput: no disponibles. El drafter DFlash-2 esta pensado para acelerar la decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UNCENSORED-JANG_4M | 29,78B | No disponible | JANG_4M (5,59 bpw) | dealignai-community-v0.3 | Hugging Face (MLX) |
| Muse-Glimmer-1.5-30B-UNCENSORED-JANG_6M | 29,78B | No disponible | JANG_6M (6,98 bpw) | dealignai-community-v0.3 | Hugging Face (MLX) |
| Muse-Glimmer-1.5-30B-UNCENSORED-JANGH2 | 29,78B | No disponible | JANGH2 (3,85 bpw) | dealignai-community-v0.3 | Hugging Face (MLX) |
| Muse-Glimmer-1.5-30B-UNCENSORED-BF16 | 29,78B | No disponible | BF16 | dealignai-community-v0.3 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `dealignai-community-v0.3` es de tipo "other"; no se detallan las restricciones exactas de uso comercial en la informacion disponible. Es necesario revisar el archivo LICENSE del repositorio.
- El modelo se denomina "UNCENSORED", lo que implica que no aplica filtros de seguridad estandar; su uso en produccion requiere controles adicionales.
- La cuantizacion introduce degradacion medible: el KL medio global es 0,0122 y el dominio multilingue es el mas afectado (KL 0,0380, Top-1 92,69%).
- El dominio `design_ui` tambien muestra mayor degradacion (KL 0,0211, Top-1 94,36%) frente a otros dominios.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- El modelo esta orientado a Apple Silicon (MLX); su despliegue en otros entornos requiere la suite GGUF separada o el BF16.
- La model card solicita credito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o derivar del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_4M
- Modelo base BF16: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Suite GGUF: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF
- Perfil JANG_6M: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_6M
- Perfil JANGH2: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANGH2
- Modelo origen meta-models: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Perfil del autor en X: https://x.com/dealignai
