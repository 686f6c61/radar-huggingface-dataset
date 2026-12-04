# askthesultans/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje de 26.070 millones de parámetros desarrollado por Thinking Machines Lab, publicado bajo licencia Apache-2.0. Este repositorio concreto, `askthesultans/Inkling-2-Mini-GGUF`, no contiene el modelo original sino dos cuantizaciones GGUF (Q8_0 y Q4_K_M) generadas con llama.cpp a partir de los pesos oficiales en NVFP4/MXFP8, pensadas para su uso con llama.cpp y verificadas en GPUs AMD con ROCm.

El interés de esta ficha radica en que el autor documenta de forma medible la pérdida de calidad de cada cuantización frente a una referencia BF16 (perplejidad sobre wikitext-2 y divergencia KL), algo poco habitual en repositorios de cuantizaciones. Además, aporta notas prácticas para repartir el modelo entre varias GPUs AMD, un escenario problemático por la arquitectura "looped" del modelo, que expone 48 slots de capa a llama.cpp aunque solo 24 contengan pesos reales.

La cuantización solo conserva el modelo de lenguaje: el encoder de visión y las cabezas de predicción multi-token del modelo original no se incluyen, por lo que estas GGUFs son estrictamente de texto. La arquitectura subyacente es un transformer con bucles de capas repetidas (etiqueta `inkling2_loop`), y requiere una versión reciente de llama.cpp (soporte incorporado el 20 de noviembre de 2026) para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle (identificador `inkling2_loop`; 24 capas almacenadas, 12 de ellas repetidas en 2 pasadas adicionales) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la verificación usa contexto 2048, pero no se especifica el máximo) |
| Tipos de cuantizacion | Q8_0 (27,8 GB) y Q4_K_M (17,5 GB); pesos originales en NVFP4/MXFP8; conversión intermedia a BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors (NVFP4/MXFP8) |

## Arquitectura y entrenamiento

El modelo base es un transformer con una innovación estructural denominada "looped": de las 24 capas almacenadas, 12 se ejecutan en dos pasadas adicionales, de modo que llama.cpp ve 48 slots de capa (24 con pesos más 2 pasadas extra de las 12 en bucle). El GGUF declara los parámetros de control del bucle (`loop.start`, `loop.end`, `loop.count`, `loop.gate_rank`, `loop.varying`), lo que confirma que la conversión preserva la lógica de repetición. El modelo original incluye además un encoder de visión y cabezas de predicción multi-token, ninguno de los cuales se conserva en estas cuantizaciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card del repositorio de cuantización no los detalla y no se ha proporcionado la del modelo base. La conversión se realizó con `convert_hf_to_gguf.py` (commit `46eb1742d`, 21 de noviembre de 2026), que descomprime los pesos de 4 bits a BF16 (704 tensores, 48,6 GiB), y después se aplicó `llama-quantize` sin imatrix ni otras modificaciones. El template de chat proviene de los archivos originales de Thinking Machines y no se ha editado.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conversación multi-turno, según el template de chat original del modelo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución en llama.cpp sobre backends ROCm, CUDA, Vulkan, Metal y CPU (solo ROCm/RDNA4 verificado por el autor).
- Capacidades de visión: no disponibles en esta cuantización (el encoder de visión se descarta en la conversión).
- Predicción multi-token: no disponible en esta cuantización (las cabezas correspondientes no se incluyen).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU AMD: el repositorio está verificado en tres Radeon AI PRO R9700 (gfx1201, ROCm 7.2.1), por lo que es una opción directa para equipos con hardware AMD que quieran ejecutar un modelo de 26B en local con llama.cpp.
- Inferencia en una sola GPU de 24 GB: la cuantización Q4_K_M (17,5 GB) cabe en tarjetas de 24 GB y permite ejecutar el modelo completo en una sola unidad, útil para prototipado y pruebas de concepto.
- Inferencia casi sin pérdida en GPU de 32 GB: Q8_0 (27,8 GB) presenta solo un +0,03 % de perplejidad frente a BF16, adecuado para evaluaciones de calidad donde la fidelidad al modelo original es prioritaria.
- Reparto multi-GPU en clústeres pequeños: las notas de `-ts` permiten distribuir las capas almacenadas entre varias tarjetas (por ejemplo, `-ts 8,8,33` en tres GPUs), útil para servir el modelo en servidores con varias GPUs de gama media en lugar de una sola de gama alta.
- Generación de texto conversacional autoalojada: con el template de chat original y compatibilidad con endpoints, puede integrarse en servicios internos de chat o asistentes sin depender de APIs externas.
- Investigación sobre cuantización: los datos de perplejidad y divergencia KL publicados (con hashes de los archivos) permiten reproducir y comparar el impacto de Q8_0 y Q4_K_M, útil para estudiar el efecto de la cuantización en modelos con arquitecturas no estándar como la "looped".
- Validación de integridad de modelos descargados: el repositorio documenta el uso de GGUF Radar y los sha256 de cada archivo, un flujo replicable para equipos que necesitan verificar artefactos antes de desplegarlos.

## Benchmarks y rendimiento

Perplejidad sobre wikitext-2 (conjunto de test completo, contexto 2048, tres Radeon AI PRO R9700 con ROCm 7.2.1):

| Modelo | PPL | Diferencia vs BF16 |
|---|---|---|
| BF16 (referencia) | 5,9341 ± 0,0353 | — |
| Q8_0 | 5,9356 ± 0,0353 | +0,03 % |
| Q4_K_M | 5,9764 ± 0,0355 | +0,71 % |

Divergencia KL frente a referencia BF16 en CPU (20 chunks, `llama-perplexity --kl-divergence`):

| ROCm vs CPU BF16 | KLD media | Mismo token top | Ratio de PPL |
|---|---|---|---|
| BF16 (solo backend) | 0,0026 ± 0,0001 | 97,92 ± 0,10 % | 1,0010 ± 0,0006 |
| Q8_0 | 0,0033 ± 0,0001 | 97,73 ± 0,10 % | 1,0011 ± 0,0007 |
| Q4_K_M | 0,0144 ± 0,0002 | 95,04 ± 0,15 % | 1,0073 ± 0,0014 |

Referencia CPU: 20 chunks, PPL 5,9658. El autor señala que la diferencia de 0,0026 en la fila BF16 corresponde al redondeo normal entre backends (un modelo denso de 65B medido de la misma forma dio 0,0022), lo que indica que el código del bucle se ejecuta correctamente en ROCm. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 27,8 GB (25,9 GiB) y Q4_K_M 17,5 GB (16,3 GiB); el BF16 intermedio ocupa 48,6 GiB.
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4, gfx1201) verificada con ROCm 7.2.1; el autor indica que debería funcionar en cualquier backend de llama.cpp (ROCm, CUDA, Vulkan, Metal, CPU), pero no se probó en CDNA ni en otras GPUs.
- Cabe en GPU de consumo: Q4_K_M en tarjetas de 24 GB; Q8_0 en tarjetas de 32 GB.
- Despliegue: llama.cpp con soporte para `inkling2_loop` (incorporado el 20 de noviembre de 2026, PR #32694, con correcciones en #32429 y #32657). Versiones anteriores y herramientas que las empaqueten no cargarán el modelo.
- Configuración en una GPU: `-ngl 99 -sm none`.
- Configuración multi-GPU: con `-sm layer` el reparto por defecto falla porque los pesos solo viven en los primeros 24 slots; en tres tarjetas a BF16 llegó a colocar 17 de 24 capas (33 GiB) en la GPU 0. La regla es dar a cada tarjeta una cuota acumulada sobre 49 slots (48 más la salida): `-ts 8,8,33` en tres tarjetas (medido) y `-ts 12,37` en dos (calculado, no ejecutado).
- Throughput observado: en una ejecución, Q8_0 tardó 15 min 35 s con el reparto por defecto y 10 min 35 s con `-ts 6,36,6`; el reparto puede provocar tráfico PCIe adicional si las pasadas repetidas mantienen memoria en una tarjeta distinta a la de sus pesos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas ni de especificaciones del modelo base (contexto máximo, idiomas, datos de entrenamiento) que permitan una comparación rigurosa con alternativas de la misma categoría. La única comparación documentada es interna al repositorio: frente a la referencia BF16, Q8_0 añade un +0,03 % de perplejidad y Q4_K_M un +0,71 %, con un 95,04 % de coincidencia en el token top para Q4_K_M. Para el resto de alternativas: no disponible.

## Limitaciones y advertencias

- Solo texto: el encoder de visión y las cabezas de predicción multi-token del modelo original no están incluidos en estas GGUFs.
- Requiere una versión muy reciente de llama.cpp; herramientas que empaqueten versiones anteriores fallarán al cargar el modelo.
- El reparto multi-GPU por defecto (`-sm layer`) es incorrecto para esta arquitectura y puede provocar fallos de memoria; es necesario calcular manualmente `-ts`.
- La verificación se realizó únicamente en RDNA4 con ROCm 7.2.1; no se probó en CDNA ni en otras GPUs, por lo que el comportamiento en otro hardware es extrapolación.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia Apache-2.0: permite uso comercial, pero el repositorio redistribuye una copia cuantizada de los pesos de Thinking Machines Lab, por lo que conviene verificar los términos del modelo base.
- Integridad: los archivos fueron escaneados con GGUF Radar 0.1.4 el 30 de noviembre de 2026 con resultado CLEAN, pero el propio autor advierte que un escaneo es una comprobación puntual y no una garantía; conviene verificar el sha256 de la descarga y ejecutar el modelo en aislamiento.
- El template de chat se conserva sin editar desde los archivos originales; aun así, el autor recomienda escanearlo por si hubiera manipulación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/askthesultans/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Thinking Machines Lab: https://thinkingmachines.ai
- Dataset de verificación: https://huggingface.co/datasets/askthesultans/Inkling-2-Mini-GGUF-verification
- GGUF Radar: https://github.com/Root0ne/gguf-radar
- Política de seguridad del autor: https://github.com/getsamsultan/rdna4-local-ai-lab/blob/main/SECURITY.md
