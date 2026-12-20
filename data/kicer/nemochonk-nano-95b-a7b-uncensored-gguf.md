# kicer/NemoChonk-Nano-95B-A7B-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-GGUF es una cuantización en formato GGUF para llama.cpp del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, una variante "abliterated" (sin censura) del modelo MoE NemoChonk-Nano-95B-A7B de Mistral. El modelo original tiene 95.192.439.439 parámetros totales, con 7B activos por token, y es de tipo multimodal image-text-to-text. Esta cuantización reproduce tensor a tensor la receta de Unsloth (UD-Q4_K_XL), pero aplicada sobre los pesos sin censura, de modo que puede sustituirla uno a uno.

El formato de archivo es MXFP4_MOE: los expertos enrutados (aproximadamente el 90% de los pesos) se copian directamente en MXFP4 desde la publicación de Mistral sin recuantizar, mientras que el resto de matrices se cuantizan a Q8_0 y las normas, el router y las proyecciones de mezcla e indexador se mantienen en F32. El resultado son dos shards GGUF de 49,52 GB y 3,86 GB, más un proyector de visión BF16 y un borrador MTP opcional (ambos copiados sin modificar de Unsloth).

Es relevante porque permite ejecutar un modelo MoE de 95B parámetros con solo 7B activos en hardware de consumo mediante llama.cpp, con soporte de visión, modo de razonamiento configurable (`reasoning_effort`) y decodificación especulativa MTP, todo bajo la licencia Mistral 5 Ecosystem Open Weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) con componentes SSM/atención híbrida (tensores `ssm_a`, `hc_attn_mix`, `hc_ffn_mix`, `indexer.proj`) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (denominación A7B) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de servidor usa `-c 32768`) |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados en MXFP4, resto en Q8_0, normas/router/mezclas en F32); proyector de visión BF16; borrador MTP Q8_0 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (dos shards MXFP4_MOE), proyector mmproj BF16, borrador MTP Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parámetros totales con 7B activos por token, perteneciente a la familia Mistral 5 Nano. Los tensores presentes en el GGUF (`ssm_a`, `hc_attn_mix`, `hc_ffn_mix`, `indexer.proj`, `ffn_down_shexp`, `ffn_latent_up`) indican una arquitectura híbrida que combina atención con componentes de espacio de estados (SSM) y mecanismos de mezcla de flujos. El modelo es multimodal: el pipeline es image-text-to-text y la visión se aporta mediante un proyector separado (`mmproj-BF16.gguf`).

Los pesos sin censura provienen de la edición "abliterated" de OpenUncensored, que modifica 72 tensores concretos (`attn_output`, `ffn_down_shexp` y `ffn_latent_up` en los bloques 8 a 35) respecto a la versión estándar de Mistral. El proyector de visión y el cabezal MTP quedan byte-idénticos a la publicación original de Mistral. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La cuantización se generó con llama.cpp (commit `80d05b1`) mediante conversión a BF16, inyección de la plantilla de chat de Unsloth (que gestiona la colocación de imágenes, `response_format` y el campo `reasoning`) y cuantización a MXFP4_MOE con tipos forzados a F32 para `hc_attn_mix`, `hc_ffn_mix` e `indexer.proj`. Los expertos enrutados se copian en MXFP4 sin recuantizar porque Mistral ya los publica en ese formato.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable: la plantilla acepta `reasoning_effort` con valores `low`, `high` o `max` (por defecto `high`).
- Capacidades multimodales de imagen a texto mediante el proyector `mmproj-BF16.gguf`.
- Decodificación especulativa con borrador MTP (`mtp-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf`), con `--spec-draft-n-max 1` como ajuste más rápido en pruebas del autor.
- Soporte multilingüe en 12 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe e hindi.
- Plantilla de chat compatible con `response_format` (salida estructurada) y campo `reasoning`.
- Variante sin censura ("uncensored" / "abliterated") que elimina los mecanismos de rechazo del modelo original.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.

## Casos de uso

- Asistente multimodal de escritorio: desplegado con `llama-server` y el proyector BF16, el modelo puede responder preguntas sobre imágenes en local con solo 7B parámetros activos por token, lo que reduce los requisitos de cómputo frente a un modelo denso de tamaño equivalente.
- Investigación sobre alineación y censura: al ser una variante abliterated, sirve para estudiar qué comportamientos se eliminan al editar los tensores `attn_output`, `ffn_down_shexp` y `ffn_latent_up` en los bloques 8 a 35, y comparar respuestas frente al modelo original.
- Generación de texto multilingüe en producción: cubre 12 idiomas con una sola implementación, útil para aplicaciones que atienden usuarios en español, francés, alemán, árabe o hindi sin cambiar de modelo.
- Razonamiento con esfuerzo ajustable: la plantilla permite fijar `reasoning_effort` a `low` para respuestas rápidas o a `max` para tareas complejas, lo que permite adaptar el coste de inferencia por petición en un mismo servidor.
- Sustitución directa de la cuantización de Unsloth: al compartir nombres, tipos y formas de los 1048 tensores con `UD-Q4_K_XL`, este GGUF puede reemplazar el archivo de Unsloth en un pipeline existente de llama.cpp sin cambiar la configuración de carga.
- Aceleración con decodificación especulativa: en entornos con VRAM suficiente, añadir el borrador MTP Q8_0 con `--spec-type draft-mtp --spec-draft-n-max 1` reduce la latencia de generación respecto a la decodificación estándar.
- Salida estructurada en pipelines de datos: el soporte de `response_format` en la plantilla permite forzar JSON u otros formatos en tareas de extracción de información sobre texto e imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los dos shards MXFP4_MOE suman 53,38 GB (49,52 GB + 3,86 GB); el proyector de visión BF16 añade 3,38 GB y el borrador MTP Q8_0 otros 3,53 GB. En total, alrededor de 60 GB de pesos en disco.
- GPU recomendadas: no disponibles en la información proporcionada. Por el volumen de pesos, se requiere hardware con capacidad de memoria igual o superior a ~60 GB para cargar todos los archivos a la vez (por ejemplo, GPUs de datacenter con 80 GB o configuraciones multi-GPU).
- Cabe en consumer GPU: no con los dos shards completos, dado que 53 GB de pesos superan la VRAM de las tarjetas de consumo actuales; sería necesario offload parcial a CPU o hardware con más memoria.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99`, `--jinja`, `-c 32768`), compatible con el tag `endpoints_compatible`. Necesita una build de llama.cpp con soporte NemoChonk (la conversión usó `80d05b1`).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor indica que `--spec-draft-n-max 1` fue el ajuste más rápido con el borrador MTP en pruebas con el modelo estándar.
- Nota de compatibilidad: usar el proyector BF16; con el proyector F16 de Unsloth (no incluido) en Vulkan se observaron bucles con algunas imágenes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kicer/NemoChonk-Nano-95B-A7B-Uncensored-GGUF | 95B totales / 7B activos | no disponible | GGUF MXFP4_MOE | mistral-5-ecosystem-open-weight-license | Variante sin censura, reproduce la receta de Unsloth |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF (UD-Q4_K_XL) | 95B totales / 7B activos | no disponible | GGUF | licencia de Mistral | Modelo estándar (con censura); 972 de 1048 tensores byte-idénticos a esta cuantización |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | safetensors (modelo base) | licencia de Mistral | Pesos originales sin cuantizar de los que deriva este GGUF |

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo no aplica los mecanismos de rechazo del original; puede generar contenido que el modelo estándar rechazaría. Es responsabilidad del despliegue aplicar filtros o políticas de uso adecuadas.
- Riesgo de alucinación: no se han publicado evaluaciones de benchmarks ni tasas de alucinación en la información disponible, por lo que no hay datos objetivos de fiabilidad.
- La cuantización MXFP4_MOE mantiene los expertos enrutados en 4 bits; aunque el autor indica que no añadir bits aportaría nada al estar Mistral publicados en ese formato, no hay mediciones de degradación frente a BF16.
- La plantilla solo acepta `reasoning_effort` con valores `low`, `high` o `max`; cualquier otro valor produce un error.
- El borrador MTP no ha sido probado con este archivo concreto; el autor solo reporta pruebas con el modelo estándar.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es "other" y debe consultarse el archivo LICENSE.md del repositorio antes de uso comercial.
- El repositorio no tiene descargas ni likes en el momento de la consulta y fue creado el 2026-12-20; es una publicación reciente sin validación comunitaria.
- El modelo requiere una build de llama.cpp con soporte NemoChonk; versiones anteriores no cargarán los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/kicer/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Cuantización de referencia de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Revisión de Unsloth usada como referencia: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF/tree/25d0e9572ce7fec24a70273d1b1e745f5f052290
- Licencia: LICENSE.md del repositorio
