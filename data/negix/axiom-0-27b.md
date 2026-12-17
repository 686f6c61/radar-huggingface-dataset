# Negix/AXIOM-0-27B

## Resumen

AXIOM-0-27B es un modelo multimodal de tipo image-text-to-text publicado por el usuario Negix en Hugging Face, derivado mediante ajuste fino del modelo base sabicap/sabi-noema-1.5. Su propuesta principal no es tanto el nucleo de razonamiento como la arquitectura de memoria en tres niveles que lo acompania: un nucleo de 27B parametros con encoder de vision congelado de 27 capas y contexto de 256K tokens, una capa de memoria asociativa estructurada en disco (Babelea, 400.000 documentos, 1,83 GiB) y una capa de memoria subconsciente sin retropropagacion (137.440 millones de bits logicos, 16,66 GiB en SSD). El objetivo declarado es ejecutar inferencia completamente offline en una unica GPU de 24 GB con cuantizacion INT4.

El ajuste fino se realizo con GRPO-RLVR solo sobre texto, mediante FastLoRA de rango 32 sobre 400 modulos (217,58 millones de parametros entrenables, el 0,78 % del total), manteniendo congelados el encoder visual, `lm_head` y los routers de LoopRes. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors, con soporte declarado para ingles, japones y multilingue.

Su relevancia actual radica en la separacion explicita entre capacidad de razonamiento y almacenamiento de conocimiento: los niveles de memoria 2 y 3 se mapean desde SSD y consumen 0,0 MB de VRAM en inferencia, lo que permite ampliar conocimiento sin coste de GPU. No obstante, el repositorio no presenta descargas ni likes en el momento de la consulta y los resultados de evaluacion se limitan a registros internos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso con LoopRes R=2 (base sabicap/sabi-noema-1.5, 64 capas, 27 capas de vision congeladas) |
| Parametros totales | 27B (nucleo) + 217,58M entrenables en LoRA GRPO-RLVR |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | INT4 (~17-20 GB VRAM) y BF16 (~51 GB VRAM) |
| Idiomas soportados | Ingles, japones, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) + ficheros propietarios `.axm` y `.bpack` para las capas de memoria |

Datos adicionales verificados en la model card: vocabulario de 248.044 tokens, 23 routers FP32 de LoopRes preservados, tamano del repositorio 24,2 GB.

## Arquitectura y entrenamiento

El modelo combina un nucleo multimodal de 27B parametros con dos capas de memoria externas. El nucleo parte de sabicap/sabi-noema-1.5, descrito como un hibrido Qwen3.5/3.8 de 64 capas con LoopRes R=2 y contexto de 256K. El encoder de vision tiene 27 capas y permanece 100 % congelado, de modo que la comprension de imagen nativa del modelo base se conserva sin alteraciones. Los 23 routers FP32 de LoopRes tambien se preservan y se distribuyen en `loopres_adapter/` junto con un plugin para vLLM (`vllm-loopres/`).

El entrenamiento se limita a texto y se realizo con GRPO-RLVR sobre 400 tareas, 49 pasos de optimizacion, 149 actualizaciones activas y 144,3 minutos de computo en una NVIDIA B200 con pico de 60,93 GB. Los hiperparametros declarados son `beta_kl=0.06`, `lr=1.5e-5` y muestreo de modo thinking con temperatura 0,6, top_p 0,95 y top_k 20. El adaptador es�� un FastLoRA de rango 32 y alpha 64 sobre 400 modulos, con 217,58 millones de parametros entrenables.

Las capas de memoria son la innovacion tecnica principal. El nivel 2 (`.axm`) almacena 137.438.953.472 bits logicos organizados en 4 niveles x 2^21 grupos x 16.384 bits, construidos a partir de 4.000.875.167 tokens (en_edu 1,20B, code_tech 1,40B, math_stem 0,60B, ja_wiki 0,80B) en 88,3 segundos y con cero pasos de retropropagacion, lo que segun el autor elimina el olvido catastrofico. Se fusiona a nivel de logits por token con un coste declarado de ~6 microsegundos por token. El nivel 3 (`.bpack`) usa Babelea v0.4.0, escrito en Rust, sin pesos de embedding, con 400.000 documentos en cuatro shards y latencia inferior a 1 ms; aplica passthrough sin inyectar tokens cuando la consulta no esta relacionada y soporta reescritura por contradiccion en 2-3 saltos.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Comprension de imagen nativa gracias al encoder visual de 27 capas heredado del modelo base.
- Codigo y matematicas, con corpus especificos de codigo (1,40B tokens) y STEM (0,60B tokens) en las capas de memoria.
- Modo thinking con muestreo especifico (temperatura 0,6, top_p 0,95, top_k 20) segun la configuracion de entrenamiento.
- Memoria asociativa estructurada con recuperacion en menos de 1 ms y capacidad de sobrescritura ante contradicciones.
- Memoria de conocimiento ampliable en disco sin consumo de VRAM y con cartuchos overlay intercambiables en caliente.
- Soporte multilingue declarado (ingles, japones, multilingue), con shard especifico de Wikipedia en japones.
- Ejecucion completamente offline, sin APIs externas ni acceso a internet.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la libreria transformers (>=5.6.2).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible de forma explicita; la model card menciona el tag `coding-agent` sin detallar el mecanismo.

## Casos de uso

- Asistente de codigo offline en entornos aislados: el modelo puede integrarse en estaciones de trabajo sin conexion gracias a su runtime standalone (`runtime/axiom0_infer.py`) y a la memoria de codigo de 1,40B tokens, sin depender de APIs externas.
- Analisis de documentacion tecnica en japonés e ingles: el shard `ja_wiki` (675 MB) y el corpus `en_edu` permiten responder consultas sobre documentacion en ambos idiomas con recuperacion estructurada en menos de 1 ms.
- Razonamiento sobre imagenes en un unico equipo: al conservar el encoder visual de 27 capas congelado, el modelo puede describir, interpretar y razonar sobre imagenes en una GPU de 24 GB con cuantizacion INT4.
- Agente de programacion en local: el tag `coding-agent` y el contexto de 256K tokens lo hacen adecuado para tareas de edicion de repositorios y analisis de impacto de codigo, segun la integracion con Babelea v0.4.0.
- Despliegue en infraestructura con VRAM limitada: los niveles de memoria 2 y 3 consumen 0,0 MB de VRAM, por lo que el modelo cabe en una RTX 4090 o similar con INT4 (~17-20 GB) mientras el conocimiento reside en SSD.
- Ampliacion de conocimiento sin reentrenamiento: los cartuchos overlay `.axm` son intercambiables en caliente, lo que permite actualizar dominios de conocimiento sin coste de GPU ni reentrenamiento del nucleo.
- Servicio de inferencia compatible con OpenAI: el tag `endpoints_compatible` y la dependencia `openai` en el quickstart sugieren integracion en servidores existentes mediante API compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un directorio `eval/` con registros de auditoria de benchmarks de dos carriles, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K u otras pruebas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17-20 GB en INT4; ~51 GB en BF16 (segun la model card). Las capas de memoria 2 y 3 consumen 0,0 MB de VRAM.
- GPU recomendadas: el autor menciona ejecucion en una unica GPU de 24 GB (por ejemplo, RTX 4090 o similar) en INT4. El entrenamiento se realizo en NVIDIA B200 con pico de 60,93 GB.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores con cuantizacion INT4.
- Opciones de despliegue: runtime standalone `runtime/axiom0_infer.py`, plugin `vllm-loopres/` para vLLM, transformers >=5.6.2, accelerate y safetensors. Babelea v0.4.0 se instala via Cargo para el nivel 3 de memoria.
- Latencia y throughput: fusion de logits declarada en ~6 microsegundos por token; recuperacion de memoria estructurada en menos de 1 ms; construccion de la memoria `.axm` en 88,3 segundos sobre B200. No se proporcionan cifras de throughput global.
- Almacenamiento: 24,2 GB de repositorio; 16,66 GiB para `.axm`, 1,83 GiB para `.bpack`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AXIOM-0-27B | 27B denso + 217,58M LoRA | 256K | Apache 2.0 | Tres niveles de memoria en SSD, multimodal, offline |
| sabicap/sabi-noema-1.5 | No disponible | 256K | No disponible | Modelo base del que deriva AXIOM-0-27B |
| Alternativas de 27B multimodal | No disponible | No disponible | No disponible | No se dispone de datos verificados para comparar |

La informacion proporcionada solo permite comparar con el modelo base, del que no se detallan parametros ni licencia mas alla de lo citado. No se dispone de datos de benchmarks ni de otros modelos de la misma categoria para una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Los resultados de evaluacion no se publican en la model card; las afirmaciones sobre baja alucinacion y eficiencia de tokens no estan respaldadas con cifras verificables.
- El ajuste fino se realizo unicamente sobre texto; el encoder visual permanece congelado, por lo que las mejoras de RLVR no afectan a la comprension de imagen.
- El entrenamiento consta de solo 49 pasos de optimizacion sobre 400 tareas, una cantidad reducida que puede limitar la generalizacion del adaptador.
- El modelo depende de formatos propietarios (`.axm`, `.bpack`) y de un runtime especifico (`axiom0_infer.py`) ademas de una herramienta externa en Rust (Babelea), lo que incrementa la complejidad de despliegue y el riesgo de mantenimiento.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de componentes con licencias propias (Babelea MIT) y del modelo base debe verificarse antes de produccion.
- Los idiomas soportados se limitan a ingles, japones y multilingue sin detalle de cobertura; el espanol no se menciona explicitamente.
- El contexto de 256K tokens es el del modelo base y no se indica si el adaptador fue entrenado con secuencias de esa longitud.
- Las capacidades de tool calling, function calling y agentes multi-paso no estan documentadas de forma explicita.

## Enlaces

- Hugging Face: https://huggingface.co/Negix/AXIOM-0-27B
- GitHub del proyecto: https://github.com/heynegix/AXIOM-0
- Babelea (repositorio de la memoria estructurada): https://github.com/Babelea/Babelea
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
