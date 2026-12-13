# AugmentationAI/augmem

## Resumen

augmem es un adaptador residual de pequeño tamaño (192,2 KiB) diseñado para complementar el modelo de embeddings `nomic-ai/nomic-embed-text-v1.5` en tareas de recuperación de memoria a largo plazo. Lo desarrolla Augmentation AI (2821478 ALBERTA INC.) y se distribuye como parte del ecosistema augmem, un motor de memoria local escrito en Rust que se publica por separado. El adaptador no es un modelo generativo: es un ajuste fino ligero que modifica las representaciones del encoder base para mejorar la recuperación de recuerdos conversacionales, temporales y de preferencias en contextos de agentes y asistentes.

El problema que aborda es la baja precisión de los embeddings genéricos cuando se usan como base de un sistema de memoria persistente: el modelo base acierta el documento relevante en primera posición en el 88,33 % de los casos, mientras que el adaptador eleva esa cifra al 95 % en la evaluación sintética declarada por el autor. El adaptador se entrena únicamente con tripletas contrastivas sintéticas generadas en CPU, sin dependencias de PyTorch ni de runtimes de ML externos, y se valida contra el runtime nativo en Rust del motor augmem.

La relevancia actual del proyecto reside en su enfoque local-first y en su integración con MCP (Model Context Protocol), que permite conectarlo a clientes de agentes. No obstante, conviene subrayar que el resultado estrella del proyecto (98,0 % en LongMemEval-S) corresponde al sistema alojado completo con un adaptador privado y un lector Claude, no a este adaptador descargable, cuya evaluación propia es la del estudio sintético de 60 consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual sobre encoder transformer `nomic-embed-text-v1.5` (cabezas `head.a [32,768]`, `head.b [768,32]`, `head.scale = 0.5`) |
| Parametros totales | No disponible (el artefacto pesa 196.836 B; el encoder base se distribuye aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del encoder base `nomic-embed-text-v1.5`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | Safetensors (`adapters/augmem-basic-v1.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un módulo residual de dos proyecciones lineales (`head.a` de 32×768 y `head.b` de 768×32) con un factor de escala de 0,5, aplicado sobre las representaciones del encoder `nomic-embed-text-v1.5`. No es un transformer completo ni un modelo generativo: su función es reorientar el espacio de embeddings del encoder base hacia la recuperación de memoria conversacional. El motor augmem, que ejecuta la recuperación, se distribuye de forma independiente y no forma parte de este repositorio.

El entrenamiento se realizó íntegramente en CPU local con coste cero, usando exclusivamente el modelo base público y tripletas contrastivas 100 % sintéticas de tipo conversacional, temporal y de preferencias (semilla 20261208), sin dependencias de PyTorch ni de runtimes de ML externos. La validación se hizo a través del runtime nativo en Rust `augmem_nomic::Runtime`, con una deriva máxima float32 entre Python y Rust de 9,74e-8. El autor declara que el adaptador se entrenó sin ajustar sobre el conjunto de evaluación Fresh-267 del estudio LongMemEval-S.

## Capacidades

- Extracción de características (feature-extraction) para recuperación de memoria a largo plazo sobre el encoder base.
- Mejora de la recuperación de recuerdos conversacionales, temporales y de preferencias mediante tripletas contrastivas.
- Integración con el motor augmem a través de MCP (Model Context Protocol) para clientes de agentes.
- Ejecución local-first: el adaptador y el motor están pensados para correr en local sin servicios externos.
- Verificación offline de evidencias mediante scripts incluidos (`verify.py`, `regrade.py`).
- Proyección determinista en CPU para comprobar pesos y cómputo (`reproduce_basic_adapter_eval.py`).
- No soporta generación de texto, tool calling, visión ni audio por sí mismo; esas capacidades dependen del lector y del motor externos.

## Casos de uso

- Memoria persistente para agentes conversacionales: el adaptador mejora la recuperación de recuerdos previos en un almacén local gestionado por el motor augmem, lo que resulta adecuado para asistentes que necesitan recordar preferencias y contexto entre sesiones.
- Recuperación aumentada en asistentes de soporte: al elevar el Recall@1 del encoder base del 88,33 % al 95 % en el estudio declarado, reduce la necesidad de reordenar manualmente los documentos recuperados en conversaciones multi-turno.
- Despliegue local-first en entornos con requisitos de privacidad: al ejecutarse en CPU y sin servicios externos, encaja en escenarios donde los datos no pueden salir de la máquina.
- Integración con clientes MCP: se arranca como proceso desde un cliente MCP (`--mcp --store memory.store`), lo que permite añadir memoria a largo plazo a herramientas compatibles con el protocolo.
- Evaluación y auditoría de sistemas de memoria: los scripts de verificación offline permiten comprobar hashes y recuentos de etiquetas guardadas, útil para validar evidencias en pipelines de investigación.
- Prototipado de sistemas de recuperación sobre `nomic-embed-text-v1.5`: al ser un adaptador de 192 KiB, se puede probar y comparar frente al baseline sin reentrenar el encoder completo.
- Investigación en recuperación temporal: las tripletas sintéticas incluyen señales temporales, lo que permite experimentar con consultas que dependen de fechas y secuencias de eventos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false` en el model-index):

| Configuracion (60 consultas disjuntas / 180 documentos sobre `nomic-embed-text-v1.5`) | Recall@1 | Recall@3 | MRR |
|---|---:|---:|---:|
| Baseline (`nomic-embed-text-v1.5`, sin adaptador) | 88,33 % (53/60) | 100,00 % | 0,9417 |
| Adaptado (`augmem-basic-v1.safetensors`, 192,2 KiB) | 95,00 % (57/60, +6,67 pp) | 100,00 % | 0,9722 (+0,0306) |

Además, el autor declara un resultado de sistema alojado de 98,0 % (490/500) en LongMemEval-S, autodeclarado el 12 de diciembre de 2026, con recuperación y empaquetado de evidencias por parte de Augmentation AI y respuestas de Claude (`claude-opus-5-5`), calificado con el evaluador oficial `evaluate_qa.py` usando `gpt-4o-2024-08-06`. Este resultado corresponde al sistema alojado con un adaptador privado y un lector, no al adaptador descargable. El autor indica además 228/233 en Lab y 262/267 en Fresh, y que el lector anterior obtenía 473/500 (94,6 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado; depende del encoder base `nomic-embed-text-v1.5` y del motor augmem.
- GPU recomendadas: no disponible; el entrenamiento y la proyección determinista se ejecutaron en CPU.
- Cabe en GPU de consumo: no disponible; el adaptador en sí ocupa 192,2 KiB, pero el encoder base y el motor determinan el requisito real.
- Opciones de despliegue: motor augmem (binario Rust) arrancado desde un cliente MCP con `AUGMEM_NOMIC_ADAPTER` apuntando al safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| augmem (adaptador basic) | Adaptador residual sobre encoder | 192,2 KiB (adaptador) | No disponible | Recall@1 95,00 % en eval sintética de 60 consultas | AGPL-3.0-or-later | Hugging Face |
| `nomic-ai/nomic-embed-text-v1.5` (baseline) | Encoder de embeddings | No disponible en la informacion | No disponible | Recall@1 88,33 % en la misma eval | No disponible en la informacion | Hugging Face |
| Sistemas de memoria con lector generativo (p. ej. el sistema alojado de augmem) | Pipeline retrieval + LLM | No disponible | No disponible | 98,0 % en LongMemEval-S (autodeclarado) | AGPL-3.0-or-later (proyecto) | Servicio alojado |

No se dispone de datos de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-step por sí mismo; requiere el encoder base y el motor augmem.
- Solo soporta inglés (`en`); no se declaran capacidades multilingües.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden de una evaluación sintética de 60 consultas y 180 documentos, de tamaño reducido.
- El resultado de 98,0 % en LongMemEval-S corresponde al sistema alojado con un adaptador privado y un lector Claude, no al adaptador descargable; no debe atribuirse a este artefacto.
- El autor reconoce que se quedó por debajo de su objetivo del 98,8 % y que mantuvo dos problemas de etiquetado conocidos entre los diez fallos.
- Licencia AGPL-3.0-or-later: impone obligaciones de copyleft para uso en red; el autor ofrece licencias comerciales por contacto (`admin@augmentationai.com`).
- El motor se distribuye por separado y no está incluido en el repositorio de Hugging Face (tamaño del repo: 0,0 GB).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un adaptador de recuperación, el riesgo recae en el lector y en los datos almacenados.
- El repositorio tiene 35 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/AugmentationAI/augmem
- Repositorio del motor augmem: https://github.com/augmentation-ai/augmem#readme
- Release v0.3.2 del motor: https://github.com/augmentation-ai/augmem/releases/tag/v0.3.2
- Benchmarks y evidencias LongMemEval-S: https://github.com/augmentation-ai/augmem/tree/main/bench/longmemeval-s-20261212
- Ficheros de prueba locales: eval/longmemeval-s-20261212/README.md (dentro del repositorio)
- Descargas y archivos fuente: https://augmentationai.com/download/
- Benchmarks y recibos: https://augmentationai.com/benchmarks/
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
