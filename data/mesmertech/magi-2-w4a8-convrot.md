# mesmertech/MAGI-2-W4A8-ConvRot

## Resumen

MAGI-2-W4A8-ConvRot es una cuantización no oficial del modelo de difusión audio-vídeo MAGI-2 de Sand AI, publicada por el usuario mesmertech. Se trata de un transformer de difusión de 482 000 millones de parámetros con arquitectura de mezcla de expertos (MoE) que genera vídeo y audio de forma conjunta a partir de texto o de una imagen de entrada (pipeline text-to-video / image-to-video). El checkpoint original se distribuye en BF16 y esta versión lo comprime al formato W4A8 ConvRot, con pesos cuantizados a 4 bits y activaciones previstas a 8 bits.

La relevancia de esta versión reside en el tamaño: el repositorio ocupa 214,6 GB frente a los aproximadamente 965 GB extra que requiere reconstruir los pesos BF16 originales, lo que reduce de forma notable los requisitos de almacenamiento y memoria para un modelo de casi medio billón de parámetros. El formato emplea un codebook compartido de 16 entradas en FP32 por tensor, escalas FP8 por grupos de 16 columnas de entrada, escalas FP32 por fila y una rotación Hadamard normalizada (ConvRot) aplicada a cada grupo de 256 columnas de entrada.

La publicación está marcada como WIP (upload in progress): pueden faltar shards o el índice. Además, la licencia MAGI Model Community License v1.0 restringe el uso a fines no comerciales salvo autorización escrita de Sand AI, lo que condiciona cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion audio-video con mezcla de expertos (MoE), 36 capas MoE segun la model card |
| Parametros totales | 482B (modelo completo MAGI-2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 ConvRot (pesos 4 bits, activaciones previstas 8 bits; codebook FP32 de 16 entradas, escalas FP8 por grupo de 16 columnas, escalas FP32 por fila, rotacion Hadamard) |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license (MAGI Model Community License Agreement v1.0), uso no comercial |
| Formato de pesos | safetensors con tensores `.weight`, `.weight_codebook`, `.weight_s_rel`, `.weight_s_channel` y `.comfy_quant` (JSON `asym_w4a8_int8`); repo de 214,6 GB |

## Arquitectura y entrenamiento

El checkpoint es el transformer de difusión de audio y vídeo de 482B parámetros de MAGI-2, cuantizado en su totalidad: todas las matrices BF16 están convertidas, incluidas las tres dimensiones de los bancos de expertos en las 36 capas MoE, mientras que los tensores FP32 conservan sus valores originales. Cada tensor cuantizado incluye un tensor de bytes `.comfy_quant` con JSON UTF-8 donde `format` vale `asym_w4a8_int8`. El payload usa el sufijo `.weight`; las capas lineales ordinarias mantienen sus claves originales y los bancos de expertos añaden el sufijo a `W_gate_up` y `W_down` conservando el orden lógico de ejes `[expert, output, input]`.

El esquema de cuantización ConvRot funciona así: cada byte de `.weight` almacena dos índices de 4 bits sobre un codebook compartido de 16 entradas FP32 por tensor; los valores indexados se multiplican por la escala FP8 `.weight_s_rel` de cada grupo de 16 columnas de entrada, se redondean y se acotan al rango INT8 con signo (−127 a 127), y después se multiplican por la escala FP32 por fila `.weight_s_channel` y se deshace la rotación. ConvRot aplica una transformada de Hadamard normalizada a cada grupo de 256 columnas de entrada, que es su propia inversa. La designación A8 describe la precisión de activación prevista en inferencia; el checkpoint almacena únicamente pesos. El script `restore_bf16.py` reconstruye los nombres, formas y dtypes BF16/FP32 originales en un directorio aparte, requiriendo unos 965 GB adicionales de disco, y los valores reconstruidos aproximan los pesos fuente. No se dispone de información sobre datos de entrenamiento, volumen de tokens, composición del dataset ni fases de RLHF/DPO.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video) mediante el transformer de difusión cuantizado.
- Generación de vídeo a partir de imagen (image-to-video), con flujos de trabajo de ejemplo proporcionados por el autor de la cuantización.
- Generación de audio conjunta con el vídeo (audio-generation), según las etiquetas del modelo.
- Mezcla de expertos en 36 capas con bancos de expertos cuantizados incluidos.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidad especial: reconstrucción opcional a BF16 mediante script incluido y carga en streaming con el wrapper de ComfyUI.

## Casos de uso

- Generación de vídeo publicitario a partir de una descripción textual: el modelo recibe el prompt y produce secuencias de vídeo con audio sincronizado, adecuado en flujos de prototipado creativo donde el coste de almacenamiento importa (214,6 GB frente a 965 GB de reconstrucción).
- Image-to-video para animar fotografías de producto: partiendo de una imagen fija, el pipeline de image-to-video genera movimiento, utilizable en demostraciones de catálogo o presentaciones internas.
- Investigación sobre cuantización de modelos de difusión de gran tamaño: el checkpoint permite reproducir esquemas W4A8 con codebook y rotación Hadamard sobre un transformer de 482B y comparar contra reconstrucciones BF16 con el script incluido.
- Experimentación en ComfyUI con carga en streaming: el wrapper ComfyUI-MAGI2Wrapper lee el checkpoint desde SSD local y realiza las multiplicaciones de matrices en BF16, lo que facilita pruebas iterativas sin descomprimir el modelo completo.
- Desarrollo de flujos internos con audio y vídeo co-generados: apropiado para prototipar piezas audiovisuales de uso interno o académico bajo la licencia no comercial.
- Evaluación de despliegue en entornos de una sola máquina: el formato reducido permite estimar requisitos de memoria y latencia antes de adoptar el modelo original en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio de pesos ocupa 214,6 GB en disco y la reconstrucción completa a BF16 exige unos 965 GB adicionales de disco.
- GPU recomendadas: no disponible. La model card no indica GPU específicas; el script de reconstrucción selecciona CUDA automáticamente si está disponible y permite `--device cpu`.
- Compatibilidad con GPU de consumo: no disponible. Por el tamaño de 482B parámetros en W4A8 no se puede confirmar que quepa en GPU de consumo.
- Opciones de despliegue: ComfyUI con el wrapper experimental ComfyUI-MAGI2Wrapper (opción `--format w4a8`, carga en streaming desde SSD local mediante `--format w4a8` en el downloader, selector `MAGI-2 Load Model`). ComfyUI estándar y el loader original de MAGI-2 no soportan el checkpoint empaquetado directamente. También se puede reconstruir a BF16 con `restore_bf16.py` para usar con las herramientas del ecosistema original.
- Latencia y throughput: no disponible. La validación end-to-end completa está pendiente según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-W4A8-ConvRot (esta ficha) | 482B (MoE, 36 capas) | no disponible | W4A8 ConvRot, repo 214,6 GB | magi-model-community-license, solo no comercial | Hugging Face mesmertech |
| sand-ai/MAGI-2 | 482B (MoE, 36 capas) | no disponible | BF16 original | magi-model-community-license | Hugging Face sand-ai |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización es con pérdida y puede afectar a la calidad de los vídeos y audios generados.
- Publicación en progreso (WIP): pueden faltar shards o el índice; el autor recomienda esperar a que termine la subida antes de descargar.
- Licencia no comercial: cualquier uso comercial del modelo o de sus salidas, incluso por organizaciones con ánimo de lucro o la prestación de inferencia alojada a terceros, aunque sea gratuita, requiere licencia escrita de Sand AI (opensource@sand.ai).
- La sección V.2 de la licencia prohíbe emplear el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorización previa y por escrito; la excepción cubre derivados no comerciales basados en los pesos de MAGI-2.
- La redistribución solo está permitida bajo la sección IV: conservar licencia, NOTICE y atribución, identificar modificaciones e informar a los receptores de las mismas restricciones.
- Es una modificación no oficial: las referencias a Sand AI señalan el origen y no implican respaldo.
- No se han identificado sesgos específicos ni datos sobre idiomas soportados, alucinación o longitud de contexto.
- El loader estándar de ComfyUI no soporta este checkpoint empaquetado; se requiere el wrapper experimental y validación end-to-end pendiente.
- La reconstrucción a BF16 es aproximada y exige unos 965 GB adicionales de disco.
- Advertencia general: no se han publicado benchmarks, por lo que el rendimiento real no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/mesmertech/MAGI-2-W4A8-ConvRot
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Revisión del modelo base: https://huggingface.co/sand-ai/MAGI-2/tree/43a3c128df8df62625dde2742306ce401c3cef34
- Repositorio oficial de MAGI-2: https://github.com/SandAI-org/MAGI-2
- Wrapper ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Flujo text-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/t2v.json
- Flujo image-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/i2v.json
- Contacto de licencias: opensource@sand.ai
