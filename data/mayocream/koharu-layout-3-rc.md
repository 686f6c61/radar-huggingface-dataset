# mayocream/koharu-layout-3-rc

## Resumen

Koharu Layout 3 RC es un modelo de segmentación de instancias especializado en localizar y enmascarar el texto y los efectos de sonido (onomatopeyas y sfx dibujados a mano) en páginas de manga y cómic. Lo desarrolla el usuario mayocream y su propósito es proporcionar una máscara y unas cajas delimitadoras precisas del entintado de las letras para que un flujo de traducción de manga pueda borrarlas sin dañar el dibujo subyacente. No detecta bocadillos ni viñetas: solo la tinta de las letras.

El modelo se publica como three checkpoints en formato safetensors (`apexH1` de 443,8 M parámetros, `apexM7` de 357,2 M y `apexD1` de 595,0 M) y combina backbones DINOv3 con un detector basado en D-FINE-seg y un decodificador de máscaras inspirado en BiRefNet-V2. La información de la model card lo presenta como release candidate, con evaluación sobre 400 dobles páginas de Manga109 no vistas ni ajustadas durante el entrenamiento. Es relevante ahora porque la traducción automática de manga requiere segmentación de artefactos y onomatopeyas de alta fidelidad, un problema que los modelos genéricos de detección de texto no resuelven.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: dos backbones DINOv3 (ConvNeXt-Tiny y ViT-L/16), encoder híbrido RT-DETRv4 y decoder D-FINE-seg; decodificador de máscaras BiRefNet-V2 y módulo de detalle ViTMatte; encoder adicional de Hayai OCR v2.7 para onomatopeyas |
| Parametros totales | `apexH1`: 443,8 M; `apexM7`: 357,2 M; `apexD1`: 595,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No se documentan cuantizaciones publicadas. Los pesos se distribuyen en bf16, con el detector y el módulo de comprobación en fp32 al cargar |
| Idiomas soportados | `ja` (según tags); el texto detectado no se reconoce, solo se segmenta |
| Licencia | other (licencia compuesta: DINOv3 License para los backbones; Apache 2.0 para D-FINE-seg y Transformers; MIT para BiRefNet-V2; Apache 2.0 para Hayai OCR v2.7) |
| Formato de pesos | safetensors (bf16, con configuración JSON en la metadata `config`) |

## Arquitectura y entrenamiento

El pipeline procesa cada página una sola vez con dos backbones de DINOv3: ConvNeXt-Tiny a resolución de hasta 1.536 px por lado y ViT-L/16 a 0,5625 de esa escala. Sobre las características de ambos backbones corre un encoder híbrido de RT-DETRv4 y un decoder de D-FINE-seg que localizan cajas delimitadoras de letras y efectos de sonido. Cada sfx se somete después a dos comprobaciones de si realmente es lettering: una a partir de los mapas del ViT a su alrededor y otra, en `apexH1` y `apexD1`, desde los propios píxeles de la página ampliados, leídos por el encoder de imagen de Hayai OCR v2.7.

La generación de máscaras emplea el decoder de BiRefNet-V2, con una query por caja, más el módulo de detalle de ViTMatte. Los backbones y la etapa de máscara se ejecutan en bf16; el detector, la comprobación y las normalizaciones del "close look" se pasan a fp32 al cargar el fichero. El autor no documenta número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO; únicamente describe el conjunto de evaluación de 400 dobles páginas de Manga109 no visto y no ajustado.

## Capacidades

- Segmentación de instancias de lettering en páginas de manga y cómic, con máscara booleana y cajas delimitadoras.
- Distinción entre texto de diálogo (clase 0) y efectos de sonido u onomatopeyas dibujadas a mano (clase 1).
- Generación de máscara con las mismas dimensiones que la página original.
- Soporte de inferencia desde línea de comandos (`inference.py`) y desde Python (`koharu_layout.py`), con salida de máscara, JSON de cajas y superposición opcional (`--overlay`).
- Procesado por lotes de carpetas de páginas.
- No realiza OCR ni reconocimiento de texto; no detecta bocadillos ni paneles.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni salida de texto generativo.

## Casos de uso

- Limpieza automática de manga para traducción: el modelo produce una máscara de la tinta de las letras para que un pipeline de inpainting borre el texto original antes de colocar la traducción, evitando dañar el dibujo.
- Eliminación de onomatopeyas en digitalizaciones japonesas: la clase dedicada a sfx permite localizar y separar las onomatopeyas dibujadas a mano, que suelen ser el punto débil de los detectores de texto genéricos.
- Preprocesado de datasets para OCR o traducción automática: las cajas y máscaras generadas sirven para recortar regiones de texto y pasarlas a un motor de OCR o de traducción sin revisar la página entera.
- Sistemas de tiposeta asistida para editoriales de cómic: el JSON de cajas permite distribuir los bocadillos de la traducción sobre la página original respetando la disposición detectada.
- Investigación en extracción de texto sobre Manga109: el modelo está evaluado explícitamente sobre este corpus y puede usarse como baseline para comparativas de segmentación de letras.
- Edición de archivos ya escaneados: la máscara booleana a resolución de página permite aplicar una capa de corrección o censura sobre las zonas de texto sin reescribir la imagen completa.
- Procesado local en CPU para lotes pequeños: la model card indica 4-5 s por doble página en un Ryzen 9 9950X, lo que permite limpiar colecciones modestas sin GPU dedicada.

## Benchmarks y rendimiento

Evaluación del autor sobre 400 dobles páginas de Manga109 no vistas ni ajustadas; las etiquetas no están auditadas, por lo que parte de lo contado como error fuera de etiqueta es letra que falta en las anotaciones.

| Métrica | `apexH1` | `apexM7` | `apexD1` |
|---|---:|---:|---:|
| Efectos de sonido no detectados (de 1.805) | 64 | 95 | 64 |
| Efectos de sonido sin pintar (de 1.360) | 29 | 49 | 29 |
| Efectos de sonido pintados enteros (de 1.360) | 1.035 | 1.025 | 955 |
| Texto no detectado (de 3.981) | 4 | 4 | 4 |
| Cajas fuera de toda etiqueta | 70 | 79 | 70 |
| Píxeles pintados fuera de etiqueta | 322.440 | 324.793 | 285.023 |
| Milisegundos por doble página, RTX 5090 | 80 | 76 | 86 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de segmentación de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 443,8 M parámetros en bf16 el peso ronda 0,9 GB, pero el pipeline cargando a la vez los backbones DINOv3, el encoder híbrido, el decoder de máscaras y el encoder de Hayai OCR exige bastante más; el tamaño del repo (2,8 GB) sugiere un pico del orden de varios gigabytes.
- GPU recomendadas: RTX 5090, con 80-86 ms por doble página según el modelo. No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, aunque el autor no especifica el mínimo de VRAM; se espera holgura en RTX 4090 (24 GB) y previsiblemente en tarjetas de 8-12 GB, dato este no confirmado.
- CPU: funciona a 4-5 segundos por doble página en un Ryzen 9 9950X.
- Opciones de despliegue: inferencia oficial con `inference.py` o la clase `KoharuLayout` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es de texto generativo).
- Latencia y throughput: 80 ms por doble página (`apexH1`), 76 ms (`apexM7`), 86 ms (`apexD1`) en RTX 5090; 4-5 s en CPU (Ryzen 9 9950X). No se da throughput agregado por lotes.

## Comparativa con modelos similares

No se han identificado modelos comparables directamente en la información proporcionada. Los componentes reutilizados (DINOv3, D-FINE-seg, BiRefNet-V2, Hayai OCR v2.7) son las alternativas técnicas que el propio autor emplea como base, pero no se ofrecen cifras comparativas aislando Koharu Layout frente a ellos.

| Modelo | Parámetros | Función | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Koharu Layout 3 RC (`apexH1`/`apexM7`/`apexD1`) | 443,8 M / 357,2 M / 595,0 M | Segmentación de lettering y sfx en manga | other (compuesta DINOv3, Apache 2.0, MIT) | Hugging Face |
| Alternativas específicas para manga | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los ficheros se publican como release candidates, no como versiones estables.
- Los propios datos de evaluación provienen de etiquetas no auditadas: algunas letras faltan en las anotaciones, de modo que los errores reales son previsiblemente algo menores, pero la comparación no es limpia.
- Errores conocidos: omite onomatopeyas pequeñas y tiende a pintar tiras finas de dibujo junto a las letras. `apexM7` falla más en onomatopeyas; `apexD1` pinta menos dibujo pero tiende a dejar incomplete algunas onomatopeyas (pinta enteras 955 de 1.360 frente a 1.035 de `apexH1`).
- El modelo no detecta bocadillos ni paneles, y no realiza OCR: si se necesita reconocer el texto, hay que añadir un motor aparte.
- Está orientado al japonés y a páginas de manga; no está validado para otros idiomas ni para cómic occidental, pese a la etiqueta genérica de cómic.
- La licencia es "other" y combina la DINOv3 License de Meta con Apache 2.0 de D-FINE-seg y de Transformers, MIT de BiRefNet-V2 y Apache 2.0 de Hayai OCR v2.7. Cualquier uso comercial debe revisar específicamente las condiciones de la DINOv3 License, cuyos términos no se reproducen en la model card.
- No se han publicado cifras de VRAM mínima; estimar el consumo antes de desplegar en tarjetas de consumo.
- Riesgo de alucinación de máscaras en regiones texturizadas del dibujo no documentado más allá de las tiras finas junto a letras; auditar visualmente la máscara generada en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mayocream/koharu-layout-3-rc
- DINOv3 (backbones): https://github.com/facebookresearch/dinov3
- D-FINE-seg (código del detector): https://github.com/ArgoHA/D-FINE-seg
- BiRefNet-V2 (decoder de máscaras): https://github.com/ZhengPeng7/BiRefNet-V2
- Transformers (módulo de detalle y código DINOv3): https://github.com/huggingface/transformers
- Hayai OCR v2.7 (encoder del close look): https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova
