# johnhenderson11/af_head_424

## Resumen

`johnhenderson11/af_head_424` es un repositorio de pesos alojado en Hugging Face por el usuario `johnhenderson11`, identificado en su model card como una "cabeza" (head) del modelo AFFiNE SN120, correspondiente a la ronda `r000299` y con UID de minero `424`. Se distribuye como un modelo "fully folded" (pesos plegados listos para inferencia) acompañado de un manifiesto `affine-head.json` que registra hashes SHA-256. La etiqueta `qwen3_5` en los metadatos del Hub sugiere que los pesos derivan de una arquitectura de la familia Qwen 3.5, aunque la model card no lo confirma explícitamente.

El repositorio ocupa 18,8 GB y declara 9.409.813.744 parámetros totales según los metadatos del Hub, lo que encaja con un modelo denso de aproximadamente 9,4 mil millones de parámetros en precisión de 16 bits. No se proporciona información sobre contexto, tokenizador, datos de entrenamiento ni evaluación. El interés de este tipo de repositorios radica en su papel dentro de pipelines descentralizados de entrenamiento o ajuste (los campos `sn120`, `affine` y "Miner UID" apuntan a un esquema de minería de modelos), más que en su uso como modelo generalista de producción.

Dado que se trata de una cabeza parcial y no de un modelo completo documentado, la ficha refleja únicamente los datos verificables del Hub y de la model card; el resto de apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de Hub: `qwen3_5`; probablemente transformer denso de la familia Qwen 3.5) |
| Parametros totales | 9.409.813.744 (según metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; el repo incluye versión "fully folded", sin maestro fp32) |
| Idiomas soportados | No disponible |
| Licencia | `other` (licencia personalizada no detallada en la model card) |
| Formato de pesos | `safetensors` (18,8 GB en el repositorio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Los metadatos del Hub incluyen la etiqueta `qwen3_5`, lo que apunta a una base de la familia Qwen 3.5, pero no se especifica número de capas, dimensión de atención, tipo de atención (estándar, GQA, lineal) ni mecanismo de normalización. Tampoco se indica si el modelo emplea mezcla de expertos.

El repositorio se presenta como una "cabeza" (head) plegada de la ronda `r000299` del esquema AFFiNE SN120, con un UID de minero (`424`) y un hash de versión de cabeza (`9c625df8c7c5fd03a7719841a2e82232de889a9d6b0a4918a87b88f475582804`). El archivo `affine-head.json` contiene el manifiesto público y los hashes SHA-256. Se indica explícitamente que el maestro en fp32 no se incluye porque no es necesario para inferencia. No hay información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas.

## Capacidades

- Generación de texto: no confirmada explícitamente en la model card; al derivar de una base tipo Qwen 3.5 es plausible, pero no está documentado.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo think, visión, audio): no disponible.
- Integración con el manifiesto `affine-head.json` para verificación de integridad de pesos: sí, documentado.

## Casos de uso

- Verificación de integridad en pipelines de minería de modelos: el repositorio incluye `affine-head.json` con hashes SHA-256, lo que permite validar que los pesos plegados corresponden a la ronda `r000299` antes de cargarlos en un nodo de inferencia o de agregación.
- Reproducción de una ronda concreta de entrenamiento distribuido: al estar identificada por UID de minero y hash de cabeza, la cabeza puede usarse para auditar o reproducir el estado exacto de un participante en la red.
- Inferencia de bajo coste tras plegado: al distribuirse "fully folded" y sin maestro fp32, el repositorio está pensado para cargar directamente en memoria de GPU sin pasos adicionales de fusión de capas.
- Evaluación comparativa de cabezas: investigadores que analicen el esquema AFFiNE SN120 pueden cargar esta cabeza junto a otras rondas y medir diferencias de perplejidad o calidad en un conjunto de validación propio.
- Base para experimentos de ajuste fino: los 9,4 mil millones de parámetros en `safetensors` permiten continuar el ajuste con LoRA o QLoRA en GPUs de 24-48 GB, siempre que la licencia `other` lo permita.
- Servido en infraestructura propia: al ser un checkpoint estándar en `safetensors`, puede cargarse con frameworks habituales (vLLM, TGI, Transformers) una vez confirmada la arquitectura exacta y el tokenizador asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18-19 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB de pesos; en 4 bits, en torno a 5-6 GB (estimaciones basadas en el número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para fp16; RTX 3090/4080 o superiores para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con margen ajustado, y en GPUs de 16-24 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama (previa conversión) y Transformers; no se documenta compatibilidad específica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `johnhenderson11/af_head_424` | 9,41 B | No disponible | `other` | Hugging Face (repo público, 0 descargas) | Cabeza plegada de AFFiNE SN120, ronda r000299 |
| Qwen 3.5 (base, referencia) | No disponible en la información | No disponible | No disponible | No disponible | Etiqueta `qwen3_5` en el Hub; sin ficha confirmada |
| Alternativas de ~9 B densos (p. ej. Gemma 2 9B, Llama 3.1 8B) | 8-9 B | 8K-128K según modelo | Licencias comunitarias | Hugging Face | Comparativa orientativa; no se dispone de datos de rendimiento del modelo evaluado |

La comparación cuantitativa no es posible porque el repositorio no publica benchmarks ni especificaciones de contexto. La única referencia directa es la etiqueta `qwen3_5` de los metadatos.

## Limitaciones y advertencias

- La model card no documenta arquitectura, tokenizador, contexto ni idiomas; no debe asumirse comportamiento de un modelo Qwen 3.5 completo sin verificación.
- Es una "cabeza" parcial de un esquema de minería (AFFiNE SN120), no un modelo generalista validado; su uso en producción sin evaluación previa es arriesgado.
- Licencia `other` sin texto detallado: las condiciones de uso comercial no están claras y deben consultarse con el autor antes de desplegar.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- El maestro fp32 no se incluye; no es posible reproducir el entrenamiento ni inspeccionar pesos originales sin el manifiesto y la infraestructura del esquema.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso comunitario ni soporte.
- Fecha de creación y actualización en 2026-12-14; conviene verificar si el repositorio sigue activo.

## Enlaces

- Hugging Face: https://huggingface.co/johnhenderson11/af_head_424
- Manifiesto de cabeza (referenciado en la model card): `affine-head.json` dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
