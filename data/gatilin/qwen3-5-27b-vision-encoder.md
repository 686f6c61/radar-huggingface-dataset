# gatilin/qwen3-5-27b-vision-encoder

## Resumen

`gatilin/qwen3-5-27b-vision-encoder` es un componente extraído del modelo multimodal Qwen/Qwen3.5-27B: concretamente la torre visual (vision Transformer) y el merger que proyecta las representaciones visuales al espacio del modelo de lenguaje. No es un modelo generativo autónomo, sino un artefacto de 460,7 millones de parámetros en BF16 que reproduce únicamente el subgrafo `model.visual.` del modelo original, con el prefijo de claves eliminado. Lo publica el usuario gatilin bajo licencia Apache-2.0, heredada del modelo base.

El interés de esta extracción es de ingeniería: permite estudiar, auditar o reutilizar el codificador visual de Qwen3.5-27B de forma aislada, sin cargar los aproximadamente 27.000 millones de parámetros del modelo completo. La model card documenta un proceso de verificación de integridad (hashes de rangos descargados frente a los bytes exportados) y una validación funcional mínima en CPU con FP32 sobre dos imágenes COCO redimensionadas a 224 × 224.

El repositorio incluye además un estudio comparativo de atención entre esta torre base, una variante denominada Flora-Captioner (base más un delta) y Flora-Rewarder, midiendo divergencia Jensen-Shannon entre distribuciones de atención por cabeza en las capas 0, 13 y 26. Es material de investigación reproducible, no un modelo listo para producción: no incluye el modelo de lenguaje ni código de generación, y por sí solo no reproduce las salidas de Qwen ni de Flora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (27 bloques, 16 cabezas de atención, ancho 1.152) con merger de salida de ancho 5.120 |
| Parametros totales | 460.730.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (componente visual; no gestiona contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; la validación se hizo en FP32) |
| Idiomas soportados | no disponible (componente sin capacidad lingüística propia) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (333 tensores BF16) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la torre visual de Qwen3.5-27B: 27 bloques de vision Transformer con 16 cabezas de atención y dimensión oculta de 1.152, seguidos de un merger que proyecta la salida a un espacio de anchura 5.120, presumiblemente para alinearse con la dimensión del modelo de lenguaje del sistema completo. El repositorio contiene 333 tensores en BF16 y se ha eliminado únicamente el prefijo `model.visual.` de las claves; el resto de la estructura se conserva tal cual.

No se aportan datos sobre el entrenamiento del codificador original (número de tokens, composición del dataset, resolución nativa de entrenamiento, uso de RLHF o DPO). La model card sí documenta el proceso de extracción: la revisión de origen es `fc05daec18b0a78c049392ed2e771dde82bdf654` y los metadatos de tamaño y SHA-256 LFS del shard fuente coinciden con el espejo oficial de Qwen en ModelScope en la revisión `a6513f1833d295ab9f0202d311e30d8c44d0f5c3`. Cada rango descargado se verificó por hash contra los bytes exportados, aunque el shard original completo no se descargó ni se verificó de forma independiente. Los ficheros `extraction.json` y `tensor_mapping.json` recogen el detalle.

La innovación técnica destacable no está en el modelo sino en el método de extracción y validación: carga estricta de la torre aislada, ejecución en CPU en FP32 sobre dos imágenes COCO, y comparación entre atención explícita y SDPA en las capas 0, 13 y 26 con resultados concordantes. Las imágenes se redimensionaron a 224 × 224, por debajo del mínimo del procesador original, por lo que el autor califica estas pruebas como smoke tests y no como evaluación de rendimiento.

## Capacidades

- Extracción de características visuales: produce representaciones de imagen a través de 27 bloques de vision Transformer con atención de 16 cabezas.
- Proyección al espacio del modelo de lenguaje mediante el merger de anchura 5.120, pensada para integrarse en un pipeline multimodal Qwen3.5-27B.
- Estudio de atención: permite inspeccionar y comparar mapas de atención por cabeza entre variantes (base, Flora-Captioner, Flora-Rewarder).
- Reproducibilidad de investigación: incluye scripts de validación (`validate_local_reference.py`) y artefactos de comparación (`attention_maps_32.json`, `three_tower_comparison_32.json`).
- No incluye generación de texto, tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de audio. No es un modelo de chat.
- No se declaran capacidades multilingües propias, al carecer de componente lingüístico.

## Casos de uso

- Auditoría de componentes multimodales: cargar la torre aislada para inspeccionar pesos, formas y comportamiento de atención de un modelo propietario de gran tamaño sin necesidad de disponer de los 27.000 millones de parámetros completos.
- Investigación en interpretabilidad visual: usar los mapas de atención exportados y el script de validación para estudiar cómo distribuye la atención un codificador visual entrenado a gran escala, comparando capas superficiales (0) y profundas (26).
- Reutilización en pipelines propios: integrar la torre más el merger como extractor de características de imagen en un sistema multimodal casero, siempre que se implemente el adaptador hacia el modelo de lenguaje correspondiente (no incluido).
- Reproducción de experimentos de destilación o deltas: combinar esta base con el delta Flora-Captioner (repositorio enlazado) para replicar el ensamblaje descrito, respetando los requisitos de FP32 y memoria documentados.
- Verificación de integridad de artefactos: emplear `extraction.json` y `tensor_mapping.json` como referencia para comprobar que una copia de los pesos coincide byte a byte con la extracción original.
- Docencia y formación: disponer de un submodelo de 0,46 GB y 460 millones de parámetros que cabe en CPU y permite explicar el funcionamiento interno de un vision Transformer real sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de humo (carga estricta y ejecución en CPU FP32 sobre dos imágenes COCO a 224 × 224) y un estudio de divergencia de atención, no métricas de calidad visual ni de downstream.

El estudio de atención reporta divergencia Jensen-Shannon media entre distribuciones de atención recibida por cabeza, en un muestreo fijo de 32 imágenes de COCO128 a 224 × 224, en FP32 sobre CPU:

| Comparación | Capa 0 (bits) | Capa 13 (bits) | Capa 26 (bits) |
|---|---|---|---|
| Base vs Flora-Captioner | 0,00000263 | 0,000306 | 0,001758 |
| Base vs Flora-Rewarder | 0,000236 | 0,011309 | 0,032433 |

El propio autor advierte que la correspondencia entre cabezas no está establecida, que la muestra de imágenes y las tres capas seleccionadas son limitadas y que no se deriva ninguna afirmación causal ni de rendimiento downstream.

## Requisitos de hardware

- VRAM estimada: unos 0,9 GB en BF16 (460,7 M de parámetros × 2 bytes); aproximadamente 1,8 GB en FP32. El repositorio ocupa 0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre sirve para inferencia del componente aislado; no requiere A100 ni H100. Para integrarlo con el modelo de lenguaje completo de Qwen3.5-27B harían falta los requisitos de ese modelo, no cubiertos aquí.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU, como demuestra la validación del autor en FP32.
- Opciones de despliegue: carga mediante `component.load_model` sobre un snapshot local, con las dependencias de `requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo estas herramientas no aplican directamente.
- Latencia y throughput: no disponibles. Solo consta que la torre se ejecutó en CPU sobre dos imágenes a 224 × 224 sin medición de tiempos publicada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el componente se corresponde con la torre visual de Qwen/Qwen3.5-27B (modelo base del que se extrae), pero no se aportan parámetros, contexto ni licencia de ese modelo más allá de la licencia Apache-2.0 heredada y la revisión citada. Tampoco se documentan alternativas como codificadores visuales de otros sistemas multimodales.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/qwen3-5-27b-vision-encoder | 460,7 M (solo torre visual) | no aplica | Apache-2.0 | Hugging Face, 26 descargas |
| Qwen/Qwen3.5-27B (modelo base) | no disponible en la información | no disponible | Apache-2.0 (según la model card) | Hugging Face |
| Flora-Captioner vision delta | no disponible | no disponible | no disponible | Hugging Face (enlazado) |

## Limitaciones y advertencias

- No es un modelo autónomo: carece de modelo de lenguaje y de código de generación; por sí solo no reproduce las salidas de Qwen ni de Flora.
- Las pruebas de validación son smoke tests con imágenes a 224 × 224, por debajo del mínimo del procesador original; no acreditan calidad ni robustez en resolución nativa.
- La verificación de integridad cubre los rangos descargados, pero el shard original completo no se descargó ni se verificó de forma independiente.
- El estudio de atención tiene alcance limitado (32 imágenes, tres capas, correspondencia de cabezas no establecida) y no permite conclusiones causales ni de rendimiento.
- No se documentan sesgos, tasas de alucinación ni comportamiento en dominios concretos; al no generar texto, el riesgo de alucinación textual no aplica, pero sí el de representaciones visuales sesgadas heredadas del entrenamiento original, sobre el que no hay información.
- Licencia Apache-2.0, que permite uso comercial, pero el autor remite a la licencia original incluida en el repositorio; conviene revisarla antes de un despliegue en producción.
- Requisitos de memoria y precisión (FP32) documentados para la combinación con el delta Flora-Captioner; ignorarlos puede provocar fallos de carga.
- Repositorio con 26 descargas y 0 likes: ecosistema de validación muy reducido, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/qwen3-5-27b-vision-encoder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Delta Flora-Captioner: https://huggingface.co/gatilin/flora-captioner-vision-delta
- Espejo oficial de Qwen en ModelScope (citado en la model card): revisión `a6513f1833d295ab9f0202d311e30d8c44d0f5c3`
