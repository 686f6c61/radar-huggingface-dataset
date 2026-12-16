# Ashain/LightOnOCR-3-1B-W8A16-AutoRound-GPTQ

## Resumen

LightOnOCR-3-1B-W8A16-AutoRound-GPTQ es una cuantización de 8 bits de los pesos del modelo lightonai/LightOnOCR-1B, un modelo multimodal de tipo imagen-texto a texto especializado en OCR y comprensión de documentos. La cuantización la ha realizado el usuario Ashain con la herramienta Intel AutoRound y se distribuye en formato GPTQ para su uso con vLLM. El modelo base está desarrollado por LightOn y se publica bajo licencia Apache 2.0.

El modelo resuelve el problema de extraer texto de imágenes de documentos (páginas escaneadas, formularios, artículos) manteniendo una fidelidad alta: según la model card, recupera el 97,00 % de las palabras escritas a mano en 149 formularios escaneados del conjunto FUNSD, idéntico al modelo original. La cuantización reduce el tamaño de descarga de 2,01 GB a 1,61 GB y el peso en memoria de GPU de 1,88 GiB a 1,51 GiB, con aceleraciones de 1,1× a 1,25× en páginas individuales y de 1,2× a 1,7× combinada con el modelo borrador EAGLE-3.

Es relevante porque permite desplegar OCR de alta precisión en GPU de consumo (probado en Tesla T4 de 16 GB y en una RTX 3050 de portátil con 6 GB) sin sacrificar exactitud respecto al modelo original, y porque corrige un problema de desbordamiento en float16 que afecta al modelo original en GPU sin bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral3 (modelo multimodal imagen-texto a texto; detalles internos no disponibles) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se debe inferir el tamaño a partir de él) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 8192`) |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones de 16 bits), AutoRound, formato GPTQ |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato GPTQ para vLLM) |

## Arquitectura y entrenamiento

El modelo base es lightonai/LightOnOCR-1B, de arquitectura mistral3 según la etiqueta de arquitectura del repositorio, y está diseñado para la tarea imagen-texto a texto (pipeline `image-text-to-text`). La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

La innovación técnica principal de esta versión es la cuantización W8A16 realizada con Intel AutoRound y exportada en formato GPTQ para vLLM. Según la model card, el codificador de visión de esta build ya está escalado para mantenerse dentro de rango en float16, de modo que no necesita el parche que sí requiere el modelo original en GPU sin soporte de bfloat16 (como la Tesla T4). Además, el modelo se puede combinar con un modelo borrador EAGLE-3 (Ashain/LightOnOCR-1B-EAGLE3) para decodificación especulativa con 3 tokens especulativos, lo que aporta la mayor parte de la ganancia de velocidad en escenarios de muchas páginas simultáneas.

## Capacidades

- OCR y extracción de texto de imágenes de documentos: páginas escaneadas, formularios y artículos.
- Comprensión de documentos con salida en texto, incluyendo fórmulas escritas en LaTeX.
- Localización de etiquetas y cajas delimitadoras: añadiendo la palabra `grounding` después de la imagen, el modelo devuelve etiquetas y bounding boxes en una escala de 0 a 1000.
- Conversación de un solo turno orientada a imagen: el uso recomendado es enviar la imagen de la página sin prompt de sistema.
- Modo de razonamiento desactivable mediante `enable_thinking: false` en los kwargs de la plantilla de chat.
- Decodificación especulativa compatible con EAGLE-3 a través de la configuración de vLLM.
- Capacidades multilingües: solo inglés según la etiqueta de idioma del repositorio.
- No se documentan capacidades de tool calling, uso de agentes ni audio.

## Casos de uso

- Digitalización de formularios escaneados: el modelo extrae el texto de formularios como los de FUNSD con un 97,00 % de palabras recuperadas, por lo que es adecuado para pipelines de captura de datos estructurados a partir de papel.
- Procesamiento de artículos científicos en PDF: convierte páginas de arXiv a texto, incluyendo fórmulas en LaTeX, con un 93,50 % de coincidencia frente al texto almacenado en el PDF.
- Despliegue en GPU de consumo: al ocupar 1,51 GiB de pesos en memoria, cabe en una RTX 3050 de portátil con 6 GB y permite OCR local sin infraestructura de centro de datos.
- Servicio de OCR por lotes con vLLM: con 16 páginas simultáneas alcanza 170 tokens/s en una Tesla T4 (formularios) y 132,3 tokens/s con el modelo borrador EAGLE-3 en páginas mixtas, adecuado para colas de digitalización masiva.
- Extracción con coordenadas para maquetación: usando la palabra `grounding` tras la imagen se obtienen etiquetas y cajas delimitadoras, útil para reconstruir la estructura de la página o para anotación automática de datasets.
- Migración desde el modelo original en hardware sin bfloat16: en una Tesla T4 con `--dtype float16` esta build funciona sin el desbordamiento que produce texto basura en el original, lo que la convierte en la opción recomendada para ese hardware.
- Aceleración de inferencia con decodificación especulativa: combinada con el borrador EAGLE-3 mejora de 1,2× a 1,7× el rendimiento global, útil cuando la latencia por página es crítica.

## Benchmarks y rendimiento

Los datos provienen de la model card. Salvo indicación contraria, se midieron en una Tesla T4 de 16 GB con vLLM 0.34.0, float16 y decodificación greedy, con las cachés de prefijo e imagen desactivadas.

| Metrica | Original | Esta build |
|---|---:|---:|
| Tamano de descarga | 2,01 GB | 1,61 GB |
| Pesos en memoria de GPU | 1,88 GiB | 1,51 GiB |

Exactitud (palabras encontradas, ignorando mayúsculas y puntuación):

| Test | Referencia | Original | Esta build |
|---|---|---:|---:|
| 149 formularios escaneados (FUNSD) | 22.073 palabras escritas por personas | 97,00 % | 97,00 % |
| Artículo arXiv de 10 páginas (2612.11687) | Texto almacenado en el PDF | 93,50 % | 93,50 % |

Velocidad en tokens por segundo (Tesla T4, float16):

| Paginas | Simultaneas | Original | Esta build | Esta build + borrador |
|---|---:|---:|---:|---:|
| 76 páginas mixtas | 1 | 54,4 | 60,0 (1,10×) | 91,7 (1,69×) |
| 76 páginas mixtas | 16 | 89,5 | 87,4 (0,98×) | 132,3 (1,48×) |
| Artículo arXiv | 1 | 58,8 | 66,2 (1,12×) | 95,9 (1,63×) |
| Artículo arXiv | 10 | 93,6 | 96,9 (1,03×) | 140,1 (1,50×) |
| 149 formularios | 16 | 165,7 | 170,0 (1,03×) | no medido |

Velocidad en tokens por segundo (RTX 3050 de portátil, 6 GB, bfloat16):

| Paginas | Simultaneas | Original | Esta build | Esta build + borrador |
|---|---:|---:|---:|---:|
| Artículo arXiv | 1 | 85,4 | 106,4 (1,25×) | 133,4 (1,56×) |
| 34 páginas mixtas | 8 | 166,4 | 195,2 (1,17×) | 205,7 (1,24×) |
| 40 formularios | 8 | 322,6 | 356,8 (1,11×) | 455,1 (1,41×) |

Estabilidad del texto (76 páginas mixtas frente al original):

| Comparacion | Paginas con texto identico |
|---|---:|
| El original consigo mismo, 16 páginas a la vez | 65 / 76 |
| Esta build | 56 / 76 |
| Esta build + borrador | 57 / 76 |

De las 20 páginas que difieren, 13 solo cambian en números de cajas delimitadoras (como máximo 7 en la escala 0-1000 del modelo) y en 6 cambian entre 1 y 17 palabras.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 1,51 GiB en memoria de GPU; hay que añadir la caché KV y las activaciones, por lo que el requisito total depende de la longitud de contexto y del número de secuencias simultáneas.
- GPU recomendadas: Tesla T4 de 16 GB (probada en float16) y RTX 3050 de portátil con 6 GB (probada en bfloat16). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, se ha probado en una RTX 3050 de portátil con 6 GB usando `--gpu-memory-utilization 0.80 --max-num-seqs 8`.
- Opciones de despliegue: vLLM, que es la librería declarada del repositorio. No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 60 y 170 tokens/s en Tesla T4 según el lote y el tipo de página; entre 106 y 455 tokens/s en la RTX 3050 según el lote y con el borrador EAGLE-3. Con el borrador, la mejora global es de 1,2× a 1,7×.
- Nota de precisión: en GPU sin bfloat16 (T4) hay que añadir `--dtype float16`; en ese caso el modelo original desborda y produce texto basura, mientras que esta build no necesita corrección.
- Limitación de recursos por prompt: el ejemplo de despliegue limita a una imagen por prompt (`--limit-mm-per-prompt '{"image": 1, "video": 0}'`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-1B (original) | no disponible | no disponible (el ejemplo de despliegue usa 8192) | 97,00 % en FUNSD; 93,50 % en artículo arXiv | Apache 2.0 | Hugging Face (lightonai/LightOnOCR-1B) |
| LightOnOCR-1B-W8A16-AutoRound-GPTQ (esta build) | no disponible | 8192 tokens (configuración de ejemplo) | 97,00 % en FUNSD; 93,50 % en artículo arXiv | Apache 2.0 | Hugging Face (Ashain/LightOnOCR-1B-W8A16-AutoRound-GPTQ) |
| LightOnOCR-1B-EAGLE3 (borrador) | no disponible | no disponible | No es un modelo de OCR independiente; es un borrador de decodificación especulativa | no disponible | Hugging Face (Ashain/LightOnOCR-1B-EAGLE3) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Riesgo de repetición: el modelo puede quedarse repitiendo una línea hasta alcanzar el límite de tokens, comportamiento que también presenta el original. Ocurrió en 1 de las 76 páginas mixtas, una ficha de producto con muchos valores cercanos.
- No es un fine-tune: es una copia cuantizada del modelo base y no está afiliada ni respaldada por LightOn.
- Idiomas: solo se declara inglés; no hay garantía de calidad en otros idiomas.
- Salida variable: al procesar 16 páginas simultáneas en lugar de una, el texto puede cambiar en algunas páginas debido a diferencias de redondeo que alteran tokens casi equiprobables; en la comparación frente al original, 20 de 76 páginas difirieron.
- Fórmulas y figuras: parte de las palabras ausentes en el artículo arXiv corresponden a símbolos de fórmulas escritos en LaTeX y a texto dentro de figuras.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de evaluación.
- Precisión numérica: en GPU sin bfloat16 es obligatorio usar `--dtype float16`; no se recomienda ejecutar el modelo original en float16 en ese hardware.
- Recuento de parámetros: el número de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Uso de la plantilla: el ejemplo recomienda enviar solo la imagen de la página, sin prompt de sistema, y desactivar el modo de razonamiento con `enable_thinking: false`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ashain/LightOnOCR-1B-W8A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-1B
- Modelo borrador EAGLE-3: https://huggingface.co/Ashain/LightOnOCR-1B-EAGLE3
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Dataset FUNSD (nielsr/funsd-layoutlmv3): https://huggingface.co/datasets/nielsr/funsd-layoutlmv3
- Artículo arXiv 2612.11687: https://arxiv.org/abs/2612.11687
- Artículo arXiv 2601.14251: https://arxiv.org/abs/2601.14251
