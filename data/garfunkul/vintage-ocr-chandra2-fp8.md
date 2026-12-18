# garfunkul/vintage-ocr-chandra2-fp8

## Resumen

`garfunkul/vintage-ocr-chandra2-fp8` es un repositorio de despliegue para OCR de libros antiguos (pre-1930) que empaqueta el verificador Chandra 2 de Datalab en cuantización FP8 dinámica junto con dos cabezas de decodificación especulativa: un cabezal EAGLE-3 entrenado específicamente sobre las salidas de Chandra y un drafter DFlash de difusión por bloques. El modelo subyacente es un lector de 9B basado en Qwen3.5, según la model card, cuantizado a FP8 y servido con vLLM 0.35.0.

El valor diferencial del repositorio no es el modelo base sino la receta de servicio completa: incluye los pesos del verificador, los checkpoints de los drafters, el runbook con los flags exactos de vLLM y las métricas medidas de latencia y aceptación. La decodificación especulativa reduce el tiempo por página de 0,247–0,264 s a 0,1785–0,1815 s (1,31–1,45× de aceleración) en RTX PRO 6000 con 64 páginas en vuelo, manteniendo la fidelidad de texto dentro de la banda de ruido del decodificado normal.

Es relevante ahora porque demuestra una técnica de producción poco documentada: entrenar un cabezal especulativo sobre las salidas reales del verificador en el dominio objetivo (páginas de libros antiguos) y medir la aceptación de tokens como métrica de calidad, en lugar de reutilizar drafters genéricos. El repositorio está marcado como privado por el autor y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (verificador de 9B); cabezal EAGLE-3 y drafter DFlash como modelos auxiliares |
| Parametros totales | 9B (verificador, según la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la receta de servicio usa `--max-model-len 10000` |
| Tipos de cuantizacion | FP8 dinámica (verificador) |
| Idiomas soportados | en, de, fr, la |
| Licencia | openrail (OpenRAIL-M de Datalab para Chandra 2; los drafters se liberan bajo los mismos términos) |
| Formato de pesos | safetensors; checkpoints EAGLE-3 en formato `speculators`; DFlash con `config.native.json` |

## Arquitectura y entrenamiento

El verificador es Chandra 2 de Datalab, un lector OCR de 9B basado en Qwen3.5 según la model card, cuantizado a FP8 dinámica. El repositorio incluye un espejo de `dangvansam/chandra-ocr-2-FP8-dynamic` en el directorio `verifier/`. La receta de servicio usa `--mamba-ssm-cache-dtype float16`, lo que sugiere componentes de tipo SSM/Mamba en la arquitectura base, aunque la model card no detalla la composición exacta de capas.

El cabezal EAGLE-3 se entrenó durante 5 épocas con `vllm-project/speculators` (lr 1e-4, vocabulario del drafter de 32k) sobre 19.600 páginas de libros pre-1930 (2.800 volúmenes de Internet Archive × 8 hojas a 1.540 px), usando como objetivos las salidas greedy de Chandra bajo la receta de producción exacta. El drafter DFlash se inicializó desde `z-lab/Qwen3.5-4B-DFlash` y se entrenó 2 épocas (lr 1e-4, bloque 16, capas auxiliares 2, 6, …, 30); la época 1 fue la de mejor pérdida de validación. La model card documenta una discrepancia de causalidad en vLLM 0.35: el servidor aplica máscara causal a todas las capas del drafter DFlash mientras el entrenamiento mantiene bidireccional la capa de atención completa; el script `e13_native_config.py` genera un directorio con la configuración nativa que restaura la máscara de entrenamiento (+4 % de tokens aceptados por draft en Chandra, +14 % en el modelo de 0,8B).

## Capacidades

- OCR de documentos y libros antiguos con salida de layout (`ocr_layout` prompt del paquete `chandra`).
- Reconocimiento multilingüe en inglés, alemán, francés y latín.
- Decodificación especulativa con EAGLE-3 (k=5) y DFlash (7 drafts), con 73 % de tokens de draft aceptados en el caso EAGLE-3.
- Procesamiento de imágenes con control de resolución vía `min_pixels`/`max_pixels` (3.136 a 6.291.456 píxeles) y preprocesado `scale_to_fit`.
- Servicio por lotes de alto rendimiento: 64 secuencias en vuelo con `--max-num-seqs 64` y prefix caching.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión general más allá del OCR.

## Casos de uso

- Digitalización masiva de libros pre-1930: el pipeline sirve 64 páginas en paralelo a ~0,18 s/página en RTX PRO 6000, lo que permite procesar volúmenes completos de Internet Archive en minutos con fidelidad de texto medida (distancia mediana normalizada de 0,004 respecto al decodificado normal).
- Re-OCR de corpus históricos en latín y alemán: el modelo cubre los cuatro idiomas del corpus (en, de, fr, la) con un prompt de layout específico para páginas de libro antiguo.
- Extracción de layout estructurado: el prompt `ocr_layout` devuelve la estructura de la página, útil para indexar contenido en bases de datos de humanidades digitales.
- Servicio de OCR con requisitos de latencia estrictos: la aceleración de 1,31–1,45× con EAGLE-3 reduce el coste por página en flotas de GPU consumer (RTX 5090: 0,312 s/página en decodificado normal).
- Investigación en decodificación especulativa: el repositorio incluye checkpoints, logs, métricas de aceptación y scripts de corrección de máscara causal, lo que lo convierte en un banco de pruebas reproducible para comparar EAGLE-3 frente a DFlash en un dominio real.
- Evaluación de cuantización FP8 en OCR: permite medir el impacto de FP8 dinámica sobre la fidelidad de transcripción frente a los pesos originales de Chandra 2.

## Benchmarks y rendimiento

Métricas medidas por el autor en páginas held-out de la misma distribución de libros, segundos por página con 64 páginas en vuelo:

| Decoder | RTX PRO 6000 (s/página) | Aceleración | Tokens confirmados/paso | Notas |
|---|---:|---:|---:|---|
| Plain | 0,247–0,264 | 1,0 | 1 | 0,312 s/página en RTX 5090 |
| EAGLE-3 head, k=5 | 0,1785–0,1815 | 1,31–1,45 | 4,65 | 73 % de tokens de draft aceptados; 1,51× en H100 con k=3 |
| DFlash drafter, 7 drafts | 0,1778 | 1,48 | 5,74 | Empata con el cabezal (1,02×); con 15 drafts baja a 0,201 s/página |

Fidelidad de texto: ambos drafters se mantienen dentro de la banda de ruido del batching del decodificado normal (distancia mediana normalizada 0,004; ~6 % de páginas por encima de 0,10 frente a un control plain-vs-plain del 6,0 %). Calidad de Chandra sobre estos libros: distancia mediana de contenido frente a gold frontier de 1,2 % en páginas limpias y 4,2–7,3 % en celdas difíciles (REVIEW2_HARD).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Verificador de 9B en FP8: el repositorio completo ocupa 12,0 GB, por lo que la VRAM de inferencia se sitúa en torno a 10–12 GB para pesos más caché KV, sin cifra oficial publicada.
- GPU recomendadas por el autor: RTX PRO 6000 y RTX 5090 (receta de producción); también medido en H100 (1,51× con EAGLE-3 a k=3).
- Cabe en GPU consumer de gama alta (RTX 5090, 32 GB); no se documenta funcionamiento en GPUs de 16 GB o menos.
- Despliegue: vLLM 0.35.0 con `--speculative-config` para EAGLE-3 o DFlash, `--enable-prefix-caching`, `--mamba-ssm-cache-dtype float16` y `--gpu-memory-utilization 0.90`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia medida: 0,1785–0,1815 s/página en RTX PRO 6000 con EAGLE-3 y 64 secuencias concurrentes; 0,312 s/página en RTX 5090 con decodificado normal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| garfunkul/vintage-ocr-chandra2-fp8 | 9B (verificador) + drafters | max-model-len 10000 en receta | 0,18 s/página con EAGLE-3 en RTX PRO 6000 | OpenRAIL-M | Repo privado, 0 descargas |
| datalab-to/chandra-ocr-2 (base) | 9B | no disponible | Referencia de calidad del repo (1,2 % distancia en páginas limpias) | OpenRAIL-M | Público en Hugging Face |
| dangvansam/chandra-ocr-2-FP8-dynamic | 9B en FP8 | no disponible | Verificador espejo sin drafters | OpenRAIL-M | Público en Hugging Face |
| z-lab/Qwen3.5-4B-DFlash | 4B | no disponible | Drafter genérico, no entrenado en OCR de libros antiguos | no disponible | Público en Hugging Face |

## Limitaciones y advertencias

- El repositorio está marcado como privado por el autor y registra 0 descargas y 0 likes; la disponibilidad efectiva de los pesos no está garantizada.
- El cabezal EAGLE-3 se entrenó con un prompt y un preprocesado exactos (PNG tras `scale_to_fit`, prompt `ocr_layout`, temperature 0, top_p 0,1, max_tokens 2.500–4.000); cualquier variación de prompt o entrada JPEG reduce la tasa de aceptación.
- La discrepancia de causalidad de DFlash en vLLM 0.35 exige generar un directorio con `e13_native_config.py`; servir el checkpoint directamente degrada la aceptación.
- Los drafters se entrenaron con salidas de Chandra para investigación no comercial y se liberan bajo OpenRAIL-M por precaución; las restricciones de uso de OpenRAIL-M aplican al verificador y a los derivados.
- Idiomas limitados a en, de, fr y la; no se documenta soporte para español ni otras lenguas.
- No hay benchmarks estándar publicados; las métricas son específicas del dominio de libros pre-1930.
- Riesgo de alucinación en celdas difíciles documentado por el propio autor: 4,2–7,3 % de distancia de contenido frente a gold frontier en celdas difíciles.
- La cuantización FP8 dinámica puede introducir degradación de fidelidad no cuantificada frente a los pesos originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/garfunkul/vintage-ocr-chandra2-fp8
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Verificador FP8 espejo: https://huggingface.co/dangvansam/chandra-ocr-2-FP8-dynamic
- Drafter DFlash de partida: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Herramienta de entrenamiento de drafters: https://github.com/vllm-project/speculators
