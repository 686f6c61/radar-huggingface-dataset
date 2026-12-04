# DRUPEs/CherryPit-1.3-2B

## Resumen

CherryPit-1.3-2B es un modelo de lenguaje causal de aproximadamente 2.500 millones de parámetros desarrollado por DRUPEs (Dense Representation & Unified Parameter Encoding Systems). Se construye sobre MiniCPM5-2B de openbmb y sobre el fine-tune matemático Caldalis/MiniCPM5-2B-Math mediante una técnica de fusión de pesos (weight merge) seguida de un ajuste fino adicional y una mezcla 75/25 con una línea CherryPit-1.1. El objetivo es ofrecer un modelo pequeño, desplegable en dispositivo, con capacidades reforzadas de matemáticas, razonamiento, generación de aplicaciones web y seguimiento de instrucciones, sin aumentar el número de parámetros ni el coste de inferencia respecto a versiones anteriores.

La relevancia del modelo radica en que demuestra que una fusión de pesos bien diseñada sobre una base de 2B puede superar a ambos modelos progenitores en matemáticas de presupuesto largo, manteniendo el mismo tamaño, arquitectura Llama estándar y velocidad. Según la model card, la versión 1.2 pasa de 67,5 a 79,2 en AIME 2025+2026 con modo thinking y de 87,2 a 91,8 en MATH-500, con mejoras también en generación de aplicaciones web multi-feature e IFEval.

El modelo usa una arquitectura Llama estándar con 128K tokens de contexto, soporte de tool calling a través de su plantilla de chat integrada y licencia Apache 2.0. Está pensado para inglés y para escenarios de inferencia en local o en servidores modestos, con pesos en safetensors (bf16) y una variante GGUF publicada en un repositorio separado. La ficha del modelo en Hugging Face corresponde a la versión 1.3, aunque la model card disponible documenta principalmente la 1.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama estándar (transformer causal denso) |
| Parámetros totales | 2.516.756.480 (~2,5B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantización | bf16 (pesos completos); GGUF Q4_K_M y otras en el repo GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

CherryPit-1.3-2B es un transformer causal denso con arquitectura Llama estándar, sin innovaciones estructurales respecto a la base MiniCPM5-2B. El proceso de construcción combina tres etapas: primero, una media de pesos entre CherryPit-1.0 y Caldalis/MiniCPM5-2B-Math, un fine-tune matemático con licencia Apache 2.0 del mismo modelo base; segundo, un ajuste fino sobre datos propios verificados de aplicaciones web, Python, seguimiento de instrucciones y código; y tercero, una mezcla 75/25 con un modelo de la línea CherryPit-1.1, que eleva el seguimiento de instrucciones por encima de ambos progenitores. No se añadieron parámetros en ninguna etapa.

La model card indica que la ratio de mezcla 75/25 se fijó antes de medir resultados y que ninguno de los benchmarks reportados se usó en entrenamiento. El modelo soporta modo thinking a través de su plantilla de chat y recomienda temperatura 1.0 y top_p 0.95. La variante GGUF Q4_K_M emplea un redondeo con reconocimiento de Hessiano que, según el autor, está aproximadamente 2,2 veces más cerca de la precisión completa con el mismo tamaño. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático con modo thinking, con presupuesto de hasta 32K tokens nuevos para problemas difíciles (referencia AIME).
- Generación de código Python y de aplicaciones web (React), incluyendo componentes con múltiples funcionalidades combinadas.
- Tool calling y function calling a través de la plantilla de chat integrada.
- Seguimiento de instrucciones estrictas (evaluado con IFEval en modo strict).
- Modo thinking activable y desactivable mediante `enable_thinking=False` en la plantilla de chat, para respuestas cortas y directas.
- Despliegue en dispositivo y en entornos con recursos limitados gracias a su tamaño de ~2,5B.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo puede usarse con modo thinking y presupuestos de hasta 32K tokens nuevos para abordar problemas tipo AIME o MATH-500, donde la model card reporta 79,2 y 91,8 respectivamente. Es adecuado para entornos educativos o de verificación asistida donde se requiera razonamiento paso a paso.
- Generación de componentes React en producción: con WebApp1K-React reportando 84,6 en tareas de una sola funcionalidad, el modelo sirve para generar componentes aislados y, con revisión humana, componentes de dos o tres funcionalidades (52,7 y 49,7). Encaja en pipelines de scaffolding de frontend donde el coste por token importa.
- Asistente de código en local: al caber en GPU de consumo y ofrecer HumanEval+ de 84,1 sin thinking, puede integrarse en editores o plugins que requieran baja latencia y no puedan enviar código a la nube.
- Automatización con tool calling: la plantilla de chat integrada permite definir funciones y encadenar llamadas, lo que habilita agentes ligeros para tareas de extracción de datos, consultas a APIs o automatización de flujos administrativos en inglés.
- Despliegue en dispositivo o edge: con ~2,5B parámetros y cuantización GGUF Q4_K_M, el modelo puede ejecutarse en portátiles y mini-PC mediante llama.cpp, Ollama o LM Studio, útil para asistentes offline o entornos con requisitos de privacidad.
- Filtrado y clasificación con instrucciones estrictas: con IFEval strict de 87,2, el modelo es adecuado para tareas de etiquetado, formateo de salida y validación de respuestas donde se exija cumplir restricciones de formato de forma fiable.
- Prototipado rápido de aplicaciones web: la mejora en WebApp1K Duo, Trio y Quartet (52,7, 49,7 y 35,0) permite generar borradores de interfaces multi-feature que un desarrollador revisa y completa, reduciendo el tiempo de arranque de prototipos.

## Benchmarks y rendimiento

Los datos disponibles en la model card comparan CherryPit-1.1 con CherryPit-1.2, medidos con el mismo harness (bf16 en vLLM, un token de inicio de texto). No se han publicado resultados específicos de la versión 1.3 en la información disponible.

| Benchmark | Configuración | CherryPit-1.1 | CherryPit-1.2 | Delta |
|---|---|---:|---:|---:|
| AIME 2025 + 2026 | thinking, 32K, 2 muestras | 67,5 | 79,2 | +11,7 |
| MATH-500 | sin thinking, greedy | 87,2 | 91,8 | +4,6 |
| WebApp1K-React, 1 feature | sin thinking, 1.000 tareas | 83,2 | 84,6 | +1,4 |
| WebApp1K Duo, 2 features | sin thinking, 1.000 tareas | 48,3 | 52,7 | +4,4 |
| WebApp1K Trio, 3 features | sin thinking, 1.000 tareas | 45,7 | 49,7 | +4,0 |
| WebApp1K Quartet, 4 features | sin thinking, 1.000 tareas | 29,5 | 35,0 | +5,5 |
| LiveCodeBench v6 | thinking, 8K, media de 2 | 47,7 | 45,7 | −2,0 (no significativo) |
| LiveCodeBench v6 | sin thinking, media de 4 | 38,4 | 36,0 | −2,4 (no significativo) |
| HumanEval+ | sin thinking, greedy | 84,8 | 84,1 | −0,7 (no significativo) |
| MBPP+ | sin thinking, greedy | 68,3 | 68,8 | +0,5 |
| IFEval | strict, nivel de prompt | 86,1 | 87,2 | +1,1 |

El autor señala que en AIME, problema a problema, la versión 1.2 resuelve 22 que la 1.1 falla y falla 8 que la 1.1 resuelve (test de signos unilateral, p = 0,008). Ningún benchmark empeoró de forma significativa según tests de signos pareados por ítem.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 5 GB para los pesos (2,5B parámetros × 2 bytes) más overhead de activaciones y caché KV; con contexto largo la caché KV crece de forma notable.
- VRAM estimada en GGUF Q4_K_M: del orden de 1,5-2 GB para los pesos, lo que permite ejecución en GPU de consumo y en CPU.
- GPU recomendadas: A100 o H100 para despliegues con contexto largo y concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contexto moderado; GPUs de 8 GB o menos con cuantización GGUF.
- Cabe en GPU de consumo: sí, especialmente con cuantización GGUF; en bf16 requiere al menos ~6-8 GB de VRAM según contexto.
- Opciones de despliegue: transformers, vLLM (`vllm serve DRUPEs/CherryPit-1.2-2B --max-model-len 32768` según la model card), llama.cpp, Ollama y LM Studio mediante el repo GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la velocidad es la misma que en las versiones 1.0 y 1.1 al no cambiar tamaño ni arquitectura.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CherryPit-1.3-2B | ~2,5B | 128K | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| MiniCPM5-2B (openbmb) | ~2B | no disponible | no disponible | Hugging Face |
| Caldalis/MiniCPM5-2B-Math | ~2B | no disponible | Apache 2.0 | Hugging Face |
| CherryPit-1.1-2B (DRUPEs) | ~2B | 128K | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de 2B: puede responder con seguridad a cuestiones en las que se equivoca; conviene verificar respuestas críticas.
- El código no mejora respecto a 1.1: LiveCodeBench −2,0 con thinking y −2,4 sin thinking, HumanEval+ −0,7, todas dentro del ruido estadístico.
- La combinación de funcionalidades en un mismo componente sigue sin resolverse: cuatro features pasan el 35,0% de las veces frente al 84,6% con una sola.
- Solo probado en inglés; no hay evidencia de calidad en otros idiomas.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en matemáticas sin modo thinking o con presupuestos cortos.
- No se detallan sesgos conocidos ni la composición del dataset de ajuste fino, lo que limita la evaluación de riesgos.
- La model card disponible documenta la versión 1.2, no la 1.3; las cifras de la ficha deben tomarse como referencia de la línea, no necesariamente de la versión publicada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DRUPEs/CherryPit-1.3-2B
- Repositorio GGUF (referenciado en la model card): https://huggingface.co/DRUPEs/CherryPit-1.2-2B-GGUF
- Versión anterior CherryPit-1.1-2B: https://huggingface.co/DRUPEs/CherryPit-1.1-2B
- Modelo base MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
- Fine-tune matemático Caldalis/MiniCPM5-2B-Math: https://huggingface.co/Caldalis/MiniCPM5-2B-Math
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
