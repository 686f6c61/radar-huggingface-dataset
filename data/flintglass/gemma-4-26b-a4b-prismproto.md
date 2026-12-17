# flintglass/Gemma-4-26B-A4B-PrismProto

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismProto` es un adaptador LoRA (PEFT) especializado en la síntesis de esquemas Protocol Buffers (`proto3`) y contratos gRPC de calidad de producción, entrenado sobre el modelo base `google/gemma-4-26b-a4b-it`. Lo desarrolla el usuario `flintglass` mediante LoRA SFT sobre el corpus propio `flintglass/PrismProto-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test ciego en dominios no vistos). Su propuesta de valor es concreta: pasar de un 43,40% de All-Pass@1 en el modelo base a un 92,80% en el adaptador, medido con un oráculo real de `protoc` (`FileDescriptorSet`), reglas de lint Buf STANDARD / Google AIP y comprobaciones de seguridad de evolución de wire format.

El adaptador pesa 0,3 GB (solo los pesos LoRA, no el modelo completo), se distribuye en formato safetensors bajo licencia Apache-2.0 y está etiquetado únicamente para inglés. La relevancia práctica radica en que cubre una tarea de nicho (diseño de APIs gRPC/proto3 verificable por compilador) donde los modelos generalistas, incluso de mayor tamaño, obtienen resultados notablemente inferiores en el benchmark publicado por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-26b-a4b-it` (arquitectura del base no detallada en la información disponible) |
| Parámetros totales | No disponible para el adaptador; el modelo base se denomina 26B-A4B (26B totales, ~4B activos según nomenclatura) |
| Parámetros activos | No disponible explícitamente; por nomenclatura del base, ~4B |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF disponible en repo separado (`flintglass/Gemma-4-26B-A4B-PrismProto-GGUF`); cuantizaciones concretas no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); GGUF en el repo GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado mediante SFT supervisado sobre el checkpoint instruct `google/gemma-4-26b-a4b-it`. No se reentrena el modelo base: el adaptador se aplica sobre él en tiempo de inferencia. El corpus de entrenamiento, `flintglass/PrismProto-Hard-Corpus`, consta de 3.200 ejemplos de entrenamiento, 300 de validación y 500 de test ciego (`hard_test`) en dominios de sistemas distribuidos estrictamente disjuntos respecto al entrenamiento.

La innovación metodológica destacable no está en la arquitectura sino en el pipeline de verificación: tanto la generación del corpus como la evaluación emplean un oráculo dual basado en `protoc` real y `FileDescriptorSet`, junto con reglas de lint Buf STANDARD / Google AIP y comprobaciones de seguridad de evolución de wire format. El autor declara explícitamente que entrenamiento y `hard_test` fueron sintetizados por el mismo pipeline oráculo Apache-2.0, lo que constituye una advertencia de distribución sintética relevante para interpretar los resultados. El checkpoint se seleccionó exclusivamente por validación (mejor época: 1, All-Pass@1 de validación 87,67%). No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de esquemas Protocol Buffers (`proto3`) sintácticamente válidos y verificables por `protoc`.
- Diseño de contratos RPC gRPC (servicios, mensajes, métodos, streaming).
- Cumplimiento de reglas de estilo y lint Buf STANDARD y Google AIP.
- Razonamiento sobre seguridad de evolución de wire format (compatibilidad hacia adelante/atrás de campos).
- Generación de texto conversacional heredada del modelo base instruct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el ajuste se orienta a generación de esquemas en una pasada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- **Generación de APIs gRPC en pipelines de CI/CD**: el adaptador produce ficheros `.proto` que pasan `protoc` en el 98,20% de los casos del test ciego, por lo que puede integrarse como paso de generación previo a la compilación y al lint Buf, reduciendo iteraciones manuales de corrección.
- **Migración y evolución de esquemas**: las comprobaciones de wire safety (97,40% en el test) lo hacen adecuado para proponer cambios de campos (renumeración, deprecación, reserva de tags) que no rompan compatibilidad binaria entre clientes y servidores.
- **Scaffolding de microservicios**: a partir de una descripción en lenguaje natural de un dominio de sistemas distribuidos, el modelo emite el contrato de servicio completo (mensajes, RPCs, streaming) listo para alimentar generadores de código en Go, Java o Python.
- **Revisión asistida de contratos existentes**: puede usarse para reescribir `.proto` heredados conforme a las guías Google AIP y Buf STANDARD, con un coste medio de 881,8 tokens por respuesta según el benchmark del autor.
- **Formación y documentación técnica**: generación de ejemplos de API bien formados para documentación interna o material de onboarding de equipos backend.
- **Evaluación comparativa de modelos de código**: el corpus `hard_test` y el oráculo `protoc` permiten montar un banco de pruebas reproducible para medir la calidad de otros modelos en esta tarea específica.
- **Prototipado rápido de contratos entre equipos**: dado el tamaño reducido del adaptador (0,3 GB), es viable mantener varias especializaciones LoRA sobre el mismo base y conmutarlas según la tarea.

## Benchmarks y rendimiento

Resultados publicados por el autor en el `hard_test` (n = 500 dominios no vistos, decodificación greedy con temperatura 0,0, mismo prompt y oráculo `protoc` real para todos los modelos):

| Modelo | All-Pass@1 ↑ | `protoc` válido ↑ | Contrato RPC ↑ | Estilo Buf ↑ | Wire safety ↑ | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismProto` (entrenado) | 92,80% | 98,20% | 93,60% | 98,20% | 97,40% | 881,8 |
| `google/gemma-4-26b-a4b-it` (base) | 43,40% | 85,60% | 44,00% | 83,60% | 85,60% | 933,8 |
| `DeepSeek-V3.2` | 86,60% | 93,80% | 88,20% | 92,60% | 93,20% | 707,4 |
| `Qwen3.8-27B` | 60,60% | 79,60% | 62,20% | 78,80% | 78,60% | 980,4 |
| `Gemma-4-31B-IT` | 54,40% | 98,40% | 54,60% | 98,00% | 98,00% | 738,9 |
| `GPT-OSS-120B` | 43,60% | 85,80% | 44,00% | 85,20% | 85,60% | 884,5 |
| `Qwen3.6-35B-A3B` | 17,80% | 76,20% | 19,00% | 71,00% | 73,80% | 1077,2 |

Advertencia del propio autor: entrenamiento y `hard_test` fueron sintetizados por el mismo pipeline oráculo, y los baselines de frontera se evaluaron zero-shot sin ajuste sobre este corpus. Las cifras deben interpretarse como rendimiento en la distribución del corpus, no necesariamente como transferencia a APIs reales de producción.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el requisito real lo marca el modelo base `google/gemma-4-26b-a4b-it` (26B totales, ~4B activos por nomenclatura).
- VRAM estimada para inferencia: no disponible en la información proporcionada; dependerá de la cuantización elegida del base (el repo GGUF separado sugiere despliegue con `llama.cpp`/Ollama).
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del base, cabría esperar GPUs de gama alta (A100/H100) para precisión completa y GPUs consumer de gama alta (RTX 4090) con cuantización, pero el autor no publica cifras.
- Cabe en GPU consumer: no confirmado en la información disponible; la existencia de GGUF apunta a que es posible con cuantización.
- Opciones de despliegue: `llama.cpp` y Ollama mediante el repo GGUF; PEFT/Transformers para cargar el adaptador sobre el base. vLLM, TGI u otras no mencionadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismProto | LoRA sobre 26B-A4B | No disponible | 92,80% | Apache-2.0 | HF (adaptador + GGUF) |
| Gemma-4-26B-A4B-IT (base) | 26B-A4B | No disponible | 43,40% | No disponible en la información | HF |
| DeepSeek-V3.2 | No disponible | No disponible | 86,60% | No disponible en la información | OpenRouter |
| Gemma-4-31B-IT | 31B | No disponible | 54,40% | No disponible en la información | HF |
| GPT-OSS-120B | 120B | No disponible | 43,60% | No disponible en la información | OpenRouter |

La comparativa se limita a la tarea de síntesis proto3/gRPC del corpus del autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para el adaptador.

## Limitaciones y advertencias

- **Distribución sintética**: entrenamiento y test provienen del mismo pipeline oráculo; el 92,80% de All-Pass@1 puede sobreestimar el rendimiento en APIs reales fuera de esa distribución.
- **Idioma**: solo inglés; no hay soporte declarado para otros idiomas.
- **Alcance de tarea**: especializado en proto3/gRPC; no se publican capacidades generales ni benchmarks estándar del adaptador.
- **Dependencia del base**: requiere cargar `google/gemma-4-26b-a4b-it`; el adaptador por sí solo no es un modelo autónomo.
- **Licencia**: el adaptador es Apache-2.0, pero el uso comercial está sujeto también a la licencia del modelo base, no detallada en la información proporcionada.
- **Riesgo de alucinación**: como cualquier modelo generativo, puede emitir campos o RPCs plausibles pero incorrectos; el propio autor recomienda verificación con `protoc` y lint Buf.
- **Contexto y cuantizaciones**: no se especifican longitud de contexto ni cuantizaciones concretas del GGUF.
- **Madurez**: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismProto
- Versión GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismProto-GGUF
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
