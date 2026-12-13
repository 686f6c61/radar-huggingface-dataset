# Elster-1/Mistral-Small-4-119B-2603

## Resumen

Mistral Small 4 119B A6B es un modelo de lenguaje multimodal desarrollado por Mistral AI que unifica en una sola arquitectura las capacidades de tres familias previas de la casa: Instruct (chat general), Reasoning (antes Magistral) y Devstral (orientado a código y agentes). Se trata de un transformer con mezcla de expertos (MoE) de 119.000 millones de parámetros totales, de los cuales solo 6.500 millones se activan por token, lo que permite un equilibrio entre calidad y coste de inferencia.

El modelo acepta entrada de texto e imagen con salida de texto, dispone de una ventana de contexto de 256.000 tokens y permite alternar por petición entre un modo de respuesta inmediata y un modo de razonamiento con esfuerzo configurable mediante el parámetro `reasoning_effort`. Según la model card, en configuraciones optimizadas para latencia reduce un 40% el tiempo de finalización extremo a extremo y en configuraciones optimizadas para throughput procesa 3 veces más peticiones por segundo que Mistral Small 3.

Es relevante ahora porque combina licencia Apache 2.0 (uso comercial sin restricciones), capacidades agénticas con function calling nativo, soporte multilingüe amplio y un checkpoint cuantizado en FP8 disponible en el Hub, lo que lo sitúa como una alternativa abierta a modelos propietarios de tamaño medio-grande para despliegues en producción. El repositorio de Elster-1 aquí referenciado es una réplica del checkpoint oficial de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 128 expertos con 4 activos por token |
| Parametros totales | 119.401.317.376 (119B) |
| Parametros activos | 6.5B por token |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | FP8 (checkpoint oficial), NVFP4 (checkpoint oficial), GGUF (via Unsloth) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 en este repo); NVFP4 y GGUF en repositorios oficiales/derivados |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos de 128 expertos y 4 activos por token, con 119B parámetros totales y 6.5B activos. Incorpora entrada multimodal (texto e imagen) y un modo de razonamiento conmutables por petición mediante `reasoning_effort` (`none` o `high`), lo que permite ajustar el cómputo en tiempo de inferencia según la complejidad de la tarea. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Entre las innovaciones técnicas destacadas figuran la decodificación especulativa mediante una cabeza eagle entrenada (`Mistral-Small-4-119B-2603-eagle`) y un checkpoint cuantizado en NVFP4 para reducir requisitos de memoria. El modelo está diseñado para servir con vLLM (recomendado), llama.cpp y LM Studio. La información disponible no especifica detalles sobre la estrategia de atención ni sobre posibles mecanismos de atención lineal.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo conmutable por petición (`reasoning_effort="none"` o `"high"`).
- Comprensión de imágenes: análisis de contenido visual para extracción y análisis de datos.
- Capacidades de código: orientado a tareas de ingeniería de software, exploración de bases de código y generación en producción.
- Razonamiento matemático y de investigación.
- Function calling nativo y salida en JSON para integración en pipelines agénticos.
- Capacidades agénticas multi-paso con adherencia fuerte a system prompts.
- Soporte multilingüe en decenas de idiomas, incluidos inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe.
- Ajuste fino y personalización sobre el checkpoint base.

## Casos de uso

- Asistente de chat general: con 256k tokens de contexto puede mantener conversaciones multi-turno extensas y recordar documentación previa dentro de la misma sesión, con temperatura entre 0.0 y 0.7 en modo sin razonamiento.
- Agente de codificación: integrado en pipelines de CI/CD mediante function calling y salida JSON, puede explorar repositorios, proponer parches y ejecutar tareas de automatización de ingeniería de software.
- Análisis y extracción de documentos: la entrada multimodal permite procesar imágenes de documentos escaneados o capturas y extraer campos estructurados en JSON para su volcado a bases de datos.
- Asistente de investigación: el modo `reasoning_effort="high"` habilita razonamiento paso a paso para problemas matemáticos y de análisis, con verbosidad controlada para reducir coste de salida.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo y respeta system prompts, lo que facilita definir tono y políticas por cliente.
- Traducción y localización multilingüe: cubre más de veinte idiomas, incluidos español, francés, alemán o japonés, para pipelines de localización de contenido.
- Despliegue de bajo coste por token: al activar solo 6.5B parámetros por token, resulta adecuado para servicios con alto volumen de peticiones donde el throughput importa más que la calidad máxima.
- Personalización sectorial: al estar bajo Apache 2.0, permite ajuste fino sobre dominios especializados (legal, sanitario, financiero) sin restricciones de uso comercial.

## Benchmarks y rendimiento

La model card menciona resultados cualitativos y comparativas gráficas, pero no publica una tabla numérica completa de benchmarks en el texto disponible. Los datos concretos citados son:

| Benchmark | Resultado | Notas |
|---|---|---|
| AA LCR | 0.72 | Con solo 1.6K caracteres de salida; los modelos Qwen requieren 3.5-4x más salida (5.8-6.1K) para rendimiento comparable |
| LiveCodeBench | Supera a GPT-OSS 120B | Generando un 20% menos de salida |
| AIME25 | No disponible (solo gráfico) | La model card remite a una imagen |
| Comparativa con GPT-OSS 120B | Iguala o supera en los tres benchmarks citados | Con salidas significativamente más cortas |

No se han publicado resultados numéricos de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 120 GB de pesos más overhead de KV cache; con 256k de contexto el consumo de KV cache puede ser muy elevado y requiere planificación por lotes.
- El checkpoint NVFP4 reduce el peso a aproximadamente 60 GB, lo que permite desplegarlo en una sola GPU de 80 GB (A100, H100) con margen para KV cache moderada.
- En consumer GPU: no cabe en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta de consumo; requiere múltiples GPU o cuantización GGUF agresiva vía llama.cpp para entornos con poca VRAM.
- GPU recomendadas: H100 80 GB (una o varias), A100 80 GB, o clústeres multi-GPU para FP8 con contexto completo.
- Opciones de despliegue: vLLM (recomendado por el autor), llama.cpp (GGUF de Unsloth), LM Studio.
- Aceleración: decodificación especulativa mediante la cabeza eagle oficial para reducir latencia; cuantización NVFP4 para mejorar throughput.
- Latencia y throughput: la model card indica un 40% de reducción en tiempo de finalización extremo a extremo en configuración optimizada para latencia y 3x más peticiones por segundo en configuración optimizada para throughput frente a Mistral Small 3. No se aportan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral Small 4 119B A6B | 119B | 6.5B | 256k | Apache 2.0 | Multimodal, modo razonamiento conmutable, function calling |
| GPT-OSS 120B | 120B (no confirmado en la info) | no disponible | no disponible | no disponible | Mistral Small 4 lo iguala o supera en AA LCR, LiveCodeBench y AIME25 con salidas más cortas |
| Mistral Small 3.2 24B Instruct | 24B | denso | no disponible | Apache 2.0 | Referencia interna de Mistral para modo sin razonamiento |
| Magistral Small 2509 | no disponible | no disponible | no disponible | no disponible | Referencia interna para verbosidad del modo razonamiento |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; conviene realizar auditorías propias antes de desplegar en producción.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en modo `reasoning_effort="none"` donde no hay verificación paso a paso.
- El contexto de 256k tokens es amplio, pero el coste de KV cache crece de forma lineal y puede degradar el throughput en despliegues con muchas peticiones concurrentes.
- El modo razonamiento aumenta la verbosidad y el coste; la model card recomienda `reasoning_effort="high"` solo para tareas complejas.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, el repositorio aquí referenciado es una réplica de un tercero (Elster-1) con 0 descargas; para producción conviene usar el checkpoint oficial de Mistral AI.
- El soporte de idiomas listado incluye más de veinte lenguas, pero la calidad relativa por idioma no está cuantificada en la información disponible.
- No se especifican límites de uso aceptable más allá de la licencia Apache 2.0; es responsabilidad del integrador aplicar filtros de contenido.

## Enlaces

- Repositorio en Hugging Face (réplica): https://huggingface.co/Elster-1/Mistral-Small-4-119B-2603
- Checkpoint oficial de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Cabeza eagle para decodificación especulativa: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603-eagle
- Checkpoint NVFP4: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603-NVFP4
- Mistral Small 3.2 24B Instruct: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Magistral Small 2509: https://huggingface.co/mistralai/Magistral-Small-2509
- GGUFs de Unsloth: https://huggingface.co/unsloth/Mistral-Small-4-119B-2603-GGUF
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
