# BombyxNetwork/DeepSeek-R1-Qwen-14B-bombyx

## Resumen

BombyxNetwork/DeepSeek-R1-Qwen-14B-bombyx es una variante calibrada para int7 de DeepSeek-R1-Distill-Qwen-14B, un modelo de razonamiento de 14.770.033.664 parámetros derivado del Qwen2-14B y destilado a partir de DeepSeek-R1. Lo publica BombyxNetwork con licencia MIT y pesos exportados en BF16 mediante `safetensors`, aplicando SmoothQuant y un proceso de QAT-LoRA fusionado en las capas lineales estándar.

El modelo está pensado para su uso en un protocolo PoUW (proof of useful work) con cuantización simétrica int7 por fila en el rango `[-63, 63]`, sin sobrecarga en tiempo de ejecución: 336 de 336 capas lineales son minables según la model card. La calibración reduce el KL medio frente a int7 sin calibrar de 0,079182 a 0,029603 (reducción del 62,61 %) y eleva el `top1_match` del 63,771 % al 71,228 %, lo que resulta relevante para despliegues con requisitos estrictos de memoria y verificación de cómputo.

Se trata de un repositorio recién creado (0 descargas, 0 likes en el momento de la consulta) de 29,6 GB, por lo que conviene tratarlo como un artefacto experimental orientado a cuantización y verificación de trabajo útil más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2), destilado de razonamiento |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int7 simétrico por fila (`[-63, 63]`) con SmoothQuant (`alpha=0.4`, `alpha_down=0.5`) y QAT-LoRA; pesos exportados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (BF16) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-14B |
| Capas lineales PoUW-minables | 336/336 según la model card |
| Tamaño del repositorio | 29,6 GB |

## Arquitectura y entrenamiento

La base es DeepSeek-R1-Distill-Qwen-14B, un transformer Qwen2 destilado a partir de DeepSeek-R1 para tareas de razonamiento. Sobre esa base, BombyxNetwork aplica dos fases: primero SmoothQuant con `alpha=0.4` y `alpha_down=0.5`, plegando 288 proyecciones y manteniendo una invarianza BF16 con KL de 0,000897; después un QAT-LoRA de 3,00 millones de tokens (3064 secuencias) con rango 64, `lora_alpha=128.0` y `argmax_weight=0.25`, fusionado en parámetros estándar `nn.Linear` y `RMSNorm` para no introducir sobrecarga en inferencia.

Los pesos resultantes se exportan como `safetensors` BF16 estándar, por lo que el modelo es compatible con el ecosistema HuggingFace sin capas personalizadas. La model card informa del SHA-256 del `safetensors` resultante: `43675864db420ed2657cc2e27faf296040e081569cd814e81d347f8abb9ab476`. El objetivo técnico declarado es producir pesos listos para ejecutar en int7 con menor degradación de calidad tras la calibración.

## Capacidades

- Generación de texto y razonamiento multi-paso heredados del destilado de DeepSeek-R1-Distill-Qwen-14B.
- Razonamiento explícito mediante etiquetas think, según el linaje DeepSeek-R1 indicado por el modelo base.
- Resolución de problemas matemáticos y lógicos (capacidad esperada del modelo base; sin cifras propias publicadas en la model card).
- Generación y comprensión de código (capacidad esperada del modelo base; no hay benchmarks propios en la información disponible).
- Ejecución con cuantización int7 simétrica por fila y verificación PoUW de las capas lineales.
- Integración directa con bibliotecas HuggingFace al usar formatos estándar `safetensors` y operadores estánndar (`nn.Linear`, `RMSNorm`).
- Soporte de tool calling y uso de agentes: no confirmado en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Razonamiento matemático en entornos con memoria limitada: usar la variante int7 calibrada para ejecutar el modelo en GPU con 7 bits en lugar de BF16, manteniendo un `top1_match` del 71,228 % en la calibración informada.
- Verificación de trabajo útil (PoUW): integrar las 336 capas lineales minables en protocolos que requieran comprobar cómputo verificable asociado a inferencia real.
- Investigación en cuantización y QAT: emplear el modelo como referencia reproducible para comparar SmoothQuant + QAT-LoRA frente a int7 sin calibrar, usando las métricas KL y `top1_match` publicadas.
- Asistentes de resolución de problemas con explicación paso a paso: aprovechar el comportamiento de razonamiento destilado de R1 y las etiquetas think para tareas de trazado de razonamiento.
- Generación de código asistida en entornos locales: desplegar el modelo en un servidor con GPU de 24–48 GB en formato int7 para autocompletado y explicación de código.
- Evaluación de pipelines de conversión de pesos: usar los `safetensors` BF16 resultantes como entrada de herramientas de cuantización posteriores (por ejemplo, GGUF o engines específicos).
- Prototipado de agentes en investigación: aprovechar la licencia MIT para experimentar con el modelo en cadenas de razonamiento y herramientas, siempre que se verifique el soporte real de function calling.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. Sí incluye métricas de calibración de la cuantización int7:

| Configuración | mean_kl | top1_match |
|---|---|---|
| int7 sin calibrar | 0,079182 | 63,771 % |
| SmoothQuant int7 (0.40/0.50) | 0,029603 | 71,228 % |
| QAT-LoRA (3,00 M tokens, rank 64, fusionado en BF16) | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 29,5 GB solo de pesos (14.770.033.664 parámetros × 2 bytes), más caché KV y activaciones.
- VRAM estimada en int7: alrededor de 13 GB solo de pesos, más estado asociado a KV y activaciones.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para BF16 con contexto amplio; para int7 caben en GPUs de 24 GB como RTX 4090 o L4 (sujeto a longitud de contexto).
- GPU consumer: sí cabe en RTX 4090 (24 GB) y en GPUs de 24 GB con cuantización int7. En BF16 no cabe en GPUs consumer de 24 GB sin cuantización adicional u offload.
- Opciones de despliegue: Transformers con PyTorch/Safetensors; vLLM o TGI si el kernel int7 está soportado; llama.cpp/Ollama requerirían conversión a GGUF (no disponible en el repo). SmoothQuant no añade sobrecarga en runtime según la model card.
- Latencia y throughput: no disponibles; el repositorio es nuevo (0 descargas) y no publica mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BombyxNetwork/DeepSeek-R1-Qwen-14B-bombyx | 14,77 B | No disponible | MIT | Repositorio recién creado, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,77 B | No disponible | MIT (según card del derivado) | Modelo base oficial en Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | No disponible | MIT (según el linaje) | Modelo oficial, menor tamaño |
| DeepSeek-R1-Distill-Qwen-32B | 32 B | No disponible | MIT (según el linaje) | Modelo oficial, mayor capacidad |

No se dispone de datos comparativos de benchmarks para esta variante frente a los modelos de la misma familia; los únicos datos cuantitativos disponibles son las métricas de calibración int7 indicadas arriba.

## Limitaciones y advertencias

- Repositorio experimental: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación comunitaria.
- La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la calidad real del destilado ajustado no está documentada.
- Riesgo de alucinación y errores de razonamiento propio de los modelos destilados a partir de R1; no hay datos que cuantifiquen el impacto del QAT-LoRA sobre este aspecto.
- La mejora de calibración se mide solo con KL y `top1_match`, no con métricas de tarea final; puede no reflejar el comportamiento en generaciones largas.
- Idiomas soportados no disponibles en la ficha del Hub; conviene verificar cobertura multilingüe antes de usarlo en producción.
- Contexto máximo no disponible; no se puede planificar el uso con prompts largos sin consultar la configuración del modelo base.
- Compatibilidad de kernels int7 limitada: el modelo se exporta en BF16 y el uso de int7 requiere herramientas externas (por ejemplo, engines que soporten el esquema simétrico por fila `[-63, 63]`).
- Al ser una derivación con licencia MIT del modelo base, el cumplimiento de licencias debe verificarse también en el modelo original.
- Sobreajuste específico al dominio de calibración (3,00 M tokens): puede perder calidad en tareas muy alejadas de ese conjunto.

## Enlaces

- Hugging Face: https://huggingface.co/BombyxNetwork/DeepSeek-R1-Qwen-14B-bombyx
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Paper de SmoothQuant: referencia general a https://arxiv.org/abs/2211.10438 (no enlazado en la model card)
- Otros enlaces (repos, demos, papers de QAT-LoRA o del protocolo PoUW): no disponibles en la información proporcionada.
