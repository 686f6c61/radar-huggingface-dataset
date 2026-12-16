# Avifenesh/Qwen4-35B-A3B-drinkme-W8-QLoRA

## Resumen

Qwen4-35B-A3B-drinkme-W8-QLoRA es una conversión cuantizada en formato W8 del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario Avifenesh dentro del ecosistema de entrenamiento Myron/drinkme. No es un modelo generativo listo para usar: es un backbone de texto congelado, empaquetado para entrenar clasificadores mediante QLoRA (adaptadores PEFT de rango 16 y una cabeza de 18 clases). El repositorio contiene únicamente los pesos del backbone cuantizado, sin cabeza de lenguaje, sin torre de visión y sin pesos MTP.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes, orientado a un flujo de trabajo muy específico (entrenamiento de clasificación de texto con la librería drinkme y el recetario Myron). La cuantización W8 almacena códigos de 8 bits con escala y offset FP16 por cada 64 pesos en los 10.240 expertos enrutados, mientras que el resto de proyecciones permanecen en BF16. El repo ocupa 79,8 GB y los pesos en dispositivo ocupan 35,24 GiB.

El modelo base es Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos (según la nomenclatura A3B). La ficha se redacta con la información disponible en la model card y los metadatos de Hugging Face; muchos datos del modelo base no están publicados en esta página y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con proyecciones DeltaNet y atención; 40 capas almacenadas; 10.240 expertos enrutados |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible (el entrenamiento de ejemplo usa 512, 1.024 y 2.048 tokens) |
| Tipos de cuantizacion | W8 (códigos de 8 bits con escala y offset FP16 por cada 64 pesos en expertos enrutados); resto de proyecciones en BF16; también existe variante W4 en el mismo ecosistema |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato drinkme-affine-text-v1, requiere el loader dedicado de drinkme) |

## Arquitectura y entrenamiento

El backbone es un transformer MoE de Qwen4-35B-A3B modificado a un checkpoint text-only `drinkme-affine-text-v1`. La cuantización W8 afecta a los 10.240 expertos enrutados: cada 64 pesos se almacenan códigos de 8 bits con una escala y un offset en FP16. Las demás proyecciones (atención, DeltaNet) permanecen en BF16. El modelo original tenía una tabla n-gram de 38,15 GiB en BF16 que se mantiene mapeada en host y solo mueve a CUDA las filas seleccionadas.

El entrenamiento previsto es QLoRA: adaptadores PEFT de rango 16 sobre las proyecciones de atención y DeltaNet, más una cabeza clasificadora nueva de 18 clases. Los expertos congelados dejan pasar gradientes a través de las puntuaciones de enrutamiento hasta los adaptadores. La model card reporta que los 102 tensores entrenables tuvieron gradientes finitos y no nulos en el paso dos, y que guardar, poner a cero y recargar el adaptador y la cabeza reprodujo logits idénticos. No se documenta el dataset de preentrenamiento del modelo base ni si hubo RLHF/DPO; esa información no está disponible en esta página.

## Capacidades

- Backbone de texto congelado para extracción de características y clasificación de texto (no genera texto por sí solo).
- Entrenamiento de clasificadores mediante QLoRA con adaptadores de rango 16 y cabeza de 18 clases configurable.
- Soporte de entrenamiento con texto crudo y etiquetas enteras en formato JSONL (`{"text": "...", "label": N}`).
- No incluye cabeza de lenguaje, torre de visión ni pesos MTP; no es un modelo de chat ni de generación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en esta página.
- La fidelidad de la cuantización W8 frente al BF16 original se midió en 36 extractos de Gutenberg (18.432 posiciones): KL(BF16‖W8) de 0,02566 nats, 92,12 % de acuerdo top-1 y solapamiento top-5/10/128 de 91,54 % / 91,63 % / 91,77 %; coseno medio-pooled de 0,999704.

## Casos de uso

- Clasificación de reseñas o feedback de clientes: el flujo documentado entrena una cabeza de 18 clases sobre texto crudo con etiquetas enteras; es adecuado porque el backbone congelado y los adaptadores LoRA permiten ajustar sin reentrenar los 35B de parámetros.
- Moderación de contenido en pipelines internos: se puede entrenar un clasificador de categorías sobre el backbone W8 usando el recetario Myron, con la ventaja de que los expertos cuantizados reducen la huella en dispositivo a 35,24 GiB.
- Etiquetado automático de documentos largos: el entrenamiento de ejemplo soporta secuencias de 512, 1.024 y 2.048 tokens, útil para clasificar fragmentos de artículos o informes.
- Investigación en cuantización de MoE: el checkpoint sirve para reproducir las mediciones de fidelidad W8 frente a BF16 (KL, acuerdo top-k) reportadas en la model card.
- Experimentos de QLoRA sobre arquitecturas MoE con DeltaNet: el repo documenta el paso de gradientes a través de expertos congelados y puntuaciones de enrutamiento hasta adaptadores en atención y DeltaNet.
- Prototipado de clasificadores de bajo rango en entornos con A100 40 GB: el recetario está calibrado para ese hardware con perfil `a100`, `q4`, `packed` y 512 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de fidelidad de la cuantización y de entrenamiento:

| Metrica | Valor |
|---|---|
| KL(BF16‖W8) en 36 extractos Gutenberg (18.432 posiciones) | 0,02566 nats |
| Acuerdo top-1 W8 vs BF16 | 92,12 % |
| Solapamiento top-5 / top-10 / top-128 | 91,54 % / 91,63 % / 91,77 % |
| Coseno medio-pooled | 0,999704 |
| Sonda nearest-centroid sobre features congeladas | 36/36 predicciones coincidentes con BF16, 21 correctas |
| KL de la variante W4 (referencia) | 0,08291 nats |
| Pico de memoria asignada (batch 1 × 512 tokens) | 36,22 GiB |
| Pico de memoria asignada (batch 1 × 1.024 tokens) | 36,94 GiB |
| Pico de memoria asignada (batch 1 × 2.048 tokens) | 38,58 GiB |
| Throughput de entrenamiento (1 × 512 / 1.024 / 2.048) | 73 / 97 / 172 tokens/s |

Las mediciones de fidelidad se hicieron en una RTX 5090 Laptop; las de entrenamiento en una A100-SXM4-40GB con cómputo BF16, adaptadores y cabeza en FP32 y activation checkpointing.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo generativo; para entrenamiento, los pesos en dispositivo ocupan 35,24 GiB y el pico asignado va de 36,22 GiB (512 tokens) a 38,58 GiB (2.048 tokens).
- GPU recomendadas: A100 40 GB (configuración de referencia del recetario); a 2.048 tokens hay poco margen de memoria.
- Consumer GPU: no se ha probado una L4 física; la model card indica que incluso el layout W4 de menor memoria en GB10 usó 22,71 GiB a 2.048 tokens, por lo que no cabe en GPUs de consumo habituales.
- Opciones de despliegue: requiere el loader dedicado de drinkme y el entorno CUDA de Myron; no es compatible con `AutoModel`, bitsandbytes ni lectores EXL3.
- Latencia y throughput: 73 tokens/s a 512 tokens, 97 tokens/s a 1.024 y 172 tokens/s a 2.048 en A100-SXM4-40GB (tres pasos de optimizador tras dos warmups por forma).
- Almacenamiento: descarga de 74,35 GiB; se recomienda mantener los ficheros en SSD local porque el rendimiento depende de la caché de páginas del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-drinkme-W8-QLoRA | 35B totales, ~3B activos (MoE) | No disponible | Solo métricas de fidelidad W8; sin benchmarks de tarea | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos (MoE) | No disponible | No disponible en esta ficha | Apache 2.0 (según el repo derivado) | Hugging Face |
| Avifenesh/Qwen3.8-27B-drinkme-W8-QLoRA | 27B (según nombre) | No disponible | Más rápido que este modelo en el mismo test de entrenamiento según la model card | Apache 2.0 (según el repo derivado) | Hugging Face |
| Variante W4 del mismo backbone (drinkme) | 35B totales (MoE) | No disponible | KL de 0,08291 nats frente a BF16 (peor que W8) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: no incluye cabeza de lenguaje, torre de visión ni pesos MTP; no debe usarse para chat, generación de texto ni visión.
- No contiene un clasificador entrenado: la cabeza de 18 clases y los adaptadores LoRA deben entrenarse con datos propios; el repo solo aporta el backbone congelado.
- Requiere el loader dedicado de drinkme y el entorno Myron; no funciona con `AutoModel`, bitsandbytes ni lectores EXL3.
- El rendimiento de entrenamiento depende de la caché de páginas del host (tabla n-gram de 38,15 GiB en BF16 mapeada en host) y del almacenamiento local.
- A 2.048 tokens el margen de memoria en A100 40 GB es escaso; no se ha validado en GPUs de consumo.
- No hay datos publicados de sesgos, alucinación ni cobertura de idiomas para este checkpoint.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto es un backbone de investigación sin garantías de calidad downstream; la fidelidad W8 medida (92,12 % top-1) no equivale a precisión en tareas.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-drinkme-W8-QLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Recetario Myron (experimentos qwen_style): https://github.com/avifenesh/myron/tree/main/experiments/qwen_style
- Notebook de Colab: https://colab.research.google.com/github/avifenesh/myron/blob/main/experiments/qwen_style/colab.ipynb
- Documentación del formato drinkme: https://github.com/avifenesh/drinkme/blob/main/docs/qwen-affine.md
- Manifiesto de pesos: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-drinkme-W8-QLoRA/blob/main/drinkme.json
- Medición de entrenamiento en A100: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-a100-local-encode.jsonl
- Pasada de huella en A100: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-a100-fingerprint.jsonl
- Medición de layout W4 en GB10: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-l4-layout-gb10.jsonl
- Medición de fidelidad W8: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-a100.json
- Medición de fidelidad W4: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-l4.json
- Control min/max W8: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-a100-minmax.json
- Modelo relacionado Qwen3.8 W8: https://huggingface.co/Avifenesh/Qwen3.8-27B-drinkme-W8-QLoRA
