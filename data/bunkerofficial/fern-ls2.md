# BunkerOfficial/Fern-LS2

## Resumen

Fern-LS2 es un modelo derivado de ByteDance/Ouro-1.4B, desarrollado por BunkerOfficial, concebido como verificador de memoria de Tier-1 por defecto para la librería `fern-memory`. El modelo parte de un backbone de 1.400 millones de parámetros con arquitectura de transformer en bucle (looped transformer) y le añade adaptadores LoRA por bucle, junto con cabezas de memoria específicas para tareas de verificación y recuperación de información.

La propuesta del modelo no es la generación de texto generalista, sino la verificación de memorias y evidencias dentro de un pipeline de recuperación: incorpora cabezas de elección, de span, de estado, de multi-evidencia y de parada óptima (optimal-stopping halt). Esto lo sitúa en la categoría de modelos especializados en retrieval y memoria, más que en asistentes conversacionales.

Es relevante ahora por su integración directa con la herramienta `fern-memory`: al instalarla y ejecutar `fern setup`, la primera llamada a `MemoryBank.verify_tier1()` descarga y carga automáticamente `BunkerOfficial/Fern-LS2`. Su licencia Apache 2.0 y su formato safetensors sin pickle facilitan la inspección y el despliegue en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con backbone Ouro-1.4B y adaptadores LoRA por bucle |
| Parametros totales | 1.4B (backbone) más adaptadores LoRA y cabezas de memoria; total exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`Fern-LS2.safetensors` + `config.json`, zero-pickle) |

## Arquitectura y entrenamiento

Fern-LS2 se construye sobre `ByteDance/Ouro-1.4B`, fijado en la revisión `574fa66cb8bf5abdc979642d01cf2b79b16bfab1`. Ouro es un modelo de arquitectura looped transformer, en el que un mismo bloque se reutiliza en varios bucles de cómputo. Sobre ese backbone, el autor añade adaptadores LoRA por bucle (Per-Loop LoRA) con `rank=12` y `num_loops=4`, aplicados a las proyecciones `q`, `v`, `o`, `gate`, `up` y `down`.

Además, incorpora varias cabezas de memoria especializadas: dimensión `d_fast=512` y `d_slow=256`, con cabezas de elección (choice), de span, de estado (status), de multi-evidencia y de parada óptima (optimal-stopping halt). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La distribución de pesos en safetensors sin pickle es una decisión de seguridad relevante para su carga automatizada.

## Capacidades

- Verificación de memoria de Tier-1: evaluación de evidencias y memorias recuperadas dentro del pipeline `fern-memory`.
- Selección de evidencia (choice head): elección entre candidatos de memoria o pasajes.
- Extracción de span: localización de fragmentos relevantes en el contexto.
- Clasificación de estado (status head): determinación del estado de una verificación.
- Multi-evidencia: manejo de varias piezas de evidencia de forma conjunta.
- Parada óptima (optimal-stopping halt): decisión de cuándo detener el proceso de verificación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque la naturaleza de bucle y parada óptima sugiere procesamiento iterativo.
- Capacidades multilingües: no disponibles.
- Capacidades especiales adicionales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Verificación de memoria en pipelines RAG: Fern-LS2 actúa como verificador de Tier-1 dentro de `fern-memory`, comprobando si una memoria recuperada es válida antes de pasarla al generador, lo que reduce respuestas basadas en recuperaciones erróneas.
- Filtrado de evidencias en sistemas de recuperación: gracias a la cabeza de elección y a la de span, puede seleccionar el pasaje correcto entre varios candidatos y descartar los irrelevantes.
- Deduplicación y control de estado de memorias: la cabeza de estado permite clasificar el estado de una memoria (válida, obsoleta, contradictoria) en un banco de memoria persistente.
- Agregación de multi-evidencia: en escenarios donde una afirmación requiere varias fuentes, el modelo puede evaluar el conjunto de evidencias de forma conjunta antes de emitir un veredicto.
- Control de coste computacional en verificación: la cabeza de parada óptima decide cuándo detener el bucle de verificación, evitando cómputo innecesario en produccción.
- Integración como servicio de memoria en asistentes: al cargarse automáticamente mediante `MemoryBank.verify_tier1()`, se puede desplegar como componente de un asistente con memoria a largo plazo sin configuración manual adicional.
- Auditoría de memorias en sistemas de agentes: verificación de que las memorias almacenadas por un agente siguen siendo consistentes antes de reutilizarlas en una nueva sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un backbone de 1.4B en FP16 requiere aproximadamente 2.8 GB solo para pesos, a los que hay que sumar adaptadores LoRA y cabezas de memoria; el tamaño del repo (2.8 GB) es coherente con pesos en FP16.
- GPU recomendadas: no disponible. Por tamaño, una GPU consumer de 8 GB o más podría alojar el modelo en FP16; para cuantización a 4 bits bastarían GPUs de 4-6 GB, aunque no hay datos oficiales.
- ¿Cabe en consumer GPU?: probablemente sí en GPUs de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090), si bien no se confirma en la información disponible.
- Opciones de despliegue: la vía documentada es `fern-memory` (`pip install fern-memory` + `fern setup`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fern-LS2 | 1.4B (backbone) + LoRA/cabezas | No disponible | Verificación de memoria / retrieval | Apache 2.0 | Hugging Face |
| ByteDance/Ouro-1.4B | 1.4B | No disponible | Modelo base generalista (looped transformer) | No disponible en la información | Hugging Face |
| Alternativas de verificación de retrieval dedicadas | No disponible | No disponible | Verificación de evidencias | No disponible | No disponible |

No se dispone de información sobre modelos comparables directos en la categoría de verificación de memoria con cabezas especializadas. La comparación más directa es con su modelo base, Ouro-1.4B, del que hereda la arquitectura.

## Limitaciones y advertencias

- Modelo especializado: no está pensado como generador de texto generalista; su uso fuera del pipeline `fern-memory` no está documentado.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento multilingüe.
- Longitud de contexto no disponible: no se puede planificar su uso con contextos largos sin validación previa.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en tareas de verificación, un falso positivo podría propagar memorias erróneas.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Ouro-1.4B, cuya licencia no se detalla en la información proporcionada.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere un proyecto reciente y sin validación comunitaria amplia.
- Dependencia de la herramienta: la carga automática está ligada a `fern-memory` y a la revisión fijada del backbone; cambios en la herramienta podrían afectar a la integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BunkerOfficial/Fern-LS2
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Herramienta fern-memory: https://www.coelfern.com
