# karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw

## Resumen

G4-MeroMero-v2-31B-FITQ-3.25bpw es una versión cuantizada del modelo zerofata/G4-MeroMero-v2-31B, un modelo de lenguaje de 31B parámetros (32,68B según los datos de planificación de la model card) orientado a generación de texto y conversación. La cuantización la ha realizado el usuario karwin7664 mediante el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización con trellis que produce checkpoints deterministas y neutrales en cuanto a hardware.

El checkpoint resultante ocupa 15,36 GB con una tasa efectiva de 3,25 bits por peso (bpw), lo que permite ejecutar el modelo en configuraciones con 18 GiB de VRAM mediante offload híbrido GPU+CPU/RAM. La model card indica que el archivo `.fitq` es portable entre runtimes CUDA (sm_70 a sm_120) y Apple Metal sin reconversión específica por arquitectura.

Es relevante para quienes quieran desplegar un modelo de 31B con contexto declarado de 128k en hardware de gama media o consumer, a costa de una pérdida de precisión derivada de la cuantización agresiva a 3,25 bpw. La licencia es apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base G4-MeroMero-v2-31B; detalles no incluidos en la información proporcionada) |
| Parámetros totales | 32,68B (según planificación FITQ); nominalmente 31B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k (objetivo de conversión FITQ) |
| Tipos de cuantización | FITQ 1.0 trellis, 3,25 bpw; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0), 15,36 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base zerofata/G4-MeroMero-v2-31B (tipo de transformer, composición del dataset, número de tokens de entrenamiento, uso de RLHF/DPO, etc.) en la documentación proporcionada. La model card del checkpoint cuantizado solo describe el proceso de conversión, no el entrenamiento original.

La innovación técnica documentada se refiere al proceso de cuantización: FITQ 1.0 es un esquema de cuantización con trellis que genera checkpoints deterministas y verificables (con SHA-256 y comando `fitq verify`). La conversión se realizó en EPYC2 (3× Tesla V100, sm_70) usando un fork público de FITQ para Volta. El plan de cuantización fija el presupuesto de VRAM (18 GiB), el contexto (128k) y el dtype de KV (q8) como únicos parámetros que determinan la asignación. Dado que 18 GiB no bastan para alojar pesos más KV en GPU (el KV q8 a 131072 tokens requiere 11,25 GiB por tarjeta), el checkpoint está pensado para offload híbrido GPU+CPU/RAM.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation).
- Contexto extendido declarado de hasta 128k tokens, útil para documentos largos o historiales extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Al ser una cuantización, conserva las capacidades del modelo base en la medida en que la precisión de 3,25 bpw las preserve; no se documenta una evaluación cualitativa de la degradación.

## Casos de uso

- Despliegue en hardware consumer con offload: el checkpoint está dimensionado para 18 GiB de VRAM con offload híbrido GPU+CPU/RAM, lo que permite ejecutar un modelo de 31B en una RTX 4090 (24 GB) o configuraciones similares con RAM suficiente, a cambio de mayor latencia por el trasiego de pesos.
- Procesamiento de documentos largos: con contexto declarado de 128k tokens, adecuado para resumir o analizar contratos, informes o bases de código extensas en una sola pasada.
- Prototipado e investigación: la licencia apache-2.0 y el formato portable facilitan experimentar con un modelo de 31B en entornos de laboratorio sin clusters dedicados.
- Chat conversacional de dominio general: el pipeline text-generation y la orientación conversacional lo hacen apto para asistentes de texto en aplicaciones internas.
- Evaluación comparativa de cuantización: útil como referencia para medir la degradación de calidad de FITQ 3,25 bpw frente al modelo base en tareas concretas.
- Inferencia en Apple Silicon: la portabilidad a Metal permite ejecutarlo en equipos Mac con memoria unificada suficiente, sin reconversión del archivo.
- Pipelines de generación por lotes tolerantes a latencia: el offload permite throughput aceptable en tareas offline donde la latencia por token no es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del checkpoint cuantizado no incluye métricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM objetivo: 18 GiB con KV cache en q8 (según el plan de conversión FITQ).
- El modelo completo no cabe en GPU a ese presupuesto: requiere offload híbrido GPU+CPU/RAM; incluso a 2 bits se necesitarían al menos 25,35 GiB por tarjeta para pesos más KV a 128k.
- GPU compatibles: runtimes CUDA sm_70, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 (V100, A100, RTX 30/40/50, H100) y Apple Metal.
- Cabe en GPU consumer con offload: RTX 4090 (24 GB) o similares, siempre que la RAM del sistema soporte la parte offloaded.
- Opciones de despliegue: runtime FITQ (librería `fitq`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-v2-31B-FITQ-3.25bpw | 32,68B | 128k | FITQ 1.0, 3,25 bpw | apache-2.0 | Hugging Face |
| zerofata/G4-MeroMero-v2-31B (base) | 31B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas de 30B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos de terceros de la misma categoría (parámetros, contexto, rendimiento) más allá del propio modelo base.

## Limitaciones y advertencias

- La cuantización a 3,25 bpw implica pérdida de precisión respecto al modelo base; no se documenta la magnitud de la degradación en tareas de razonamiento, código o matemáticas.
- El modelo no cabe íntegro en 18 GiB de VRAM: el offload a CPU/RAM es obligatorio, lo que incrementa la latencia y exige RAM abundante.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de seguridad del modelo base en la documentación proporcionada.
- El contexto de 128k es un objetivo de conversión FITQ; no se verifica la calidad de la atención en ventanas largas tras la cuantización.
- Uso comercial permitido por la licencia apache-2.0, pero conviene revisar la model card del modelo base para condiciones adicionales.
- El ecosistema de despliegue se limita al runtime FITQ; la integración con herramientas estándar (vLLM, llama.cpp) no está documentada.
- Repositorio con muy pocas descargas (10) y sin likes: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
- Sumas de verificación SHA-256: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw/blob/main/SHA256SUMS.txt
