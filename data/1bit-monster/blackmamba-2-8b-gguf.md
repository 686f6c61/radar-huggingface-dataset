# 1bit-MONSTER/BlackMamba-2.8B-GGUF

## Resumen

BlackMamba-2.8B-GGUF es una conversión al formato GGUF del modelo base Zyphra/BlackMamba-2.8B, publicada por el usuario 1bit-MONSTER. El modelo original, desarrollado por Zyphra, emplea una arquitectura híbrida que combina capas Mamba-1 (modelo de espacio de estados) con capas de mezcla de expertos (MoE) de tipo Switch, con enrutador sigmoide top-1 con sesgo y expertos GELU con compuerta. Esta conversión permite ejecutar el modelo en infraestructura basada en llama.cpp, algo que el repositorio upstream de llama.cpp no soporta de forma nativa.

El paquete incluye pesos cuantizados y una validación numérica frente al código PyTorch original de Zyphra. Con 2.783.213.584 parámetros totales y un tamaño de repositorio de 4,6 GB, el modelo está pensado para inferencia local en GPUs de consumo y estaciones de trabajo con aceleración Vulkan. La licencia Apache 2.0 se hereda del modelo base.

Es relevante porque demuestra la viabilidad de portar arquitecturas SSM híbridas con MoE a ecosistemas de inferencia ligeros, y porque documenta con transparencia el proceso de cuantización, incluyendo métricas de divergencia KL frente a BF16. Se trata de un modelo base, no ajustado para diálogo, orientado a continuación de texto y evaluación de arquitecturas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas Mamba-1 (SSM) alternadas con Switch MoE (enrutador sigmoide top-1 con sesgo, expertos GELU con compuerta) |
| Parametros totales | 2.783.213.584 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (recomendada), IQ4_XS con imatrix; otras cuantizaciones nominales (Q6_K, IQ2, IQ3) degradan a otros formatos en esta arquitectura |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base BlackMamba-2.8B de Zyphra combina capas Mamba-1, un modelo de espacio de estados con complejidad lineal en la longitud de secuencia, con capas de mezcla de expertos tipo Switch. El enrutador utiliza una función sigmoide con sesgo para seleccionar top-1 experto, y cada experto aplica una GELU con compuerta. Esta combinación busca reducir el coste computacional del mecanismo de atención tradicional manteniendo capacidad de modelado.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión GGUF fue realizada por 1bit-MONSTER mediante un conversor propio integrado en su fork de llama.cpp (rama `1bit/vulkan-upstream`), que añade un kernel Vulkan para el escaneo Mamba-1. La validación reportada indica que el port coincide con el código PyTorch de Zyphra en FP32 sobre CPU en 96 de 96 posiciones con teacher forcing para BlackMamba-1.5B; el modelo de 2.8B no fue validado de forma independiente con teacher forcing. La perplejidad en wikitext-2 (60 fragmentos de 512 tokens, Q8_0 sobre Vulkan) es de 15,28 ± 0,34.

## Capacidades

- Generación de texto y continuación de texto: es un modelo base, no un modelo de chat ajustado por instrucciones.
- Razonamiento y modelado de lenguaje general, derivado de su entrenamiento como modelo de lenguaje.
- Procesamiento de secuencias largas con coste lineal gracias a las capas Mamba-1.
- Capacidad de mezcla de expertos con activación top-1, lo que reduce el cómputo por token.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de arquitecturas SSM híbridas: investigadores pueden ejecutar el modelo en local para comparar el comportamiento de capas Mamba-1 con MoE frente a transformers convencionales, usando los GGUF publicados y el fork de llama.cpp.
- Generación de texto en local sobre GPU de consumo: con Q8_0 (2831 MiB) o IQ4_XS (1542 MiB), el modelo cabe en GPUs con 8 GB o más y permite experimentar con continuación de texto sin infraestructura en la nube.
- Benchmarking de kernels Vulkan: el fork incluye un kernel de escaneo Mamba-1 para Vulkan, útil para medir rendimiento en硬件 como Strix Halo (Radeon 8060S), donde se reportan 229 tok/s en decodificación con Q8_0.
- Estudio de cuantización: el repositorio documenta métricas de divergencia KL y coincidencia top-1 frente a BF16, lo que sirve como caso de estudio para evaluar el impacto de IQ4_XS e imatrix en arquitecturas no transformer.
- Prototipado de pipelines de continuación de texto: al ser un modelo base, puede integrarse en tareas de autocompletado o generación condicionada por prefijo en entornos de investigación.
- Validación de ports de modelos: la metodología de teacher forcing descrita permite replicar la verificación de fidelidad numérica entre implementaciones PyTorch y C++.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Perplejidad wikitext-2 (Q8_0, Vulkan, 60 fragmentos de 512 tokens) | 15,28 ± 0,34 |
| Perplejidad wikitext-2 (BlackMamba-1.5B, misma prueba) | 17,84 |
| KLD media vs BF16 (IQ4_XS-imx) | 0,026519 |
| Coincidencia top-1 vs BF16 (IQ4_XS-imx) | 91,005 % |
| KLD media vs BF16 (Q8_0, rebuild 11-05) | 0,001312 |
| Coincidencia top-1 vs BF16 (Q8_0, rebuild 11-05) | 97,99 % |
| Teacher forcing vs PyTorch (BlackMamba-1.5B, 96 posiciones) | 96/96 |
| llama-bench pp512 (Strix Halo, IQ4_XS-imx) | 5641 ± 87 tok/s |
| llama-bench tg128 (Strix Halo, IQ4_XS-imx) | 161 ± 4 tok/s |
| Decodificación (Strix Halo, Radeon 8060S, Vulkan, Q8_0) | 229 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,8 GB para Q8_0 (2831 MiB) y 1,5 GB para IQ4_XS (1542 MiB), más overhead de contexto y del runtime.
- GPU recomendadas: Strix Halo (Radeon 8060S) validada con Vulkan; GPUs con soporte Vulkan y al menos 4 GB de VRAM para IQ4_XS.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para Q8_0 y con 4 GB o más para IQ4_XS.
- Opciones de despliegue: motor 1bit (`1bit serve -m ... --device hrx`) y fork de llama.cpp de 1bit-MONSTER (rama `1bit/vulkan-upstream`). El llama.cpp upstream no soporta BlackMamba.
- Latencia y throughput: en Strix Halo con IQ4_XS-imx, pp512 de 5641 ± 87 tok/s y tg128 de 161 ± 4 tok/s; con Q8_0 sobre Vulkan, 229 tok/s en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlackMamba-2.8B-GGUF (este) | 2,78 B | no disponible | Mamba-1 + Switch MoE | Apache 2.0 | GGUF en HF |
| Zyphra/BlackMamba-2.8B | 2,78 B | no disponible | Mamba-1 + Switch MoE | Apache 2.0 | Pesos originales en HF |
| BlackMamba-1.5B (referencia en la model card) | 1,5 B | no disponible | Mamba-1 + MoE | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos transformer de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: continúa texto, no mantiene conversaciones ni sigue instrucciones de chat.
- No se han publicado datos sobre sesgos; al ser un modelo base, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe.
- Longitud de contexto no disponible; no se especifica la ventana máxima efectiva.
- Varias cuantizaciones nominales (Q6_K, IQ2, IQ3) degradan silenciosamente a otros formatos en esta arquitectura, por lo que solo se publican Q8_0 e IQ4_XS.
- Requiere el fork de llama.cpp de 1bit-MONSTER o el motor 1bit; el llama.cpp upstream no soporta BlackMamba.
- La validación con teacher forcing se realizó sobre BlackMamba-1.5B, no sobre el modelo de 2.8B.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y debe verificarse cualquier restricción adicional del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/BlackMamba-2.8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/BlackMamba-2.8B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
