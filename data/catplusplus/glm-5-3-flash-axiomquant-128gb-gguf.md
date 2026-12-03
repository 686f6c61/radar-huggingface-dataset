# catplusplus/GLM-5.3-Flash-AxiomQuant-128GB-GGUF

## Resumen

GLM-5.3-Flash-AxiomQuant-128GB-GGUF es una cuantizacion GGUF del modelo zai-org/GLM-5.3-Flash realizada por el usuario independiente catplusplus. El modelo base es un transformer MoE de 313.326.811.966 parametros totales, con 18B parametros activos, 45 capas, 288 expertos enrutados mas 1 experto compartido, y una arquitectura hibrida que combina KDA (Kimi Delta Attention) con DSA MLA (Multi-head Latent Attention) y mHCx4. Esta pensado para ejecutarse en maquinas con 128 GB de memoria unificada, como el NVIDIA Jetson AGX Thor Dev Kit.

La contribucion principal es AxiomQuant, una metodologia de asignacion de precision por capa basada en pruebas formales en Lean 4 (problema de la mochila multiple-choice). En lugar de aplicar una cuantizacion uniforme, el autor mide la divergencia KL de cada capa MoE sobre tareas de codigo, tool calling, matematicas, prosa en ingles y japones, y asigna a cada capa la anchura de bits optima (Q6_K, Q3_K, IQ2_S, IQ2_XS, IQ2_XXS) con matrices de importancia (imatrix).

El resultado son 94,93 GiB de pesos en tres shards, dejando aproximadamente 27 GiB para una cache KV de 262K tokens en q8_0, el proyector multimodal BF16 (--mmproj) y un drafter especulativo DSpark de 1,6 GiB. El modelo conserva los 288 expertos sin poda, decision justificada por el autor tras comprobar que la poda del 25% de expertos empeora la divergencia respecto al profesor FP8 mas que la cuantizacion mixta completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: KDA + DSA MLA + mHCx4 |
| Parametros totales | 313.326.811.966 (320B nominales) |
| Parametros activos | 18B |
| Longitud de contexto | 262K tokens (configurado con cache KV q8_0) |
| Tipos de cuantizacion | GGUF mixto: Q6_K, Q3_K, IQ2_S, IQ2_XS, IQ2_XXS con imatrix; activaciones Q8_1/F16 |
| Idiomas soportados | no disponible (la model card menciona evaluacion en ingles y japones) |
| Licencia | MIT |
| Formato de pesos | GGUF (3 shards, 94,93 GiB), proyector multimodal BF16 separado |
| Capas | 45 (42 capas MoE) |
| Expertos | 288 enrutados + 1 compartido |
| Tamano del repo | 104,9 GB |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura MoE con 45 capas, de las cuales 42 son MoE, con 288 expertos enrutados y 1 compartido. La atencion es hibrida: combina KDA (Kimi Delta Attention) con DSA MLA (Multi-head Latent Attention) y una variante denominada mHCx4. En cada token se activan 8 de los 288 expertos enrutados. El pipeline es image-text-to-text, con un proyector multimodal BF16 distribuido por separado.

La cuantizacion AxiomQuant parte de un profesor FP8 de 320B. El autor midio la divergencia KL Top-64 de cada capa MoE sobre cinco dominios (codigo, tool calling agentico, matematicas/razonamiento, prosa en ingles y japones) y resolvio la asignacion de bits como un problema de mochila multiple-choice con pruebas formales en Lean 4 (archivos en extras/lean/). Se conservaron los 288 expertos: el autor documenta que los expertos enrutados son casi mutuamente ortogonales (p90_max_cos de 0,013 a 0,047; ningun par redundante por encima de 0,3 en 40 de 42 capas) y que podar el 25% de expertos (288 a 216) supone +0,807 de KLD Top-64 antes de cuantizar, frente a 0,6168 de KLD retenida con todos los expertos y cuantizacion mixta. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Generacion y comprension de codigo, con soporte declarado para tareas de codificacion de nivel frontier.
- Capacidades multimodales image-text-to-text mediante proyector BF16 separado.
- Tool calling y function calling en contextos agenticos.
- Razonamiento matematico.
- Soporte multilingue parcial: la model card cita evaluacion en ingles y japones; el resto de idiomas no esta detallado.
- Decodificacion especulativa mediante un drafter DSpark de 1,6 GiB incluido en la release.
- Integracion con llama.cpp y endpoints compatibles.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 18B parametros activos y 262K de contexto, el modelo puede mantener repositorios medianos en memoria y responder sobre ellos en un Jetson AGX Thor o un Mac Studio de 128 GB, sin depender de la nube.
- Agente de tool calling en produccion interna: la ventana de 262K permite encadenar docenas de llamadas a herramientas con el historial completo, y el formato GGUF se integra en llama.cpp para desplegar en hardware propio.
- Razonamiento matematico y verificacion formal: el modelo base esta asociado a tareas de Lean 4 y verificacion formal segun las etiquetas de la release, lo que lo hace adecuado para asistir en demostraciones y comprobaciones de codigo formal.
- Procesamiento de documentos largos con imagen: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o PDF escaneados junto con texto extenso en una sola pasada.
- Atencion al cliente multilingue (ingles/japones): el autor evaluo explicitamente ambos idiomas en el proceso de cuantizacion, lo que reduce la degradacion en esos dominios frente a una cuantizacion uniforme.
- Inferencia en el borde con memoria unificada: disenado para Jetson AGX Thor (122 GiB usables), tambien corre en Apple Silicon de 128 GB o AMD Strix Halo de 128 GB, util para prototipos desconectados o entornos con requisitos de privacidad.
- Investigacion en cuantizacion: los shards y los archivos Lean en extras/lean/ sirven como referencia reproducible para estudiar asignacion de precision por capa.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KLD Top-64 retenida frente al profesor FP8 de 320B | 0,6168 |
| KLD Top-64 con poda del 25% de expertos (288 a 216) | +0,807 |
| KLD Top-64 con poda a 192 expertos | +1,025 |
| Ortogonalidad de expertos (p90_max_cos) | 0,013 a 0,047 |
| Pares de expertos redundantes (> 0,3) | 0 en 40 de 42 capas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 95 GiB para pesos, mas unos 27 GiB para cache KV de 262K en q8_0, proyector multimodal BF16 y drafter DSpark de 1,6 GiB. Total recomendado: 128 GB.
- GPU recomendadas: NVIDIA Jetson AGX Thor Dev Kit (sm_110, 122 GiB usables), Apple Silicon de 128 GB o mas (Mac Studio, MacBook Pro), AMD Strix Halo de 128 GB, y configuraciones multi-GPU en Linux.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 5090 de 32 GB) sin offloading parcial a RAM del sistema, lo que degradaria gravemente el throughput.
- Despliegue: llama.cpp como runtime principal; el repo declara compatibilidad con endpoints. No se menciona soporte de vLLM ni TGI para estos shards.
- Latencia y throughput: no disponibles. El autor senala que el prefill y decode en Thor estan limitados por el ancho de banda de memoria unificada (unos 273 GB/s) y por la recoleccion de expertos (8 de 288 por token en 42 capas MoE).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GLM-5.3-Flash-AxiomQuant-128GB | 313B | 18B | 262K | MIT | GGUF |
| GLM-5.3-Flash-UniqueREAP-128-GrandHybrid-NVFP4-MXFP8 (mismo autor) | no disponible | no disponible | no disponible | no disponible | NVFP4/MXFP8 |
| zai-org/GLM-5.3-Flash (base) | 320B | 18B | no disponible | no disponible | FP8 |

No se dispone de datos de rendimiento comparativo con alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion mixta agresiva (hasta IQ2_XXS en algunas capas) introduce divergencia respecto al modelo base; el autor reporta 0,6168 de KLD Top-64, que no es cero.
- El proceso de asignacion de bits se optimizo sobre cinco dominios concretos (codigo, tool calling, matematicas, prosa en ingles y japones); el rendimiento en otros idiomas o tareas puede degradarse mas de lo esperado.
- La model card no documenta sesgos del modelo base ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan tasas medidas.
- El contexto de 262K depende de una cache KV en q8_0, lo que anade una segunda fuente de perdida de precision.
- La licencia MIT se aplica a esta release de cuantizacion; conviene verificar la licencia del modelo base zai-org/GLM-5.3-Flash antes de uso comercial, ya que no se detalla en la informacion disponible.
- El autor advierte que la medicion de calidad bajo poda de expertos mediante KL forward puede penalizar reformulaciones igualmente validas; las cifras de KLD deben interpretarse con cautela.
- Requiere hardware de 128 GB de memoria unificada; no es desplegable en GPU de consumo estandar sin penalizacion severa.

## Enlaces

- Hugging Face: https://huggingface.co/catplusplus/GLM-5.3-Flash-AxiomQuant-128GB-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Release previa del mismo autor (NVFP4): https://huggingface.co/catplusplus/GLM-5.3-Flash-UniqueREAP-128-GrandHybrid-NVFP4-MXFP8
- Experimento previo en 16 GB: https://huggingface.co/catplusplus/Qwen3.6-19B-A3B-UniqueREAP-QAD-v2-Grand-Hybrid-NVFP4
- Fundamentos formales de AxiomQuant en Lean 4: https://huggingface.co/catplusplus/Inkling-2-Nano-160K-v2
