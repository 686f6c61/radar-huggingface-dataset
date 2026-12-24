# charcot-ai/marimba-quant-cpu-int8

## Resumen

Marimba-quant-cpu-int8 es el paquete de builds cuantizados a INT8 para CPU del codificador de audio del proyecto Marimba, desarrollado por charcot-ai. No contiene un modelo completo de extremo a extremo: agrupa únicamente el codificador de audio de Qwen/Qwen3-ASR-0.6B, convertido a grafos estáticos de 8 bits mediante calibración en OpenVINO (NNCF) y en PyTorch 2 Export. Su función es extraer los estados ocultos de las capas 9, 12 y 18 a partir de un espectrograma log-mel de entrada `[B, 128, 800]`, con salidas `[B, 104, 896]` en float32.

El interés práctico radica en que permite desplegar la parte de percepción auditiva de Marimba en CPUs sin GPU con un formato de pesos de 187 MB frente a los 370 MB de la variante fp16 o el encoder fp32 original. El repositorio pesa 3,9 GB porque incluye todas las variantes (ov-fp16, nncf-acc-0p01, nncf-ptq, ov-w8 y pt2e-float-convs), y la variante recomendada por el autor, `nncf-acc-0p01/`, mantiene la precisión del referente fp32 (AUROC 0,9310 en turn end, 0,9926 en same speaker) con 79 decisiones cambiadas sobre 396 ventanas de evaluación.

Su relevancia reciente es que el proyecto Marimba —construido sobre este codificador más cabezas lectoras propias— implementa una API de preguntas binarias sobre audio de ocho segundos orientada a detección de fin de turno conversacional y cambio de hablante, tareas típicas de pipelines de voz en tiempo real donde el coste por inferencia en CPU importa. Fecha de creación del repositorio: 23 de noviembre de 2026; última actualización: 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de audio (encoder de Qwen/Qwen3-ASR-0.6B), pesos estáticos INT8 con calibración |
| Parametros totales | no disponible (las variantes de 8 bits ocupan 187 MB; fp16 370 MB; PT2E 1.500 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada fija de 8 segundos de audio (16 kHz mono), tensor `[B, 128, 800]`; dimensión de batch dinámica |
| Tipos de cuantizacion | INT8 estático (NNCF accuracy control, NNCF PTQ), INT8 de pesos con activaciones float (ov-w8), INT8 en lineales con convoluciones float (PT2E), FP16/BF16 (ov-fp16) |
| Idiomas soportados | no disponible (el codificador de audio no depende de idioma; la calibración usó audio en pt_br, es_419 y en_us) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`encoder.xml` + binarios), PyTorch 2 Export (`torch.export.load`), safetensors en el modelo base |

## Arquitectura y entrenamiento

El repositorio no entrena nada: cuantiza. El codificador subyacente es el encoder de Qwen3-ASR-0.6B (transformer de audio con capas convolucionales de entrada), y los grafos exportados producen los estados ocultos de las capas 9, 12 y 18, 104 tokens por ventana de 8 segundos con dimensión oculta 896. Las cabezas lectoras, la API de preguntas y el protocolo de evaluación viven en el repositorio `charcot-ai/marimba`, no aquí.

La cuantización usó NNCF 3.4.0 sobre OpenVINO 2026.4.1 y PyTorch 2.8.0. El conjunto de calibración consta de 396 ventanas públicas de ocho segundos (Smart Turn v3.2 train, VoxConverse dev, AMI train, ESC-50 y FLEURS train en pt_br, es_419 y en_us), más 198 ventanas adicionales para el control de precisión; ninguna pertenece al conjunto de evaluación. La variante PT2E usó solo las primeras 128 ventanas. La variante `nncf-acc-0p01/` aplica control de precisión con umbral 0,01 y deja la primera convolución en float; `ov-w8/` comprime pesos a 8 bits sin calibración y mantiene activaciones en float.

## Capacidades

- Extracción de características de audio: log-mel `[B, 128, 800]` a estados ocultos de las capas 9, 12 y 18, cada uno `[B, 104, 896]`.
- Soporte para las tareas del proyecto Marimba (según la model card del modelo base): detección de fin de turno, cambio de hablante, recuento de hablantes y actividad de voz.
- API de preguntas binarias sobre audio (documentada en la card de Marimba, no en este repo).
- Inferencia con batch dinámico y longitud de audio fija de ocho segundos.
- Ejecución en CPU sin GPU mediante OpenVINO runtime.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni agentes, no recibe prompts.

## Casos de uso

- Detección de fin de turno en asistentes de voz: el codificador alimenta al lector de Marimba para decidir si el usuario ha terminado de hablar; con 8 segundos de ventana y 26-31 ventanas por segundo en CPU a batch 8 es viable en tiempo real en servidores sin GPU.
- Enrutado de llamadas y control de speaker shift en centralitas: la variante `nncf-acc-0p01/` obtiene AUROC 0,9558 en detección de cambio de hablante, suficiente para disparar la reasignación de agente.
- Recuento de participantes en reuniones: accuracy de 0,7862 en el conjunto de evaluación del proyecto (idéntica al referente fp32), útil para etiquetar reuniones grabadas en pipelines batch.
- Preprocesado de audio para búsqueda y moderación: los estados ocultos de tres capas actúan como embedding fijo que se puede indexar para similitud entre segmentos.
- Servicios en infraestructura legacy: si el entorno no tiene GPU pero sí CPU con AVX-512 y VNNI o AMX, `nncf-ptq/` da 30,9 ventanas por segundo a capas 1-12 y batch 8 frente a 8,0 de PyTorch fp32.
- Prototipado y evaluación offline: `ov-w8/` no requiere calibración y mantiene AUROC cercanos al referente (0,9301 en turn end, 0,9931 en same speaker), adecuado para experimentar sin el coste de un positivo de calibración completo.
- Detección de actividad de voz y gating de micrófono: AUROC de 0,9968-0,9969 en todas las variantes, con una huella en disco de 187 MB.

## Benchmarks y rendimiento

Evaluación con kernels AVX-512 en un AMD EPYC 4564P (AUROC para preguntas binarias, accuracy para número de hablantes):

| Variante | MB | Turn end | Same speaker | Speaker change | Speaker count | Decisiones cambiadas |
|---|---:|---:|---:|---:|---:|---:|
| fp32 referencia (PyTorch) | — | 0,9310 | 0,9926 | 0,9557 | 0,7862 | 0 |
| `ov-fp16/` | 370 | 0,9310 | 0,9926 | 0,9557 | 0,7862 | 5 |
| `nncf-acc-0p01/` | 187 | 0,9335 | 0,9927 | 0,9558 | 0,7862 | 79 |
| `nncf-ptq/` | 187 | 0,9322 | 0,9922 | 0,9562 | 0,7782 | 109 |
| `ov-w8/` | 187 | 0,9301 | 0,9931 | 0,9555 | 0,7920 | 27 |
| `pt2e-float-convs/` | 1.500 | 0,9318 | 0,9934 | 0,9563 | 0,7874 | 104 |

Latencia y throughput en EPYC 4564P (8 núcleos, 16 hilos), de log-mel a estados ocultos:

| Encoder | Capas 1-12, batch 1: p50 (ms) | Capas 1-12, batch 8 (ventanas/s) | Capas 1-18, batch 8 (ventanas/s) |
|---|---:|---:|---:|
| PyTorch fp32 | 195 | 8,0 | 6,8 |
| PyTorch bf16 | 98 | 16,7 | 13,9 |
| `ov-fp16/`, inferencia bf16 | 110 | 17,6 | 14,0 |
| `nncf-acc-0p01/` | 76 | 26,4 | 23,4 |
| `nncf-ptq/` | 69 | 30,9 | 23,9 |
| `ov-w8/` | 122 | 12,1 | 10,6 |
| `pt2e-float-convs/` | 70 | 11,7 | 11,1 |

En batch 1 las filas de PyTorch ejecutan las 18 capas, por lo que la comparación justa es a batch 8. Con kernels AVX2 (sin VNNI) los grafos de 8 bits rinden a velocidad parecida a fp32: `nncf-ptq/` alcanza 8,8 ventanas/s a capas 1-12 y batch 8.

## Requisitos de hardware

- VRAM: no aplica al ser inferencia CPU; el runner pyOpenVINO puede usar GPU si se compila con ese plugin, sin datos publicados.
- Tamaño en disco por variante: 187 MB para las INT8 de NNCF, 370 MB para `ov-fp16/`, 1.500 MB para `pt2e-float-convs/`, más 3,9 GB totales del repo al descargarlo completo.
- CPU recomendada: x86 con AVX-512, VNNI y BF16 (EPYC 4564P es la referencia medida). Para el máximo rendimiento de `ov-fp16/` se requiere AVX512_BF16, que si no está presente cae a fp32.
- Cabe en CPU consumer y en servidores sin GPU; no se mencionan requisitos de GPU dedicada.
- Despliegue: OpenVINO Runtime 2026.4.1 (`core.compile_model` con `PERFORMANCE_HINT=LATENCY`) para los grafos `.xml`; PyTorch 2.8.0 con `torch.export.load` y `torch.compile` para la variante PT2E (el compilado tarda unos dos minutos). No se documentan rutas llama.cpp u Ollama.
- No requiere GPU, por lo que es apto para Raspberry Pi? No hay datos de ARM en la card; el caso documentado es AVX2/AVX-512.
- Latencia medida: 69 ms p50 (batch 1, capas 1-12) para `nncf-ptq/`, 195 ms para fp32.

## Comparativa con modelos similares

| Modelo | Contexto / entrada | Tamaño | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Marimba-quant-cpu-int8 | 8 s de audio, `[B,128,800]` | 187 MB (INT8) | Apache-2.0 | AUROC 0,9310-0,9335 en turn end; 26-31 ventanas/s | Hugging Face, OpenVINO IR |
| Qwen3-ASR-0.6B (encoder original) | 8 s de audio | ~0,6B params fp32 | Apache-2.0 | Referencia fp32; 8,0 ventanas/s en EPYC | Hugging Face |
| Marimba (modelo completo, con lectores) | 8 s de audio | no disponible | Apache-2.0 | No publicado aquí; la card enlaza el protocolo | Hugging Face |
| Otros codificadores de audio para CPU (Whisper encoder, etc.) | Variable | Variable | Variable | No se aportan datos comparativos | no disponible |

## Limitaciones y advertencias

- Solo contiene el codificador de audio: sin las cabezas lectoras de Marimba ni la API de preguntas, las salidas `[B, 104, 896]` no tienen interpretación semántica directa.
- Entrada fija de 8 segundos: no se pueden pasar ventanas más largas ni más cortas (aunque el batch es dinámico).
- Las variantes de 8 bits no son más rápidas que fp32 en CPUs sin VNNI ni AMX; el beneficio de rendimiento solo se obtiene con AVX-512 VNNI o AMX.
- Redondeos distintos por juego de instrucciones: en Xeon solo AVX2, `nncf-acc-0p01/` cambia 92 decisiones y `nncf-ptq/` 127; respuestas próximas a una frontera de decisión pueden variar entre CPUs.
- `ov-fp16/` ejecuta en bf16 solo con AVX512_BF16; en otras CPUs cae a fp32 y pierde velocidad.
- `pt2e-float-convs/` es más grande que el encoder fp32 y no compiló en un Xeon solo AVX2.
- Riesgo de alucinación: no aplica como modelo generativo, pero las decisiones binarias del proyecto pueden fallar en audio con solapamiento vocal, ruido o acentos no cubiertos por la calibración.
- Sesgos: la calibración se limita a ventanas de Smart Turn v3.2, VoxConverse, AMI, ESC-50 y FLEURS (pt_br, es_419, en_us); el rendimiento fuera de esos dominios no está medido.
- Licencia Apache-2.0 heredada de Qwen3-ASR-0.6B, sin restricciones comerciales conocidas; verificar atribuciones al redistribuir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/charcot-ai/marimba-quant-cpu-int8
- Modelo base Marimba: https://huggingface.co/charcot-ai/marimba (evaluación y protocolo en el ancla #quantized-encoders)
- Encoder original Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- NNCF: https://github.com/openvinotoolkit/nncf
- OpenVINO: https://github.com/openvinotoolkit/openvino
- Demo interactiva: no disponible
- Paper: no disponible
