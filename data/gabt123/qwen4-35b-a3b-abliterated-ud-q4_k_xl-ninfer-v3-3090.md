# Gabt123/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-NInfer-V3-3090

## Resumen

Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-NInfer-V3-3090 es un artefacto de inferencia en formato `.ninfer` versión 3, publicado por el usuario Gabt123, que empaqueta una cuantización UD-Q4_K_XL del modelo Qwen4-35B-A3B en su variante abliterated (eliminación de rechazos). No se trata de un modelo entrenado desde cero, sino de una conversión de contenedor: los tensores del GGUF original de SC117 se importan sin recuantizar, cambiando únicamente el formato de almacenamiento para que el motor NInfer-3090 pueda cargarlos en GPUs con arquitectura sm_86 (RTX 3090, entre otras).

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35 000 millones de parámetros totales y 3 000 millones activos por token, según la nomenclatura A3B. Incluye capacidades multimodales (texto e imagen), un cabezal MTP (multi-token prediction) para decodificación especulativa y soporte de visión mediante el proyector `mmproj-BF16.gguf`. La variante abliterated implica que se han modificado 78 de los 912 tensores para eliminar comportamientos de rechazo, lo que la hace adecuada para investigación sobre alineación, pero con caveats importantes de seguridad.

La relevancia de este artefacto es doble: por un lado, demuestra el flujo de conversión de GGUF a `.ninfer` para el motor NInfer-3090; por otro, documenta explícitamente que las pruebas se realizaron en una GPU sm_120 (RTX PRO 4500 Blackwell) mediante JIT de PTX, sin validación real en hardware sm_86. Esto lo convierte en un artefacto experimental más que en una opción de producción estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4ExpForCausalLM) con MTP y visión |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) por token |
| Longitud de contexto | 16 384 tokens verificados (no se probó más allá) |
| Tipos de cuantizacion | UD-Q4_K_XL (mezcla K-quant: Q4_K, Q5_K, Q6_K por capa); embeddings IQ4_NL almacenados como Q8_0; cabezal de salida Q6_K; atención/GDN/expertos compartidos/MTP en Q8_0; normas y routers en BF16/FP32 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (contenedor propietario del motor NInfer); volumen `.ninfer.ngram` separado para la tabla PLE |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con atención estándar más módulos GDN (gated delta network) y expertos compartidos, según se deduce de la tabla de representación del artefacto. El modelo incorpora un cabezal MTP (multi-token prediction) que actúa como drafter interno para decodificación especulativa, y un proyector visual BF16 para entrada de imágenes. El checkpoint base es la abliteración por transplante de tensores de SC117 sobre la cuantización UD-Q4_K_XL de unsloth/Qwen4-35B-A3B-GGUF, con 78 de 912 tensores modificados respecto al cuantizado original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La conversión a `.ninfer` se realizó con la herramienta `tools.convert` del repositorio ninfer-3090 (revisión `7cae5549d`), tardando 41,1 segundos en CPU para el artefacto principal (1198 objetos) y unos minutos para el volumen n-gram. El conversor registró "MTP drafter: rounded 50 237 858 values to BF16" durante el proceso.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`), con visión disponible pero no ejercitada en las pruebas del autor.
- Decodificación especulativa mediante MTP interno y, opcionalmente, mediante un drafter externo DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) que se pasa en tiempo de servicio.
- Capacidad de tool calling y function calling: no confirmada explícitamente en la información disponible, aunque es esperable en la familia Qwen4.
- Razonamiento multi-paso y uso como agente: no verificado en este artefacto.
- Modo "uncensored" / abliterated: se han eliminado los rechazos, lo que permite generar contenido que el modelo base rechazaría.
- Soporte de contexto largo hasta 16 K tokens verificado; no se probó más allá.
- No se ha verificado el rendimiento en serving con batching (max-concurrency 1 en la configuración de ejemplo).

## Casos de uso

- Investigación sobre alineación y seguridad: el artefacto permite estudiar el comportamiento de un modelo con los rechazos eliminados, comparando respuestas frente al modelo base no abliterated en tareas controladas.
- Despliegue en RTX 3090 con 24 GB: la configuración documentada usa `--partial-ram-residency` para mantener los expertos que no caben en VRAM en RAM del host fijada (pinned), permitiendo ejecutar un MoE de 35B en una sola GPU consumer.
- Generación de texto en inglés y chino: adecuado para aplicaciones bilingües de resumen, redacción o traducción entre ambos idiomas.
- Prototipado de pipelines multimodales: el proyector de visión BF16 permite experimentar con entrada de imagen, aunque el autor no lo validó.
- Evaluación de decodificación especulativa: sirve como banco de pruebas para comparar MTP interno frente a DFlash2 externo con `--draft-tokens 7`.
- Pruebas de conversión de formato: útil para desarrolladores que quieran replicar el flujo GGUF → `.ninfer` con la herramienta `tools.convert` y el recetario `qwen4_exp_gguf`.
- Serving local con contexto medio (16 K): para asistentes personales o herramientas internas en una estación de trabajo con una RTX 3090, aceptando la latencia derivada del streaming de expertos desde RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se midieron perplejidad, velocidad, memoria ni comportamiento de scheduling en hardware sm_86; solo se verificó carga y generación en una GPU sm_120 (RTX PRO 4500 Blackwell, 32 GB) mediante JIT de PTX.

## Requisitos de hardware

- VRAM estimada: el artefacto principal ocupa 26,2 GB y el volumen n-gram 11,7 GB; en una tarjeta de 24 GB los expertos no caben y el motor hace streaming desde RAM fijada del host.
- GPU recomendadas: RTX 3090 (sm_86, objetivo del artefacto), aunque el autor solo probó en RTX PRO 4500 Blackwell (sm_120, 32 GB) vía JIT de PTX. No se validó en sm_70, sm_80 ni sm_89.
- Cabe en GPU consumer: sí, en RTX 3090 de 24 GB con `--partial-ram-residency`; también en tarjetas sm_89 (RTX 4090) según el build del motor, aunque sin validación.
- Opciones de despliegue: exclusivamente `ninfer-serve` del repositorio ashalliants/ninfer-3090 (revisión `7cae5549d` o posterior). No hay soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no medidos. El autor advierte que no se ha caracterizado el comportamiento de velocidad, memoria ni scheduling en 3090.
- Requisitos adicionales: `ulimit -l unlimited` (o `--ulimit memlock=-1` en Docker) para la caché de expertos en memoria fijada; `--kv-dtype int8` obligatorio porque el artefacto registra caché de atención INT8 y el loader rechaza otro tipo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-NInfer-V3-3090 (este) | 35B totales / 3B activos | 16 K verificado | Apache-2.0 | `.ninfer` v3 | Hugging Face, 93 descargas |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (base) | 35B / 3B | no disponible | Apache-2.0 | GGUF | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (base cuantizado) | 35B / 3B | no disponible | Apache-2.0 | GGUF | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter externo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: el autor declara explícitamente "use at your own risk" y que no se ha validado la corrección a nivel SASS ni el comportamiento en 3090.
- Sin validación en hardware objetivo: las pruebas se hicieron en sm_120 con JIT de PTX, no en sm_86, sm_89, sm_80 ni sm_70.
- Visión no ejercitada: el flag `--vision` se mantuvo desactivado durante las pruebas.
- Contexto no validado más allá de 16 K; no se probó serving con batching (max-concurrency 1).
- Modelo abliterated: la eliminación de rechazos implica riesgo de generar contenido dañino, sesgado o inapropiado; no apto para aplicaciones de cara al público sin filtros adicionales.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano.
- Riesgo de alucinación no cuantificado: no se midió perplejidad ni se ejecutaron evaluaciones de fidelidad.
- Dependencia de un motor propietario: solo funciona con `ninfer-serve` del repositorio ashalliants/ninfer-3090; no es portable a otros runtimes.
- El drafter DFlash2 no forma parte del artefacto y debe descargarse por separado.
- El volumen `.ninfer.ngram` debe mantenerse junto al artefacto principal; el motor lo busca por defecto al lado.
- Licencia Apache-2.0 heredada, pero la naturaleza abliterated puede tener implicaciones legales o de política de uso en determinados contextos.

## Enlaces

- Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-NInfer-V3-3090
- Modelo base (GGUF abliterated): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Base cuantizada original: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor NInfer-3090: https://github.com/ashalliants/ninfer-3090
