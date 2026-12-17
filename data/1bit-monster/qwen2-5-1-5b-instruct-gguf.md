# 1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF

## Resumen

Qwen2.5-1.5B-Instruct-GGUF es un repositorio de cuantización en formato GGUF del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de una cuantización propia: el autor re-hospeda los bytes originales de Qwen/Qwen2.5-1.5B-Instruct-GGUF en una revisión concreta, sin reconvertir ni recuantizar, y añade mediciones de rendimiento para su motor 1bit en hardware Strix Halo (AMD Ryzen AI Max+ 395).

El modelo base es un transformer denso de 1.777.088.000 parámetros (aproximadamente 1,5B) desarrollado por Alibaba Qwen, afinado para instrucciones y conversación. Su interés radica en que ofrece un archivo Q4_K_M de aproximadamente 1,1 GB que cabe en cualquier GPU de consumo y en sistemas con memoria unificada, con métricas verificadas de velocidad de prefill y generación.

El propio autor advierte de que la calidad de esta cuantización Q4_K_M queda por debajo de su umbral interno: mide un 89,0 % de coincidencia top-1 (KLD medio de 0,0430) frente al FP16 de referencia, cuando su criterio para una cuantización anunciada es del 95 %. Recomienda usar Q8_0 o superior si prima la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-1.5B-Instruct; detalles finos de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 1.777.088.000 (1,777B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en el repo) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento; remite al modelo base Qwen/Qwen2.5-1.5B-Instruct. Se trata de un transformer denso de 1,777B de parámetros, afinado para instrucciones (Instruct), con etiquetas de conversación en el Hub. No hay información proporcionada sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones específicas del modelo base.

En cuanto al proceso de cuantización, el autor declara explícitamente que no ha cuantizado ni convertido nada: re-hospeda los bytes de Qwen/Qwen2.5-1.5B-Instruct-GGUF en la revisión 91cad51170dc346986eccefdc2dd33a9da36ead9. La única aportación técnica propia son las mediciones de calidad y rendimiento: comparación contra FP16 con `llama-perplexity --kl-divergence` (8 ventanas de 512 tokens de wikitext-2, CPU, 2026-12-16) y benchmarks con `llama-bench -p 512 -n 128 -r 3` sobre AMD Ryzen AI Max+ 395 (Radeon 8060S) usando `--device HRX0 -ngl 99`.

## Capacidades

- Generación de texto conversacional en modo instruct (etiqueta `conversational` en el Hub).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen2.5-1.5B-Instruct.
- Generación de código y matemáticas básicas: capacidades típicas del modelo base, aunque no se detallan en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Asistente conversacional local en equipos modestos: el archivo Q4_K_M de ~1,1 GB cabe en GPUs de consumo (8 GB o menos) y en sistemas con memoria unificada como Strix Halo, permitiendo un chatbot instruct sin conexión a la nube.
- Prototipado rápido de aplicaciones de chat: al ser un GGUF compatible con llama.cpp, Ollama y motores similares, permite validar prompts y flujos conversacionales antes de escalar a modelos mayores.
- Inferencia en el borde (edge) y dispositivos con recursos limitados: el tamaño reducido y la licencia Apache 2.0 facilitan su despliegue embebido en aplicaciones de escritorio o dispositivos con poca VRAM.
- Evaluación de motores de inferencia: el repositorio incluye métricas reproducibles (pp512 y tg128 con `llama-bench`) que sirven para comparar el rendimiento de distintos backends (HRX, Vulkan, CPU) sobre el mismo archivo.
- Generación de texto en pipelines de CI/CD o pruebas automatizadas: su bajo coste de cómputo lo hace adecuado como modelo de referencia para tests de integración de servidores de inferencia (vLLM, TGI, llama.cpp server).
- Educación y experimentación con cuantización: el aviso del autor sobre la caída de calidad (89 % top-1 frente a FP16) lo convierte en un caso práctico para estudiar el impacto de Q4_K_M frente a Q8_0 en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí incluye métricas de calidad de cuantización y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs FP16 | 89,0 % | 8 x 512 tokens wikitext-2, CPU, 2026-12-16 |
| KLD medio vs FP16 | 0,0430 | Mismo experimento; umbral del autor: 95 % top-1 |
| pp512 (prefill) | 7.178 ± 135 tok/s | Strix Halo (Ryzen AI Max+ 395, Radeon 8060S), HRX, 2026-11-27 |
| tg128 (generacion) | 177 ± 0,2 tok/s | Mismo entorno; `--device HRX0 -ngl 99` |
| pp512 (Vulkan, retirado) | 5.198 tok/s | Septiembre de 2026, backend Vulkan ya eliminado |
| tg128 (Vulkan, retirado) | 172 tok/s | Mismo periodo |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el archivo Q4_K_M, más overhead de contexto y runtime; cabe holgadamente en GPUs de 4 GB o superiores.
- GPU recomendadas: cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) o iGPU con memoria unificada; el autor mide sobre AMD Ryzen AI Max+ 395 (Radeon 8060S) con el motor 1bit (HRX).
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (ruta GGUF estándar), Ollama, motores compatibles con GGUF, y el motor 1bit (`1bit serve -m qwen2.5-1.5b-instruct-q4_k_m.gguf --device hrx`). vLLM y TGI no se mencionan en la información proporcionada.
- Latencia y throughput estimados: 7.178 tok/s de prefill y 177 tok/s de generación en Strix Halo con HRX; en el backend Vulkan retirado, 5.198 tok/s de prefill y 172 tok/s de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF (Q4_K_M) | 1,777B | No disponible | 89 % top-1 vs FP16; 177 tok/s tg en Strix Halo | Apache 2.0 | GGUF en HF |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF (original) | 1,777B | No disponible | Referencia FP16 y cuantizaciones oficiales | Apache 2.0 | GGUF en HF |
| Qwen/Qwen2.5-1.5B-Instruct (pesos completos) | 1,777B | No disponible | Base de referencia | Apache 2.0 | Safetensors en HF |

La diferencia principal frente al repositorio original de Qwen es que este mirror añade mediciones de calidad (KLD, coincidencia top-1) y de rendimiento en hardware concreto, además de servir como espejo con revisión fijada. No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con otros modelos de tamaño similar.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: 89,0 % de coincidencia top-1 y KLD medio de 0,0430 frente a FP16, por debajo del 95 % que el autor exige a una cuantización anunciada. Para calidad, recomienda Q8_0 o superior.
- Riesgo de alucinación: inherente a un modelo de 1,5B parámetros; no hay datos específicos en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base.
- Caveats para producción: el repositorio es un mirror de terceros, no una publicación oficial de Qwen; conviene verificar la revisión fijada (91cad51170dc346986eccefdc2dd33a9da36ead9) y considerar el repositorio original para despliegues en producción. Las mediciones de rendimiento corresponden a un único entorno (Strix Halo, HRX) y a una sola ventana en una máquina compartida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia 1bit: https://huggingface.co/1bit-MONSTER#families
