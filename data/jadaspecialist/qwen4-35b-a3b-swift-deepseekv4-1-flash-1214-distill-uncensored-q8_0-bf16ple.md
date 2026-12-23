# jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE

## Resumen

Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE es un ajuste fino (LoRA fusionado) del modelo base ukisai/Swift-Qwen4-35B-A3B, publicado por el usuario jadaspecialist. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, derivado de la familia Qwen4, que combina capas de atencion lineal Gated DeltaNet (GDN) con capas de atencion completa y expertos enrutados.

El modelo ha sido destilado a partir de 1.583 trayectorias verificadas por ejecucion generadas por DeepSeek-V4.1-Flash-1214, cubriendo 13 dominios tecnicos (depuracion agentica, backend, auditoria de seguridad, desarrollo frontend, razonamiento matematico, codigo seguro, entre otros). El ajuste se aplico a las 40 capas del modelo (30 capas GDN y 10 capas de atencion completa) con rango 32 y rsLoRA, e incluye un LoRA de estilo tecnico y una ablacion de direccion de rechazo para eliminar restricciones de contenido.

Su relevancia actual radica en que ofrece un GGUF unico de 72,91 GiB con expertos cuantizados en Q8_0 y la tabla de Per-Layer Embeddings (PLE, 20.500 millones de parametros) mantenida en BF16 sin perdida, lo que permite ejecutarlo en equipos de consumo de gama alta como AMD Strix Halo (128 GB) o Apple Silicon (96-128 GB), con velocidades de 68,9 a 105 tokens por segundo y un prefill de 2.080 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con capas Gated DeltaNet (GDN) de atencion lineal y capas de atencion completa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (expertos enrutados y proyecciones densas), BF16 (Per-Layer Embeddings sin perdida) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 72,91 GiB); el repositorio tambien contiene safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen4-35B-A3B, un Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos. La arquitectura combina 30 capas de atencion lineal Gated DeltaNet (GDN) con 10 capas de atencion completa, ademas de expertos MoE compartidos y enrutados. Una caracteristica destacable es la tabla de Per-Layer Embeddings (PLE), con 20.500 millones de parametros, que se mantiene en BF16 sin cuantizar en el GGUF final.

El entrenamiento consistio en un ajuste LoRA (r=32, alpha=64, rsLoRA) aplicado directamente sobre el modelo base Swift-Qwen4-35B-A3B, no sobre Qwen4 original, evitando asi la deriva de pesos entre base y Swift. El dataset de destilacion contiene 1.583 trayectorias de razonamiento agentico verificadas por ejecucion, generadas por DeepSeek-V4.1-Flash-1214 y distribuidas en 13 dominios: agentic_debug, backend, bughunt, feature_build, frontend, game_logic, geometry3d, motion, ops_cli, reasoning, secure_coding, security_reasoning y svg. El ajuste cubrio todas las capas: las 30 capas GDN (in_proj_qkv, in_proj_z, out_proj), las 10 capas de atencion completa (q/k/v/o_proj) y todos los expertos MoE compartidos y enrutados (gate/up/down_proj). Ademas, se incorporo un LoRA de estilo (scale=0.5) para respuestas tecnicas directas y una ablacion de direccion de rechazo (scale=1.1) para eliminar restricciones de contenido. El modelo base Swift reduce en un 48-54% los tokens de sobre-razonamiento de Qwen4 original.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento agentico multi-paso con trayectorias de depuracion y resolucion de problemas.
- Generacion y parcheo de codigo en Python y otros lenguajes, con enfasis en codigo seguro.
- Auditoria de seguridad de solo lectura (bughunt) y razonamiento sobre vulnerabilidades.
- Razonamiento matematico avanzado (problemas de olimpiada) y cientifico de posgrado.
- Soporte de tool calling y function calling (tasa de error de herramienta del 0,42% en 44 de 46 tareas, con 40 de 46 sin errores).
- Capacidades de agente con ejecucion de herramientas y verificacion de resultados.
- Modo de razonamiento extendido con etiquetas think (el modelo genera trazas de pensamiento antes de responder).
- Modelo sin censura (uncensored): la ablacion de rechazo permite respuestas sin filtros de contenido.
- Estilo tecnico directo y sin relleno, calibrado mediante LoRA de estilo.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza un 98,17% de pass@1 en HumanEval (161/164 tareas) y soporta tool calling con una tasa de error del 0,42%, lo que permite integrarlo en pipelines de CI/CD para generacion y revision automatica de codigo.
- Depuracion agentica automatizada: entrenado sobre trayectorias de agentic_debug verificadas por ejecucion, puede ejecutar ciclos de diagnostico, propuesta de parche y verificacion en entornos de desarrollo.
- Auditoria de seguridad de codigo: el modelo obtiene un 33,3% de aciertos en auditorias de solo lectura (bughunt) y un 66,7% en parcheo de codigo seguro (4/6 repositorios), adecuado para revisiones automatizadas de vulnerabilidades en bases de codigo.
- Razonamiento matematico y cientifico: con un 80% en AIME 2026 y un 81,31% en GPQA-Diamond, es util para asistencia en investigacion tecnica y resolucion de problemas de posgrado.
- Asistencia en desarrollo frontend y generacion de SVG: el dataset de destilacion incluye dominios frontend y svg, permitiendo generar interfaces y graficos vectoriales a partir de descripciones.
- Automatizacion de operaciones CLI: el dominio ops_cli del dataset de entrenamiento permite generar y depurar comandos de shell y scripts de automatizacion.
- Despliegue local en equipos de consumo: el GGUF de 72,91 GiB cabe en AMD Strix Halo (128 GB) o Apple Silicon (96-128 GB), con velocidades de 68,9-105 tokens por segundo, adecuado para entornos de desarrollo sin GPU de datacenter.
- Asistencia de razonamiento sin restricciones: la version uncensored permite su uso en investigacion de seguridad ofensiva y analisis de contenido sensible donde otros modelos aplican rechazos.

## Benchmarks y rendimiento

| Benchmark | Qwen4 base | Este modelo (Swift-Max-v3) | Delta |
|---|---|---|---|
| HumanEval (164 tareas Python, pass@1) | 97,0% (8-bit) / 91-92% (4-bit) | 98,17% (161/164) | +1,2 pp vs 8-bit |
| GPQA-Diamond (198 preguntas, pass@1) | no disponible | 81,31% (161/198) | no disponible |
| AIME 2026 (30 problemas, pass@1) | no disponible | 80,00% (24/30) | no disponible |
| Coding, Agentic & Security (34 repos) | 26,5% (9/34) | 52,9% (18/34) | 2,00x |
| Suite completa de 46 tareas dificiles | 23,9% (11/46) | 43,5% (20/46) | 1,82x |
| Parcheo de codigo seguro (6 repos) | 16,7% (1/6) | 66,7% (4/6) | 4,00x |
| Auditorias de seguridad solo lectura (bughunt) | 0,0% (0/6) | 33,3% (2/6) | primeros aciertos |
| Completaciones limpias "finished" | 17,4% (8/46) | 45,7% (21/46) | 2,63x |
| Tokens de salida medios (34 tareas de codigo) | 16,63 ktok | 12,65 ktok | -24% |
| Tasa de error de herramienta (44/46 tareas) | 1,21% | 0,42% (40/46 sin errores) | -65% |
| Velocidad local (AMD Strix Halo, DFlash2) | ~69-87 tok/s | 68,9-105 tok/s (155 agregados con 4 agentes) | prefill de 2.080 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF unico ocupa 72,91 GiB; se necesita al menos esa cantidad de memoria unificada o VRAM, mas margen para el contexto KV.
- GPU recomendadas: AMD Strix Halo (128 GB de memoria unificada), Apple Silicon con 96-128 GB o mas, o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en equipos con 96 GB o mas de memoria unificada (Strix Halo, Apple Silicon de gama alta); no cabe en GPUs de consumo de 24 GB como la RTX 4090.
- Opciones de despliegue: formato GGUF compatible con llama.cpp y Ollama; el autor menciona compatibilidad con endpoints y el uso de DFlash2 en Strix Halo. No se especifican otras opciones como vLLM o TGI.
- Latencia y throughput estimados: 68,9-105 tokens por segundo en AMD Strix Halo con DFlash2; 155 tokens por segundo agregados con 4 agentes; prefill de 2.080 tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Swift-Max-v3) | 35B totales / 3B activos (MoE) | no disponible | HumanEval 98,17%, GPQA-Diamond 81,31%, AIME 2026 80% | Apache 2.0 | GGUF y safetensors en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | HumanEval 97% (8-bit) / 91-92% (4-bit); 26,5% en suite de 34 repos | no disponible | Hugging Face |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos (MoE) | no disponible | HumanEval 97% (8-bit) / 91-92% (4-bit); 23,9% en suite de 46 tareas | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo uncensored, puede generar contenido sensible o inapropiado sin filtros.
- Riesgo de alucinacion: no se han publicado evaluaciones de calibracion o tasa de alucinacion; los benchmarks miden tareas verificables por ejecucion, no la fidelidad factual en generacion abierta.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible en la informacion proporcionada; el modelo solo soporta ingles segun la model card.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion; sin embargo, el modelo es un ajuste fino sobre un modelo base cuya licencia original no se especifica en la informacion disponible.
- El modelo esta marcado como uncensored mediante ablacion de direccion de rechazo, lo que puede afectar la seguridad en despliegues de produccion orientados al publico.
- El alcance del recuento de parametros no esta verificado y el tamano del repositorio (964,9 GB) incluye multiples artefactos; no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros.
- El modelo se distribuye principalmente como GGUF de 72,91 GiB, lo que limita su despliegue a equipos con al menos 96 GB de memoria unificada o configuraciones multi-GPU.
- La model card indica que la version v4 esta en desarrollo y no ha sido entrenada; los resultados presentados corresponden a v3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Dataset de destilacion: https://huggingface.co/datasets/jadaspecialist/DeepSeek-V4.1-Flash-Agentic-Reasoning-Traces
- Blog de investigacion: https://jadaspecialistblog.vercel.app
- Pagina de la version v4: https://jadaspecialistblog.vercel.app/v4/
- Repositorio GitHub con scripts y configuraciones: https://github.com/dufleuvecontact-cmd/qwen4-swift-max-v3
