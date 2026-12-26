# mobilint/EXAONE-4.0-1.2B-aries-rc

## Resumen

EXAONE-4.0-1.2B-aries-rc es una compilación cuantizada para NPU del modelo EXAONE-4.0-1.2B de LG AI Research, publicada por Mobilint. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint (pinneado al commit `3abf2810673c7c0778df64a73c2d52eab32d91c4` del repositorio original) transformado para ejecutarse exclusivamente sobre la NPU Mobilint aries-rc con el runtime qb.

Su relevancia es de despliegue en hardware: permite ejecutar un transformer de 209.715.200 parámetros en edge con anchos de bits mixtos (8 bits en pesos y 8 o 16 bits en activaciones según la proyección), lo que reduce la huella de memoria a un artefacto `decoder.mxq` de 1.360.690.597 bytes. El modelo base EXAONE-4.0-1.2B es de tipo conversacional y de generación de texto, con soporte de cuantización y arquitectura definida por LG AI Research; esta variante conserva los archivos de tokenizer y el `chat_template.jinja` originales.

El repositorio está orientado a un uso muy concreto: inferencia con `transformers-mblt` 0.8.0 o `vllm-mblt` sobre aries-rc. No aporta derechos adicionales respecto a la licencia upstream EXAONE AI Model License Agreement 1.2 - NC.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base EXAONE-4.0-1.2B; artefacto compilado para NPU) |
| Parámetros totales | 209.715.200 (según metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en el modelo base; límites del runtime: `maxSequenceLength` 1024, `maxCacheLength` 16384, `maxCoreDataLength` 256 |
| Tipos de cuantización | Pesos en 8 bits en todas las proyecciones; activaciones en 16 bits (ffn.down, ffn.gate, ffn.up, output) y 8 bits (head, key, query, router, value). Sin sobrescritura por capa |
| Idiomas soportados | No disponible |
| Licencia | EXAONE AI Model License Agreement 1.2 - NC (`license: other`, `license_name: exaone`) |
| Formato de pesos | `decoder.mxq` (formato propietario de Mobilint, 1.360.690.597 bytes), `model.safetensors` (419.430.536 bytes), `HF_RUNTIME_MANIFEST.json`, `proxy_exaone4.py` |

Datos adicionales del artefacto de compilación:

| Parámetro | Valor |
|---|---|
| Dispositivo objetivo | aries-rc (NPU Mobilint) |
| Esquema de inferencia | `all` |
| Variante | `aries-rc-all-rk` |
| Runtime requerido | transformers-mblt 0.8.0, qb Runtime y driver compatibles con aries-rc |
| Tamano de batch en runtime | 1 |
| Modos de core | `single`, `global4`, `global8` (por defecto `global8`) |
| Chunk de prefill por modo | `single`: 128, `global4`: 256, `global8`: 512 |

## Arquitectura y entrenamiento

El checkpoint es una compilación y cuantización del modelo `LGAI-EXAONE/EXAONE-4.0-1.2B` de LG AI Research, no un entrenamiento nuevo. La arquitectura subyacente corresponde al modelo base decoder-only de generación de texto de 209.715.200 parámetros; la variante publicada por Mobilint aplica cuantización post-entrenamiento con pesos de 8 bits en todas las proyecciones (`ffn.down`, `ffn.gate`, `ffn.up`, `head`, `key`, `output`, `query`, `router`, `value`) y activaciones de 8 o 16 bits según la proyección, sin sobrescrituras por capa.

La innovación técnica de este repositorio es el pipeline de compilación a NPU: el modelo se divide y compila en tres modos de ejecución (`single`, `global4`, `global8`) con chunks de prefill de 128, 256 y 512 tokens respectivamente, y se empaqueta en `decoder.mxq` junto con un manifiesto (`HF_RUNTIME_MANIFEST.json`) que el runtime carga. El repositorio incluye `proxy_exaone4.py` como código de integración con `transformers`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, procesos de RLHF o DPO ni innovaciones de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Plantilla de chat incluida (`chat_template.jinja`) para diálogo multi-turno.
- Inferencia en modo batch 1 sobre NPU aries-rc.
- Compilación en tres modos de core reconfigurables en carga (`single`, `global4`, `global8`).
- Razonamiento, código, matemáticas, visión, tool calling, function calling, agentes, modo thinking, audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia edge en dispositivos con NPU Mobilint aries-rc: el modelo está compilado para ese acelerador concreto y permite ejecutar generación de texto sin GPU, integrable mediante `transformers-mblt` o `vllm-mblt`.
- Asistentes conversacionales embebidos: el repositorio incluye plantilla de chat y un presupuesto de `maxSequenceLength` de 1024 tokens, adecuado para ventanas de diálogo acotadas en dispositivos locales.
- Prototipado de despliegue con vLLM: la integración `vllm-mblt` permite servir el modelo con la API de vLLM en entornos con aries-rc, con batch 1.
- Canal de conversación de baja caché: `maxCacheLength` de 16384 y `maxCoreDataLength` de 256 definen la memoria compartida disponible; útil para escenarios donde el consumo de memoria es la restricción principal.
- Pruebas de integración del runtime qb en pipelines de CI: el manifiesto `HF_RUNTIME_MANIFEST.json` y los hashes SHA-256 por archivo permiten validar la integridad del artefacto antes de cargarlo.
- Evaluación de modelos 1.2B en cuantización 8/8 y 8/16 bits: sirve para medir la degradación de calidad respecto al checkpoint `LGAI-EXAONE/EXAONE-4.0-1.2B` en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint aries-rc; el modelo no ejecuta en GPU convencional ni en CPU según la model card ("runs only on a Mobilint aries-rc NPU, with a qb Runtime and driver that support aries-rc").
- VRAM: no aplica; el artefacto principal es `decoder.mxq` de 1.360.690.597 bytes, con pesos en 8 bits y activaciones de 8 o 16 bits por proyección.
- Memoria de runtime: `maxSequenceLength` 1024, `maxCacheLength` 16384, `maxCoreDataLength` 256.
- GPU recomendadas: no disponible; el formato compilado es específico de la NPU aries-rc.
- Opciones de despliegue: `transformers-mblt` 0.8.0 con `transformers` (`trust_remote_code=True`) o `vllm-mblt` sobre `vllm`.
- Batch en runtime: 1; no se han publicado datos de latencia ni throughput.
- Modos de core y chunk de prefill: `single` (128), `global4` (256), `global8` (512); por defecto `global8` según `config.json`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-4.0-1.2B-aries-rc | 209.715.200 | 1024 (`maxSequenceLength`); 16384 (`maxCacheLength`) | 8 bits pesos, 8/16 bits activaciones | EXAONE AI Model License Agreement 1.2 - NC | Solo NPU Mobilint aries-rc |
| LGAI-EXAONE/EXAONE-4.0-1.2B | No disponible | No disponible | No disponible | EXAONE AI Model License Agreement 1.2 - NC | Checkpoint upstream genérico |
| Otras variantes cuantizadas del mismo base | No disponible | No disponible | No disponible | EXAONE 1.2 - NC | No disponible |

## Limitaciones y advertencias

- Restricción de hardware severa: solo se ejecuta en NPU Mobilint aries-rc con runtime qb y driver compatibles; no es desplegable en GPU, CPU ni en NPUs de otros fabricantes.
- Licencia NC: EXAONE AI Model License Agreement 1.2 - NC no permite uso comercial; esta compilación conserva la licencia del modelo upstream y no otorga derechos adicionales.
- Ventana efectiva acotada: `maxSequenceLength` de 1024 tokens y chunk de prefill de 128 a 512 tokens según el modo de core, muy por debajo de contextos habituales en modelos conversacionales.
- Batch fijo de 1 en runtime: limita el throughput en servicios con concurrencia.
- Idiomas soportados: no disponible en la información del repositorio.
- Sesgos, riesgo de alucinación y comportamiento multilingüe del modelo base: no documentados en la model card de esta variante.
- `trust_remote_code=True` requerido: implica ejecutar código del repositorio (`proxy_exaone4.py`) y usar la librería `transformers-mblt`; conviene auditar el artefacto antes de desplegar en producción.
- Artefactos propietarios: `decoder.mxq` y el manifiesto de runtime dependen de la versión de `transformers-mblt` (0.8.0) y del runtime qb; incompatibilidades de versión pueden impedir la carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-4.0-1.2B-aries-rc
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B
- Commit upstream pinneado: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/tree/3abf2810673c7c0778df64a73c2d52eab32d91c4
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/blob/3abf2810673c7c0778df64a73c2d52eab32d91c4/LICENSE
