# amanwalksdownthestreet/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-exl3-4.66bpw-optimized

## Resumen

Esta ficha describe una cuantización EXL3 del modelo NVIDIA Nemotron-3.5 Super VL 120B A12B, un modelo visión-lenguaje de NVIDIA con arquitectura híbrida Mamba2-MoE-Attention de 120.000 millones de parámetros totales y 12.000 millones activos por token. La cuantización la publica el usuario amanwalksdownthestreet, no NVIDIA, y reduce el peso de los pesos a una media de 4,66 bits por peso (bpw) mediante una receta de asignación de bits por tensor basada en medición de sensibilidad, en lugar de un bitrate uniforme.

El resultado ocupa 74,3 GB en disco (unos 69,1 GiB de pesos) frente a los 223,8 GiB del modelo BF16 original, con una divergencia KL media de 0,0047 respecto al BF16 en una traza de texto autogenerada de 61.742 tokens. El modelo conserva la torre de visión a 6 bits, por lo que sigue aceptando entrada de imagen, y la cabeza MTP a 4 bits para decodificación especulativa. Es relevante porque permite ejecutar un modelo multimodal de 120B con ventana de contexto larga en hardware muy inferior al necesario para el BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + MoE + Attention (tag `nemotron_h_omni`); 88 bloques en la pila de texto: 40 Mamba2, 40 MoE con 512 expertos enrutados cada uno y 8 de atención |
| Parametros totales | 120B según la denominación del modelo base; 37.108.464.904 parámetros en los metadatos del Hub para esta cuantización |
| Parametros activos | 12B (A12B) por token |
| Longitud de contexto | No disponible en la información proporcionada; solo se indica que únicamente las 8 capas de atención mantienen caché por token, aproximadamente 8 KiB por token en FP16 |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), media de 4,66 bpw; expertos enrutados a 5 bits (21 capas), 4 bits (18 capas) y 3,5 bits (1 capa); proyecciones Mamba, expertos compartidos, proyecciones latentes y atención a 6-8 bits; cabeza de salida a 8 bits; embeddings sin cuantizar; torre de visión y proyector a 6 bits; cabeza MTP a 4 bits |
| Idiomas soportados | Inglés, español, francés, alemán, italiano y japonés |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, etiquetada como `other`) |
| Formato de pesos | Safetensors con código personalizado (`custom_code`), cargable con ExLlamaV3 v1.7.5 y compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida de tipo `nemotron_h_omni`: la pila de texto combina 40 bloques Mamba2 (modelo de espacio de estados), 40 bloques MoE con 512 expertos enrutados cada uno y 8 bloques de atención. Los expertos enrutados representan el 94 % de los pesos del modelo, lo que determina el tamaño de la cuantización. El modelo es multimodal (pipeline `image-text-to-text`) e incluye una torre de visión con proyector, además de una cabeza MTP (multi-token prediction) que actúa como modelo borrador para decodificación especulativa.

Los datasets de entrenamiento y post-entrenamiento declarados en los metadatos son `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`; no se detalla el número de tokens ni la composición del dataset en la información disponible. La cuantización se generó con ExLlamaV3 mediante una traza de calibración de 374 filas de 2.048 tokens generadas por el propio modelo, una medición de sensibilidad sobre 297 grupos de tensores (tres niveles de ruido, dos repeticiones cada uno), corrección del suelo de ruido (aproximadamente 0,002 KLD) y una optimización de receta que predijo 0,0047 KLD antes de construir la cuantización, valor que coincidió con la medición posterior.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activado por defecto mediante la plantilla de chat (`enable_thinking`); se puede desactivar poniéndolo a `false`.
- Comprensión de imagen: el modelo acepta entrada de imagen a través de la torre de visión y el proyector, ambos cuantizados a 6 bits.
- Generación de código y matemáticas: capacidad esperable en un modelo de 120B de NVIDIA, aunque no se aportan benchmarks específicos en la información disponible.
- Capacidades multilingües en inglés, español, francés, alemán, italiano y japonés.
- Decodificación especulativa mediante la cabeza MTP incluida a 4 bits.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información proporcionada; la model card no lo menciona.
- Contexto largo con coste de caché reducido: solo las 8 capas de atención mantienen caché por token (unos 8 KiB por token en FP16).

## Casos de uso

- Asistente multimodal de análisis de documentos: el modelo puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto y responder en varios idiomas, gracias a la torre de visión a 6 bits y a la ventana de contexto larga con caché barata.
- Razonamiento con modo thinking en tareas complejas: para análisis técnico, depuración de código o problemas matemáticos se activa `enable_thinking` y se obtiene una cadena de razonamiento antes de la respuesta final.
- Generación de código asistida en local: con 12B de parámetros activos por token y decodificación especulativa vía MTP, el modelo puede servir como asistente de programación en un servidor con una o dos GPU de gama alta.
- Atención al cliente multilingüe: soporta seis idiomas y conversaciones multi-turno; el coste de caché de aproximadamente 8 KiB por token permite mantener historiales largos sin agotar la VRAM.
- Procesamiento de imágenes en pipelines de datos: clasificación o descripción de imágenes en lote usando la entrada image-text-to-text, con la ventaja de que los pesos ocupan 69 GiB frente a los 224 GiB del BF16.
- Investigación en cuantización: la receta y la metodología de medición de sensibilidad documentadas sirven como referencia reproducible para estudiar asignación no uniforme de bits en modelos MoE híbridos.
- Despliegue con contexto largo en una única máquina: al mantener caché solo en 8 capas de atención, se pueden manejar contextos de decenas de miles de tokens con sobrecoste de memoria moderado respecto a los pesos.

## Benchmarks y rendimiento

Los únicos datos publicados son de fidelidad de cuantización (divergencia KL respecto al BF16), no de tareas:

| Modelo | Tamano (capas de texto + cabeza) | KLD media | KLD percentil 99 | Tokens con KLD > 0,1 | Perplejidad |
|---|---|---|---|---|---|
| Referencia BF16 | 223,8 GiB | n/a | n/a | n/a | 1,1822 |
| Suelo de ruido BF16 | n/a | 0,0020 | 0,035 | 0,13 % | 1,1822 |
| Receta 5,0 bpw, mismo método | 71,0 GiB | 0,0037 | 0,066 | 0,48 % | 1,1836 |
| Esta cuantización, 4,66 bpw | 65,8 GiB | 0,0047 | 0,080 | 0,67 % | 1,1843 |
| `turboderp sc_4.23bpw` (referencia) | 59,6 GiB | 0,0077 | 0,135 | 1,59 % | 1,1744 |

La medición se realizó con `eval/qbench.py` de ExLlamaV3 sobre una traza autogenerada de 61.742 tokens. El error propio de esta cuantización por encima del suelo de ruido es de 0,0027 KLD. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 69 GiB solo para los pesos; hay que sumar la caché KV (unos 8 KiB por token en FP16, únicamente en las 8 capas de atención) y los buffers de activación.
- GPU recomendadas: H100 80 GB, A100 80 GB o dos GPU de 48 GB (por ejemplo, dos RTX 4090 o dos L40S) repartiendo los pesos.
- No cabe en una GPU de consumo individual de 24 GB; sí cabe en configuraciones multi-GPU de consumo con 48 GB o más en total.
- Opciones de despliegue: ExLlamaV3 v1.7.5 (versión probada; v1.6.5 es la primera que soporta esta arquitectura según el autor original) y transformers con `custom_code`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados por NVIDIA: temperatura 1,0 y top_p 0,95 para texto; temperatura 0,6 para entrada de visión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Esta cuantización (4,66 bpw) | 120B totales, 12B activos | No disponible | EXL3, 74,2 GB en disco (65,8 GiB texto + cabeza) | OpenMDW 1.1 | KLD media 0,0047 frente a BF16 |
| Base BF16 (`nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16`) | 120B totales, 12B activos | No disponible | BF16 safetensors, 223,8 GiB (texto + cabeza) | OpenMDW 1.1 | Referencia de calidad; requiere hardware de 8 GPU de 80 GB o similar |
| `turboderp/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-exl3` (`sc_4.23bpw`) | 120B totales, 12B activos | No disponible | EXL3, 59,6 GiB (texto + cabeza) | OpenMDW 1.1 | Menor tamaño, KLD media 0,0077; regla de bits fija de una versión anterior de ExLlamaV3 |
| Receta 5,0 bpw del mismo método | 120B totales, 12B activos | No disponible | EXL3, 71,0 GiB (texto + cabeza) | OpenMDW 1.1 | KLD media 0,0037; 5,2 GiB más que esta cuantización |

## Limitaciones y advertencias

- La evaluación de la cuantización mide fidelidad de probabilidades de tokens en texto (KLD); no es un benchmark de tareas y la traza no contiene imágenes, por lo que no hay datos sobre la calidad de la torre de visión a 6 bits.
- El suelo de ruido del modelo (0,0020 KLD) implica que cualquier perturbación, por pequeña que sea, ya cuesta aproximadamente 0,002 KLD; el margen real de mejora es estrecho.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las advertencias habituales de un modelo de lenguaje de 120B.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas: solo se declaran seis idiomas (en, es, fr, de, it, ja); el rendimiento fuera de ellos no está garantizado.
- Licencia OpenMDW 1.1: es una licencia de pesos abiertos con condiciones propias; hay que revisar el texto completo en openmdw.ai antes de uso comercial.
- La cuantización es de un tercero (amanwalksdownthestreet), no de NVIDIA; el soporte y las garantías de calidad dependen del autor de la cuantización.
- Requiere ExLlamaV3 v1.7.5 o superior con soporte de la arquitectura `nemotron_h_omni`; no hay confirmación de funcionamiento en otros motores de inferencia.
- El modelo base está etiquetado con `custom_code` en transformers, lo que exige confiar en el código remoto del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria de la cuantización.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/amanwalksdownthestreet/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-exl3-4.66bpw-optimized
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Cuantización de referencia de turboderp: https://huggingface.co/turboderp/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-exl3
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
