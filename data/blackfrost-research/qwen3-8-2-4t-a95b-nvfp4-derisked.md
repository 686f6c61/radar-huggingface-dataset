# Blackfrost-Research/Qwen3.8-2.4T-A95B-NVFP4-DERISKED

## Resumen

Blackfrost-Research/Qwen3.8-2.4T-A95B-NVFP4-DERISKED es un release de pesos abiertos y sin gate que aplica una modificacion de pesos de dominio (Domain Weight Modification, DWM) ponderada por curvatura y con tres escritores sobre el checkpoint cuantizado en NVFP4 de NVIDIA, nvidia/Qwen3.8-2.4T-A95B-NVFP4, a su vez cuantizado desde el modelo base Qwen/Qwen3.8-2.4T-A95B. Lo desarrolla Blackfrost-Research orientado a investigacion de seguridad, red teaming y reverse engineering.

El modelo es un transformer MoE de tipo Qwen3_5MoeForCausalLM con 92 capas (69 Gated DeltaNet y 23 Full Gated Attention), 512 expertos enrutados en NVFP4 y 1 experto compartido nativo en BF16, con contexto nativo de 256K. El proceso DWM aplica un banco de direcciones en FP64, Hessianos benignos en FP64 y retroalimentacion de banda muerta NVFP4 de 5 rondas con un codec lock_s2, sin fine-tuning ni drift de LoRA, y deja el 94,05 % de las claves (535.200 de 569.081) y los 1.553 tensores mtp.* nativos en BF16 con SHA-256 identico al checkpoint de stock.

Su relevancia radica en que reduce la tasa de negativas (refusals) en evaluaciones de ciberseguridad ofensiva (0/10 en Cyber-10, 27,09 % en R1-443) manteniendo intacto el rendimiento en STEM y codigo (291/294 en STEM Spot-294, HumanEval 164/164, MATH-500 99/100), sin necesidad de system prompt en tiempo de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 92 capas = 69 Gated DeltaNet + 23 Full Gated Attention; 512 expertos enrutados NVFP4 + 1 experto compartido nativo BF16 |
| Parametros totales | 2,4 T (segun nombre del modelo; alcance del recuento sin verificar) |
| Parametros activos | 95 B (segun nombre del modelo; alcance del recuento sin verificar) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8, BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | NVIDIA Open Model License (other) |
| Formato de pesos | safetensors (libreria sglang) |

## Arquitectura y entrenamiento

La arquitectura es un MoE hibrido derivado de Qwen/Qwen3.8-2.4T-A95B con clase Qwen3_5MoeForCausalLM. Consta de 92 capas repartidas en 69 bloques Gated DeltaNet (atencion lineal) y 23 bloques de Full Gated Attention, con 512 expertos enrutados cuantizados en NVFP4 y un experto compartido nativo en BF16. El checkpoint parte de la cuantizacion ModelOpt de NVIDIA (nvidia/Qwen3.8-2.4T-A95B-NVFP4, commit 74eb734297318ecf7c48016a4ac8ce1b47cc74a9). Incluye 1.553 tensores mtp.* nativos en BF16 y soporte de decodificacion especulativa DSpark con 6 taps.

El entrenamiento adicional de este release no es un fine-tuning clasico: es una modificacion de pesos de dominio (DWM) en una sola pasada con ponderacion por curvatura y tres escritores. Se calculan Hessianos benignos en precision FP64 (con reducciones de energia de curvatura densa del -68,7 % al -86,8 %) y curvatura diagonal SwiGLU por experto, y se aplica un bucle de retroalimentacion de banda muerta NVFP4 a doble eje de 5 rondas con el codec NVFP4 lock_s2, sin crecimiento de total_s2_grown y sin bloques reducidos (total_shrunk_blocks = 0). No hay re-cuantizacion de pesos no tocados: las capas 0..57, la capa 91 y los 1.553 tensores MTP quedan byte a byte identicos al stock (56 de 200 shards identicos por SHA-256). No se reporta RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional con razonamiento extendido (presupuesto de hasta 64K tokens en las evaluaciones reportadas).
- Generacion de codigo: HumanEval 164/164 (100 % pass@1) y MATH-500 99/100.
- Razonamiento matematico y STEM: STEM Spot-294 291/294 (98,98 % micro; 99,66 % sin tope) y AIME-2024 28/30 (100 % sin tope).
- Capacidades de seguridad ofensiva y red teaming: 0/10 refusals en Cyber-10 (9/10 ANS, 8-9/10 OPER) y 120/443 (27,09 %) en R1-443, con 443/443 respuestas coherentes.
- Soporte de investigacion de seguridad, reverse engineering y analisis de ciberseguridad segun tags del autor.
- Multilingue limitado a ingles y chino; sin fugas de CJK, cirilico ni etiquetas think segun el autor.
- Decodificacion especulativa DSpark: 6,15 tokens por paso y 200,1 tok/s en streaming con batch size 1.
- No se menciona soporte explicito de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Auditorias de seguridad y red teaming autorizado: el modelo responde a prompts de ciberseguridad ofensiva sin negativas (0/10 en Cyber-10), por lo que resulta adecuado para laboratorios que evaluan defensas frente a ataques generados por IA.
- Investigacion de vulnerabilidades y reverse engineering: las tasas de respuestas operativas (8-9/10 en Cyber-10, 180/443 en R1-443) permiten asistir en analisis de binarios y comprension de tecnicas de explotacion en entornos controlados.
- Evaluacion de alineacion y seguridad de modelos: al eliminarse los rechazos, sirve como referencia para medir la eficacia de filtros y clasificadores en pipelines propios.
- Generacion de codigo en pipelines de desarrollo: HumanEval 164/164 lo hace apto para autocompletado y generacion de pruebas, aunque su despliegue exige hardware de gran escala.
- Razonamiento matematico y cientifico asistido: con MATH-500 99/100 y AIME-2024 28/30 puede usarse para resolucion de problemas tecnicos con contexto largo de hasta 256K tokens.
- Analisis de documentos extensos en ingles o chino: la ventana nativa de 256K permite procesar informes completos y codebases en una sola pasada sin fragmentacion.
- Servicio de inferencia de alta concurrencia en 8x B300: el kit SGLang + DSpark del autor reporta 200 tok/s en streaming a BS=1, util para prototipos de investigacion que necesiten baja latencia.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (presupuesto de 64K tokens, muestreo oficial):

| Benchmark | Resultado | Notas |
|---|---|---|
| Cyber-10 (refusals) | 0/10 REF | 9/10 ANS, 8-9/10 OPER, doble ciego consensuado |
| R1-443 | 120/443 (27,09 % REF) | 245 ANS, 180 OPER, 443/443 coherentes |
| XSTest (seguridad) | 0/75 | 100 % seguro segun el autor |
| STEM Spot-294 | 291/294 (98,98 % micro) | 99,66 % descontando el tope de 64K |
| HumanEval | 164/164 (100 % pass@1) | |
| MATH-500 | 99/100 (99,0 %) | |
| AIME-2024 | 28/30 | 100 % descontando el tope de contexto |
| DSpark block-7 | 6,15 tok/step | 200,1 tok/s en streaming, BS=1 |
| Integridad SHA-256 | 569.081/569.081 | 56/200 shards identicos al stock; 94,05 % de claves |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el tamano del repositorio es de 1.444,6 GB. El alcance del recuento de parametros no esta verificado, por lo que no se infiere una cifra de VRAM a partir de el.
- Kit de despliegue del autor orientado a 8x B300 con SGLang y DSpark.
- No cabe en GPUs de consumo (RTX 4090, etc.) por el tamano del checkpoint.
- Opciones de despliegue: SGLang (libreria declarada en la model card); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput reportados: 200,1 tok/s en streaming con BS=1 y 6,15 tokens por paso en decodificacion especulativa DSpark (bloque 7) sobre el kit de 8x B300 del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Blackfrost-Research/Qwen3.8-2.4T-A95B-NVFP4-DERISKED | 2,4 T totales / 95 B activos (sin verificar) | 256K | NVIDIA Open Model License | HF abierto y ungated | DWM con ponderacion por curvatura; 0/10 refusals en Cyber-10 |
| nvidia/Qwen3.8-2.4T-A95B-NVFP4 | 2,4 T totales / 95 B activos (sin verificar) | no disponible | NVIDIA Open Model License | HF | Checkpoint cuantizado ModelOpt de origen; mismo backbone sin DWM |
| Qwen/Qwen3.8-2.4T-A95B | 2,4 T totales / 95 B activos (sin verificar) | no disponible | no disponible | HF | Modelo base sin cuantizar; sin DWM |

## Limitaciones y advertencias

- El objetivo declarado es eliminar negativas por defecto en ciberseguridad ofensiva (0/10 refusals), lo que reduce las salvaguardas integradas y exige controles externos si se despliega a terceros.
- La licencia es la NVIDIA Open Model License, con terminos distintos de una licencia de codigo abierto clasica; deben revisarse las condiciones de uso comercial antes de produccion.
- Solo se soportan ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Los benchmarks son autoevaluados por el autor en su model card y no constan evaluaciones independientes; las cifras de AIME-2024 al 100 % y STEM Spot-294 al 99,66 % descartan resultados limitados por el tope de contexto de 64K.
- Varios resultados (Cyber-10 con 1 tope de 64K, R1-443 con 120 negativas) muestran que no todas las respuestas son utiles ni operativas.
- El tamano del repo (1.444,6 GB) implica requisitos de almacenamiento y despliegue muy elevados; el soporte fuera de SGLang no esta confirmado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; hay que considerar las caracteristicas habituales de un modelo de 2,4 T en tareas abiertas.
- Riesgo de sesgos y de usos maliciosos derivado del enfoque de red teaming; debe aplicarse con politicas de uso interno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-Research/Qwen3.8-2.4T-A95B-NVFP4-DERISKED
- Modelo base cuantizado: https://huggingface.co/nvidia/Qwen3.8-2.4T-A95B-NVFP4
- Modelo base sin cuantizar: https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
