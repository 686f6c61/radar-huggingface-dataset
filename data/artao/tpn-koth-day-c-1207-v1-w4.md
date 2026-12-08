# artao/tpn-koth-day-c-1207-v1-w4

## Resumen

`artao/tpn-koth-day-c-1207-v1-w4` es una cuantizacion GGUF de tipo Q8_0 del modelo `HuggingFaceTB/SmolLM2-135M-Instruct`, publicada por el usuario artao como participante ganador de la competicion "King of the TPN" (koth-day-c-1207, version 1) organizada por True Performance Network. No se trata de un modelo entrenado desde cero, sino de un artefacto derivado: un fichero `SmolLM2-135M-Instruct-Q8_0.gguf` extraido del repositorio `artao/c53-3` y evaluado con el banco de pruebas TPN Workbench.

El modelo hereda por completo la arquitectura y las capacidades de SmolLM2-135M-Instruct, un transformer decoder-only de 134.515.008 parametros (aproximadamente 135 millones) desarrollado por Hugging Face. Su interes no reside en el rendimiento bruto, sino en la metodologia de evaluacion: la model card documenta de forma explicita la fidelidad de la cuantizacion frente al modelo original mediante divergencia KL token a token (KL medio de 0,00514, retencion del 99,5 % de las predicciones) y el consumo de memoria medido en GPU (589.824 KB, unos 576 MB).

Es relevante ahora como ejemplo de ficha reproducible y auditable para cuantizaciones: incluye procedencia de las ejecuciones, controles de fidelidad y puntuaciones de benchmark con fecha. Para desarrolladores que despliegan modelos pequenos en entornos con recursos limitados, este tipo de artefacto permite verificar cuanto se degrada un modelo al cuantizarlo antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo base admite otras cuantizaciones GGUF, no detalladas aqui |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `SmolLM2-135M-Instruct-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es la de SmolLM2-135M-Instruct: un transformer decoder-only denso de 135 millones de parametros, disenado por Hugging Face para ejecucion en dispositivos con recursos muy limitados. Este repositorio no aporta entrenamiento propio; es una conversion a formato GGUF con cuantizacion Q8_0 (8 bits por peso) del checkpoint original, realizada a partir del repositorio `artao/c53-3` en el commit `3027dc3cf9bfbb4da872279c621cde9efd52d873`.

La innovacion tecnica documentada no esta en el modelo sino en el proceso de evaluacion: la model card incluye una seccion de fidelidad que compara la salida del candidato cuantizado con el modelo F16 de referencia token a token, reportando divergencia KL por capa, perplejidad relativa (+0,4 %) y la metrica "Keeps" (e elevado a menos KL, es decir, la proporcion de predicciones del siguiente token que se conservan). Tambien se documenta el uso de imatrix (matriz de importancia) como tag, un mecanismo habitual para calibrar cuantizaciones de baja precision, aunque no se detalla su aplicacion concreta en este fichero.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones de corta extension, limitado por el tamano del modelo.
- Generacion de codigo sencillo y completado de texto, sin garantias en tareas complejas.
- Soporte multilingue: no documentado en la informacion disponible; el modelo base de SmolLM2 esta orientado principalmente al ingles.
- Tool calling / function calling: no documentado para este artefacto.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el tamano del modelo las hace poco realistas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue en infraestructura de inferencia compatible con la API de Hugging Face.

## Casos de uso

- Pruebas de humo en pipelines de cuantizacion: sirve como referencia para validar que una conversion GGUF Q8_0 conserva fidelidad (KL medio 0,00514, retencion del 99,5 %) antes de aplicar la misma receta a modelos mayores.
- Inferencia en dispositivos de borde con 1 GB de memoria o menos: con 589.824 KB medidos en GPU, cabe en GPUs integradas, Raspberry Pi con aceleracion o telefonos de gama media mediante llama.cpp.
- Clasificacion y etiquetado de texto a pequena escala: tareas de extraccion de entidades o categorizacion simple donde la latencia importa mas que la precision maxima.
- Prototipado de asistentes conversacionales: permite iterar sobre prompts y flujos de dialogo sin coste de GPU dedicada, dado su reducido consumo de memoria.
- Evaluacion comparativa de metodologias de benchmark: util como caso de estudio para replicar el protocolo de TPN Workbench (fidelidad KL, lm-eval, procedencia de ejecuciones) en otros modelos.
- Filtrado y generacion de texto en entornos aislados (air-gapped): al ser un fichero GGUF autocontenido de 0,1 GB, se puede distribuir y ejecutar sin dependencias de red.
- Educacion y demostraciones: ejemplo didactico de como documentar una cuantizacion con metricas de fidelidad reproducibles.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card:

| Benchmark | Puntuacion | Configuracion | Fecha |
|---|---:|---|---|
| Fluid Knowledge (Q8_0) | 1,9 | 0-shot | 2026-12-02 |

| Control de fidelidad | Comparado con | Cuantizacion | KL medio | Retencion | Perplejidad | Fecha |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ 12fd25f | Q8_0 | 0,00514 | 99,5 % | +0,4 % | 2026-11-17 |

Ademas, la model card reporta un KL de 0,02003 nats en P99 (puntuacion KL 0,9802) frente al control F16 sobre el corpus privado de la competicion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 589.824 KB medidos en GPU (aproximadamente 576 MB) para el fichero Q8_0.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo esta pensado para hardware modesto, no para A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs de consumo modernas, asi como en iGPUs y aceleradores de borde.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints de Hugging Face (tag `endpoints_compatible`); vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| tpn-koth-day-c-1207-v1-w4 | 134,5 M | no disponible | GGUF Q8_0 | no disponible | Cuantizacion auditada de SmolLM2-135M-Instruct |
| SmolLM2-135M-Instruct | 135 M | no disponible | safetensors | no disponible en esta ficha | Modelo base de referencia; control F16 en la evaluacion de fidelidad |
| SmolLM2-360M-Instruct | 360 M | no disponible | safetensors / GGUF | no disponible en esta ficha | Alternativa mayor de la misma familia, mas capacidad a costa de mas memoria |

La comparativa con modelos de otras familias (Qwen2.5-0.5B, TinyLlama-1.1B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad muy limitada: con 135 millones de parametros, el modelo falla en razonamiento complejo, matematicas y codigo no trivial; no es adecuado como asistente general.
- Riesgo de alucinacion elevado: los modelos de este tamano inventan hechos con frecuencia y no deben usarse como fuente de verdad.
- Idiomas: no se documenta soporte multilingue; el modelo base esta orientado al ingles, por lo que el rendimiento en castellano es incierto.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base SmolLM2-135M-Instruct antes de desplegarlo.
- Procedencia de la cuantizacion: el artefacto deriva de un repositorio de terceros (`artao/c53-3`); conviene auditar el proceso de conversion si se usa en produccion.
- Contexto: la longitud de contexto no se especifica en esta ficha; no asumir ventanas largas sin verificarlo en el modelo base.
- Metricas de benchmark escasas: solo hay una puntuacion (Fluid Knowledge, 1,9) y un control de fidelidad; no hay evidencia de rendimiento en tareas reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/artao/tpn-koth-day-c-1207-v1-w4
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de origen de la cuantizacion: https://huggingface.co/artao/c53-3
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
