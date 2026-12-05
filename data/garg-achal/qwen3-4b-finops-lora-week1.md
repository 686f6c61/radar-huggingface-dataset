# garg-achal/qwen3-4b-finops-lora-week1

## Resumen

qwen3-4b-finops-lora-week1 es un adaptador LoRA de PEFT construido sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario garg-achal en el marco del programa Applied AI Foundry (v4.0) vinculado a curons.org. El adaptador se entrena para generar informes deterministas de diagnostico FinOps orientados a dimensionamiento de GPU empresarial, cuellos de botella de KV-cache y optimizacion de serving con vLLM, emitidos bajo la etiqueta `[FINOPS_AUDIT_REPORT]`.

El interes tecnico del checkpoint no reside en su rendimiento de tarea, sino en la documentacion exhaustiva del analisis espectral mediante descomposicion en valores singulares (SVD) tanto de los pesos base de la capa 18 como de la actualizacion de bajo rango del adaptador. El autor reporta que la actualizacion LoRA modifica unicamente entre el 0,15 % y el 0,28 % de la norma de Frobenius de los pesos base, lo que constituye una caracterizacion cuantitativa poco habitual en adaptadores publicados.

Se trata de un experimento de laboratorio de primer sprint: 15 pasos de SFT sobre un Apple M4 de 24 GB de memoria unificada, sin benchmark de tarea publicado. El propio autor lo describe como una primera aproximacion y anuncia como siguiente paso una version QLoRA con cuantizacion W4A16 para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-4B |
| Parametros totales | Adaptador LoRA con r=8, alpha=16; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B; no especificada en la model card) |
| Tipos de cuantizacion | No disponible en este checkpoint; el autor anuncia una version W4A16 en garg-achal/qwen3-4b-finops-w4a16-vllm |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 y alpha 16 sobre los modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de MLP (`gate_proj`, `up_proj`, `down_proj`) del modelo Qwen3-4B. El entrenamiento se realizo con Hugging Face transformers v5, peft y trl.SFTTrainer sobre hardware Apple M4 con 24 GB de memoria unificada, en precision bfloat16 mediante el backend MPS de PyTorch. La convergencia reportada va de una perdida SFT inicial de 3,8433 a una final de 2,0771 en 15 pasos, un regimen de entrenamiento muy corto.

La innovacion documentada es el analisis de "weight surgery": el autor publica el espectro de valores singulares de los pesos base de la capa 18 (por ejemplo, valor singular principal de 9,465 en `q_proj` con forma 4096x2560, y energia espectral top-8 del 6,24 %) y de la actualizacion del adaptador. La norma de Frobenius de la actualizacion oscila entre 0,09817 (`k_proj`) y 0,31559 (`gate_proj`), con rango verificado de 8 en todos los modulos, lo que confirma que el adaptador satura el rango configurado. No se documenta composicion del dataset, numero de tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Generacion de informes estructurados de diagnostico FinOps bajo la etiqueta `[FINOPS_AUDIT_REPORT]`.
- Razonamiento tecnico sobre dimensionamiento de GPU, cuellos de botella de KV-cache y optimizacion de serving con vLLM.
- Telemetria de espectro SVD de pesos base y de actualizaciones de bajo rango.
- Conserva las capacidades del modelo base Qwen3-4B (generacion de texto, codigo, matematicas y modo de razonamiento con etiquetas think), aunque el adaptador no las refuerza de forma especifica.
- Soporte de tool calling y function calling: heredado del modelo base, no validado en este adaptador.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en este checkpoint.
- Capacidades multilingues: no documentadas para el adaptador.

## Casos de uso

- Auditoria de costes de inferencia: el adaptador genera informes estructurados que estiman el impacto de la configuracion de GPU y del tamaño de KV-cache en el coste por token de un despliegue concreto.
- Revision de configuraciones de vLLM: dado un fichero de configuracion de serving, el modelo produce un diagnostico con recomendaciones sobre `max_model_len`, `gpu_memory_utilization` y grado de paralelismo de tensor.
- Analisis de espectro de adaptadores propios: el formato de telemetria SVD documentado sirve de plantilla para comparar la magnitud relativa de actualizaciones LoRA entre experimentos.
- Prototipado rapido en estaciones Apple Silicon: al entrenarse con MPS en 24 GB, el flujo completo es reproducible en un MacBook con M4, sin GPU dedicada.
- Educacion y formacion interna: el checkpoint y su model card funcionan como material didactico sobre LoRA, rango efectivo y descomposicion espectral de pesos.
- Base para experimentos de merging y weight surgery: la cuantificacion de la norma relativa de la actualizacion permite estudiar tecnicas de fusion de adaptadores o de poda de componentes de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe benchmark de tarea y solo reporta la curva de perdida SFT (3,8433 a 2,0771 en 15 pasos). Los unicos datos cuantitativos son las metricas espectrales de la capa 18:

| Modulo | Norma de Frobenius de la actualizacion | Actualizacion relativa | Valor singular principal |
|---|---|---|---|
| `self_attn.q_proj` | 0,19809 | 0,2721 % | 0,15251 |
| `self_attn.k_proj` | 0,09817 | 0,2779 % | 0,06768 |
| `self_attn.v_proj` | 0,10558 | 0,2666 % | 0,09297 |
| `self_attn.o_proj` | 0,16738 | 0,2369 % | 0,13356 |
| `mlp.gate_proj` | 0,31559 | 0,2717 % | 0,2168 |
| `mlp.up_proj` | 0,31411 | 0,2726 % | 0,21712 |
| `mlp.down_proj` | 0,17051 | 0,1526 % | 0,11922 |

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,1 GB en el repositorio; el coste real de inferencia lo determina el modelo base Qwen3-4B.
- VRAM estimada para el modelo base en bfloat16: en torno a 8 GB de pesos, mas overhead de activaciones y KV-cache; el autor lo ejecuto en 24 GB de memoria unificada en un Apple M4.
- GPU recomendadas: cualquier GPU consumer con 12 GB o mas para bfloat16 (RTX 4070 Ti Super, RTX 4080, RTX 4090); A100 o H100 para despliegues concurrentes.
- Cabe en GPU consumer: si, con cuantizacion del modelo base (GGUF Q4/Q5) o en bfloat16 en tarjetas de 12-16 GB.
- Opciones de despliegue: transformers + peft (validado), llama.cpp u Ollama fusionando el adaptador en el base, vLLM tras fusion de pesos (el autor anuncia una variante W4A16 especifica para vLLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| garg-achal/qwen3-4b-finops-lora-week1 | LoRA r=8 sobre Qwen3-4B | No disponible | Adaptador FinOps con telemetria SVD | Apache 2.0 | Hugging Face, 58 descargas |
| Qwen/Qwen3-4B | 4B | Especificado en la model card del base (no incluido aqui) | Modelo base generalista | Apache 2.0 | Hugging Face |
| garg-achal/qwen3-4b-finops-w4a16-vllm | LoRA sobre Qwen3-4B | No disponible | Version QLoRA W4A16 para vLLM | No disponible | Anunciado por el autor, no verificado |

No se dispone de informacion sobre otros adaptadores FinOps comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento de solo 15 pasos SFT: no hay evidencia de que el adaptador generalice fuera de la distribucion exacta de ejemplos de entrenamiento.
- Ausencia total de benchmarks de tarea: no se puede afirmar calidad ni fiabilidad del formato `[FINOPS_AUDIT_REPORT]` en produccion.
- Riesgo alto de alucinacion en cifras de costes, dimensionamiento de GPU y recomendaciones de configuracion, ya que el modelo no tiene acceso a telemetria real.
- La model card no documenta composicion del dataset, idiomas ni sesgos; no se puede evaluar su comportamiento multilingue.
- Los informes de auditoria generados no deben usarse como unica fuente para decisiones de capacidad o presupuesto sin validacion humana.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y limitaciones del modelo base Qwen3-4B.
- El checkpoint es un experimento de laboratorio de un unico autor; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/garg-achal/qwen3-4b-finops-lora-week1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante anunciada: https://huggingface.co/garg-achal/qwen3-4b-finops-w4a16-vllm
- Proyecto Applied AI Foundry: https://curons.org
- Perfil del autor: https://huggingface.co/garg-achal
