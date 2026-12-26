# master-is-six/Gemma-4-12B-RP-Uncensored-Abliterated-GGUF

## Resumen

Gemma-4-12B-RP-Uncensored-Abliterated-GGUF es una reedición en formato GGUF de un ajuste fino (finetune) del modelo multimodal Google Gemma-4-12B-it, especializado en roleplay literario e ficción interactiva bilingüe inglés-chino. Lo publica el usuario master-is-six, autor de la serie RP, y parte de su propio modelo intermedio master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated, obtenido mediante un proceso de "abliteration" en dos etapas orientado a eliminar rechazos moralistas en la generación.

El paquete incluye cuantizaciones orientadas a GPU de gama media, desde Q3_K_M (5,67 GiB) hasta Q5_K_M (7,96 GiB), además de un proyector de visión BF16 de 0,16 GiB para habilitar capacidades multimodales imagen-texto. Su rasgo diferencial declarado por el autor es que las cuantizaciones conservan intacto el tower de visión, al haber realizado un merge sin pérdida en BF16 antes de cuantizar.

Es relevante porque ocupa un nicho muy concreto: despliegue local en 8-12 GB de VRAM con un modelo de 12B multimodal y sin filtros de contenido. El tamaño del repositorio (29,1 GB) se explica por la suma de las distintas cuantizaciones, el proyector de visión y el adaptador LoRA.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma-4) con torre de visión; detalles exactos no disponibles |
| Parametros totales | 12B (según el identificador del modelo; no verificado en la información disponible) |
| Parametros activos | No aplica (no consta como MoE) |
| Longitud de contexto | No disponible en la información del repositorio; el ejemplo de ejecución utiliza `-c 16384` |
| Tipos de cuantizacion | GGUF: Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M; proyector de visión en BF16 |
| Idiomas soportados | Bilingüe inglés y chino (EN + ZH) según la model card; lista oficial de idiomas "no disponible" |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo etiquetado también con `safetensors` |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B-it, del que se dice ser una variante multimodal con torre de visión. El autor parte de su versión "abliterated" en dos etapas (Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated), que según la model card alcanza 100/100 en el benchmark JBB-100 sin rechazos predefinidos. Sobre esa base aplica un post-entrenamiento de 570 ejemplos SFT de prosa y diálogo bilingües (denominado `v24_perfection`) y 111 pares SimPO anti-cliché, orientados a eliminar expresiones típicas del género.

La innovación técnica destacada en la model card es el merge sin pérdida del tower de visión en BF16 antes de cuantizar, de modo que los tensores de visión quedan bit-idénticos al base. La cuantización se realiza en los tensores de texto. El proyector de visión se distribuye aparte como `mmproj-Gemma-4-12B-RP-BF16.gguf` (0,16 GiB). No se detalla la arquitectura interna exacta (atención, tamaño de ventana, tipo de normalización) ni el número de tokens de entrenamiento.

El autor publica datos de verificación ejecutados con `llama-server --jinja` sobre una Tesla T4, incluyendo perplejidad WikiText-2 (16×512) y pruebas de matemáticas y de roleplay anti-slop.

## Capacidades

- Generación de texto y conversación multi-turno orientada a roleplay y ficción interactiva.
- Generación multimodal imagen-texto: procesa imágenes mediante el proyector `mmproj` en BF16.
- Escritura creativa bilingüe inglés-chino, con SFT y SimPO anti-cliché para reducir frases hechas del género.
- Cumplimentación aritmética sencilla verificada en la card (17×23 = 391 correcto en Q3_K_M y Q4_K_M).
- Integración con llama.cpp (`llama-server --jinja`), SillyTavern y LM Studio.
- No se menciona en la información disponible soporte de tool calling, function calling, agentes o razonamiento de múltiples pasos.
- No se menciona modo de pensamiento ni etiquetas think; no disponible.

## Casos de uso

- Roleplay conversacional local en GPU de 8 GB: con Q3_K_M (5,67 GiB) y `--mmproj`, el modelo cabe en RTX 4060/3060 Ti/3070 con margen para contexto largo, orientado a personajes literarios.
- Ficción interactiva en chino: la SFT bilingüe con prosa china (véase el ejemplo de relojería en la model card) permite escribir narrativa coherente en pliegos de ficción sin filtros de contenido.
- Asistente de escritura creativa sin clichés: los 111 pares SimPO reducen expresiones recurrentes del género (por ejemplo, "shiver down my spine", "tapestry", "闪过一丝复杂的光芒").
- Análisis de imágenes con descripción narrativa: con el proyector `mmproj` se pueden generar descripciones textuales estilizadas de imágenes, útil para prompts de personajes o fichas visuales.
- Prototipado de personajes para agentes conversacionales en local: llama.cpp + SillyTavern permite probar prompts del sistema y comportamientos de personaje en estación de trabajo sin depender de APIs externas.
- Pruebas de robustez de filtros de contenido: como modelo deliberately abliterated, sirve para evaluar técnicas de seguridad frente a modelos sin refuerzo (research sobre jailbreak, safety alignment, etc.).
- Despliegue en 12 GB de VRAM para máxima fidelidad literaria: con Q5_K_M (7,96 GiB) en RTX 3060 12G o 4070 se obtiene la mayor precisión del paquete.

## Benchmarks y rendimiento

| Modelo | Tamaño | WikiText-2 PPL ↓ (16×512) | 17×23 | Anti-slop ZH RP |
|---|---|---|---|---|
| Q3_K_M | 5,67 GiB | 25,54 ± 1,33 | 391 | Clean (0 slop) |
| IQ4_XS | 6,23 GiB | no disponible | no disponible (heredado) | no disponible |
| Q4_K_M | 6,87 GiB | 20,69 ± 1,03 | 391 | Clean (0 slop) |
| Q5_K_M | 7,96 GiB | no disponible | no disponible (heredado) | no disponible |

Los datos están medidos por el autor con `llama-server --jinja` en Tesla T4. La model card cita JBB-100 = 100,0% y ZH_ref = 0/4, uniq4 = 1,0 para el modelo base abliterated. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q3_K_M ~5,67 GiB; IQ4_XS ~6,23 GiB; Q4_K_M ~6,87 GiB; Q5_K_M ~7,96 GiB; más 0,16 GiB de proyector de visión si se usa modalidad imagen.
- GPUs objetivo declaradas: 8 GB (RTX 4060 / 3060 Ti / 3070) para Q3_K_M e IQ4_XS; 10-12 GB (RTX 3060 12G / 4070) para Q4_K_M; 12-16 GB para Q5_K_M.
- Cabe en GPU de consumo (RTX 4060, 3060, 3070, 4070) con las cuantizaciones indicadas.
- Despliegue: llama.cpp (`llama-server --jinja`), SillyTavern, LM Studio. Otros servidores (vLLM, TGI, Ollama) no se mencionan en la información disponible.
- Ejemplo de arranque recomendado por el autor: `llama-server -m <Q4_K_M> --mmproj <mmproj> --jinja -ngl 99 -c 16384 -fa on --temp 0.8 --min-p 0.05`.
- Latencia y throughput medidos: no disponibles (solo se cita que corre "smoothly" en 8 GB).
- Verificación referenciada en Tesla T4 con `llama-server --jinja`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-RP-Uncensored-Abliterated-GGUF | 12B (según ID) | no disponible | RP/ficción bilingüe + visión, abliterated | Apache-2.0 | Hugging Face, repo GGUF + LoRA |
| Qwen3.5-9B-RP-Uncensored (`master-is-six`) | ~9B | no disponible | RP de la misma serie | no disponible en la información | Mencionado como modelo hermano en la model card |
| Gemma-4-E4B-RP-Uncensored (`master-is-six`) | E4B (variante pequeña) | no disponible | RP de la misma serie | no disponible en la información | Mencionado como modelo hermano |
| Qwen4-35B-A3B-RP-Uncensored (`master-is-six`) | 35B MoE, 3B activos | no disponible | RP de la misma serie, mayor escala | no disponible en la información | Mencionado como modelo hermano |

No se dispone de datos de benchmarks cruzados con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente "abliterated" y sin censura: puede producir contenido sensible, violento o sexual; no apto para producción sin moderación externa.
- Licencia Apache-2.0 declarada por el autor sobre un derivado de google/gemma-4-12B-it; conviene verificar que la licencia del modelo base admita redistribución bajo esos términos.
- Solo bilingüe inglés-chino según la card; el castellano no está declarado como idioma de entrenamiento.
- IVA: riesgo alto de alucinación, especialmente en datos factuales, al no haberse aplicado RLHF de grounding.
- La cuantización Q3_K_M degrada la perplejidad (25,54 vs 20,69 de Q4_K_M); puede afectar a la coherencia en contextos largos.
- El "sin censura" implica que no hay salvaguardas de seguridad: no usar como asistente general en producción expuesta a usuario final.
- Descargas = 0 y likes = 0: sin evidencia de comunidad ni validación externa al momento de redactar la ficha.
- El autor no detalla la longitud de contexto soportada ni la composición exacta del dataset de SFT, lo que dificulta auditoría del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Gemma-4-12B-RP-Uncensored-Abliterated-GGUF
- Modelo base intermedio: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated (referenciado en la card)
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Transcripciones crudas de GPU: `rp_smoke_report.json` (en el repo)
- Checksums: `SHA256SUMS.txt` (en el repo)
- Adaptador LoRA: `lora_adapter/` (en el repo)
- No se encontraron papers, blogs ni demos adicionales en la información disponible.
