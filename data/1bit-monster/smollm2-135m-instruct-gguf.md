# 1bit-MONSTER/SmolLM2-135M-Instruct-GGUF

## Resumen

SmolLM2-135M-Instruct-GGUF es un repositorio de distribución que aloja una cuantización GGUF Q4_K_M del modelo SmolLM2-135M-Instruct, desarrollado originalmente por HuggingFaceTB. El autor del repositorio, 1bit-MONSTER, no ha realizado la cuantización ni la conversión: re-aloja sin modificar los bytes publicados por unsloth en una revisión concreta, y añade mediciones de rendimiento propias sobre hardware Strix Halo con su motor de inferencia (1bit engine).

El modelo subyacente es un transformer decoder-only de 134.515.008 parámetros (aproximadamente 135M), diseñado para instrucciones y conversación. Con ese tamaño, el archivo Q4_K_M ocupa del orden de decenas de megabytes y está pensado para ejecutarse en CPU, GPUs integradas y dispositivos de muy baja capacidad, lo que lo convierte en una opción para prototipado rápido, pruebas de pipelines y despliegue en el borde.

La relevancia de este repositorio concreto no está en el modelo, sino en la trazabilidad: la model card documenta una medición de calidad de la cuantización (84,5 % de coincidencia top-1 y KLD medio de 0,0538 frente al BF16 en wikitext-2) y advierte explícitamente de que el archivo queda por debajo del umbral de calidad del autor (95 %), recomendando Q8_0 o superior para usos sensibles a la calidad. También publica cifras de throughput medidas en un AMD Ryzen AI Max+ 395.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base ni su proceso de entrenamiento; se limita a re-alojar la cuantización de unsloth y a documentar sus propias mediciones. Por el identificador y el recuento de parámetros, se trata de SmolLM2-135M-Instruct de HuggingFaceTB, un transformer decoder-only de aproximadamente 135M de parámetros. Los detalles sobre número de tokens de entrenamiento, composición del dataset, fases de alineación (SFT, DPO, RLHF) e innovaciones técnicas del modelo original no están disponibles en la información proporcionada y deben consultarse en la model card de HuggingFaceTB.

La contribución técnica documentada en este repositorio es la evaluación de la cuantización: comparación de la salida Q4_K_M contra el BF16 del modelo base con 16 ventanas de 512 tokens sobre wikitext-2, ejecutada en CPU el 2026-11-29. El resultado es 84,5 % de coincidencia en top-1 y un KLD medio de 0,0538, por debajo del umbral de 95 % que el autor fija para una cuantización "anunciada". El autor atribuye el resultado al tamaño reducido del modelo, que hace que la cuantización de 4 bits degrade más la distribución de salida que en modelos mayores.

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas del modelo base SmolLM2-135M-Instruct.
- Razonamiento básico y respuesta a preguntas simples, limitado por el tamaño de 135M de parámetros.
- Generación de código y matemáticas elementales: capacidad muy limitada por escala; no es un modelo adecuado para tareas de código en producción.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamaño del modelo hace poco realista esperar planificación multi-paso fiable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Inferencia en CPU y GPUs integradas mediante llama.cpp y el motor 1bit, con throughput medido de 452 tok/s en generación sobre Strix Halo.

## Casos de uso

- Pruebas de integración de pipelines de inferencia: el archivo pesa del orden de decenas de MB y arranca en segundos, lo que permite validar el cableado de una aplicación (endpoints compatibles, formato de prompts, parseo de respuestas) antes de cambiar al modelo de producción.
- Despliegue en el borde con recursos mínimos: al caber en CPU y en GPUs integradas, sirve para autocompletado, clasificación de texto corto o respuestas plantilla en dispositivos sin acelerador dedicado.
- Generación de texto de bajo coste en lote: para tareas de reescritura simple, resumen de frases o etiquetado, el throughput de 452 tok/s en generación permite procesar volúmenes moderados sin GPU dedicada.
- Benchmarking de motores de inferencia: la model card publica cifras reproducibles (pp512: 28.097 ± 385 tok/s; tg128: 452 ± 0,9 tok/s) que sirven como referencia para comparar backends de llama.cpp o configuraciones de hardware.
- Educación y experimentación: modelo pequeño y de licencia permisiva para estudiar cuantización, medir degradación KLD y practicar evaluación de modelos sin incurrir en costes de GPU.
- Filtrado y preprocesado en pipelines RAG: tareas auxiliares de normalización de consultas o descarte rápido de fragmentos irrelevantes antes de invocar un modelo mayor.
- Pruebas de compatibilidad de endpoints: la etiqueta endpoints_compatible permite verificar el contrato de la API de inferencia en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos publicados son mediciones de fidelidad de la cuantización y de throughput:

| Métrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 84,5 % | 16 × 512 tokens wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0538 | 16 × 512 tokens wikitext-2, CPU, 2026-11-29 |
| Umbral de calidad del autor | 95 % top-1 | No alcanzado por este archivo |
| pp512 (prefill) | 28.097 ± 385 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3` |
| tg128 (generación) | 452 ± 0,9 tok/s | Mismas condiciones, 2026-11-27 |
| pp512 (backend Vulkan, retirado) | 30.637 tok/s | Medición anterior, 2026-09 |
| tg128 (backend Vulkan, retirado) | 562 tok/s | Medición anterior, 2026-09 |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M de un modelo de 135M ocupa del orden de 80-100 MB; la inferencia requiere muy poca memoria adicional para el contexto.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU; también funciona enteramente en CPU.
- GPU recomendadas: no hay requisito mínimo relevante; para máximo throughput se documenta un AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) usando el motor 1bit con backend llama.cpp.
- Opciones de despliegue: llama.cpp, el motor 1bit (`1bit serve -m SmolLM2-135M-Instruct-Q4_K_M.gguf --device hrx`), y cualquier runtime compatible con GGUF. Ollama, vLLM o TGI no se mencionan en la información proporcionada, aunque el formato GGUF es compatible con Ollama y llama.cpp.
- Latencia y throughput: 28.097 tok/s en prefill y 452 tok/s en generación medidos en Strix Halo; en CPU de escritorio convencional el throughput será sustancialmente menor, sin cifras disponibles.
- El autor indica que la medición se hizo en una ventana compartida de un equipo, por lo que las cifras pueden variar entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-GGUF (este repo) | 134,5M | no disponible | Apache 2.0 | GGUF Q4_K_M | Calidad de cuantización medida: 84,5 % top-1 |
| SmolLM2-135M-Instruct (HuggingFaceTB) | 134,5M | no disponible | Apache 2.0 | safetensors (BF16) | Modelo base de referencia; sin pérdida de cuantización |
| unsloth/SmolLM2-135M-Instruct-GGUF | 134,5M | no disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Origen de los bytes re-alojados; incluye Q8_0 y otras variantes |
| SmolLM2-360M-Instruct | 360M aprox. | no disponible | Apache 2.0 | safetensors / GGUF | Alternativa de la misma familia con más capacidad, a costa de mayor memoria |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: 84,5 % de coincidencia top-1 frente al BF16, con un umbral declarado del 95 %. Para usos sensibles a la calidad, el propio autor recomienda Q8_0 o superior.
- Riesgo de alucinación elevado: con 135M de parámetros, el modelo tiene capacidad limitada para mantener coherencia factual y de contexto; no es adecuado para respuestas de las que dependa un usuario final sin verificación.
- Contexto e idiomas no documentados en este repositorio; deben consultarse en la model card del modelo base antes de asumir una ventana concreta o cobertura multilingüe.
- Capacidad limitada para razonamiento multi-paso, matemáticas y código; no recomendado para agentes autónomos ni pipelines de producción críticos.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base; no se añaden restricciones adicionales en este repositorio.
- El repositorio es un espejo: no se garantiza que el autor mantenga actualizaciones de seguridad o correcciones del modelo base.
- Las cifras de throughput proceden de una única configuración de hardware (Strix Halo con el motor 1bit) y de una ventana compartida; no son extrapolables a otros entornos.
- El modelo base SmolLM2-135M-Instruct puede tener sesgos propios de sus datos de entrenamiento, no documentados en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/SmolLM2-135M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Cuantización original de unsloth: https://huggingface.co/unsloth/SmolLM2-135M-Instruct-GGUF
- Motor de inferencia 1bit: https://github.com/1bit-MONSTER/engine
- Página de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
