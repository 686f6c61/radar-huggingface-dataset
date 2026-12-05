# khronnuz/ThinkingCap-Qwen3.8-27B-exl3

## Resumen

ThinkingCap-Qwen3.8-27B-exl3 es una cuantización EXL3 del modelo ThinkingCap-Qwen3.8-27B, un ajuste fino de Qwen3.8-27B desarrollado por bottlecapai. El trabajo de cuantización lo firma khronnuz y se distribuye a través de Hugging Face con el pipeline image-text-to-text, lo que confirma que el modelo base conserva capacidades multimodales de entrada de imagen y texto. El paquete incluye cinco puntos de cuantización (2,50, 3,00, 4,00, 5,00 y 6,00 bits por peso) más un pack de referencia de 8 bits, cada uno con configuraciones de bits distintas para capas del decodificador, cabeza de salida, bloque MTP y torre de visión.

La relevancia de esta ficha es doble. Por un lado, documenta una familia de cuantizaciones con mediciones de divergencia KL frente al checkpoint BF16 original, lo que permite elegir el compromiso entre tamaño y fidelidad de distribución con datos concretos en lugar de estimaciones. Por otro, aclara las restricciones de despliegue: requiere ExLlamaV3 1.5.1 y está pensado para servir en GPU con ese backend, no para llama.cpp ni Ollama.

El modelo base es denso (no es una arquitectura MoE), con 27B parámetros según la nomenclatura del nombre, y la licencia del pack es Polyform Small Business 1.0.0, una licencia de código fuente disponible con restricciones para uso comercial de mayor escala que conviene revisar antes de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B, ajuste fino ThinkingCap), cuantización EXL3 |
| Parámetros totales | 27B (según nomenclatura del modelo base) |
| Parámetros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 en 2,50, 3,00, 4,00, 5,00 y 6,00 bits por peso, más pack de referencia de 8,00 bpw |
| Idiomas soportados | No disponible |
| Licencia | Polyform Small Business 1.0.0 (license_name en la model card) |
| Formato de pesos | EXL3 (requiere ExLlamaV3 1.5.1) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8, ajustado por bottlecapai bajo el nombre ThinkingCap-Qwen3.8-27B. La model card del pack cuantizado confirma explícitamente que la arquitectura es densa y que no existe tabla n-gram, además de indicar que la opción `-hq` del conversor no eleva ninguna capa. El modelo incorpora un bloque MTP (multi-token prediction) y una torre de visión, ya que el pipeline es image-text-to-text; ambos componentes reciben bits específicos en cada pack.

La cuantización se construyó con ExLlamaV3 y un proceso de calibración no estándar. Primero se generó un pack de 8 bpw a partir de los pesos BF16, y desde ese pack se muestrearon 217 trazas con `sc_trace.py` usando esfuerzo de razonamiento `xhigh`. Cada pack posterior es una conversión nueva de los pesos BF16 con `-cd` apuntando a esa traza, no una recuantización del pack de 8 bpw. Los mapas de bits de 3 a 6 bpw coinciden con los packs autoclibrados de turboderp para Qwen3.8-27B. El pack de 2,50 bpw conserva la configuración H4/MTP3/V4 del pack de 3,00 bpw y solo cambia el objetivo del decodificador; no es el mapa heredado de 2,50 bpw H6. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un ajuste fino orientado a razonamiento, con esfuerzo de razonamiento configurable (`xhigh` aparece en la metodología de calibración).
- Procesamiento de imagen y texto: el pipeline image-text-to-text y la presencia de una torre de visión cuantizada confirman entrada multimodal.
- Predicción multi-token: el bloque MTP está presente y cuantizado de forma independiente en cada pack.
- Capacidades de código y matemáticas: no disponibles de forma explícita en la información proporcionada, aunque son esperables en la familia Qwen3.8; no se confirma en la model card.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Modo thinking: la metodología menciona esfuerzo de razonamiento, pero no se detalla el formato de etiquetas think.

## Casos de uso

- Servicio de inferencia multimodal en GPU con contexto de imagen y texto: el pack de 4,00 bpw (12,125 GiB de pesos según qbench) permite desplegar un modelo de 27B con visión en GPUs de 24 GB, usando ExLlamaV3 1.5.1 como backend.
- Evaluación de fidelidad de cuantización: los datos de KLD por bitrate permiten a un equipo de investigación elegir el pack que cumple un umbral de divergencia concreto antes de invertir en hardware.
- Razonamiento asistido con esfuerzo alto: el modelo base se calibró con trazas generadas a esfuerzo `xhigh`, lo que sugiere uso en tareas de razonamiento prolongado donde la fidelidad de la distribución importa.
- Despliegue en estaciones de trabajo con una sola GPU consumer de gama alta: el pack de 2,50 bpw (7,729 GiB de pesos) es el punto de menor huella y permite pruebas locales con pérdida de fidelidad medible (KLD medio 0,055157).
- Comparación de backends de cuantización: útil para equipos que evalúan EXL3 frente a GGUF o AWQ en el mismo modelo base, ya que aquí se publican metodología y resultados en formato legible por máquina.
- Prototipado de pipelines image-text-to-text: la torre de visión se mantiene a 4 o 6 bits según el pack, lo que permite validar flujos multimodales sin cargar el checkpoint BF16 de 47,725 GiB.
- Archivado y reproducibilidad: los packs de 5,00 y 6,00 bpw ofrecen KLD medio de 0,001995 y 0,000838 respectivamente, adecuados cuando se necesita una réplica casi exacta del BF16 con menos VRAM.

## Benchmarks y rendimiento

La model card publica mediciones de divergencia KL frente al checkpoint BF16 original, evaluadas sobre una traza congelada de 29 conversaciones y 47.181 posiciones puntuadas, sin solapamiento exacto con la traza de calibración de 217 filas.

| Modelo | bpw medido capa/cabeza | Pesos qbench (GiB) | PPL | KLD medio | KLD mediana | KLD p90 |
|---|---:|---:|---:|---:|---:|---:|
| Original BF16 | 16,000 / 16,000 | 47,725 | 1,578609 | — | — | — |
| Baseline de perturbación BF16 | 16,000 / 16,000 | 47,725 | 1,578556 | 0,000589 | 0,000054 | 0,001890 |
| EXL3 2,50 H4 | 2,518 / 4,003 | 7,729 | 1,659542 | 0,055157 | 0,010549 | 0,154857 |
| EXL3 3,00 H4 | 3,017 / 4,003 | 9,145 | 1,616753 | 0,026683 | 0,004951 | 0,073542 |
| EXL3 4,00 H5 | 4,016 / 5,003 | 12,125 | 1,586931 | 0,006764 | 0,001215 | 0,018208 |
| EXL3 5,00 H6 | 5,015 / 6,003 | 15,105 | 1,580335 | 0,001995 | 0,000387 | 0,005439 |
| EXL3 6,00 H6 | 6,014 / 6,003 | 17,937 | 1,578916 | 0,000838 | 0,000171 | 0,002315 |
| EXL3 8,00 H8 | 8,012 / 8,003 | 23,897 | 1,577754 | 0,000389 | 0,000085 | 0,001121 |

El KLD medio decrece de forma monótona con el bitrate. El autor advierte que el baseline de perturbación BF16 es una autocomparación perturbada deliberadamente y no una cota inferior, por lo que el KLD medio del pack de 8 bpw por debajo de ese baseline no implica que la cuantización supere al BF16. Estas mediciones son de distribución de siguiente token en texto; no miden calidad de visión, aceptación de MTP, VRAM en servicio real ni throughput. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: 7,729 GiB (2,50 bpw), 9,145 GiB (3,00 bpw), 12,125 GiB (4,00 bpw), 15,105 GiB (5,00 bpw) y 17,937 GiB (6,00 bpw) según qbench. El tamaño total del repo es de 83,0 GB e incluye todos los packs; la descarga de cada pack es menor que esa cifra.
- El peso reportado no incluye caché KV, activaciones ni el overhead de ExLlamaV3; la VRAM real en servicio será superior y no está cuantificada en la model card.
- GPU recomendadas: no disponibles de forma explícita. Por huella de pesos, los packs de 2,50 y 3,00 bpw caben en GPUs consumer de 12-16 GB, el de 4,00 bpw en 16-24 GB, y los de 5,00 y 6,00 bpw requieren 24 GB o más. Estas estimaciones se derivan de los GiB de pesos, no de pruebas de servicio publicadas.
- Backend obligatorio: ExLlamaV3 1.5.1. No es compatible con llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: no disponibles. La model card indica explícitamente que no se midió throughput ni VRAM de servicio en vivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-exl3 (este) | 27B | No disponible | EXL3 (2,50-6,00 bpw + 8,00) | Polyform Small Business 1.0.0 | Hugging Face, 132 descargas, 3 likes |
| bottlecapai/ThinkingCap-Qwen3.8-27B (base) | 27B | No disponible | BF16 (safetensors, presumiblemente) | No disponible | Hugging Face |
| turboderp/Qwen3.8-27B-exl3 | 27B | No disponible | EXL3 | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B (original) | 27B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a la familia Qwen3.8-27B porque la información proporcionada no incluye otros modelos de referencia. Los mapas de bits de 3 a 6 bpw de este pack coinciden con los de turboderp/Qwen3.8-27B-exl3, pero este último cuantiza el modelo original y no el ajuste fino ThinkingCap. No se dispone de datos de rendimiento comparativo entre estos modelos.

## Limitaciones y advertencias

- La licencia Polyform Small Business 1.0.0 no es de código abierto plena: restringe el uso comercial a empresas por encima de un umbral de ingresos. Es imprescindible revisar el archivo LICENSE antes de desplegar en producción.
- Dependencia estricta de ExLlamaV3 1.5.1; no hay soporte documentado para otros runtimes, lo que limita la portabilidad y obliga a mantener esa versión.
- Las mediciones de KLD son de distribución de siguiente token en texto y no cubren calidad de visión, aceptación de MTP ni comportamiento en servicio real. La calidad multimodal de estos packs no está evaluada.
- El pack de 2,50 bpw presenta un KLD medio de 0,055157 y un p90 de 0,154857, valores notablemente altos frente al baseline; puede degradar tareas sensibles a la fidelidad de distribución.
- El baseline de perturbación BF16 no es una cota inferior; comparar el pack de 8 bpw contra él de forma literal induce a error.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe no está garantizado ni documentado.
- No hay datos publicados de sesgos, tasa de alucinación ni evaluaciones de seguridad para este ajuste fino.
- El modelo base es un ajuste fino de terceros (bottlecapai) sobre Qwen3.8-27B; los términos de licencia del modelo base y del original pueden añadir restricciones no reflejadas en la model card del pack.
- El repositorio pesa 83,0 GB en total; descargar todos los packs requiere ese espacio, aunque cada pack individual sea mucho menor.

## Enlaces

- Hugging Face del pack cuantizado: https://huggingface.co/khronnuz/ThinkingCap-Qwen3.8-27B-exl3
- Pack 2,50 bpw H4/V4: https://huggingface.co/khronnuz/ThinkingCap-Qwen3.8-27B-exl3/tree/2.50bpw_h4_v4
- Pack 3,00 bpw H4/V4: https://huggingface.co/khronnuz/ThinkingCap-Qwen3.8-27B-exl3/tree/3.00bpw_h4_v4
- Pack 4,00 bpw H5/V6: https://huggingface.co/khronnuz/ThinkingCap-Qwen3.8-27B-exl3/tree/4.00bpw_h5_v6
- Pack 5,00 bpw H6/V6: https://huggingface.co/khronnuz/ThinkingCap-Qwen3.8-27B-exl3/tree/5.00bpw_h6_v6
- Pack 6,00 bpw H6/V6: https://huggingface.co/khronnuz/ThinkingCap-Qwen3.8-27B-exl3/tree/6.00bpw_h6_v6
- Modelo base del ajuste fino: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Packs EXL3 de referencia de turboderp: https://huggingface.co/turboderp/Qwen3.8-27B-exl3
- Resultados KLD legibles por máquina: assets/kld/results.json (dentro del repositorio)
- Metodología y validación: assets/kld/methodology.json (dentro del repositorio)
