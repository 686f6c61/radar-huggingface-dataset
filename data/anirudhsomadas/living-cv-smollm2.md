# AnirudhSomadas/living-cv-smollm2

## Resumen

Living CV SmolLM2 es un ajuste fino mediante LoRA del modelo HuggingFaceTB/SmolLM2-360M-Instruct, desarrollado por Anirudh Somadas como parte de un experimento personal de currículum vitae interactivo en navegador. No se trata de un modelo de propósito general, sino de un adaptador estrecho que enseña tres comportamientos concretos: generar planes de dibujo en un protocolo compacto, responder preguntas sobre un portfolio fundamentadas en contexto recuperado y abstenerse explícitamente cuando el contexto verificado no permite establecer un hecho.

El modelo base SmolLM2-360M-Instruct es un transformer decoder-only de 360 millones de parámetros entrenado por Hugging Face, pensado para ejecución en dispositivos modestos. Sobre él, este adaptador añade un comportamiento especializado sin memorizar los hechos del portfolio en los pesos, que permanecen en el contexto de recuperación (RAG). El resultado se distribuye como un modelo ONNX cuantizado a 8 bits de aproximadamente 347 MB, orientado a Transformers.js y ONNX Runtime.

Su relevancia es acotada pero ilustrativa: demuestra un patrón de post-entrenamiento para tareas de protocolo cerrado con abstención segura en un tamaño que cabe en el navegador. Los resultados publicados (96,0 % de coincidencia exacta en 151 ejemplos sintéticos retenidos) son estrechos y no miden calidad general del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-360M-Instruct) con adaptador LoRA |
| Parámetros totales | 360 millones (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (model_q8.onnx, ~347 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base; ver LICENSE y NOTICE) |
| Formato de pesos | ONNX (model_q8.onnx); configuración y tokenizer en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only con atención causal estándar. Sobre esa base se aplicó un post-entrenamiento LoRA de alcance estrecho, con un piloto de 0,2 épocas ejecutado en Apple MPS. El adaptador no busca conocimiento general, sino inculcar un protocolo de dibujo compacto, respuestas fundamentadas en contexto de recuperación y abstención explícita ante hechos no verificables.

Los hechos del portfolio no se memorizan en los pesos: permanecen en el contexto de recuperación en tiempo de inferencia. La evaluación se realizó sobre 151 ejemplos sintéticos retenidos del protocolo, con métricas de coincidencia exacta, validez de planes de dibujo y abstención segura. No se detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de planes de dibujo en un protocolo compacto y estructurado.
- Respuestas sobre portfolio fundamentadas en contexto recuperado (RAG).
- Abstención explícita cuando el contexto verificado no permite establecer un hecho.
- Generación de texto básica heredada del modelo base SmolLM2-360M-Instruct.
- Ejecución en navegador mediante Transformers.js y ONNX Runtime.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso

- Currículum vitae interactivo en navegador: el modelo genera planes de dibujo que la interfaz web interpreta para renderizar elementos visuales, con validación de comandos por parte del navegador.
- Asistente de portfolio con RAG: responde preguntas sobre experiencia y proyectos usando solo el contexto recuperado, lo que reduce el riesgo de inventar datos biográficos.
- Abstención controlada en dominios sensibles: útil como patrón de diseño para asistentes que deben declinar responder cuando la evidencia no está en el contexto verificado.
- Demostración de inferencia local en el cliente: al pesar unos 347 MB en INT8, puede ejecutarse en el navegador sin backend, útil para prototipos de privacidad por diseño.
- Generación de comandos estructurados para interfaces gráficas: el protocolo de dibujo sirve como ejemplo de salida restringida validable por el cliente.
- Base para experimentos de post-entrenamiento LoRA de bajo coste: el piloto de 0,2 épocas en Apple MPS ilustra un flujo reproducible para tareas de protocolo cerrado.

## Benchmarks y rendimiento

| Métrica | Resultado | Conjunto de evaluación |
|---|---|---|
| Coincidencia exacta | 96,0 % | 151 ejemplos sintéticos retenidos del protocolo |
| Planes de dibujo válidos | 96,6 % | 151 ejemplos sintéticos retenidos del protocolo |
| Abstención segura | 100 % | 151 ejemplos sintéticos retenidos del protocolo |

Estos resultados son estrechos y no miden la calidad general del modelo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo cuantizado INT8 ocupa unos 347 MB, por lo que el consumo de memoria es bajo.
- GPU recomendadas: no disponible; el piloto se ejecutó en Apple MPS.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se confirma en la información disponible.
- Opciones de despliegue: Transformers.js y ONNX Runtime (runtime documentado); vLLM, llama.cpp, Ollama o TGI no están confirmados para este artefacto ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Living CV SmolLM2 | 360 M (base) + LoRA | no disponible | Apache-2.0 | ONNX INT8 | Adaptador estrecho para protocolo de dibujo y RAG con abstención |
| SmolLM2-360M-Instruct | 360 M | no disponible | Apache-2.0 | safetensors, GGUF, ONNX | Modelo base de propósito general |
| Qwen2.5-0.5B-Instruct | 500 M | no disponible | Apache-2.0 | safetensors, GGUF | Modelo pequeño de propósito general |

La comparación con alternativas de la misma categoría se limita al modelo base y a modelos pequeños de propósito general; no hay datos de rendimiento comparables publicados para este adaptador.

## Limitaciones y advertencias

- Los resultados de evaluación proceden de 151 ejemplos sintéticos del propio protocolo y no miden calidad general.
- El adaptador es de alcance estrecho: no debe usarse como asistente general ni como sustituto del modelo base.
- Riesgo de alucinación en hechos del portfolio si el contexto de recuperación es insuficiente o incorrecto; el navegador debe seguir validando comandos de dibujo y fundamentar las respuestas.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Licencia: Apache-2.0 heredada del modelo base; conviene revisar LICENSE y NOTICE del repositorio antes de uso comercial.
- El artefacto distribuido es ONNX INT8; no se confirma compatibilidad con otros runtimes.
- El repositorio tiene 95 descargas y 0 likes, lo que indica adopción muy limitada y escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnirudhSomadas/living-cv-smollm2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Release v0.1.0 con model_q8.onnx: no disponible como URL directa en la información proporcionada
