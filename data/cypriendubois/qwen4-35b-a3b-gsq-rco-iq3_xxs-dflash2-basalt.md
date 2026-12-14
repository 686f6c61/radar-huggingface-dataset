# CyprienDubois/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt es un empaquetado en formato Basalt (versión 2) del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) desarrollada por Qwen. Esta conversión concreta la ha producido el usuario CyprienDubois a partir de los artefactos GGUF cuantizados de ISTA-DASLab y del drafter DFlash2 de RadixArk, sin ningún entrenamiento ni ajuste fino adicional. El resultado es un pack de 58.768.305.671 bytes (aproximadamente 58,8 GB) pensado para el motor Basalt-RTX40, orientado a GPUs de la serie RTX 40 (sm_89).

El modelo subyacente es un MoE de 35.000 millones de parámetros totales con 3.000 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos grandes pero con coste de inferencia contenido. La cuantización IQ3_XXS reduce el peso de los expertos, mientras que la tabla PLE (per-layer token embedding, tipo n-gram) se conserva en BF16 byte a byte. Se le ha acoplado un drafter DFlash2 para decodificación especulativa, lo que puede acelerar la generación en el motor Basalt.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de reempaquetado y cuantización de un modelo Qwen4 para un motor específico de GPU de consumo; por otro, sirve como referencia de los artefactos, hashes y pasos de conversión necesarios para reproducir el proceso. Es importante subrayar que no es un lanzamiento oficial de Qwen, ISTA-DASLab ni RadixArk, sino una conversión local para evaluación del formato Basalt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla PLE (per-layer token embedding / n-gram) y drafter DFlash2 para decodificación especulativa |
| Parámetros totales | 35 000 millones (35B) |
| Parámetros activos | 3000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_XXS (expertos), BF16 (tabla PLE), Q8_0 (matrices QSA attn_k/attn_v/output y proyecciones del drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`, versión 2); origen GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token, lo que permite un equilibrio entre capacidad y coste computacional. La conversión documentada aquí no entrena ni ajusta el modelo: parte de los GGUF cuantizados de ISTA-DASLab (shard 1 con los expertos en IQ3_XXS y shard 2 con la tabla n-gram BF16) y del drafter DFlash2 de RadixArk. El proceso de conversión (Basalt-RTX40 v0.3.10) genera un pack de 13 secciones: 5 de tokenizer, `dense`, `dense.index`, `experts`, `experts.layout`, `gguf`, `hc8`, `dflash2` y `meta`.

Las innovaciones técnicas destacables son: (1) la preservación byte a byte de la tabla PLE en BF16 dentro de la sección `gguf`, que debe servirse con `--ple-io direct`; (2) el redondeo a Q8_0 de las 20 matrices QSA BF16 (`attn_k`, `attn_v`, `output`) del modelo base; (3) la eliminación de los bloques `blk.40.nextn.*` (MTP) mediante `drop_nextn`, sustituidos por el drafter DFlash2; y (4) el redondeo a Q8_0 de las proyecciones del drafter (fc, self-attention q/k/v/o y mlp gate/up/down), manteniendo el resto en BF16. La verificación reporta 1022 tensores comprobados con 0 diferencias respecto al GGUF de origen. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto: el pack es explícitamente text-only (`--no-vision`), sin secciones de visión ni MTP.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B (no verificadas en esta conversión).
- Generación de código: capacidad esperable del modelo base, no documentada en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas del repo está vacío.
- Capacidad especial: decodificación especulativa mediante el drafter DFlash2 acoplado (`--drafter dflash2`, por ejemplo `--spec 8`).
- Capacidad especial: tabla PLE (per-layer token embedding / n-gram) en BF16 servida con `--ple-io direct`.

## Casos de uso

- Evaluación del formato Basalt y del motor Basalt-RTX40: el pack está diseñado para probar la conversión, el acoplado del drafter y la verificación de secciones en GPUs sm_89, por lo que es adecuado como banco de pruebas de la cadena de herramientas.
- Inferencia local en GPUs RTX 40: al estar empaquetado para sm_89 y ocupar 58,8 GB, puede desplegarse en configuraciones de una o varias RTX 40 de gama alta para generación de texto sin depender de la nube.
- Aceleración de generación con decodificación especulativa: el drafter DFlash2 permite activar `--spec 8` para reducir la latencia en tareas de generación larga, útil en asistentes interactivos.
- Reproducción de pipelines de cuantización: los hashes por sección y el script `convert/convert.sh` permiten auditar y reproducir el proceso de conversión, útil para investigación en formatos de pesos.
- Servicio de texto con contexto largo (si el modelo base lo soporta): el MoE de 3B activos abarata el coste por token frente a modelos densos de 35B, adecuado para procesamiento de documentos extensos.
- Investigación sobre MoE y tablas n-gram: la preservación de la tabla PLE en BF16 permite estudiar el efecto de las representaciones n-gram en la calidad de generación sin re-cuantización.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 facilita el uso comercial, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 58.768.305.671 bytes (~58,8 GB); se necesita al menos esa cantidad de VRAM más overhead del motor y del contexto, por lo que en la práctica se requieren 64 GB o más.
- GPU recomendadas: el motor es Basalt-RTX40 (sm_89), por lo que el objetivo son GPUs de la serie RTX 40; para 58,8 GB se necesitan configuraciones multi-GPU (por ejemplo, varias RTX 4090) o GPUs profesionales con suficiente memoria.
- ¿Cabe en GPU de consumo? Una sola RTX 4090 (24 GB) no es suficiente; se requieren al menos tres RTX 4090 o una RTX 6000 Ada (48 GB) más memoria adicional, según la configuración del motor.
- Opciones de despliegue: motor Basalt-RTX40 v0.3.10 (formato `.basalt`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput estimados: no disponibles; el uso de `--spec 8` con el drafter DFlash2 está pensado para mejorar la velocidad de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt (este) | 35B / 3B | no disponible | Apache-2.0 | Basalt | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | safetensors | Hugging Face (oficial) |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B / 3B | no disponible | no disponible | GGUF (IQ3_XXS + BF16 PLE) | Hugging Face |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B / 3B (drafter) | no disponible | no disponible | safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial: es una conversión local de CyprienDubois para evaluar el formato Basalt; no cuenta con el respaldo de Qwen, ISTA-DASLab ni RadixArk.
- Solo texto: se convirtió con `--no-vision`, por lo que no incluye secciones de visión ni MTP; debe servirse con `--vision off`.
- Dependencia del motor: el pack está atado a Basalt-RTX40 v0.3.10 y a GPUs sm_89; no es portable a otros runtimes sin reconversión.
- Reproducibilidad parcial: el SHA-256 del archivo completo no se reproduce entre ejecuciones porque la sección `meta` embebe un sufijo aleatorio; solo los hashes por sección son invariantes.
- Riesgo de alucinación: heredado del modelo base; no se documentan evaluaciones de fiabilidad en esta conversión.
- Sesgos: no disponibles; no se aporta información sobre sesgos del modelo base ni de la cuantización.
- Idiomas: el campo de idiomas está vacío; no hay confirmación de cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 en el pack, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/CyprienDubois/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
