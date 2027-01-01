# florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt

## Resumen

Muse-Glimmer-1.5-30B-STQ-Basalt es una cuantización de precisión mixta (STQ, formato `PAIR1`) del modelo multimodal denso Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario florian862-art dentro del ecosistema Skalith. El objetivo es ejecutar el modelo completo de 30B parámetros —con visión integrada ViT-G/14 y decodificación especulativa DFlash-2— en una única GPU de 12 GB o 16 GB de VRAM, algo inviable con los pesos BF16 originales.

La cuantización se realiza directamente desde los pesos BF16 oficiales del modelo base (sin GGUF ni repacks de terceros) y se distribuye en cuatro niveles de bits por peso (3.50, 3.00, 2.50 y 2.00 bpw), con presupuestos de atención diferenciados. Según la model card, el nivel 3.50bpw-Attn4.00 reduce un 28,2 % la divergencia KL respecto a BF16 frente al checkpoint NVFP4 de Meta, con un 94,27 % de Top-1 en seis dominios.

Su relevancia actual radica en que demuestra que un modelo multimodal de 30B puede desplegarse en hardware de consumo con pérdida de fidelidad acotada y verificada, usando el motor Basalt (requiere versión v0.11.0 o superior, y compilación de `main` para los paquetes `-STQDrafter`). El repositorio acumula 496.871 descargas y 319 likes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas densas, vision ViT-G/14, decodificador especulativo DFlash-2) |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 512K en RAM de host con `--kv-resident auto` (contexto nativo del base no disponible) |
| Tipos de cuantizacion | STQ PAIR1 en 4 niveles: 3.50bpw-Attn4.00 (11,93 GiB texto), 3.00bpw-Attn3.50 (10,47 GiB), 2.50bpw-Attn3.00 (9,00 GiB), 2.00bpw-Attn2.50 (7,54 GiB) |
| Idiomas soportados | Ingles, aleman, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato nativo del motor Basalt); adaptadores LoRA/control-vector en PEFT/GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros con 52 capas y 260 proyecciones cuantizadas, al que se añaden dos componentes propios del pipeline multimodal: un codificador visual ViT-G/14 y un borrador de decodificación especulativa DFlash-2 (1,74 GiB en NVFP4, reducido a 0,87 GiB en la variante STQ). La cuantización STQ `PAIR1` aplica presupuestos de bits distintos al bloque de atención (Attn) y al resto de proyecciones, de modo que el nivel 3.50bpw usa atención a 4.00 bits y el nivel 2.00bpw usa atención a 2.50 bits.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo base. La innovación destacable del paquete cuantizado es el soporte nativo de kernels CUDA STQ `PAIR1`, prefill estático de prompt, kernels AVX2 de decodificación ancha y gestión de VRAM por niveles (`--kv-resident auto`, escalado automático de chunks de prompt de 4096 a 2048 y 1024), todo integrado en Basalt. Los paquetes `-STQDrafter` sustituyen el borrador NVFP4 por uno STQ de 0,87 GiB, ahorrando unos 1,1 GiB de VRAM total con salida bit-idéntica, y requieren compilar `main` (PR #5181). También se soportan adaptadores LoRA y vectores de control en tiempo de ejecución (`--adapter`, Basalt v0.12.0+).

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto con salida de texto (pipeline `image-text-to-text`).
- Razonamiento y generación de texto con decodificación especulativa DFlash-2 (`--spec 0` o `--spec 16`).
- Capacidades multilingües: inglés, alemán y otros idiomas (etiqueta `multilingual`).
- Soporte de contexto largo: hasta 512K tokens en RAM de host con residencia de KV en VRAM.
- Ajuste en tiempo de ejecución mediante adaptadores LoRA y vectores de control (v0.12.0+), activables o desactivables por petición.
- No hay información disponible sobre tool calling, function calling ni uso de agentes multi-paso en la documentación proporcionada.
- No hay información disponible sobre modo de razonamiento explícito (etiquetas think) en la documentación proporcionada.

## Casos de uso

- Inferencia multimodal en estaciones de trabajo con una sola GPU de 16 GB: el nivel 3.00bpw-Attn3.50 (10,47 GiB de texto) permite cargar el modelo completo con ViT-G/14 y DFlash-2 en una única tarjeta de 16 GB, cubriendo tareas de descripción y análisis de imagen sin infraestructura de servidor.
- Clasificación y anotación de imágenes a escala: el modelo puede procesar lotes de capturas con prompts en inglés o alemán en un equipo con RTX 4080/4090, usando el prefill estático para reducir latencia en prompts repetidos.
- Atención al cliente bilingüe (alemán/inglés) con soporte de contexto largo: el modo `--kv-resident auto` mantiene hasta 512K tokens de contexto en RAM de host, permitiendo conversaciones multi-turno con historial extenso en una tarjeta de 16 GB.
- Asistente sobre documentación técnica con imágenes: la combinación de visión y cuantización de bajo bit permite responder preguntas sobre diagramas, capturas de pantalla o esquemas en portátiles con GPU de 12 GB usando los niveles 2.50bpw o 2.00bpw.
- Personalización ligera por dominio sin reentrenar: los adaptadores LoRA en tiempo de ejecución (`--adapter`) permiten ajustar estilo o terminología sin repacks adicionales, útil en despliegues de un solo equipo que atienden varias líneas de producto.
- Experimentación e investigación en cuantización de precisión mixta: los paquetes STQ con verificación publicada (417 conversaciones de auditoría y métricas KLD) sirven como referencia reproducible para comparar esquemas de cuantización en modelos densos multimodales.
- Evaluación comparativa de cuantizaciones en hardware de consumo: permite medir la pérdida de calidad entre 3.50, 3.00, 2.50 y 2.00 bpw sobre un mismo modelo base, útil para decidir el nivel adecuado según el presupuesto de VRAM.

## Benchmarks y rendimiento

| Metrica | Resultado | Nota |
|---|---|---|
| KLD frente a BF16 (3.50bpw-Attn4.00) | -28,2 % | Frente al checkpoint NVFP4 de Meta; 6/6 dominios |
| Top-1 de coincidencia (3.50bpw-Attn4.00) | 94,27 % | Frente a BF16 |
| VRAM comparada con NVFP4 de Meta | 2,66 GiB menos | Nivel 3.50bpw-Attn4.00 |
| Velocidad de decodificacion (3.00bpw-Attn3.50, `--spec 0`) | +18 % | Frente a NVFP4 en 2x 16 GB Split |
| Velocidad de decodificacion (3.00bpw-Attn3.50, `--spec 16`) | +3 % a +43 % | Frente a NVFP4 en 2x 16 GB Split |
| VRAM ahorrada con -*-STQDrafter.basalt | ~1,1 GiB (~150K+ de margen `--kv int8`) | Salida bit-idéntica al borrador NVFP4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,93 GiB de pesos de texto (3.50bpw), 10,47 GiB (3.00bpw), 9,00 GiB (2.50bpw) y 7,54 GiB (2.00bpw), más ViT-G/14 y DFlash-2. Los paquetes `-STQDrafter` ahorran ~1,1 GiB adicionales.
- Clasificación por tarjeta: los niveles 2.50bpw y 2.00bpw están diseñados para GPU de 12 GB; el nivel 3.00bpw para una GPU de 16 GB («All-in»); el nivel 3.50bpw cabe en 16 GB con menos margen y también se ha probado en configuración 2x 16 GB Split.
- GPU recomendadas (por categoría de memoria): tarjetas de 12 GB como RTX 3060/4070; tarjetas de 16 GB como RTX 4080/4090 o A4000; no hay datos específicos para A100/H100 en la información disponible.
- Tecnologías de despliegue: motor Basalt v0.11.0 o v0.12.0 (los paquetes `-STQDrafter` requieren compilar `main` con el PR #5181); soporte de kernels CUDA STQ y AVX2, adaptadores LoRA/control-vector (v0.12.0+). No hay información disponible sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no hay valores absolutos (tokens/s) publicados; solo mejoras relativas del +18 % con `--spec 0` y del +3 % a +43 % con `--spec 16` frente a NVFP4 en 2x 16 GB Split.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-STQ-Basalt (3.50bpw) | 30B denso | Hasta 512K en RAM host | `.basalt` | Apache 2.0 | Este repositorio | -28,2 % KLD vs NVFP4; 94,27 % Top-1 |
| Muse-Glimmer-1.5-30B NVFP4 (Meta) | 30B denso | No disponible | NVFP4 | Apache 2.0 | Checkpoint oficial de meta-models | Referencia; +2,66 GiB de VRAM respecto al mejor nivel STQ |
| Muse-Glimmer-1.5-30B BF16 (Meta) | 30B denso | No disponible | BF16 | Apache 2.0 | Checkpoint oficial de meta-models | Referencia de fidelidad; requiere ~60 GB |
| Muse-Glimmer-1.5-30B-STQ-Basalt (2.00bpw) | 30B denso | Hasta 512K en RAM host | `.basalt` | Apache 2.0 | Este repositorio | Tier para 12 GB; pérdida de fidelidad no cuantificada en la información disponible |

No hay información disponible sobre otros modelos comparables dentro de la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no hay información disponible en la model card.
- Riesgo de alucinación: no cuantificado; incluso en el mejor nivel (3.50bpw) el Top-1 frente a BF16 es del 94,27 %, lo que implica un 5,73 % de divergencias que pueden acumularse en tareas sensibles.
- Idiomas: la model card declara inglés, alemán y multilingüe, pero no se especifica el rendimiento por idioma; el español no está listado explícitamente, por lo que su calidad es desconocida.
- Restricciones de licencia: Apache 2.0 en el paquete cuantizado, pero debe verificarse la relación con el modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial.
- Compatibilidad de motor: los paquetes `.basalt` solo funcionan con el motor Basalt (v0.11.0+). Los `-STQDrafter.basalt` requieren compilar `main` desde fuente (PR #5181) y no están en los binarios v0.12.0. Los forks de Basalt sin el PR, como Basalt-Ada, solo funcionan con los paquetes estándar.
- Dependencia de versión de runtime para adaptadores LoRA y control-vector: requieren Basalt v0.12.0+ o `main`.
- En el nivel 2.00bpw-Attn2.50 el presupuesto de atención baja a 2.50 bits, con el consiguiente riesgo de degradación mayor en tareas de contexto largo o razonamiento, no cuantificada en la documentación.
- Tamaño del repositorio: 109,1 GB en total; requiere espacio en disco mayor que el tamaño de un único paquete.
- No hay información sobre tool calling ni uso agéntico, por lo que no debería asumirse en producción sin verificación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/florian862-art
- Skalith (spec y benchmarks): https://florian862-art.github.io/skalith/
- Repositorio Skalith: https://github.com/florian862-art/skalith
- Motor Basalt (releases): https://github.com/jesdga95/basalt/releases
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR #3637 (kernels STQ para museglimmer): https://github.com/jesdga95/basalt/pull/3637
- PR #4461 (kernels STQ para museglimmer): https://github.com/jesdga95/basalt/pull/4461
- PR #5181 (STQ DFlash-2 drafter): https://github.com/jesdga95/basalt/pull/5181
- PR #1793 (MoE STQ PAIR1): https://github.com/jesdga95/basalt/pull/1793
- PR #1887 (MoE STQ PAIR1): https://github.com/jesdga95/basalt/pull/1887
- PR #2215 (multi-GPU `--gpu-mode peer`): https://github.com/jesdga95/basalt/pull/2215
- PR #2422 (kernels AVX2 y management de VRAM): https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Guía de adaptadores LoRA: https://github.com/jesdga95/basalt/blob/main/docs/configuration/adapters.md#using-a-lora-with-another-quantization
- Apoyo al autor (Ko-fi): https://ko-fi.com/florian862art
