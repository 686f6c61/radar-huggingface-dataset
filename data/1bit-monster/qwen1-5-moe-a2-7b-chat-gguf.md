# 1bit-MONSTER/Qwen1.5-MoE-A2.7B-Chat-GGUF

## Resumen

Qwen1.5-MoE-A2.7B-Chat-GGUF es una cuantización comunitaria en formato GGUF (concretamente Q4_K_M) del modelo Qwen1.5-MoE-A2.7B-Chat, desarrollado originalmente por Alibaba Cloud (equipo Qwen). El modelo base es una arquitectura Mixture-of-Experts (MoE) de tipo transformer con 14.300 millones de parámetros totales y aproximadamente 2.700 millones de parámetros activos por token, lo que permite un coste computacional de inferencia cercano al de un modelo denso de 3B pese a disponer de la capacidad de representación de un modelo de 14B.

Este repositorio en concreto no ha sido cuantizado por su autor: se trata de un re-host de los bytes de RichardErkhov, publicados sin modificación en la revisión indicada. El autor añade una medición de calidad (90,0 % de coincidencia top-1 y KLD media de 0,0434 frente al BF16 original sobre wikitext-2) que queda por debajo de su propio umbral de calidad del 95 % para cuantizaciones anunciadas, y recomienda usar Q8_0 o superior si se busca máxima fidelidad.

Su relevancia práctica es acotada: es un artefacto de nicho (188 descargas, 0 likes) orientado a ejecutar el modelo base en el motor propietario "1bit engine" sobre hardware Strix Halo. Para la mayoría de casos de producción conviene acudir directamente al modelo base o a cuantizaciones GGUF más establecidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer decoder-only |
| Parámetros totales | 14.315.784.192 (~14,3B) |
| Parámetros activos | ~2,7B por token |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen1.5 admite hasta 32.768 tokens; verificar en la model card oficial) |
| Tipos de cuantización | Q4_K_M (único fichero incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Tongyi Qianwen (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (un fichero: `Qwen1.5-MoE-A2.7B-Chat.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con capas MoE: 14,3B parámetros totales de los cuales unos 2,7B se activan por token, repartidos entre expertos enrutados por token. Esta configuración reduce el coste de cómputo por token frente a un denso de 14B, aunque mantiene el coste de memoria de cargar todos los pesos en VRAM/RAM. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; la model card del repositorio re-host no los reproduce.

La innovación destacable de este artefacto no está en el modelo sino en la medición: el autor documenta una evaluación de degradación por cuantización (coincidencia top-1 y divergencia KL frente al BF16) sobre 16 fragmentos de 512 tokens de wikitext-2 en CPU, con fecha 2026-11-29. También publica métricas de rendimiento medidas en 2026-09 con un backend Vulkan del motor 1bit sobre Strix Halo (pp512: 1896 tok/s; tg128: 89,7 tok/s), si bien advierte que ese backend ha sido retirado y que las cifras sobre la ruta HRX GPU están pendientes de remedición.

## Capacidades

- Generación de texto conversacional: el modelo base es la variante Chat de Qwen1.5-MoE, afinada para diálogo multi-turno.
- Razonamiento y conocimiento general: capacidad propia de un MoE de 14,3B con ~2,7B activos.
- Generación de código y matemáticas: capacidades del modelo base; no hay evaluación específica en este repositorio.
- Soporte multilingüe: no documentado en este repositorio; consultar la model card oficial de Qwen.
- Tool calling / function calling: no documentado en este repositorio.
- Capacidades de agente y razonamiento multi-paso: no documentadas en este repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue en hardware de gama alta tipo Strix Halo con el motor 1bit: el repositorio está pensado explícitamente para `1bit serve --device hrx`, por lo que su uso natural es ese stack concreto.
- Prototipado de chat conversacional en local: un MoE de ~2,7B activos con cuantización Q4_K_M ofrece un equilibrio razonable entre calidad y velocidad para pruebas de concepto en máquinas con suficiente memoria para alojar los 14,3B de pesos.
- Evaluación comparativa de cuantizaciones: útil como caso de estudio de degradación por cuantización (90 % top-1, KLD 0,0434) frente al BF16, para calibrar qué nivel de cuantización aceptar en pipelines propios.
- Generación de texto asistida en entornos con GPU integrada: las métricas publicadas (pp512 ~1896 tok/s, tg128 ~89,7 tok/s) indican viabilidad para prellenado rápido y generación interactiva en ese hardware.
- Base para experimentos con arquitecturas MoE: permite estudiar el comportamiento de enrutamiento de expertos y su impacto en latencia sin necesidad de infraestructura de datacenter.
- Tareas de resumen y reescritura de documentos cortos: uso conversacional estándar del modelo base, siempre que se valide la calidad tras la cuantización Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de fidelidad de cuantización y de throughput:

| Métrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 90,0 % | 16 × 512 tokens wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0434 | Mismas condiciones |
| Umbral de calidad del autor | 95 % | No alcanzado por este fichero |
| pp512 | 1896 tok/s | Strix Halo, Vulkan, 2026-09 (backend retirado) |
| tg128 | 89,7 tok/s | Strix Halo, Vulkan, 2026-09 (backend retirado) |

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 9,5 GB, por lo que el fichero Q4_K_M requiere del orden de 9-10 GB de memoria para pesos, más overhead de contexto y caché KV.
- GPU recomendadas: el autor apunta a Strix Halo (GPU integrada de AMD) con su motor 1bit. Para el modelo base en otros motores, GPUs de 24 GB o más (RTX 4090, A100 40 GB, H100) permiten margen amplio de contexto.
- ¿Cabe en GPU de consumo? Sí en términos de memoria para el fichero Q4_K_M en GPUs de 12-16 GB, aunque el soporte de MoE en el runtime es determinante; en GPUs de 8 GB no cabe.
- Opciones de despliegue: motor 1bit (`1bit serve`), y en principio llama.cpp u otros runtimes con soporte GGUF y MoE, sujeto a verificación del soporte de esta arquitectura concreta.
- Latencia y throughput: 89,7 tok/s de generación y 1896 tok/s de prellenado en Strix Halo con Vulkan (medición de 2026-09, backend ya retirado); no hay cifras sobre la ruta HRX GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen1.5-MoE-A2.7B-Chat (base) | 14,3B | ~2,7B | no disponible aquí | Tongyi Qianwen | safetensors |
| Este repositorio (Q4_K_M GGUF) | 14,3B | ~2,7B | no disponible | Tongyi Qianwen | GGUF |
| Qwen2.5 / Qwen2.5-Coder (familia citada por el autor) | variable | variable | no disponible | Apache 2.0 / otras | safetensors, GGUF |
| Mistral 7B / Mixtral 8x7B | 7B / 46,7B | denso / ~12,9B | 32k | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del propio autor: 90 % de coincidencia top-1 frente al 95 % exigido; se recomienda Q8_0 o superior para uso en producción.
- Artefacto de nicho: 188 descargas y 0 likes; no es una cuantización mantenida por el equipo Qwen ni por el cuantizador original.
- Dependencia de un motor propietario: las instrucciones de ejecución apuntan al motor 1bit, y las métricas publicadas corresponden a un backend (Vulkan) ya retirado.
- Riesgo de alucinación: inherente al modelo base; no hay evaluación específica en este repositorio.
- Sesgos: no documentados en la información proporcionada; consultar la model card oficial de Qwen.
- Idiomas: no documentados en este repositorio.
- Licencia Tongyi Qianwen: permite uso comercial, pero exige licencia separada si el producto o servicio supera los 100 millones de usuarios activos mensuales.
- Contexto: no confirmado en este repositorio; verificar en la model card del modelo base antes de diseñar aplicaciones con ventanas largas.
- Fecha de creación del repositorio (2026-09-26) posterior a la del modelo base; conviene comprobar la vigencia del modelo base frente a generaciones más recientes de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen1.5-MoE-A2.7B-Chat-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen1.5-MoE-A2.7B-Chat
- Cuantización original (RichardErkhov): https://huggingface.co/RichardErkhov/Qwen_-_Qwen1.5-MoE-A2.7B-Chat-gguf
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Licencia Tongyi Qianwen: incluida como `LICENSE` en el repositorio
