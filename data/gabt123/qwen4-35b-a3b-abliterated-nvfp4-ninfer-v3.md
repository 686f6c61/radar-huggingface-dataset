# Gabt123/Qwen4-35B-A3B-abliterated-NVFP4-Ninfer-V3

## Resumen

Este repositorio contiene una conversión comunitaria del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con capacidades multimodales (texto e imagen) desarrollado originalmente por el equipo Qwen. La particularidad de esta versión es que parte del checkpoint base ha sido modificado mediante una técnica de "abliteration" (eliminación de rechazos) publicada por el usuario SC117 como un LoRA de rango 2, que posteriormente Gabt123 ha fusionado con los pesos oficiales en BF16 y ha convertido a un contenedor de precisión mixta NVFP4/FP8/BF16 para el runtime NInfer.

El modelo está pensado para ejecutarse en GPUs Blackwell de 32 GB (concretamente la RTX 5090, arquitectura `sm_120a`), lo que lo convierte en una opción interesante para desplegar un modelo MoE de 35B parámetros totales en hardware de consumo. La arquitectura declarada es `Qwen4MoeForCausalLM` e incluye componentes de texto, visión, MTP/NextN (predicción multi-token) y un drafter DFlash2 para decodificación especulativa.

Es relevante ahora porque demuestra un flujo de trabajo completo de cuantización extrema (NVFP4 para expertos enrutados) manteniendo capas críticas en FP8 y BF16, además de ofrecer una variante sin mecanismos de rechazo. No obstante, se trata de un artefacto de comunidad no verificado por el autor original del modelo base ni por SC117.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForCausalLM (transformer MoE multimodal con componentes SSM/GDN y QSA) |
| Parametros totales | 35B (declarados en el nombre; ~90% en expertos enrutados) |
| Parametros activos | 3B (A3B, según nomenclatura del modelo) |
| Longitud de contexto | 32768 tokens (configurado en el comando de ejemplo) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 (shared experts, GDN, QSA), BF16 (routers, gates, proyecciones pequeñas), FP32 (a_log, dt_bias, norms), NF4 (tabla PLE), q4/q5/q6 g64 y q8 g32 (vision tower, DFlash2) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario de NInfer, versión 3), dividido en dos ficheros (principal + part-0001) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas de texto, que combina mecanismos de atención estándar (QSA, con proyecciones q/k/v/o) con componentes de tipo SSM/GDN (proyecciones q/k/v/z/out y `ssm_out`). Los expertos enrutados (gate/up y down) constituyen aproximadamente el 90% de los parámetros declarados de texto, pero solo cerca de la mitad de los bytes del artefacto, ya que se almacenan en NVFP4. El modelo incluye además una torre de visión con patch embedding y merger, un bloque NextN/MTP para predicción multi-token y un drafter DFlash2 para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La modificación "abliterated" consiste en 78 proyecciones de rango 2 aplicadas en las capas 8 a 33 (20 `ssm_out`, 6 `attn_output`, 26 `ffn_down_shexp`, 26 `ffn_down_exps` con 6.656 slices de expertos), publicada como LoRA `P3-LoRA-r2-F16.gguf`. La fusión se realizó con escala alpha 2.0 / rank 2 = 1.0 y se verificó contra los quants `UD-Q4_K_XL` de SC117 con coseno de 0.99305 (`blk.11.attn_output`) y 0.99345 (`blk.9.ssm_out`), atribuyendo el residuo al redondeo Q8_0 del lado publicado.

## Capacidades

- Generación de texto multimodal: acepta entradas de imagen y texto (`image-text-to-text`) y produce texto.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B (no detalladas en la información disponible).
- Decodificación especulativa mediante el drafter DFlash2 incluido en el artefacto.
- Predicción multi-token (MTP/NextN) para acelerar la generación.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Variante "abliterated": se han eliminado los mecanismos de rechazo mediante la fusión del LoRA P3 de SC117.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en RTX 5090: el artefacto está empaquetado para 32 GB de VRAM con pesos de 20,5 GiB (incluyendo NextN) y tabla PLE de 10,9 GiB que puede residir en disco o RAM host, lo que permite servir un MoE de 35B en una GPU de consumo.
- Inferencia multimodal en producción: al soportar `image-text-to-text`, puede emplearse para tareas de descripción de imágenes, extracción de información de documentos escaneados o moderación visual, siempre que se acepte la licencia Apache-2.0 y las advertencias sobre el origen comunitario.
- Generación de texto sin restricciones de rechazo: la variante abliterated está pensada para escenarios de investigación donde se requiere estudiar el comportamiento del modelo sin las capas de rechazo, por ejemplo en análisis de sesgos o en generación creativa con temáticas sensibles.
- Aceleración mediante decodificación especulativa: el drafter DFlash2 integrado permite reducir la latencia en cargas de generación de texto largas, útil en asistentes conversacionales o pipelines de resumen.
- Investigación en cuantización extrema: el contenedor mixto NVFP4/FP8/BF16 sirve como referencia para estudiar el impacto de cuantizar expertos enrutados a 4 bits manteniendo routers y normas en precisión alta.
- Evaluación comparativa de ablaciones: al publicarse el LoRA P3 por separado y los quants `UD-Q4_K_XL`, permite reproducir y comparar el efecto de la abliteración sobre el modelo base en tareas controladas.
- Servicio de inferencia vía NInfer: el comando `ninfer-serve` con `--max-context 32768` permite levantar un endpoint HTTP compatible con clientes estándar en un contenedor con `io_uring` habilitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: clase de GPU de 32 GB. Los pesos ocupan 20,5 GiB incluyendo el bloque NextN; la tabla PLE (10,9 GiB) puede residir en disco o en RAM host.
- GPU recomendada: RTX 5090 (objetivo `rtx5090`, arquitectura `sm_120a`). No se indica compatibilidad con A100, H100 ni otras GPUs en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB). No se confirma compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: NInfer ([Neroued/ninfer](https://github.com/Neroued/ninfer)) en el commit `dc60e8e9` o posterior, compilado para `rtx5090` (`sm_120a`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles. El artefacto incluye MTP/NextN y DFlash2 para decodificación especulativa, pero no se publican cifras de rendimiento.
- En contenedores, el acceso a la tabla PLE en disco requiere `io_uring`: `--security-opt seccomp=unconfined`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Gabt123/Qwen4-35B-A3B-abliterated-NVFP4-Ninfer-V3 | 35B totales / 3B activos | 32768 (configurado) | Apache-2.0 | `.ninfer`, NInfer en Blackwell | Comunidad, 0 descargas |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (modelo base de esta conversión) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF (quants UD-Q4_K_XL) | Comunidad |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | Apache-2.0 | BF16 safetensors (presumiblemente) | Oficial |

No se dispone de datos de benchmarks para establecer una comparación de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Artefacto comunitario: no está producido, respaldado ni verificado por SC117 ni por Qwen. La procedencia de la abliteración es de SC117, pero la fusión y cuantización son de Gabt123.
- La abliteración elimina los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inexacto. No es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta variante.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado y sobre la cadena de custodia del modelo.
- Dependencia de un runtime específico (NInfer) y de hardware Blackwell (`sm_120a`); no hay soporte declarado para otras GPUs ni para otros motores de inferencia.
- El contenedor `.ninfer` es un formato propietario dividido en dos ficheros; la integración con herramientas estándar (transformers, vLLM) no está documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- La relación `quantized` del Hub resuelve al checkpoint raíz de Qwen en lugar de a SC117, lo que puede inducir a error sobre la procedencia real.

## Enlaces

- [Hugging Face: Gabt123/Qwen4-35B-A3B-abliterated-NVFP4-Ninfer-V3](https://huggingface.co/Gabt123/Qwen4-35B-A3B-abliterated-NVFP4-Ninfer-V3)
- [Modelo base de la cuantización: SC117/Qwen4-35B-A3B-abliterated-UD-GGUF](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Runtime NInfer: Neroued/ninfer](https://github.com/Neroued/ninfer)
- [Dataset de verificación del delta: Gabt123/qwen4-abliterated-delta-probe](https://huggingface.co/datasets/Gabt123/qwen4-abliterated-delta-probe)
