# alphadeep/gemma-4-E2B-it-litertlm

## Resumen

`alphadeep/gemma-4-E2B-it-litertlm` es una exportación cuantizada en formato LiteRT-LM (`.litertlm`) del modelo `google/gemma-4-E2B-it`, preparada para ejecución en navegador mediante WebGPU. El repositorio lo publica el usuario `alphadeep` y su aportación principal no es el modelo base, sino el empaquetado: un fichero de unos 2,3 GB con cuantización `dynamic_wi4_afp32` (pesos de 4 bits con activaciones en punto flotante de 32 bits) y 410 tensores LoRA externalizados de rango 16 inicializados a cero, con un esquema JSON que documenta sus desplazamientos en bytes.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue, no de un modelo nuevo. Su interés está en mostrar un patrón de distribución de adaptadores LoRA sin reescribir el fichero base almacenado en OPFS, lo que permite aplicar adaptadores en el cliente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card descriptiva del modelo base ni resultados de evaluación.

Al no haber información publicada sobre arquitectura interna, datos de entrenamiento o benchmarks en la información disponible, las secciones correspondientes se limitan a lo que el propio autor documenta y marcan explícitamente los datos ausentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E2B-it`; el export documenta decodificador de texto con proyecciones de atención y MLP) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1024 tokens (`cache_length=1024`); `prefill_lengths=[256]` |
| Tipos de cuantización | `dynamic_wi4_afp32` (pesos de 4 bits, activaciones fp32) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | LiteRT-LM (`.litertlm`), fichero `gemma4_e2b_q4.litertlm` de ~2,3 GB; esquema LoRA en `base_lora_schema.json` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base `google/gemma-4-E2B-it` en los datos proporcionados: ni tipo de bloque, ni número de capas, ni composición del dataset, ni si se aplicó RLHF, DPO u otra técnica de alineación. Lo único documentado por el autor del export es que el decodificador de texto se exporta con cuantización `dynamic_wi4_afp32` y que el grafo contiene 410 tensores LoRA externalizados repartidos entre las proyecciones de atención (`self_attn`) y MLP de las capas `0..34`, con `rank=16`, `alpha=16.0` y `scale=1.0`, lo que suma 92,16 MB de carga útil en `fp32`.

La innovación técnica del repositorio es el mecanismo de adaptadores externalizados: los tensores `lora_a` y `lora_b` se incluyen en el fichero con inicialización a cero, de modo que el modelo funciona con comportamiento de adaptador nulo (`zero_adapter`). Para aplicar un adaptador real sin modificar el fichero base en OPFS, se insertan los tensores en los desplazamientos de bytes indicados en `base_lora_schema.json`. El export está pensado para ejecutarse con `litert-lm` 0.21.0 y `@litert-lm/core` 0.21.0 con backend WebGPU.

## Capacidades

- Generación de texto en el decodificador exportado (el export es explícitamente text-only).
- Ejecución en navegador mediante WebGPU a través de `@litert-lm/core` 0.21.0.
- Aplicación de adaptadores LoRA en cliente mediante inserción de tensores en los desplazamientos documentados en `base_lora_schema.json`.
- Funcionamiento sin adaptador (buffers a cero) en `litert-lm` 0.21.0.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el export se describe como text-only.

## Casos de uso

- Aplicaciones web con inferencia local en navegador: el fichero `.litertlm` de ~2,3 GB se sirve o se cachea en OPFS y se ejecuta con `@litert-lm/core` 0.21.0 sobre WebGPU, evitando el envío de prompts a un servidor. Es adecuado porque el export está diseñado específicamente para ese entorno y usa una cuantización de 4 bits que reduce el peso en disco y en memoria.
- Personalización por cliente sin redistribuir el modelo: un mismo fichero base en OPFS puede servir a varios usuarios que aplican su propio adaptador LoRA insertando `lora_a` y `lora_b` en los desplazamientos del esquema. Es adecuado porque evita duplicar el fichero de 2,3 GB por cada adaptador.
- Prototipado de adaptadores LoRA sobre Gemma 4 E2B: el esquema JSON con formas, tipos y desplazamientos exactos permite escribir herramientas de parcheo y validar adaptadores de rango 16 sobre las proyecciones de atención y MLP de las 35 capas.
- Asistentes de texto con contexto corto embebidos en páginas: con `cache_length=1024` y `prefill_lengths=[256]`, encaja en tareas de respuesta breve o autocompletado dentro de una interfaz web, donde no se requiere una ventana larga.
- Evaluación comparativa de cuantizaciones en cliente: el export `dynamic_wi4_afp32` permite medir latencia y calidad frente a otras cuantizaciones del mismo modelo base en el mismo navegador y hardware.
- Distribución de demos sin backend: al ser un artefacto autocontenido con librería `litert-lm`, se puede publicar una demo estática que descargue el fichero y ejecute el modelo en el dispositivo del visitante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero pesa ~2,3 GB y la cuantización es `dynamic_wi4_afp32`, por lo que el peso en memoria es del orden de los 2,3 GB más la caché KV para 1024 tokens y las activaciones en fp32.
- GPU recomendadas: no disponibles en la información proporcionada. El único requisito documentado es compatibilidad con WebGPU en el navegador.
- Cabe en GPU de consumo: no confirmado; el export está orientado a WebGPU, no a CUDA, por lo que la pregunta aplica a GPUs con soporte WebGPU en el navegador.
- Opciones de despliegue: `litert-lm` 0.21.0 y `@litert-lm/core` 0.21.0 (WebGPU). No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphadeep/gemma-4-E2B-it-litertlm` | no disponible | 1024 tokens | sin benchmarks publicados | Gemma Terms of Use | Hugging Face, 0 descargas |
| `google/gemma-4-E2B-it` (base) | no disponible | no disponible | no disponible | Gemma Terms of Use | Hugging Face |
| Otras exportaciones LiteRT-LM de Gemma 4 E2B | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible en la información proporcionada |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas concretas; la única diferencia documentada frente al modelo base es el formato de despliegue (`.litertlm` con cuantización `dynamic_wi4_afp32` y tensores LoRA externalizados).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluación ni documentación del modelo base en la información proporcionada.
- Riesgo de alucinación: no cuantificado; no se han publicado benchmarks ni evaluaciones de fiabilidad.
- Contexto limitado a 1024 tokens (`cache_length=1024`) y prefill de 256 tokens, lo que restringe tareas que requieran ventanas largas.
- El export es text-only; no se documentan capacidades de visión, audio ni modo thinking.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe sin verificación.
- Restricciones de licencia: sujeto a los Gemma Terms of Use, que imponen obligaciones de uso y redistribución; revisar antes de uso comercial.
- Los 410 tensores LoRA están inicializados a cero: cualquier adaptador debe insertarse manualmente en los desplazamientos de `base_lora_schema.json`, y un parcheo incorrecto corrompe el fichero.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni model card propia; es un artefacto de terceros no verificado por el publicador del modelo base.
- El tamaño del fichero (~2,3 GB) puede exceder cuotas de OPFS o de caché del navegador en dispositivos con almacenamiento limitado.
- No se documentan requisitos mínimos de memoria ni de versión de navegador con WebGPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alphadeep/gemma-4-E2B-it-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
