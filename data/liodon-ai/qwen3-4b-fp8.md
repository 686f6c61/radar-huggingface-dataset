# liodon-ai/Qwen3-4B-FP8

## Resumen

Qwen3-4B-FP8 es una cuantización en FP8 del modelo Qwen/Qwen3-4B, publicada por Liodon AI. Se trata de una conversión de los pesos originales (8,0 GB en BF16) a FP8 E4M3 (4,4 GB), manteniendo la arquitectura y el comportamiento del modelo base. El objetivo es reducir el uso de memoria y aumentar el throughput en inferencia sin reentrenar ni recalibrar el modelo, ya que el esquema FP8_DYNAMIC no requiere dataset de calibración.

El modelo base Qwen3-4B es un transformer decoder-only de 4.022 millones de parámetros desarrollado por el equipo Qwen (Alibaba). Está orientado a generación de texto, razonamiento, código y conversación, e incluye modo de razonamiento con etiquetas think. Esta versión cuantizada es relevante para despliegues en producción con vLLM, TGI o SGLang sobre GPUs con compute capability ≥ 8,9 (Ada, Hopper o Blackwell), donde FP8 aporta ventajas reales de memoria y velocidad.

La ficha se centra en la versión cuantizada; los detalles de arquitectura y entrenamiento provienen del modelo base Qwen3-4B, del cual esta publicación es una conversión directa de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado a FP8 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | FP8 E4M3, esquema FP8_DYNAMIC (pesos per-channel, activaciones per-token); lm_head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers, vLLM, TGI y SGLang |

## Arquitectura y entrenamiento

La publicacion es una cuantizacion, no un modelo entrenado desde cero. El modelo base Qwen3-4B es un transformer decoder-only denso de 4.022 millones de parametros. La conversion se realizo con llm-compressor usando el esquema FP8_DYNAMIC: los pesos se convierten a FP8 (E4M3) por canal de forma anticipada y las activaciones se cuantizan dinamicamente por token en tiempo de inferencia. Al no requerir dataset de calibracion, los pesos cuantizados son esencialmente una conversion directa de los originales, sin sesgo introducido por un conjunto de calibracion. La capa lm_head se deja sin cuantizar por su impacto desproporcionado en la calidad frente a su tamano reducido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base en la informacion proporcionada; esos datos corresponden a la model card de Qwen/Qwen3-4B. El modelo base incluye modo de razonamiento con etiquetas think, segun la practica habitual de la familia Qwen3.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-4B.
- Razonamiento con modo thinking (etiquetas think) y modo sin razonamiento, segun el modelo base.
- Generacion de codigo y resolucion de problemas matematicos, capacidades propias de la familia Qwen3.
- Soporte de tool calling / function calling (capacidad del modelo base; no verificada en la model card de esta cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Inferencia acelerada en FP8 sobre GPUs Ada/Hopper/Blackwell, con menor huella de memoria (4,4 GB frente a 8,0 GB).
- Compatibilidad con vLLM, TGI y SGLang mediante el formato compressed-tensors.

## Casos de uso

- Servicio de chat en produccion: desplegar con `vllm serve liodon-ai/Qwen3-4B-FP8` para atender conversaciones multi-turno con menor uso de VRAM que la version BF16, permitiendo mas replicas por GPU.
- Asistente de codigo en IDE: el modelo base esta orientado a generacion de codigo; la version FP8 reduce el coste por token en GPUs Ada como la L4 o la RTX 4090.
- Razonamiento por lotes (batch reasoning): procesar tareas de matematicas o logica con el modo thinking en pipelines offline, aprovechando el mayor throughput de FP8.
- Backend de agentes con tool calling: integrar el modelo en frameworks de agentes que requieran function calling, sirviendolo con vLLM o SGLang para baja latencia.
- Prototipado en estaciones de trabajo: ejecutar el modelo en una RTX 40-series con 8-12 GB de VRAM, ya que los pesos FP8 ocupan 4,4 GB y dejan margen para KV cache.
- Evaluacion comparativa de cuantizaciones: usar esta version como referencia FP8 frente a otras cuantizaciones (INT8, AWQ, GPTQ) del mismo modelo base para medir degradacion de calidad.
- Despliegue en TGI dentro de Kubernetes: lanzar el contenedor oficial de TGI con `--model-id liodon-ai/Qwen3-4B-FP8` para entornos con GPUs L40S o H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,4 GB solo para pesos; con KV cache y overhead de runtime, se recomienda un minimo de 8 GB para contextos moderados.
- GPUs recomendadas: NVIDIA con compute capability ≥ 8,9 para ejecucion FP8 nativa: RTX 40-series (4090, 4080), L4, L40S, H100, H200, B100/B200/GB10.
- GPUs consumer: cabe en RTX 4090 y RTX 4080 (16 GB). En GPUs anteriores a Ada, vLLM/TGI dequantizan a un formato superior, perdiendo la ventaja de velocidad y memoria.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/Qwen3-4B-FP8`), TGI (contenedor oficial), SGLang (`--model-path liodon-ai/Qwen3-4B-FP8`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-FP8 (este) | 4.022 M | no disponible | FP8 E4M3 dinamica | other | Hugging Face |
| Qwen/Qwen3-4B (base) | 4.022 M | no disponible | BF16 | other | Hugging Face |
| Otras cuantizaciones de Qwen3-4B | 4.022 M | no disponible | INT8/INT4 segun autor | segun autor | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other"; es necesario consultar los terminos del modelo base Qwen/Qwen3-4B antes de un uso comercial.
- La cuantizacion FP8 puede introducir una ligera degradacion de calidad frente al modelo BF16; no se han publicado evaluaciones que la cuantifiquen.
- En GPUs con compute capability inferior a 8,9, el runtime dequantiza el modelo y se pierden las ventajas de memoria y velocidad.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones idiomaticas especificas de esta publicacion; deben evaluarse sobre el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de la calidad de la conversion.
- La model card no documenta la longitud de contexto efectiva ni los idiomas soportados de esta version cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liodon-ai/Qwen3-4B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Herramienta de cuantizacion (llm-compressor): https://github.com/vllm-project/llm-compressor
- Perfil del autor: https://huggingface.co/liodon-ai
