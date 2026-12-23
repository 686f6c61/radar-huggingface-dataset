# etemiz/Muse-Glimmer-1.5-30B-uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-uncensored-GGUF es una colección de cuantizaciones GGUF del modelo `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, un merge LoRA sin censura (abliterated) del modelo base `meta-models/Muse-Glimmer-1.5-30B`. Lo publica el usuario `etemiz` en Hugging Face y está pensado para su uso con `llama.cpp` y derivados, incluyendo los ficheros de proyección multimodal (mmproj) necesarios para entrada de imagen y vídeo.

El modelo es de tipo vision-language (pipeline `image-text-to-text`) con 27.854.794.240 parámetros en los pesos completos, lo que lo sitúa en la categoría de 30B. Se distribuye bajo licencia Apache-2.0 y con 13 variantes de cuantización de la serie Unsloth Dynamic (UD-*) que van desde 10,74 GB (UD-IQ2_XXS) hasta 26,25 GB (UD-Q6_K_XL), más tres ficheros mmproj para el codificador de percepción.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~30B en hardware de consumo mediante cuantizaciones agresivas, manteniendo los tensores de normalización en F32 y usando una matriz de importancia (imatrix) derivada de la release oficial de Unsloth. No obstante, la información pública disponible es escasa: no hay datos de entrenamiento, benchmarks ni idiomas declarados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (attention-only, según la model card del autor); detalles internos no disponibles |
| Parámetros totales | 27.854.794.240 (~27,85B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_M, UD-IQ3_XXS, UD-IQ3_M, UD-IQ4_XS, UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_L, UD-Q5_K_XL, UD-Q6_K_XL; mmproj en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (731 tensores en texto, 809 en mmproj) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un "uncensored attention-only LoRA merge" de `meta-models/Muse-Glimmer-1.5-30B`. Es decir, el modelo original fue modificado mediante un merge de LoRA orientado a eliminar mecanismos de rechazo (abliterated/uncensored), y la arquitectura resultante se califica como "attention-only", aunque no se detallan capas, cabezas de atención, dimensiones ocultas ni tipo de atención (estándar, GQA, lineal, etc.).

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco se documenta el proceso de abliteration ni el dataset usado para el LoRA. Lo único verificable es el proceso de cuantización: el GGUF BF16 se convirtió desde la release en safetensors con `convert_hf_to_gguf.py` de `llama.cpp`; los mapas de tipos por tensor de las 13 variantes UD-* se extrajeron de las cabeceras de `unsloth/Muse-Glimmer-1.5-30B-GGUF` (coincidencia 731/731 de nombres de tensor); y la cuantización usó `imatrix_unsloth.gguf_file` con 417 entradas que coinciden con las formas de los pesos. Los tensores de norma y QK-norm se conservan en F32.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Comprensión de imagen y vídeo mediante los ficheros mmproj (pipeline `image-text-to-text`); el codificador de percepción se ofrece en BF16, Q8_0 y Q4_K_M.
- Modo sin censura (abliterated): el modelo está modificado para reducir rechazos, lo que amplía el rango de respuestas generadas.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Inferencia local multimodal en GPU de consumo: con las variantes UD-IQ2_XXS (10,74 GB) o UD-Q4_K_XL (15,69 GB) más el mmproj Q4_K_M (1,66 GB), el modelo puede ejecutarse en tarjetas de 16-24 GB de VRAM usando `llama.cpp`, lo que permite análisis de imágenes sin depender de APIs externas.
- Descripción y etiquetado automático de imágenes en pipelines de datos: el modelo puede generar descripciones textuales de imágenes para construir datasets de entrenamiento o metadatos en un catálogo, aprovechando la entrada image-text-to-text.
- Asistente conversacional sin filtros para investigación: en entornos de estudio de seguridad, sesgos o comportamiento de modelos abliterated, permite analizar cómo cambia la distribución de respuestas respecto al modelo original.
- Análisis de vídeo de corta duración: con el mmproj cargado, el modelo acepta entrada de vídeo según la model card, útil para resúmenes o extracción de eventos en clips.
- Prototipado de aplicaciones de visión por computador con LLM: integración en scripts de `llama.cpp` o servidores compatibles con la API de OpenAI para consultas sobre imágenes en local.
- Evaluación comparativa de cuantizaciones: las 13 variantes UD-* permiten medir el impacto de la cuantización (de IQ2 a Q6) en calidad y velocidad sobre el mismo modelo, útil para calibrar despliegues en producción.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse localmente con pesos Apache-2.0, los datos no salen del equipo, adecuado para documentos sensibles siempre que se revise el comportamiento del modelo sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (texto, sin mmproj): aproximadamente el tamaño del fichero GGUF más overhead de contexto y KV cache. Orientativamente: ~11-12 GB para UD-IQ2_XXS/IQ2_XS/IQ2_M, ~13-14 GB para UD-IQ3_*, ~15-16 GB para UD-IQ4_XS y UD-Q4_K_XL, ~19-22 GB para UD-Q5_*, y ~26 GB para UD-Q6_K_XL.
- VRAM adicional para multimodal: +1,66 GB con mmproj-Q4_K_M, +2,05 GB con Q8_0 o +3,85 GB con BF16.
- GPU recomendadas: para las cuantizaciones Q4/Q5, tarjetas de 24 GB (RTX 3090, RTX 4090) o superiores; para Q6_K_XL, 32 GB o más (A100 40GB, H100, RTX 5090). Para IQ2/IQ3, tarjetas de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti, RTX 4080).
- Cabida en GPU de consumo: sí, en RTX 3060 12GB con IQ2_XXS/IQ2_XS (ajustando contexto), en RTX 4070/4080 con IQ3/IQ4, y en RTX 4090 con Q5/Q6.
- Opciones de despliegue: `llama.cpp`, `llama-server`, Ollama (importando el GGUF), LM Studio, y servidores compatibles con la API de OpenAI que soporten GGUF. vLLM y TGI no soportan GGUF de forma nativa en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-GGUF (este) | ~27,85B | No disponible | Texto + imagen/vídeo | Apache-2.0 | GGUF (13 quants + 3 mmproj) |
| `spellbreak/Muse-Glimmer-1.5-30B-uncensored` | ~27,85B | No disponible | Texto + imagen/vídeo | Apache-2.0 | Safetensors (modelo base del GGUF) |
| `unsloth/Muse-Glimmer-1.5-30B-GGUF` | ~27,85B | No disponible | Texto + imagen/vídeo | Apache-2.0 (según modelo base) | GGUF (referencia de mapas de tipos e imatrix) |
| `meta-models/Muse-Glimmer-1.5-30B` | ~27,85B | No disponible | Texto + imagen/vídeo | No disponible | Modelo original sin abliteration |

Los tres primeros comparten arquitectura y tamaño; las diferencias están en el proceso de abliteration (ausente en el modelo original) y en el formato de distribución. No se dispone de datos de rendimiento para comparar calidad entre ellos.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: se ha eliminado o reducido el mecanismo de rechazo, por lo que puede generar contenido sensible, sesgado o inapropiado sin filtros; no es adecuado para aplicaciones de cara al público sin una capa de moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; el proceso de abliteration puede degradar la coherencia y la precisión respecto al modelo original.
- Contexto e idiomas no documentados: se desconoce la longitud máxima de contexto y los idiomas soportados, lo que impide garantizar su comportamiento en castellano o en conversaciones largas.
- Cuantizaciones agresivas: las variantes IQ2 e IQ3 (10,7-13,4 GB) introducen pérdida de calidad notable frente a Q5/Q6; para tareas sensibles se recomienda Q4_K_XL o superior.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el proceso de abliteration pueden arrastrar obligaciones o restricciones no documentadas en esta ficha; conviene revisar la licencia del modelo original `meta-models/Muse-Glimmer-1.5-30B`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación ni informes de calidad.
- El fichero GGUF BF16 de texto no se incluye; solo están las 13 cuantizaciones UD-* y los 3 mmproj.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en producción sin verificación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/etemiz/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Modelo base (uncensored, safetensors): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
