# loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom` es un paquete de despliegue para el runtime Loom de AMD (parte del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Qwen_Qwen3-4B-Instruct-2507-Q4_K_M.gguf` de bartowski. No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato generada con la herramienta `loom-port` (commit `85a695125d`) que produce programas `.loom` y una tarjeta `model.json` para servir el modelo en GPUs AMD, en concreto en los runners Strix Halo.

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros de la familia Qwen3 de Alibaba, en su variante instruct ajustada en julio de 2025. La relevancia de este repositorio concreto es de infraestructura: demuestra que el GGUF Q4_K_M puede ejecutarse en Loom con un rendimiento de decodificación comparable (y hasta un 3 % superior en contextos cortos) al de llama.cpp ROCm, aunque con un prefill notablemente más lento.

El repositorio tiene 84 descargas, 0 likes, licencia MIT y un tamaño de 0,0 GB (los artefactos se distribuyen mediante el flujo `loom-fetch`). Es un runtime en estado de borrador: la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo sin recompilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507); empaquetado como programas `.loom` para el runtime Loom |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom sirve ese preset |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) convertido a paquete Loom (`.loom` + `model.json`) |
| Modelo base | bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-4B-Instruct-2507, es un transformer denso de 4.000 millones de parámetros de la familia Qwen3. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la variante Instruct-2507; esos datos corresponden a la model card original de Qwen y no aparecen en este repositorio.

La innovación técnica de este paquete no está en el modelo sino en el runtime: `loom-port` traduce el GGUF a programas `.loom` ejecutables por `loom-serve` sobre ROCm/hrx-system. El paquete incluye un preset de memoria con `--pool_backing=fixed` (reserva el pool por adelantado en lugar de crecimiento elástico) y la opción `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling: no determinado en la model card.
- Razonamiento / thinking: no determinado en la model card; el modelo base Qwen3-Instruct-2507 emplea etiquetas think, pero no se confirma su comportamiento bajo Loom.
- Decodificación especulativa: no aplicable (sin MTP head ni drafter).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite integrarlo en clientes existentes sin cambiar el código de aplicación.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 111,8 tok/s a 32k, es viable resumir o extraer información de documentos de decenas de miles de tokens, aunque el prefill es el cuello de botella (hasta un 89 % más lento que llama.cpp a 32k).
- Evaluación de rendimiento en hardware AMD: el repositorio incluye mediciones comparativas frente a llama.cpp ROCm en runners DevLab Dispatch a 85 W, útil para decidir entre motores de inferencia en Strix Halo.
- Prototipado de pipelines de inferencia sobre ROCm: sirve para validar la API `/v1/chat/completions` de Loom con un modelo pequeño y conocido antes de migrar a modelos mayores.
- Generación de respuestas en tiempo real de baja latencia: la decodificación de 77,1 tok/s en contexto corto permite respuestas interactivas de un solo flujo.
- Banco de pruebas para portabilidad de GGUF: al ser una conversión automática de un GGUF de bartowski, permite comprobar la fidelidad del port frente a la referencia de llama.cpp (aunque las puertas de corrección aún no tienen evidencia publicada).

## Benchmarks y rendimiento

Mediciones del paquete Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` en AMD DevLab Dispatch Strix Halo a 85 W (mediana de 6 sesiones, 2026-12-19):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 77,1 | +3 % |
| Decode tok/s, contexto 2k | 68,6 | +3 % |
| Decode tok/s, contexto 32k | 27,1 | -7 % |
| Prefill tok/s, documento 1k | 1627,8 | -26 % |
| Prefill tok/s, documento 2k | 1204,1 | -44 % |
| Prefill tok/s, documento 8k | 449,7 | -75 % |
| Prefill tok/s, documento 16k | 233,4 | -84 % |
| Prefill tok/s, documento 32k | 111,8 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el GGUF Q4_K_M de un modelo de 4B ocupa del orden de 2,5-3 GB, pero el preset Loom reserva un pool fijo cuyo tamaño no se detalla.
- GPU objetivo: AMD Strix Halo (medido en runners DevLab Dispatch, modelo X2-LA03-S03-D08, límite de 85 W).
- GPU recomendadas: no se especifican otras; el runtime es ROCm/hrx-system, por lo que se orienta a GPUs AMD.
- Cabe en GPU de consumo: no confirmado para GPUs consumer; el paquete está pensado para Strix Halo (APU con memoria unificada).
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port), Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom`), `loom-fetch` para descarga.
- Latencia y throughput: decodificación de 77,1 tok/s en contexto corto y prefill de 1627,8 tok/s con documento de 1k; el prefill cae a 111,8 tok/s a 32k.
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom | 4B (Q4_K_M) | 40.960 tokens (preset Loom) | MIT | Paquete Loom para ROCm/Strix Halo |
| bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF | 4B (Q4_K_M) | según runtime (llama.cpp) | MIT | GGUF universal |
| Qwen3-4B-Instruct-2507 (original) | 4B | no disponible en la información | no disponible en la información | Pesos originales en Hugging Face |

La diferencia frente a las alternativas no está en el modelo (es el mismo GGUF) sino en el runtime: Loom ofrece un 3 % más de velocidad de decodificación en contexto corto y 2k, pero pierde entre un 26 % y un 89 % en prefill frente a llama.cpp ROCm según el tamaño del documento.

## Limitaciones y advertencias

- Runtime en estado de borrador: la versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Puertas de corrección sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como no verificadas, por lo que no hay garantía publicada de fidelidad numérica frente a llama.cpp.
- Prefill muy degradado en contextos largos: hasta un 89 % más lento que llama.cpp a 32k, lo que penaliza cargas con documentos extensos.
- Concurrencia limitada a 1 petición simultánea, insuficiente para servicios multiusuario.
- Tool calling y modo de razonamiento sin determinar; no se debe asumir su funcionamiento en producción.
- Sin decodificación especulativa (no hay MTP head en el GGUF ni drafter publicado).
- Licencia MIT del paquete; la licencia del modelo base Qwen3-4B-Instruct-2507 no se detalla en la información proporcionada y debe verificarse antes de uso comercial.
- Sesgos y riesgo de alucinación del modelo base no documentados en este repositorio.
- Tamaño del repo de 0,0 GB: los artefactos se obtienen mediante `loom-fetch`, no como descarga directa de pesos.
- Los resultados de búsqueda web devueltos corresponden a Loom (la plataforma de grabación de vídeo) y a la marca textil Loom, no al runtime de AMD; no son relevantes para esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom
- GGUF base: https://huggingface.co/bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50538252165
