# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF es una conversión a GGUF del modelo base Muse-Glimmer-1.5-30B-INT4-noesis-halo, publicada por Altena Works bajo el identificador 4ltena. Se trata de un modelo de generación de texto de aproximadamente 27,85 mil millones de parámetros con pesos almacenados en INT4 mediante entrenamiento con cuantización (QAT), empaquetados como `Q4_1` de ggml sin recuantización. El repo ocupa 17,4 GB e incluye únicamente los shards 1 a 3 del backbone de lenguaje: el shard opcional 4 del codificador de visión queda excluido.

El objetivo técnico de la ficha es resolver un problema concreto: el base model almacena los pesos lineales cuantizados en formato `fractional_q4` con `group_size = 256`; dequantizar a BF16 y recuantizar a GGUF provoca una degradación de perplejidad del 3,1 % al 3,7 %. Altena Works empaqueta los códigos de 4 bits directamente en `Q4_1` (`group_size = 32`) replicando escala y offset por cada uno de los 8 sub-bloques de 32 pesos, conservando la rejilla QAT de entrenamiento.

Es relevante para quien necesite ejecutar un modelo de 30B cuantizado en GPUs de consumo con `llama.cpp` en C++17/CUDA/CPU, con caché KV híbrida SWA-2048 + Global NoPE y metadatos de contexto de hasta 1M de tokens. La licencia es MITNC-1.0 para la conversión y el bundle derivado, mientras que los pesos upstream permanecen bajo Apache-2.0 con una política de uso adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida SWA-2048 + Global NoPE; QK-norm sintetizada; RoPE con despermutación de filas en `q_proj` / `k_proj` |
| Parámetros totales | 27.854.794.240 (~27,85B) según metadatos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Metadatos de 1M tokens; híbrido SWA-2048 + Global NoPE; ejemplo de ejecución con `-c 16384` |
| Tipos de cuantización | `Q4_1` (gs=32) empaquetado directamente desde QAT `fractional_q4` (gs=256), sin recuantización; tensores F32 para escalas y normativas |
| Idiomas soportados | Inglés (`en`), japonés (`ja`), multilingüe; tokenizador `gpt2`/`llama4` con `eot_token_id = 200008` |
| Licencia | `mitnc-1.0` (LicenseRef-MITNC-1.0) para la conversión GGUF; pesos upstream bajo Apache-2.0 con `USAGE_POLICY.md` |
| Formato de pesos | GGUF (731 tensores: 418 `Q4_1` + 313 `F32`); archivo `Muse-Glimmer-1.5-30B-INT4-noesis-halo-Q4_1.gguf`, 16,23 GiB (17.427.110.816 B), SHA-256 `dbe53dfce97a734f2e3dabcff0dedb48fec696c79ad4aa876cdcf773df509b95` |

## Arquitectura y entrenamiento

El modelo upstream surge de un proceso de entrenamiento con cuantización (QAT) a 4 bits en formato `fractional_q4` con `group_size = 256`, donde la dequantización sigue `w = (q + offset) * scale` con `q` en el rango 0 a 15. La conversión en esta ficha no reentrena ni recalcula valores: mapea cada código entero de 4 bits en la rejilla entrenada directamente a los nibbles de `Q4_1` de ggml, replicando `d = float16(scale)` y `m = float16(offset * scale)` de cada grupo de 256 pesos en sus 8 sub-bloques de 32. Como resultado, la conversión se declara sin pérdida de perplejidad frente al base model.

Sobre esa rejilla QAT se aplican las transformaciones estándar de las conversiones `muse-glimmer` a GGUF: despermutación de filas de RoPE en `q_proj` y `k_proj` (de `rotate_half` a entrelazado `ggml`), pliegue `+1.0` en LayerNorm, pesos QK-norm sintetizados con factor `qk_scale_factor / 1.0`, tokenizador completo `gpt2`/`llama4`, `eot_token_id = 200008` y plantilla Jinja de chat embebida con soporte de esfuerzo de razonamiento. La atención combina una ventana deslizante de 2048 tokens con capas globales NoPE, lo que reduce el coste de caché KV respecto a una atención completa a contexto largo. No se han publicado detalles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información disponible. La variante "noesis-halo" se refiere a un bucle de memoria jerárquica con presupuesto fijo de GPU y un "pyramid" de host RAM, implementado en el runtime `Altena-Works/Noesis-Halo`, no en `llama-cli` / `llama-server`.

## Capacidades

- Generación de texto conversacional en inglés y japonés, con plantilla Jinja de chat embebida y soporte de esfuerzo de razonamiento.
- Razonamiento lógico y matemático en japonés: en la evaluación T2 (divisor-parity y filtro de primos) el modelo devolvió exactamente 395 (10 cuadrados más suma de 385).
- Seguimiento de revisiones de estado multilas de cuatro turnos en japonés con salida JSON conforme a esquema y terminación limpia (`finish=stop`), según la tarea T1.
- Generación de código en Python de nivel avanzado: la tarea T3 (planificador DAG de tareas con prioridades) generó 145 líneas.
- Capacidades multimodal: no disponibles en este repo; el shard 4 del codificador de visión queda excluido.
- Tool calling / function calling: no se documenta explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; la memoria jerárquica "noesis-halo" requiere el runtime propietario, no `llama.cpp` estándar.
- Multilingüismo limitado a inglés y japonés declarados; el tag `multilingual` indica cobertura adicional no especificada.

## Casos de uso

- Servicio conversacional en japonés e inglés con contexto largo: sirviendo `llama-server` con `--jinja`, `-fa on` y `-c 16384` se obtienen charlas multi-turno con la plantilla de chat embebida; la atención híbrida SWA-2048 + Global NoPE mantiene la caché KV acotada mientras se expone hasta 1M de contexto en metadatos.
- Generación de JSON estructurado en integraciones de negocio: la evaluación T1 demuestra que el modelo emite salida JSON conforme a esquema con `finish=stop`, lo que permite usarlo detrás de validadores Pydantic o JSON Schema en flujos de actualización de estado.
- Asistencia de programación en Python: la tarea T3 generó un planificador DAG de 145 líneas, por lo que el modelo es apto para generar módulos y refactorizaciones en pipelines de CI/CD con revisión humana.
- Razonamiento matemático y lógica en japonés: la tarea T2 produjo una respuesta exacta (395) con criterio particional, útil para automatización de puzzles, exámenes o verificaciones aritméticas.
- Despliegue en hardware de consumo: con 16,23 GiB de archivo `Q4_1`, cabe en configuraciones de una o dos GPUs consumer; el autor reportó 43,4–43,8 tok/s de generación en una RTX 4080 + RTX 5070 Ti con `-ngl 99 -c 16384 -fa on --jinja`.
- Contexto extendido con memoria jerárquica: usando el SafeTensors parent y el runtime `Noesis-Halo` se puede optar por el bucle de memoria con presupuesto fijo (`101,2 MiB` de escritorio GPU fijo y `~300–313 MiB` de host RAM en la pirámide) para sesiones de documentos extensos.
- Despliegue self-hosted compatible con OpenAI: `llama-server` expone endpoint compatible con OpenAI en el puerto configurado, permitiendo sustituir APIs cerradas en herramientas que esperan ese protocolo.

## Benchmarks y rendimiento

El autor publica una evaluación end-to-end ejecutada sobre `Altena-Works/llama.cpp-noesis` sin modificar, con doble GPU RTX 4080 + RTX 5070 Ti (`sm_89;sm_120`), `-ngl 99 -c 16384 -fa on --jinja`:

| Tarea | Categoría | Resultado | Velocidad prompt | Velocidad generación | Detalles de verificación |
|---|---|---|---|---|---|
| T1: Revisión de estado en japonés a 3 turnos | Chat multi-turno y JSON | PASS | 381–1032 tok/s | 43,4–43,8 tok/s | Actualizaciones de requisitos entre turnos y JSON válido frente a esquema (`finish=stop`) |
| T2: Divisor-parity y filtro de primos | Lógica / matemáticas en japonés | PASS | 1471,4 tok/s | 43,8 tok/s | Respuesta exacta 395 (10 cuadrados + suma 385) |
| T3: Planificador DAG con prioridades | Python avanzado (145 líneas) | PASS | no disponible en la información proporcionada | no disponible en la información proporcionada | La descripción de verificación se corta en la información disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `Q4_1` ocupa 16,23 GiB; con caché KV SWA-2048 + Global NoPE, un despliegue con `-ngl 99`, `-c 16384` y `-fa on` requiere aproximadamente 17–19 GiB efectivos, lo que suele necesitar repartir entre dos GPUs.
- GPU recomendadas: por reporte del autor, funciona en combinación de RTX 4080 + RTX 5070 Ti. Para una sola GPU de datacenter, A100 80 GB, H100 40/80 GB o L40S 48 GB son opciones conservadoras. En consumer, una RTX 4090 de 24 GB puede cargar el archivo, pero el margen para contexto largo y `--kv-cache-type` propagado es estrecho; RTX 5090 32 GB ofrece holgura.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 5090 o configuraciones duales RTX 4080/5070 Ti; también en CPU con `llama.cpp-noesis` (rendimiento no documentado).
- Opciones de despliegue: `Altena-Works/llama.cpp-noesis` (C++17/CUDA/CPU, con `llama-server`, `llama-cli` y `-hf` desde Hugging Face Hub); no se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible. El runtime `Noesis-Halo` (Python) solo funciona con el SafeTensors parent, no con este GGUF.
- Latencia y throughput estimados: en la configuración del autor, 43,4–43,8 tok/s de generación y entre 381 y 1471,4 tok/s de prompt según la tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF (esta ficha) | ~27,85B, INT4 Q4_1 | 1M en metadatos, híbrido SWA-2048 + Global NoPE | MITNC-1.0 + Apache-2.0 upstream | GGUF 16,23 GiB, repo 17,4 GB | T1 PASS 43,4–43,8 tok/s; T2 PASS 43,8 tok/s; T3 PASS (145 líneas) |
| 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo (SafeTensors) | ~27,85B, QAT 4 bits `fractional_q4` | 1M | MITNC-1.0 + Apache-2.0 | SafeTensors parent | Mismo base; habilita el runtime `Noesis-Halo` con memoria jerárquica |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | ~27,85B, QAT 4 bits | 1M | Apache-2.0 con política de uso | Hugging Face | Mismo base sin el bucle de memoria "noesis-halo" |

Otras alternativas de tamaño similar (familias 30B cuantizadas a 4 bits) no se han identificado en la información proporcionada.

## Limitaciones y advertencias

- La licencia `MITNC-1.0` cubre la conversión GGUF y el bundle derivado; los pesos upstream mantienen Apache-2.0 y un archivo `USAGE_POLICY.md` que puede imponer condiciones adicionales de uso comercial. Revisar ambos antes de desplegar en producción.
- El bucle de memoria jerárquica Strict Total-O(1) propio de la variante "noesis-halo" no está integrado en `llama-cli` / `llama-server`; para usarlo hay que recurrir al SafeTensors parent con el runtime `Altena-Works/Noesis-Halo`. Con este GGUF en `llama.cpp` se pierde esa parte de la funcionalidad.
- El repo excluye el codificador de visión; cualquier tarea multimodal no es posible con este GGUF.
- Idiomas declarados limitados a inglés y japonés; el resto de idiomas soportados por el tag `multilingual` no se detalla, por lo que conviene validar la calidad en castellano antes de usarlo en producción.
- Riesgo de alucinación no cuantificado en la información disponible: el autor solo reporta 3 tareas PASS en evaluación manual/automatizada. No hay MMLU, HumanEval ni GSM8K que permitan estimar fiabilidad general.
- Los datos de rendimiento (43–44 tok/s, 381–1471 tok/s de prompt) se obtuvieron con un hardware concreto (RTX 4080 + RTX 5070 Ti, `sm_89;sm_120`) y no son extrapolables directamente a otras configuraciones.
- El modelo está entrenado en QAT a 4 bits; reconvertir a precisiones mayores (BF16/F16) desde esta rejilla no recuperará calidad fuera de la rejilla entrenada. Si se necesita más precisión, partir del SafeTensors parent.
- El archivo GGUF tiene 16,23 GiB y un solo archivo de pesos `Q4_1`; la carga en una sola GPU de 16 GB no es posible sin offload a CPU, con la penalización de latencia que ello conlleva.
- La SHA-256 publicada (`dbe53dfce97a734f2e3dabcff0dedb48fec696c79ad4aa876cdcf773df509b95`) debe verificarse tras la descarga, dado el énfasis del autor en el empaquetado exacto de la rejilla QAT.

## Enlaces

- Repo Hugging Face GGUF: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF
- Archivo de pesos: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/Muse-Glimmer-1.5-30B-INT4-noesis-halo-Q4_1.gguf
- SafeTensors parent: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo
- Upstream base model: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Runtime Python Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Motor C++/CUDA llama.cpp-noesis: https://github.com/Altena-Works/llama.cpp-noesis
- Licencia MITNC-1.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/LICENSE
- Licencia Apache-2.0 upstream: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/LICENSE-APACHE-2.0
- Política de uso upstream: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/USAGE_POLICY.md
- Verificación GGUF (provenance): https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/gguf_verification.json
