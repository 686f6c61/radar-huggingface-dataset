# agentionai/Hy4.1-flash-AP-GGUF

## Resumen

Hy4.1-flash-AP-GGUF es una cuantización en formato GGUF de Hy4.1-flash, un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por Tencent Hy y reencodificado por AgentionAI para su uso en llama.cpp. El modelo completo cuenta con 218.938.353.741 parámetros totales (unos 220B), de los que aproximadamente 12B están activos por token, lo que reduce el coste computacional frente a un transformer denso de tamaño equivalente.

La release se distribuye en dos variantes cuantizadas de precisión mixta Q4 (AP-Q4_K_XL, de 162,5 GB, y una versión rápida de 160,7 GB con un 17% más de velocidad de decodificación), más un proyector de visión opcional en F16 de 0,97 GB. Incluye una tabla Engram de 63 GB que puede mantenerse en disco mediante `--lazy-mode on`, permitiendo ejecutar el modelo en máquinas con 128 GB de memoria y unos 90 GB en GPU.

Su relevancia actual reside en que permite desplegar localmente un MoE multimodal de 220B con soporte de tool calling y razonamiento separado usando llama.cpp, algo habitualmente reservado a infraestructura de servidor. La licencia aplicada es la Tencent Hy License versión 1.0, con condiciones comerciales específicas para empresas de servicios gestionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (texto e imagen) |
| Parametros totales | 218.938.353.741 (~220B) |
| Parametros activos | ~12B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AP-Q4_K_XL, AP-Q4_K_XL-fast (tipos tensor estándar de llama.cpp); proyector de visión F16 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp); proyector de visión en GGUF F16 |

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo de mezcla de expertos de tipo transformer con unos 220B de parámetros totales y aproximadamente 12B activos por token. La variante distribuida por AgentionAI mantiene la arquitectura original y añade dos innovaciones de ejecución: la tabla Engram de 63 GB, que actúa como memoria de conocimiento de gran tamaño que puede leerse desde disco bajo demanda, y un borrador interno de decodificación especulativa denominado DFly2.1, que no está incluido en estas conversiones porque los runtimes de llama.cpp no lo soportan.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que los pesos originales son de Tencent Hy y que AgentionAI solo realizó la conversión y reencodificación a tensores GGUF estándar. La cuantización AP-Q4_K_XL presenta una divergencia KL media de 0,1545 frente al modelo BF16 original en un contexto de 4k, con un 89,4% de coincidencia en el token top-1.

## Capacidades

- Generación de texto conversacional y razonamiento, con salida de razonamiento separada del contenido final.
- Procesamiento de imagen mediante el proyector `mmproj-Hy4.1-flash-F16.gguf` (modelo image-text-to-text).
- Soporte de tool calling y function calling a través de la plantilla de chat propia del modelo activada con `--jinja`.
- Capacidades de agente de programación: la suite de test del autor de 152 tareas de agente de código obtiene 137 superadas con AP-Q4_K_XL y 136 con la versión rápida (media de 2 ejecuciones).
- Decodificación especulativa integrada en el modelo original (DFly2.1), aunque no disponible en estas conversiones GGUF.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local: el modelo se puede integrar en un flujo de trabajo de agentes de código con tool calling y plantilla Jinja, ejecutándose en una máquina de 128 GB con unos 90 GB en GPU, lo que permite un asistente tipo IDE completamente privado sin depender de la nube.
- Análisis de imagen en local: usando el proyector de visión F16 junto con `--swa-full` y lotes de 4096, el modelo describe imágenes de referencia; adecuado para tareas de descripción y extracción de contenido visual en entornos sin conexión.
- Investigación reproducible sobre cuantización: la tabla de divergencia KL publicada permite comparar la fidelidad de AP-Q4_K_XL (0,1545 de KL media, 89,4% de coincidencia top-1) frente al original BF16, útil para estudios de compresión de MoE.
- Servicio de chat multiusuario con llama-server: el modelo expone compatibilidad con endpoints OpenAI-style y soporta tool calling, por lo que puede sustituir parcialmente APIs comerciales en cargas convexas de razonamiento donde se controla la latencia.
- Prototipado de agentes de múltiples pasos: la generación de razonamiento separado permite trazer y depurar cadenas de pensamiento antes de emitir la respuesta final, algo útil en pipelines de evaluación de agentes.
- Despliegue educativo y de prototipado: la variante rápida (160,7 GB, 1,17× de velocidad de decodificación) reduce costes iterativos en experimentos donde una pérdida mínima de calidad (0,1794 de KL media) es aceptable.

## Benchmarks y rendimiento

| Metrica | AP-Q4_K_XL | AP-Q4_K_XL fast |
|---|---:|---:|
| Divergencia KL media | 0,1545 | 0,1794 (16% mayor) |
| Divergencia KL percentil 99 | 2,99 | 3,74 |
| Coincidencia en token top-1 | 89,4% | 88,6% |
| Velocidad de decodificación | 1× | ~1,17× |
| Tareas de agente de código (152) | 137 superadas | 136 superadas |

Los datos comparan cada archivo con el modelo BF16 original en un contexto de 4k. La prueba de agente de código utilizó unos 2.550 tokens de salida por tarea en AP-Q4_K_XL y unos 2.640 en la variante rápida. No se publican benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Con `--lazy-mode on`, la tabla Engram de 63 GB permanece en disco y unos 90 GB residen en GPU, lo que permite ejecutar el modelo en una máquina con 128 GB de memoria.
- Sin `--lazy-mode on`, el modelo no cabe en una máquina de 128 GB.
- Se probó en llama.cpp upstream (release b13171) con `-ngl 99`.
- Para entrada de imagen es necesario activar `--swa-full` y aumentar los lotes (`-b 4096 -ub 4096`); sin `--swa-full`, las respuestas sobre imágenes terminan con "Context size has been exceeded".
- La velocidad de decodificación relativa se midió en una única máquina con el mismo build y configuración para ambos archivos; no hay cifras absolutas de tokens por segundo en la información proporcionada.
- No se detallan GPUs concretas recomendadas (A100, H100, RTX 4090, etc.); el único requisito cuantificado es el presupuesto de memoria descrito.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Formato | Licencia |
|---|---|---|---|---|
| agentionai/Hy4.1-flash-AP-GGUF | ~220B | ~12B | GGUF Q4 | Tencent Hy License 1.0 |
| tencent/Hy4.1-flash (original) | ~220B | ~12B | BF16 (repositorio base) | Tencent Hy License 1.0 |

No se proporcionan datos comparativos con otras alternativas de la misma categoría (MoE multimodal en GGUF); la única comparación disponible es frente al modelo base BF16 original, con las métricas de divergencia KL recogidas en la sección de benchmarks.

## Limitaciones y advertencias

- Se trata de una cuantización a Q4 con pérdida medible frente al original BF16: 0,1545 de divergencia KL media y 89,4% de coincidencia en el token top-1 en AP-Q4_K_XL.
- La decodificación especulativa integrada en el modelo original (DFly2.1) no está disponible en estas conversiones, por lo que no se aprovecha esa aceleración.
- El valor de contexto máximo del modelo no está indicado; las pruebas de fidelidad se hicieron solo a 4k.
- La licencia Tencent Hy License 1.0 impone obligaciones específicas: las empresas de servicios gestionados necesitan una licencia escrita separada de Tencent cuando superan los 50 millones de USD de ingresos en cualquier periodo de 12 meses, o antes de usar el modelo en un producto con más de 100 millones de usuarios activos mensuales; los usos estrictamente internos están exentos.
- Estos archivos son versiones modificadas de los pesos originales (convertidos y reencodificados); es aplicable el artículo 10 de la licencia.
- Para la entrada de imagen se requiere configuración adicional (`--swa-full`, lotes de 4096); sin ella la inferencia falla por agotamiento de contexto.
- No hay información disponible sobre sesgos, idiomas soportados, riesgos de alucinación específicos ni evaluaciones estándar de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentionai/Hy4.1-flash-AP-GGUF
- Modelo base original: https://huggingface.co/tencent/Hy4.1-flash
- Perfil del autor de la cuantización: https://huggingface.co/agentionai
- Perfil de Tencent Hy: https://huggingface.co/tencent
- Licencia (archivo del repositorio): https://huggingface.co/agentionai/Hy4.1-flash-AP-GGUF/blob/main/LICENSE
