# CrowBe/Muse-Glimmer-1.5-30B-pi-v2-lora

## Resumen

Muse-Glimmer-1.5-30B-pi-v2-lora es un adaptador LoRA de PEFT publicado por CrowBe que especializa el modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` para actuar como agente de programacion dentro del harness Pi Coding Agent (`pi`). El modelo base combina un LM denso de 27,8B parametros activos con un codificador de vision ViT-G/14 de unos 1,8B, hasta un total de 29,6B parametros. El adaptador se ha entrenado con SFT de solo respuesta y una politica de razonamiento `dual`: razonamiento `high` conciso emparejado con llamadas a herramientas directas en modo `low`, con el objetivo de reducir la friccion de tool calling y el consumo de tokens en hardware local Apple Silicon.

El adaptador ocupa 0,2 GB en el repositorio (safetensors de PEFT) y se distribuye tambien como LoRA GGUF F16 independiente para apilarse sobre el GGUF QAD INT4-Q4_K oficial de Meta. La relevancia practica es acotada pero concreta: permite ajustar el comportamiento agentico de un modelo de 30B sin reentrenar el modelo base, manteniendo intactos el grid de cuantizacion INT4, el encoder de vision/video y la decodificacion especulativa DFlash-2 del base. Los pesos de vision permanecieron congelados durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (LM denso + ViT-G/14 de vision), adaptado mediante LoRA |
| Parametros totales | 29,6B (modelo base: LM denso + ~1,8B ViT-G/14) |
| Parametros activos | 27,8B (texto denso; no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens en ejemplo de servicio con llama.cpp; `max_seq_length` de entrenamiento 6.144 |
| Tipos de cuantizacion | Base QAD INT4-Q4_K (GGUF oficial); adaptador F16 (GGUF LoRA); entrenamiento en 4-bit MLX QLoRA; exportacion PEFT en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) y GGUF (LoRA F16 independiente) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `Muse-Glimmer-1.5-30B`, que consta de un LM denso de 27,8B parametros activos y un ViT-G/14 de vision de aproximadamente 1,8B. El base emplea pesos con cuantizacion consciente (QAD) en la variante GGUF INT4-Q4_K, incorpora un encoder multimodal `mmproj` para vision y video y admite decodificacion especulativa DFlash-2 mediante un drafter separado. La LoRA se ha entrenado con precision 4-bit MLX QLoRA sobre Apple Mac Studio (M1 Max, 64 GiB de RAM unificada, pico de 29,6 GiB) y se ha exportado a PEFT en bfloat16.

La configuracion LoRA usa `r=16`, `lora_alpha=32`, `lora_dropout=0.0` y modulos objetivo limitados al bloque de lenguaje: `model.language_model.layers.\d+.(self_attn.(q_proj|k_proj|v_proj|o_proj|gate_proj)|mlp.(gate_proj|up_proj|down_proj))`. El entrenamiento emplea enmascarado de perdida sobre respuestas (response-only), con partes de instruccion `<|start|>user<|message|>`, `<|start|>tool`, `<|start|>developer<|message|>` y `<|start|>system<|message|>`, y respuesta `<|start|>assistant`. El dataset consta de 637 filas de entrenamiento y 115 de validacion, 40 pasos con acumulacion de gradiente 8, optimizador AdamW (MLX), `lr=2e-05`, planificador de coseno y longitud maxima de secuencia de 6.144. Perdida final de entrenamiento 0,2957; perdida de evaluacion 0,2890. La plantilla de chat nativa `muse_glimmer` (`chat_template.jinja`) se mantiene sin modificar.

## Capacidades

- Generacion de texto conversacional y de codigo, con soporte de razonamiento en dos modos (`high` y `low`) mediante la politica `dual` entrenada.
- Tool calling / function calling orientado a agentes: las etiquetas think y los turnos de herramienta (`tool`, `developer`, `system`) estan contemplados en el enmascarado de entrenamiento.
- Razonamiento multi-paso y ejecucion agentica en entornos de programacion integrados (harness Pi Coding Agent).
- Capacidades multimodales heredadas del base: vision y video mediante el `mmproj` oficial, aunque los pesos de vision no se ajustaron en esta LoRA.
- Decodificacion especulativa DFlash-2 opcional si el build de llama.cpp la soporta.
- Multiidioma: no disponible (no se declaran idiomas en la model card).

## Casos de uso

- Automatizacion de tareas de programacion en local: el modelo actua como agente dentro de Pi Coding Agent en una estacion Apple Silicon de 64 GB, reduciendo la friccion y el consumo de tokens en comparacion con el base gracias al modo de razonamiento `low` emparejado con llamadas a herramientas directas.
- Asistente de refactorizacion y edicion de codigo multi-archivo: la ventana de hasta 65.536 tokens en servicio permite cargar contexto amplio de repositorio y emitir parches mediante function calling estructurado.
- Integracion en pipelines de CI/CD como revisor o generador de cambios: el adaptador se sirve con vLLM (`--enable-lora --lora-modules`) o llama.cpp (`--lora`) y responde por API compatible con OpenAI en `localhost:8000/v1`.
- Evaluacion comparativa de adaptadores sobre un mismo base: al ser un LoRA pequeno (0,2 GB) resulta util para medir efectos de ajustes especificos de comportamiento sin coste de reentrenamiento completo.
- Agentes con acceso a herramientas sobre documentos e imagenes: al conservarse el encoder `mmproj`, puede procesar capturas de pantalla o video junto con tool calling de texto (vision sin ajustar).
- Servicios de asistencia tecnica en entornos sin GPU: despliegue con llama.cpp usando el GGUF QAD INT4-Q4_K y la LoRA F16, con decodificacion especulativa DFlash-2 para mejorar latencia en equipos de memoria unificada.

## Benchmarks y rendimiento

Datos de la model card, evaluados localmente en Apple Mac Studio (M1 Max, 64 GB) con `gBench` y `thinking: true`, frente al base:

| Benchmark | Metrica | Base | Adaptado | Delta | Delta % |
|---|---|---:|---:|---:|---:|
| `eval:golden_set` | score | 1,50 | 1,50 | +0,00 | +0,0% |
| `eval:gorilla_apibench` | score | 66,67 | 66,67 | +0,00 | +0,0% |
| `eval:t_eval` | score | 82,81 | 86,49 | +3,68 | +4,4% |

No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el base en INT4-Q4_K requiere alrededor de 15-20 GB de memoria de pesos; el ejemplo oficial se sirve con 64 GB de memoria unificada en un M1 Max.
- GPU recomendadas: Apple Silicon de 64 GB unificados (M1 Max, M2/M3 Max o superiores) para el flujo de llama.cpp. En GPU dedicada, el base en INT4 exige 24 GB o mas; no se han publicado cifras concretas.
- Cabe en consumer GPU: si, en configuraciones INT4-Q4_K en tarjetas de 24 GB como RTX 4090; con bf16 (no cuantizado) no es viable en consumer.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora` sobre el GGUF QAD y, opcionalmente, `-md` para DFlash-2 y `--mmproj` para vision), vLLM (`--enable-lora --lora-modules pi-adapter=...`), PEFT/Transformers (`PeftModel`) y MLX para cargas de trabajo en Apple Silicon.
- Latencia y throughput: no disponibles; no se han publicado mediciones formales de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrowBe/Muse-Glimmer-1.5-30B-pi-v2-lora (este) | ~29,6B totales (adaptador LoRA ~0,2 GB) | Hasta 65.536 en llama.cpp; 6.144 en entrenamiento | t_eval 86,49; gorilla_apibench 66,67; golden_set 1,50 | Apache-2.0 | Safetensors PEFT y GGUF LoRA F16 |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,6B totales / 27,8B activos | No disponible | t_eval 82,81; gorilla_apibench 66,67; golden_set 1,50 | Apache-2.0 | HF y GGUF oficial QAD |
| CrowBe/Muse-Glimmer-1.5-30B-pi-v2-GGUF | Adaptador LoRA F16 | No disponible | no disponible | Apache-2.0 | GGUF LoRA F16 |
| Otros adaptadores LoRA para Pi Coding Agent | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la comparativa se limita a los artefactos publicados por el autor y el modelo base; no hay evidencia en la informacion disponible sobre otros modelos equivalentes de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere el base `meta-models/Muse-Glimmer-1.5-30B` y una build de llama.cpp con soporte de Muse Glimmer y de LoRA, o vLLM con PEFT.
- El dataset de entrenamiento es muy pequeno (637 filas de entrenamiento, 115 de validacion) y solo 40 pasos; las mejoras fuera de t_eval no se han demostrado.
- Los pesos de vision permanecieron congelados: el comportamiento multimodal puede heredar sesgos y capacidades del base sin ajuste a la tarea agentica.
- Los benchmarks se evaluaron en una unica maquina (M1 Max, 64 GB) con `gBench`; no hay resultados MMLU, HumanEval o GSM8K que permitan extrapolar a otros entornos.
- Riesgo de alucinacion no cuantificado; el modo `low` de razonamiento puede reducir la calidad reflexiva en tareas complejas.
- Idiomas soportados no declarados: no se garantiza un comportamiento equilibrado fuera del dominio ingles de entrenamiento.
- Licencia Apache-2.0 heredada del base, que permite uso comercial, aunque el amplio espacio de responsabilidad del autor no se detalla en la model card.
- Fecha de creacion del repositorio (23-12-2026) y actualizacion (25-12-2026): revision muy reciente, sin historial ampliado de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CrowBe/Muse-Glimmer-1.5-30B-pi-v2-lora
- Adaptador GGUF F16: https://huggingface.co/CrowBe/Muse-Glimmer-1.5-30B-pi-v2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de resultados (badge gBench): https://huggingface.co/CrowBe/Muse-Glimmer-1.5-30B-pi-v2-lora#results
