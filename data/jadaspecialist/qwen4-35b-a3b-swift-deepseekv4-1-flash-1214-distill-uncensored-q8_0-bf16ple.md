# jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE

## Resumen

Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE es un ajuste fino (finetune) del modelo base `ukisai/Swift-Qwen4-35B-A3B`, publicado por el usuario `jadaspecialist`. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, destilado a partir de trazas de razonamiento del modelo profesor DeepSeek-V4.1-Flash-1214. El objetivo declarado es mejorar las capacidades agenticas, de programacion y de seguridad, ademas de eliminar los mecanismos de rechazo (uncensored).

El modelo se distribuye en formato GGUF cuantizado en Q8_0 para los expertos enrutados y proyecciones densas, manteniendo la tabla de Per-Layer Embeddings (PLE) en BF16 sin perdida. El repositorio ocupa 964,9 GB e incluye el archivo GGUF principal de 72,91 GiB, disenado para ejecutarse en equipos con 128 GB de memoria unificada (AMD Strix Halo, Apple Silicon) o configuraciones multi-GPU. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Su relevancia actual radica en que combina destilacion de un profesor de razonamiento de gran escala sobre un modelo MoE eficiente (3B activos), con una cuantizacion de alta precision que preserva la senal del ajuste LoRA en los expertos, y con metricas publicadas por el autor que muestran mejoras de hasta 4x en tareas de parcheo seguro de codigo respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas de atencion lineal Gated DeltaNet (30 capas) y atencion completa (10 capas), 40 capas en total |
| Parametros totales | 35.000 millones (según el nombre del modelo; no verificado) |
| Parametros activos | 3.000 millones (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (expertos enrutados y proyecciones densas) + BF16 (Per-Layer Embeddings, sin perdida) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 72,91 GiB) y safetensors (etiqueta del repo) |

## Arquitectura y entrenamiento

El modelo parte de `ukisai/Swift-Qwen4-35B-A3B`, un ajuste del Qwen4-35B-A3B que reduce los tokens de "sobrepensamiento" en un 48-54% respecto al Qwen4 base. Sobre esa base se aplico un LoRA de rango 32, alpha 64 y rsLoRA, entrenado en las 40 capas del modelo: las 30 capas de atencion lineal Gated DeltaNet (proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`), las 10 capas de atencion completa (`q/k/v/o_proj`) y los expertos MoE compartidos y enrutados (`gate/up/down_proj`).

El entrenamiento de destilacion utilizo 1.583 trayectorias verificadas por ejecucion del dataset `jadaspecialist/DeepSeek-V4.1-Flash-Agentic-Reasoning-Traces`, con un total de 744 millones de tokens de razonamiento de DeepSeek-V4.1-Flash-1214, repartidos en 13 dominios: `agentic_debug`, `backend`, `bughunt`, `feature_build`, `frontend`, `game_logic`, `geometry3d`, `motion`, `ops_cli`, `reasoning`, `secure_coding`, `security_reasoning` y `svg`. Ademas se aplico un Style LoRA (escala 0,5) para fijar una voz tecnica concisa y una ablacion de direccion de rechazo de rango 1 (escala 1,1) fusionada en BF16 para eliminar las negativas del modelo.

La innovacion tecnica destacada es la cuantizacion selectiva: los expertos enrutados se cuantizan a Q8_0 (con una reduccion de ruido de cuantizacion de aproximadamente 25x respecto a 4 bits, según el autor), mientras que la tabla `per_layer_token_embd.weight` (20.500 millones de parametros de Per-Layer Embedding) se mantiene en BF16 sin perdida. Todo se empaqueta en un unico GGUF de 72,91 GiB.

## Capacidades

- Generacion de texto y razonamiento multi-paso con trazas de estilo DeepSeek (etiquetas think).
- Programacion y depuracion agentica: el autor reporta mejoras de 2x en tareas de codigo, agentes y seguridad sobre el modelo base.
- Parcheo seguro de codigo (secure coding patching): 4/6 tareas resueltas frente a 1/6 del base.
- Auditorias de seguridad en modo solo lectura (`bughunt`): 2/6 tareas resueltas frente a 0/6 del base.
- Razonamiento matematico de competicion (AIME 2026) y cientifico de posgrado (GPQA-Diamond).
- Soporte de tool calling y function calling, con una tasa de error de herramienta reportada del 0,42% (frente al 1,21% del base).
- Capacidades agenticas multi-paso en 13 dominios tecnicos.
- Modo uncensored: ablacion de rechazo que elimina las negativas del modelo.
- Multilingue: solo ingles declarado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling fiable (tasa de error del 0,42%) para consultar sistemas internos, aunque la longitud de contexto no esta documentada y el soporte se limita al ingles.
- Generacion de codigo en produccion: con soporte de function calling y una tasa de exito de 161/164 en HumanEval (98,17%), puede integrarse en pipelines de CI/CD para generar parches y tests automaticos.
- Auditoria de seguridad automatizada: la capacidad de `bughunt` en modo solo lectura (2/6 tareas resueltas) permite usarlo como primer filtro en revisiones de codigo, senalando vulnerabilidades antes de la revision humana.
- Agentes de depuracion autonoma: las trazas de razonamiento destiladas de DeepSeek-V4.1-Flash y la reduccion del 24% en tokens de salida (12,65 ktok de media frente a 16,63 ktok del base) lo hacen adecuado para bucles agenticos de depuracion con coste controlado.
- Razonamiento cientifico y matematico asistido: con 81,31% en GPQA-Diamond y 80,00% en AIME 2026, puede emplearse en herramientas de apoyo a investigacion y resolucion de problemas de competicion.
- Despliegue local en hardware de memoria unificada: el GGUF de 72,91 GiB cabe en AMD Strix Halo (128 GB) o Apple Silicon (96-128 GB+), permitiendo inferencia privada a 68,9-105 tok/s según el autor.
- Generacion de interfaces y logica de juego: los dominios `frontend`, `svg`, `game_logic` y `geometry3d` del dataset de destilacion lo orientan a tareas de generacion de UI y graficos vectoriales.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Modelo base (Swift-Qwen4-35B-A3B) | Este modelo | Delta |
|---|---|---|---|
| HumanEval (164 tareas Python, pass@1) | 91-92% (4 bits) / 97,0% (8 bits) | 161/164 (98,17%) | +1,2 pp vs 8 bits |
| GPQA-Diamond (198 tareas, pass@1) | no disponible | 161/198 (81,31%) | no disponible |
| AIME 2026 (30 tareas, pass@1) | no disponible | 24/30 (80,00%) | no disponible |
| Coding, Agentic & Security (34 repos) | 9/34 (26,5%) | 18/34 (52,9%) | 2,00x |
| Suite completa de 46 tareas duras | 11/46 (23,9%) | 20/46 (43,5%) | 1,82x |
| Secure Coding Patching (6 repos) | 1/6 (16,7%) | 4/6 (66,7%) | 4,00x |
| Read-Only Security Audits (bughunt) | 0/6 (0,0%) | 2/6 (33,3%) | primeros aciertos |
| Finalizaciones limpias ("finished") | 8/46 (17,4%) | 21/46 (45,7%) | 2,63x |
| Tokens de salida medios (34 tareas de codigo) | 16,63 ktok | 12,65 ktok | -24% |
| Tasa de error de herramienta (44/46 tareas) | 1,21% | 0,42% (40/46 sin errores) | -65% |
| Velocidad local (AMD Strix Halo, DFlash2) | ~69-87 tok/s | 68,9-105 tok/s (155 agregados con 4 agentes) | prefill de 2.080 tok/s |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el archivo GGUF principal ocupa 72,91 GiB, por lo que se necesita al menos ~73 GiB de memoria disponible mas overhead de contexto KV.
- GPU recomendadas: configuraciones multi-GPU (el autor menciona H200 para cifras de throughput); no se detallan modelos concretos de GPU de datacenter en la informacion disponible.
- Cabe en GPU consumer: no en una unica GPU consumer de 24 GB. Si cabe en AMD Strix Halo (128 GB de memoria unificada) y Apple Silicon (96-128 GB+), donde el autor reporta 68,9-105 tok/s y prefill de 2.080 tok/s.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y Ollama; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 68,9-105 tok/s en Strix Halo con DFlash2; 155 tok/s agregados con 4 agentes; prefill de 2.080 tok/s. Cifras del autor, no verificadas de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE) | 35B totales / 3B activos (no verificado) | no disponible | HumanEval 98,17%, GPQA-Diamond 81,31%, AIME 2026 80,00% | Apache 2.0 | Hugging Face, GGUF |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (no verificado) | no disponible | 9/34 en suite de codigo/agentes/seguridad; 11/46 en suite dura | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B (stock, referenciado como `base_pipe`) | 35B totales / 3B activos (no verificado) | no disponible | HumanEval 97,0% (8 bits) / 91-92% (4 bits) | no disponible en la informacion | no disponible en la informacion |
| DeepSeek-V4.1-Flash-1214 (profesor de destilacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos MoE de tamano similar (por ejemplo, alternativas de 30-40B con 3B activos) mas alla de los tres modelos citados.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo ha sido sometido a una ablacion de rechazo ("uncensored") que elimina las negativas de seguridad; puede generar contenido que otros modelos rechazarian, lo que exige filtros adicionales en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad factual; las metricas disponibles se centran en codigo, matematicas y ciencia.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el profesor de destilacion tienen condiciones propias que deben verificarse antes de un despliegue comercial.
- Caveats para produccion: las cifras de benchmarks y velocidad son autoinformadas por el autor y no han sido verificadas de forma independiente; el repositorio de 964,9 GB incluye artefactos adicionales al GGUF principal; el recuento de parametros no esta verificado según la propia plataforma.
- El modelo depende de un dataset de destilacion de 1.583 trayectorias, lo que puede limitar la generalizacion fuera de los 13 dominios cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Dataset de destilacion: https://huggingface.co/datasets/jadaspecialist/DeepSeek-V4.1-Flash-Agentic-Reasoning-Traces
- Blog de investigacion interactivo: https://jadaspecialistblog.vercel.app
- Repositorio GitHub con scripts y configuraciones: https://github.com/jgouiza-debug/qwen4-swift-max-v3
