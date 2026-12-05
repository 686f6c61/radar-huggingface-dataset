# AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-Abliterated-GGUF

## Resumen

Qwen3.8-27B-GDN-Super-RCO-Abliterated-GGUF es una cuantizacion GGUF de una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen3.8-27B, publicada por el usuario AntonDziuin. Parte del modelo base Qwen/Qwen3.8-27B, sobre el que se han fusionado un adaptador super (256 modulos) y un LoRA de RL SAPO de 28 ciclos (240 modulos GDN), y posteriormente se ha aplicado una tecnica de abliteracion con preservacion de norma y proyeccion biproyectada optimizada con Optuna TPE.

El modelo emplea una arquitectura hibrida de 64 capas que combina Gated DeltaNet (GDN) con atencion completa en una proporcion 3:1, lo que reduce el coste computacional de la atencion manteniendo capacidad de contexto. Cuenta con 26.895.998.464 parametros totales (aproximadamente 26,9B) y se distribuye en un unico archivo GGUF de 11,2 GiB a 3,5737 bits por peso, disenado para caber en GPUs de 16 GB de VRAM.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion de muy baja precision (3,57 bpw) con asignacion de precision mixta y una matriz de importancia recalibrada especificamente para la version abliterated, con el objetivo declarado de mantener una divergencia KL baja respecto al modelo en BF16. Es un ejemplo tecnico de post-entrenamiento agresivo (RL + abliteracion + cuantizacion) sobre una arquitectura de atencion hibrida poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 64 capas con Gated DeltaNet (GDN) + atencion completa en proporcion 3:1 |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF a 3,5737 bpw con asignacion de precision mixta; 96 puertas de recurrencia GDN fijadas en F32; 449 tensores en F32 de 851 totales |
| Idiomas soportados | Ingles y multilingue (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 64 capas que intercala bloques de Gated DeltaNet (atencion lineal con estado recurrente) y bloques de atencion completa en una proporcion 3:1, resultando en 48 capas GDN y 16 capas de atencion completa. El pipeline de construccion parte del modelo base Qwen/Qwen3.8-27B en BF16, fusiona en FP32 los 256 modulos del super-adapter (harness-hub/Qwen3.8-27B-super-adapter) y los 240 modulos LoRA de RL SAPO (gdn_s3_final.gguf) con escala 1.0, y redondea a BF16 para garantizar paridad bit a bit con el pipeline de fusion GGUF.

Sobre esa base se aplica la abliteracion "Hybrid Norm-Preserving Biprojected Optuna TPE (Variant C)" en BF16/FP32 antes de cuantizar. La proyeccion ortogonal se restringe a 128 matrices de escritura del flujo residual: 48 ssm_out (linear_attn.out_proj), 16 attn_output (self_attn.o_proj) y 64 ffn_down (mlp.down_proj). Las puertas de recurrencia GDN (ssm_alpha, ssm_beta, ssm_a, ssm_dt, ssm_conv1d, ssm_norm) y las proyecciones de entrada (attn_qkv, attn_gate, q/k/v) quedan intactas. Se usan particiones disjuntas verificadas por SHA-256 sobre mlabonne/harmful_behaviors (128 extraccion / 32 validacion / 64 test) y mlabonne/harmless_alpaca mas 40 prompts STEM/codigo (128 / 32 / 32). Las activaciones se extraen en modo No-Think y Think, se winsorizan al 0,5%/99,5% y se biproyectan (64/64 capas activas, error maximo de ortonormalidad 2,92e-6). La optimizacion Optuna TPE ejecuta 120 trials multivariantes bajo un tope estricto de divergencia KL de 0,07 nats en continuacion de 32 tokens contra BF16. Posteriormente se recalibra con una matriz de importancia abliterated de 496 tensores y se aplica asignacion de precision mixta DP-optima, fijando las 96 puertas de recurrencia GDN en F32 exacto.

## Capacidades

- Generacion de texto conversacional y razonamiento en dos modos: No-Think y Think (cadenas de razonamiento con etiquetas think).
- Generacion de codigo, con soporte declarado para tareas de coding.
- Razonamiento cientifico y de dominio STEM (la model card reporta resultados en GPQA).
- Soporte de agentes y razonamiento multi-paso (etiquetas agents, reasoning).
- Tool calling / function calling: inferido de las etiquetas agents y endpoints_compatible, aunque no se detalla el esquema en la informacion disponible.
- Capacidades multilingues segun las etiquetas del repositorio.
- Modo "abliterated"/uncensored: se ha eliminado el comportamiento de rechazo mediante proyeccion ortogonal, con una tasa de rechazo reportada del 6,25% (frente al 96,88% del baseline).
- Compatibilidad con decodificacion especulativa (etiqueta dflash, speculative-decoding).
- Inferencia via llama.cpp por el formato GGUF.

## Casos de uso

- Despliegue en GPU de consumo: el archivo de 11,2 GiB a 3,5737 bpw cabe en GPUs de 16 GB de VRAM, lo que permite ejecutar un modelo de 26,9B en hardware de gama alta de consumo con llama.cpp.
- Generacion de codigo en pipelines locales: el modelo soporta tareas de coding y puede integrarse en flujos de trabajo de asistencia a programacion ejecutados en estaciones de trabajo sin GPU de datacenter.
- Razonamiento cientifico asistido: los resultados reportados en GPQA (74,24%) lo hacen adecuado para tareas de preguntas y respuestas de dominio STEM donde se requiere razonamiento multi-paso.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated con metricas de rechazo documentadas, sirve como caso de estudio para analizar el efecto de la eliminacion de rechazo sobre el comportamiento del modelo.
- Prototipado de agentes con tool calling: la compatibilidad con endpoints y las etiquetas de agentes permiten usarlo en bucles de razonamiento multi-paso, con la cautela de validar el esquema de herramientas en produccion.
- Evaluacion de tecnicas de cuantizacion: la documentacion de precision mixta, matriz de importancia y divergencia KL lo convierte en referencia para estudiar el impacto de cuantizaciones agresivas en arquitecturas hibridas.
- Experimentacion con decodificacion especulativa: la etiqueta dflash sugiere soporte para tecnicas de aceleracion de inferencia que pueden probarse sobre este checkpoint.

## Benchmarks y rendimiento

Los datos disponibles en la model card son limitados y se refieren a metricas internas del pipeline de abliteracion y cuantizacion, no a una suite completa de benchmarks publicos.

| Metrica | Valor reportado |
|---|---|
| GPQA (baseline parent RCOv4) | 74,24% |
| HumanEval+ (baseline parent RCOv4) | 91,46% |
| Tasa de rechazo dual-mode (held-out) | 6,25% (vs 96,88% baseline) |
| Tasa de rechazo No-Think | 1,56% |
| Tasa de rechazo Think | 10,94% |
| Degradacion | 0,0% |
| Divergencia KL BF16 (held-out, 32 tokens) | 0,0095 nats |
| Divergencia KL BF16 (validacion, 32 tokens) | 0,0050 nats |
| Tamano del archivo | 11,200 GiB (3,5737 bpw) |

La model card indica que la evaluacion completa de abliteracion sobre 962 prompts esta "pendiente". La suite canonica de benchmarks de 7 modelos (6.734 prompts, 0 errores) se referencia en el repositorio del modelo padre no abliterated, no en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,2 GiB para los pesos, mas overhead de contexto y cache KV; con 16 GB de VRAM se dispone de margen para contexto moderado.
- GPU recomendadas: RTX 4080/4090 (16-24 GB), RTX 3090 (24 GB), A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (por ejemplo RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp (formato nativo GGUF); Ollama y otros frontends basados en llama.cpp son compatibles por formato, aunque no se confirman explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-GDN-Super-RCO-Abliterated-GGUF (este) | 26,9B | No disponible | Apache 2.0 | GGUF | Abliterated, 3,5737 bpw, 11,2 GiB |
| Qwen3.8-27B-GDN-Super-RCO-GGUF (padre) | 26,9B | No disponible | Apache 2.0 | GGUF | Version estandar no abliterated, RCOv4-DP-11,2GiB |
| Qwen/Qwen3.8-27B (base) | 26,9B | No disponible | Apache 2.0 | safetensors | Modelo base sin post-entrenamiento ni cuantizar |

Las alternativas de otros desarrolladores con arquitectura hibrida GDN comparable no estan disponibles en la informacion proporcionada, por lo que no se incluye una comparativa de rendimiento cruzada.

## Limitaciones y advertencias

- El modelo ha sido abliterated, lo que elimina los mecanismos de rechazo y puede producir contenido que el modelo base rechazaria; no es adecuado para despliegues sin moderacion externa.
- La tasa de rechazo en modo Think (10,94%) es notablemente superior a la de No-Think (1,56%), lo que indica que el razonamiento interno conserva cierta tendencia a rechazar.
- La evaluacion completa de abliteracion sobre 962 prompts esta pendiente, por lo que las metricas de rechazo son parciales.
- La cuantizacion a 3,5737 bpw es muy agresiva; aunque la divergencia KL reportada es baja (0,0095 nats held-out), puede haber degradacion en tareas no cubiertas por la validacion.
- No se dispone de informacion sobre longitud de contexto soportada, sesgos conocidos ni datos de entrenamiento detallados mas alla del pipeline de post-entrenamiento.
- La model card esta mayoritariamente en ingles y las capacidades multilingues no estan cuantificadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un publicador individual; la validacion externa es practicamente inexistente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen y de los adaptadores utilizados antes de un uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-Abliterated-GGUF
- Modelo padre no abliterated: https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Dataset de comportamientos daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de comportamientos benignos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp: https://github.com/ggml-org/llama.cpp
