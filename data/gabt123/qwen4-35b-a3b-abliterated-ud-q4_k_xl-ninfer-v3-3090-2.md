# Gabt123/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Ninfer-V3-3090

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un artefacto de despliegue en formato `.ninfer` v3 del modelo Qwen4-35B-A3B-abliterated, en su mezcla de cuantización UD-Q4_K_XL. Lo publica el usuario Gabt123 como importación del GGUF de SC117, que a su vez es una versión "abliterated" (eliminación de rechazos) del Qwen4-35B-A3B de Unsloth. El artefacto está pensado para el motor de inferencia NInfer-3090, una build del engine NInfer orientada a GPUs con arquitectura `sm_70`/`sm_80`/`sm_86`/`sm_89` (entre ellas la RTX 3090).

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token (de ahí el sufijo A3B), con capacidades multimodales (texto e imagen) y un cabezal MTP (multi-token prediction) para decodificación especulativa. El contexto declarado en la configuración de servicio es de 16 384 tokens, con caché KV en INT8.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de despliegue de un MoE de 35B en una GPU de 24 GB mediante residencia parcial en RAM del host; por otro, advierte de que el artefacto no ha sido validado en hardware `sm_86` real, por lo que su fiabilidad en producción es incierta. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (clase `Qwen4ExpForCausalLM`), con MTP y visión |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B (según sufijo A3B) |
| Longitud de contexto | 16 384 tokens (configurado en el ejemplo de servicio; no se probó más allá) |
| Tipos de cuantizacion | Mezcla UD-Q4_K_XL: expertos en `q4_k_q5_k`, `q4_k_q6_k`, `q5_k_q6_k`, `q5_k_q5_k`; embedding IQ4_NL almacenado como `q8_0`; cabeza de salida `q6_k`; atención/GDN/expertos compartidos/MTP en `q8_0`; normas y routers en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (contenedor propietario del engine NInfer), más volumen `.ninfer.ngram` separado |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 35B parámetros totales y unos 3B activos, con atención estándar más capas GDN (gated delta network, según los tipos de tensor del artefacto), expertos compartidos y un bloque NextN/MTP para predicción multi-token. Incluye además un proyector multimodal (`mmproj-BF16.gguf`) que aporta capacidad image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La variante "abliterated" aplica una transplantación de tensores sobre 78 de los 912 tensores del checkpoint original, orientada a eliminar el comportamiento de rechazo. El artefacto de este repositorio no re-cuantiza: importa los bancos de expertos del GGUF tal cual los escribió llama.cpp, cambiando solo el contenedor. El conversor registró el redondeo de 50 237 858 valores del drafter MTP a BF16. La decodificación especulativa puede hacerse con MTP o con un drafter externo DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2), que no forma parte del artefacto.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la visión no fue ejercitada en las pruebas del autor.
- Decodificación especulativa mediante MTP integrado y, opcionalmente, drafter DFlash2 externo.
- Modo "uncensored": el ajuste abliterated reduce los rechazos del modelo base.
- Soporte de contexto largo hasta 16 K tokens en la configuración probada.
- No se documenta soporte de tool calling, function calling ni flujos de agente multi-paso en la información disponible.

## Casos de uso

- Despliegue de un MoE de 35B en una RTX 3090 de 24 GB: mediante `--partial-ram-residency`, el engine mantiene en VRAM lo que cabe y transmite desde RAM del host los expertos que no entran, permitiendo servir el modelo en hardware de consumo.
- Investigación sobre alineación y rechazos: la variante abliterated permite estudiar el comportamiento del modelo sin filtros de seguridad, útil en entornos controlados de evaluación.
- Procesamiento de documentos con imagen: el proyector multimodal permite extraer información de capturas o páginas escaneadas, siempre que se valide la ruta de visión, no probada por el autor.
- Generación de texto bilingüe inglés-chino: adecuado para pipelines de traducción o redacción en esos dos idiomas.
- Experimentación con decodificación especulativa: el artefacto permite comparar MTP frente a DFlash2 en latencia y throughput sobre el mismo checkpoint.
- Pruebas de conversión de formatos: sirve como referencia para validar el conversor `qwen4_exp_gguf` y el registro de registros K-quant en el engine NInfer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se midieron perplejidad, velocidad, memoria ni comportamiento de planificación en hardware `sm_86`; las pruebas de carga y generación se hicieron solo en una GPU `sm_120` (RTX PRO 4500 Blackwell, 32 GB) mediante compilación JIT del PTX embebido.

## Requisitos de hardware

- VRAM: el artefacto principal ocupa 26,2 GB y el volumen n-gram 11,7 GB; en una tarjeta de 24 GB los expertos no caben y el engine transmite los fallos desde RAM del host fijada (pinned).
- GPU recomendadas: RTX 3090 (sm_86, objetivo del artefacto); la build soporta también sm_70, sm_80 y sm_89. Las pruebas se hicieron en una RTX PRO 4500 Blackwell (sm_120) vía PTX.
- En GPU de consumo: sí, en RTX 3090 de 24 GB con residencia parcial en RAM; requiere `ulimit -l unlimited` o `--ulimit memlock=-1` en Docker para la memoria fijada.
- Despliegue: exclusivamente mediante el engine NInfer-3090 (revisión `7cae5549d` o posterior) con `ninfer-serve`; no es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Caché KV: obligatoriamente INT8 (`--kv-dtype int8`); el loader rechaza otros tipos.
- Latencia y throughput: no disponibles; no se midieron en sm_86.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este artefacto (Qwen4-35B-A3B-abliterated UD-Q4_K_XL, NInfer) | 35B totales / ~3B activos | 16 K (probado) | Apache-2.0 | `.ninfer` v3 | Solo engine NInfer; sin validar en sm_86 |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF | Modelo base del que se importa este artefacto |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF | Checkpoint original antes de la abliteración |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Drafter externo para decodificación especulativa |

## Limitaciones y advertencias

- El artefacto no ha sido validado en hardware sm_86 real: no se ha comprobado la corrección a nivel SASS ni el rendimiento, la memoria o la planificación en una RTX 3090.
- La ruta de visión no se ejercitó (`--vision` desactivado); no hay garantía de que funcione.
- No se probaron contextos superiores a 16 K, servicio por lotes ni perplejidad.
- El ajuste abliterated elimina rechazos de seguridad, lo que incrementa el riesgo de generar contenido dañino o inapropiado; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Dependencia de un engine propietario y de una revisión concreta; el drafter DFlash2 es externo y debe obtenerse por separado.
- El artefacto se distribuye "tal cual", sin garantía; el autor recomienda validarlo en la propia tarjeta antes de usarlo en producción.
- La licencia Apache-2.0 permite uso comercial, pero las implicaciones del ajuste abliterated deben evaluarse según el contexto de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Ninfer-V3-3090
- Modelo base (GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Checkpoint original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Engine NInfer-3090: https://github.com/ashalliants/ninfer-3090
