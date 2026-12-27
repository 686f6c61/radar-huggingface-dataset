# Kawlyn/qwen3-8b-q4_k_m-loom

## Resumen

Qwen3-8B en formato cuantizado Q4_K_M (5,03 GB) empaquetado como bundle HRX Loom v0.3.0. El modelo base es Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parámetros desarrollado por Alibaba Qwen, y la ficha corresponde a una compilación de terceros publicada por Kawlyn orientada a GPUs AMD de consumo con arquitecturas RDNA4 y RDNA3. El problema que resuelve es la ejecución local de un modelo de 8,2B con cuantización de 4 bits y ajuste específico para silicio AMD, un nicho históricamente peor cubierto que el de CUDA.

La relevancia del bundle está en sus cifras verificadas sobre una AMD Radeon RX 9060 XT de 8 GB (objetivo `gfx1200`): 61,5 tok/s en generación de código (0,44 tok/s/W), 3.434 tok/s de prefill para 1K de contexto, 17/18 en usabilidad global, 8/8 en JSON y herramientas, y 3/3 en pruebas NIAH a 8K. Se distribuye con dos presets, `chat` (16K de contexto, `rows=4`) y `chat-8gb` (8K, `rows=1`), e integra cuantización con matriz de importancia (imatrix). El repo ocupa 5,0 GB y la licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según model card; el detalle completo de Qwen3-8B no se reproduce en la ficha del bundle) |
| Parametros totales | 8.190.735.360 (8,2B) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | Hasta 16K en preset `chat` (`rows=4`); 8K en preset `chat-8gb` (`rows=1`), ambos sobre RX 9060 XT de 8 GB |
| Tipos de cuantizacion | GGUF `Q4_K_M` con imatrix (cuantización de matriz de importancia) |
| Idiomas soportados | No disponible en la información del bundle |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, empaquetado como bundle HRX Loom (`library_name: hrx-loom`) |
| Tamano del repo | 5,0 GB (pesos cuantizados de 5,03 GB) |
| Libreria / runtime | HRX Loom v0.3.0, con servicio `loom-serve` |
| Plataformas objetivo | AMD GPU `@rdna4` (`gfx1200`) y `@rdna3` |
| Modelo base | Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 8,2B parámetros de la familia Qwen3. La model card del bundle no documenta el tamaño del conjunto de entrenamiento, la composición del corpus ni si el modelo base se entrenó con RLHF o DPO; esa información corresponde a la ficha de Qwen/Qwen3-8B, no a esta. El bundle no modifica los pesos lógicamente: los cuantiza a `Q4_K_M` utilizando una matriz de importancia (imatrix) para preservar los canales con mayor impacto en la salida.

La innovación técnica del paquete es la compilación para vLLM alternativo propio de Kawlyn, HRX Loom v0.3.0, con kernels específicos para RDNA4 y RDNA3 y una gestión de memoria por `rows` que ajusta el número de filas residentes: `rows=4` permite 16K de contexto y `rows=1` deja 8K, ambos dentro de los 8 GB de una RX 9060 XT. No se documentan decodificación especulativa, attention linear ni otros mecanismos de aceleración más allá del ajuste de prefill y generación a nivel de kernel.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`), con ventana efectiva de 8K o 16K según preset.
- Salida estructurada en JSON: 8/8 en las pruebas JSON y herramientas reportadas por el autor.
- Soporte de tool calling y function calling, según el resultado 8/8 en la categoría "JSON/Tools".
- Razonamiento de varios pasos y uso de herramientas en agentes (la model card no detalla la implementación de tool calling; corresponde a las capacidades nativas de Qwen3-8B).
- Recuperación de información en contexto largo: 3/3 en pruebas de aguja en pajar (NIAH) a 8K.
- Capacidades multilingües: no disponibles en la información proporcionada; dependen del modelo base Qwen3-8B.
- Compatible con endpoints tipo API (`endpoints_compatible`) mediante `lemonade pull` y `loom-serve`.
- Capacidades de visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores con GPU AMD: el bundle logra 61,5 tok/s en generación de código sobre una RX 9060 XT de 8 GB, lo que permite autocompletado y chat con el repositorio en una estación de trabajo sin CUDA ni nube.
- Atención al cliente automatizada: conversaciones multi-turno con hasta 16K de contexto en el preset `chat`, suficiente para concatenar historial de sesión e información de cuenta sin truncar.
- Extracción de datos estructurados en pipelines: el resultado 8/8 en JSON y herramientas lo hace utilizable para catálogos, extracción de campos desde correos o formularios y validación de respuestas en formato estricto.
- Orquestación de agentes con tool calling: integrado como backend de un agente que consulta APIs internas, ejecuta funciones locales y encadena acciones, con 8K de contexto y `loom-serve` como servidor local.
- Resumen y preguntas sobre documentos largos: con 8K de ventana y 3/3 en NIAH a esa longitud, sirve para resumir contratos o informes que caben en una sola pasada o mediante chunking sencillo.
- Despliegue en estaciones de trabajo y entornos de borde con hardware AMD: al empaquetar kernels para `@rdna4` y `@rdna3`, evita la pérdida de rendimiento típica de ejecutar GGUF genérico sobre ROCm, con 0,44 tok/s/W en generación de código.
- Evaluación y benchmarking de variantes cuantizadas: el bundle publica métricas sobre el modelo base cuantizado y un panel comparativo, útil para equipos que eligen cuantización antes de fijar producción.

## Benchmarks y rendimiento

Métricas publicadas por el autor del bundle sobre AMD Radeon RX 9060 XT (8 GB, `gfx1200`, Loom `@rdna4`) con Q4_K_M:

| Metrica | Valor |
|---|---|
| Generacion de codigo | 61,5 tok/s (0,44 tok/s/W) |
| Prefill 1K | 3.434 tok/s |
| Usabilidad global | 17/18 |
| JSON / Tools | 8/8 |
| NIAH a 8K | 3/3 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son de inferencia y usabilidad sobre hardware concreto, no de evaluación de calidad del modelo base.

## Requisitos de hardware

- VRAM estimada: el repo pesa 5,0 GB y los pesos Q4_K_M ocupan 5,03 GB; sumado a la caché KV y al contexto, encaja en 8 GB con `rows=1` y en 8 GB con más margen a menor contexto.
- GPU verificada: AMD Radeon RX 9060 XT de 8 GB (`gfx1200`), con presets `chat` (16K, `rows=4`) y `chat-8gb` (8K, `rows=1`).
- Arquitecturas soportadas: AMD `@rdna4` y `@rdna3`, compiladas en el bundle HRX Loom v0.3.0.
- Cabe en GPU de consumo: sí, en GPU AMD de 8 GB o más de las generaciones RDNA3 y RDNA4. No hay soporte declarado para CUDA/NVIDIA en esta ficha.
- Opciones de despliegue: HRX Loom (`loom-serve`), flujo Lemonade (`lemonade pull Kawlyn/qwen3-8b-q4_k_m-loom`), y por ser GGUF compatible con el ecosistema GGUF estándar, aunque los kernels Loom son específicos de AMD.
- Latencia y throughput: 61,5 tok/s de generación de código y 3.434 tok/s de prefill a 1K sobre RX 9060 XT; sin datos de latencia por petición ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/qwen3-8b-q4_k_m-loom | 8,2B densos, Q4_K_M (5,03 GB) | 8K / 16K segun preset | 61,5 tok/s gen. codigo en RX 9060 XT; 17/18 usabilidad | Apache-2.0 | Huawei Hub, via Lemonade; 0 descargas, 0 likes |
| Qwen/Qwen3-8B | 8,2B densos, FP16 | Segun ficha oficial del modelo (no disponible aqui) | No disponible en esta ficha | Apache-2.0 | Oficial, ampliamente usado |
| Cuantizaciones GGUF Q4_K_M genericas de Qwen3-8B | 8,2B densos | Depende del runtime | No disponible en esta ficha | Apache-2.0 | Repos de terceros; rendimiento en AMD depende de los kernels |

La diferencia práctica del bundle Kawlyn no está en la calidad del modelo (es Qwen3-8B) sino en los kernels compilados para RDNA3/RDNA4 y los presets de memoria para 8 GB. Los datos de Qwen3-8B fuera de este bundle no se han publicado en la información disponible.

## Limitaciones y advertencias

- Es un modelo cuantizado a 4 bits: puede perder calidad en tareas sensibles a precisión numérica (matemáticas exactas, código con lógica fina) respecto al Qwen3-8B en FP16. No se han publicado comparativas de calidad del bundle frente al original.
- Repositorio nuevo y sin tracción: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-27. No hay evidencia de mantenimiento a largo plazo.
- Los kernels están compilados solo para AMD RDNA3/RDNA4: en NVIDIA, Apple u otras GPU no se puede esperar el rendimiento reportado y el soporte no está declarado.
- Los 16K de contexto dependen del preset `chat` (`rows=4`) y de la VRAM disponible; en tarjetas de 8 GB con mucha actividad de memoria puede ser necesario bajar a `chat-8gb` (8K).
- Riesgo de alucinación inherente a un modelo de 8B, sin datos de mitigación ni de entrenamiento con RLHF en la ficha.
- Sesgos y cobertura idiomática: no disponibles en la información del bundle; dependen del modelo base Qwen3-8B.
- Licencia Apache-2.0 heredada: permisiva y apta para uso comercial, pero conviene verificar las condiciones del ecosistema HRX Loom/Lemonade usados para ejecutarlo, que no se detallan en la ficha.
- Las cifras de rendimiento y usabilidad son del autor y se refieren a una única GPU (RX 9060 XT 8 GB); no hay validación independiente.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Kawlyn/qwen3-8b-q4_k_m-loom
- Panel de benchmarks y modelos Loom del autor: https://kawlyn.github.io/rx9070xt-loom-models/
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Papers, repositorios, demos adicionales: no disponibles en la información proporcionada.
