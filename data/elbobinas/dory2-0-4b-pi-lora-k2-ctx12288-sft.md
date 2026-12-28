# elbobinas/Dory2.0-4B-pi-lora-k2-ctx12288-sft

## Resumen

Dory2.0-4B-pi-lora-k2-ctx12288-sft es un adaptador LoRA publicado por el usuario elbobinas sobre el modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. Se distribuye como repositorio PEFT (formato safetensors) de 0,2 GB, con pipeline de text-generation y orientado a uso conversacional. Por el nombre del repositorio se deduce que se trata de un ajuste supervisado (SFT) con ventana de contexto configurada en 12.288 tokens, aunque la model card no documenta ni los datos ni el procedimiento.

El modelo resuelve, en principio, la especialización de un modelo base de 4.000 millones de parámetros de NVIDIA para tareas conversacionales de contexto largo mediante un adaptador de bajo rango, lo que permite cargarlo sobre los pesos originales en BF16 sin duplicar el almacenamiento completo. Es relevante para desarrolladores que quieran evaluar variantes comunitarias de la familia Nemotron/Dory con un coste de VRAM reducido y sin necesidad de reentrenar el modelo base.

No obstante, la información disponible es mínima: la model card es la plantilla por defecto de Hugging Face sin completar, con la mayoría de campos marcados como pendientes. Cualquier evaluación de calidad debe considerar esta ausencia de documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer base NVIDIA Nemotron-Labs-Dory2.0-4B-BF16 |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 12.288 tokens (segun el nombre del repositorio; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en BF16 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA generado con la librería PEFT (version 0.22.0 segun la model card) que se aplica sobre el modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. La arquitectura subyacente corresponde al transformer del modelo base de 4.000 millones de parámetros, pero la model card no detalla tipo de atención, dimensiones de capas, cabezas ni vocabulario.

El sufijo del nombre sugiere una etapa de SFT ("sft") con una longitud de contexto de 12.288 tokens ("ctx12288") y posiblemente un ajuste adicional ("k2"), pero no hay información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni hiperparámetros. La única referencia técnica explícita es la cita a arXiv:1910.09700 (Lacoste et al., 2019) en la plantilla de impacto ambiental.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Ajuste de estilo o tarea especifico mediante LoRA sobre el modelo base.
- Ventana de contexto potencialmente extendida a 12.288 tokens (segun el nombre del repositorio, sin confirmar).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Chat conversacional de proposito general: el adaptador se cargaria sobre el base Nemotron-Labs-Dory2.0-4B-BF16 con `PeftModel.from_pretrained` y serviria conversaciones multi-turno hasta el limite de contexto indicado en el nombre del repo.
- Prototipado de asistentes con contexto largo: si se confirma la ventana de 12.288 tokens, permitiria mantener historiales extensos o documentos medianos en la misma sesion.
- Evaluacion comparativa de adaptadores comunitarios: util para investigadores que quieran medir el efecto de un SFT LoRA frente al modelo base en tareas de dialogo.
- Despliegue ligero en entornos con VRAM limitada: al ser un adaptador de 0,2 GB, se puede servir con los pesos base en BF16 o cuantizados en un solo servidor.
- Generacion de respuestas en aplicaciones internas de bajo trafico: con 0 descargas y sin benchmarks, solo tiene sentido como prueba de concepto o experimento interno.
- Integracion en pipelines de transformers: al seguir el formato PEFT estandar, se puede cargar con `AutoModelForCausalLM` y `PeftModel` sin codigo personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en BF16 requiere aproximadamente 8-9 GB de VRAM; cuantizado a 8 bits baja a unos 4-5 GB y a 4 bits a unos 2,5-3 GB, aunque no se ofrece un adaptador cuantizado oficial.
- El adaptador LoRA ocupa 0,2 GB y se suma a los pesos base en memoria.
- GPU recomendadas: NVIDIA A100, H100 o L40S para servicio en produccion; RTX 4090 o RTX A6000 para desarrollo.
- Consumidor: cabe en GPUs de 8-12 GB (RTX 3060 Ti, RTX 3070, RTX 4060 Ti) si el base se carga en cuantizacion de 8 o 4 bits; en BF16 estricto necesitaria 10-12 GB (RTX 3080 12 GB o superior).
- Opciones de despliegue: transformers con PEFT es la via nativa. vLLM y TGI soportan LoRA dinamico sobre modelos compatibles, pero la compatibilidad con este modelo base no esta documentada. llama.cpp/Ollama requeririan fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| elbobinas/Dory2.0-4B-pi-lora-k2-ctx12288-sft | 4B (base) + LoRA | 12.288 (segun nombre) | No disponible | Hugging Face (0 descargas) | Adaptador comunitario sin documentacion |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | No disponible | No disponible | Hugging Face | Modelo base oficial del que deriva |
| Modelos de 3-4B comparables (p. ej. Qwen, Llama, Phi) | 3-4B | Variable | Variable | Hugging Face | Comparativa no detallada por falta de datos del modelo base |

## Limitaciones y advertencias

- Model card sin completar: no hay documentacion de datos, entrenamiento, evaluaciones ni usos previstos.
- Licencia no especificada: no se puede asumir uso comercial permitido; habria que consultar la licencia del modelo base de NVIDIA.
- Idiomas no declarados: se desconoce el soporte real multilingue.
- Riesgo de alucinacion y sesgos: sin evaluar ni documentar.
- Cero descargas y cero likes en Hugging Face: sin validacion externa de la comunidad.
- Contexto de 12.288 tokens inferido del nombre del repositorio, no confirmado por el autor.
- Al ser un adaptador PEFT, requiere el modelo base BF16 para funcionar; no es un checkpoint autonomo.
- No hay informacion sobre si el adaptador degrada capacidades generales del base.

## Enlaces

- Hugging Face: https://huggingface.co/elbobinas/Dory2.0-4B-pi-lora-k2-ctx12288-sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Cita de impacto ambiental (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
