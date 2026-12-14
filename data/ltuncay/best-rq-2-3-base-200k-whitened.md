# ltuncay/BEST-RQ-2.3-base-200k-whitened

## Resumen

BEST-RQ-2.3-base-200k-whitened es un codificador de audio auto-supervisado desarrollado por Ludovic Tuncay (usuario `ltuncay` en Hugging Face), basado en la familia BEST-RQ-2. Se trata de un modelo ViT-B (Vision Transformer Base adaptado a espectrogramas de audio) que produce embeddings de audio de 768 dimensiones, tanto a nivel de frame como de clip, a partir de audio mono a 16 kHz. El modelo se entrena con el objetivo BEST-RQ (BERT-based Speech pre-Training with Random-projection Quantizer) y se distribuye como extractor de características, no como modelo generativo.

El modelo ha sido entrenado durante 200.000 pasos de optimizador sobre una mezcla que muestrea en expectativa un 80% de YT-Temporal-1B y un 20% de AudioSet, con enmascaramiento de parches del 80% y un codebook esférico de e-means de 8.192 entradas. La variante "whitened" aplica transformaciones de blanqueo separadas (fitted sobre datos balanceados de AudioSet) para frames y clips, lo que la diferencia de la extracción nativa sin blanquear.

Es relevante para desarrolladores que necesitan representaciones de audio de propósito general para tareas downstream (clasificación, retrieval, segmentación, diarización) sin reentrenar desde cero. Con 86,87 millones de parámetros y un repositorio de 0,3 GB, es un modelo ligero y desplegable en hardware modesto, aunque requiere `trust_remote_code=True` por incluir código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B (Vision Transformer Base) adaptado a audio, preentrenamiento auto-supervisado BEST-RQ |
| Parametros totales | 86.870.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio mono a 16 kHz; tamaño de ventana no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto; idioma no aplica directamente) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embeddings | 768 (frame y clip) |
| Entrada | audio mono, 16 kHz |
| Codebook | e-means esferico de 8.192 entradas |
| Pasos de entrenamiento | 200.000 (10% final con cosine decay) |

## Arquitectura y entrenamiento

El modelo emplea un codificador ViT-B que opera sobre representaciones de audio (espectrogramas) divididas en parches, con enmascaramiento aleatorio del 80% de los parches durante el preentrenamiento. El objetivo BEST-RQ consiste en predecir, en las posiciones enmascaradas, los índices discretos asignados por un cuantizador de proyección aleatoria con un codebook esférico de e-means de 8.192 entradas. Este enfoque evita la necesidad de un tokenizador entrenado y es computacionalmente más eficiente que objetivos tipo wav2vec 2.0 con quantizer aprendido.

Los datos de entrenamiento combinan YT-Temporal-1B (80% en expectativa) y AudioSet (20% en expectativa). El entrenamiento se prolongó 200.000 pasos de optimizador, con los últimos 10% de pasos aplicando decaimiento coseno. La innovación principal de esta variante es la aplicación de blanqueo (whitening): transformaciones lineales ajustadas por separado sobre frames y clips usando datos balanceados de AudioSet, con el objetivo de mejorar la isotropía de las representaciones. La model card advierte explícitamente que el pooler_output (clip) debe usarse para características de clip y que promediar frames blanqueados produce un resultado distinto.

## Capacidades

- Extracción de embeddings de audio a nivel de frame (last_hidden_state) y de clip (pooler_output), ambos de 768 dimensiones.
- Procesamiento de audio mono a 16 kHz mediante AutoFeatureExtractor.
- Representaciones de propósito general útiles para tareas downstream sin fine-tuning específico.
- Preentrenamiento auto-supervisado que no requiere etiquetas durante la fase de representación.
- Soporte de inferencia en lote (batch) mediante PyTorch y transformers.
- No es un modelo generativo: no produce texto, transcripciones ni descripciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no aplica).
- Capacidades multilingües: no aplica (modelo de audio, no de texto).

## Casos de uso

- Clasificación de eventos sonoros: usar los embeddings de clip como entrada a un clasificador lineal o MLP entrenado sobre AudioSet o un dataset propio; el blanqueo mejora la separabilidad de clases.
- Recuperación de audio por similitud (audio retrieval): indexar embeddings de clip en una base vectorial para búsqueda por similitud entre fragmentos de audio.
- Segmentación temporal de audio: emplear los embeddings de frame (last_hidden_state) para detectar cambios de evento o actividad a lo largo del tiempo con un modelo secuencial ligero.
- Detección de voz y actividad (VAD) como característica auxiliar: los embeddings de frame pueden alimentar un clasificador binario de voz/no voz tras un fine-tuning mínimo.
- Diarización de hablantes: combinar embeddings de frame con clustering (por ejemplo, spectral clustering) para agrupar segmentos por hablante, dado que el modelo captura información acústica de bajo nivel.
- Preentrenamiento de modelos downstream: usar el codificador como inicialización congelada o con fine-tuning parcial para tareas de audio con pocos datos etiquetados.
- Análisis de contenido multimedia a escala: extraer embeddings de grandes volúmenes de audio de YouTube (dominio de YT-Temporal-1B) para clustering temático o deduplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-1 GB en fp32 para los 86,87 M de parámetros, más memoria para activaciones según la longitud del audio de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 y GPUs integradas modernas son suficientes.
- Cabe en GPU de consumo: sí, en todas las GPU consumer con 4 GB o más de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: transformers con PyTorch y torchaudio (requerido por el código personalizado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un extractor de características de audio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: requiere `trust_remote_code=True` y versiones compatibles de PyTorch y torchaudio según requirements.txt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEST-RQ-2.3-base-200k-whitened | 86,87 M | audio 16 kHz mono | BEST-RQ con blanqueo | MIT | Hugging Face |
| wav2vec 2.0 Base | ~95 M | audio 16 kHz | wav2vec 2.0 (quantizer aprendido) | MIT / Apache-2.0 (según checkpoint) | Hugging Face |
| HuBERT Base | ~95 M | audio 16 kHz | HuBERT (clustering iterativo) | MIT | Hugging Face |
| WavLM Base | ~94 M | audio 16 kHz | wav2vec 2.0 + denoising | MIT | Hugging Face |

La comparación con wav2vec 2.0, HuBERT y WavLM se basa en la categoría (codificadores de audio auto-supervisados de tamaño base); no se dispone de resultados de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- No es un modelo generativo: no transcribe, traduce ni describe audio; solo produce embeddings.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; revisar y fijar el commit antes de usar en producción.
- Dependencia estricta de versiones compatibles de PyTorch y torchaudio; desajustes pueden romper la inferencia.
- El blanqueo está ajustado sobre AudioSet; su comportamiento en dominios muy distintos (música, audio médico, ruido industrial) puede degradarse.
- La model card advierte que promediar frames blanqueados no equivale al pooler_output de clip; usar la salida correcta según la tarea.
- Sesgos conocidos: no documentados explícitamente, pero la mezcla de entrenamiento (YT-Temporal-1B y AudioSet) puede infrarrepresentar ciertos idiomas, acentos o tipos de audio.
- Riesgo de alucinación: no aplica en sentido generativo, pero los embeddings pueden no capturar información semántica fina en dominios fuera de distribución.
- Licencia MIT permite uso comercial, pero el código personalizado y las dependencias deben auditarse por separado.
- Sin descargas ni likes en el Hub en el momento de la consulta: ecosistema de validación limitado.

## Enlaces

- Hugging Face: https://huggingface.co/ltuncay/BEST-RQ-2.3-base-200k-whitened
- Repositorio de recetas y resultados: https://github.com/LudovicTuncay/audio-embeddings
- Colección BEST-RQ-2 family: https://huggingface.co/collections/ltuncay/best-rq-2-family-6aad761396dfe31da48ff91a
- Paper original BEST-RQ-2: https://arxiv.org/abs/2606.30700
