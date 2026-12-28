# guan-wang/EBFM-FineWeb-520M

## Resumen

EBFM-FineWeb-520M es un modelo de lenguaje de tipo energy-based (EBFM, *energy-based foundation model*) de la familia OpenEBFM, desarrollado por guan-wang junto con el equipo OpenEBFM (Datamllab). Se trata de un checkpoint de preentrenamiento de 477 millones de parámetros (etiquetado como "477M" en la configuración del modelo, aunque el repositorio del Hub se denomina 520M) entrenado sobre el conjunto FineWeb.

La peculiaridad del modelo es su arquitectura personalizada OpenEBFM (variante d20), una implementación propia que se exporta a formato compatible con Hugging Face Transformers bajo la tarea de `fill-mask` (masked language modeling), con una ventana de contexto de 2048 tokens y un vocabulario de 32768 tokens. No es un transformer estándar de tipo decoder causal, sino un modelo basado en energía enmascarado.

Es relevante por ser una de las primeras exportaciones prácticas y reproducibles de un modelo de lenguaje basado en energía de escala media, bajo licencia MIT, lo que permite experimentar con paradigmas alternativos al transformer autorregresivo clásico en tareas de enmascarado y puntuación de secuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenEBFM, implementación personalizada (variante d20), tipo energy-based language model enmascarado con 20 bloques |
| Parametros totales | 477.519.360 (etiqueta del autor: 477M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (entrenado sobre FineWeb, mayoritariamente inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más código remoto Python (`modeling_ebfm.py`, `configuration_ebfm.py`) |
| Dimension de embedding | 1280 |
| Cabezas de atencion | 10 |
| Vocabulario | 32768 tokens |
| Dataset de entrenamiento | FineWeb |
| Etapa | Pretraining |
| Tamano del repositorio | 6,1 GB |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura OpenEBFM, una variante propia de modelos de lenguaje basados en energía ("energy-based language model") con 20 bloques, dimensión de embedding de 1280 y 10 cabezas de atención. A diferencia de los transformers causales convencionales, el entrenamiento se enmarca en la tarea `fill-mask` (modelado enmascarado), coherente con un paradigma de puntuación energética de secuencias más que con una generación estrictamente autorregresiva. El checkpoint se exporta a Transformers mediante código remoto (`trust_remote_code=True`).

El entrenamiento corresponde a la fase de preentrenamiento sobre FineWeb, sin que se especifiquen en la model card el número de tokens vistos ni detalles de composición del dataset, ni si hubo fases posteriores de RLHF, DPO o instrucción. El informe técnico asociado (OpenESM, arXiv:2610.33005) describe el enfoque general de modelos guiados por energía escalables, pero los datos concretos de entrenamiento de este checkpoint no están disponibles en la información proporcionada.

## Capacidades

- Modelado de lenguaje enmascarado (`fill-mask`): predice tokens enmascarados en una secuencia dada, apto para puntuación de secuencias y probabilidad de completitudes.
- Puntuación energética de secuencias: al tratarse de un modelo basado en energía, puede asignar una función de energía/logits a secuencias completas, útil para reranking y evaluación de fluidez.
- Contexto de 2048 tokens: adecuado para documentos cortos y tareas de contexto moderado.
- Vocabulario de 32768 tokens con tokenizador propio serializado (`tokenizer.pkl`, basado en tiktoken).
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes ni razonamiento multi-paso.
- No se reporta soporte multilingüe explícito (dataset FineWeb mayoritariamente en inglés).
- No se reportan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Rellenado de huecos en texto (`fill-mask`): dada una frase con un token enmascarado, el modelo predice la completitud más probable; se usaría directamente con la API de `AutoModelForMaskedLM` para tareas de autocompletado no causal.
- Puntuación y reranking de candidatos de traducción o generación: al poder asignar logits/energía a secuencias, puede usarse como modelo de rescoring para ordenar hipótesis producidas por otros generadores.
- Detección de anomalías y calidad de texto: la energía asignada a una secuencia puede servir como señal para filtrar texto de baja calidad en pipelines de datos (FineWeb proviene de pipelines de filtrado web, por lo que hay afinidad con el dominio).
- Evaluación de fluidez y coherencia en datasets: puntuar secuencias enmascaradas para medir consistencia de corpus o modelos generativos en investigación de NLP.
- Investigación sobre modelos basados en energía: punto de partida reproducible (licencia MIT, 477M parámetros) para comparar arquitecturas energy-based frente a transformers causales en tareas enmascaradas.
- Experimentos de continuacion enmascarada en dominio web: al estar entrenado en FineWeb, funciona razonablemente en texto web en inglés, útil para prototipos de relleno de titulares o párrafos parciales.
- Base para fine-tuning de clasificación/MLM en dominios de nicho: con 477M parámetros y código abierto, permite adaptar el checkpoint a tareas específicas de enmascarado en recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,9 GB en fp16 (477M × 2 bytes) más overhead de activaciones y tokenizador; en fp32 unos ~3,8 GB. El repositorio ocupa 6,1 GB, lo que sugiere pesos en precisión superior (posiblemente fp32) junto con ficheros auxiliares.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; no requiere A100/H100 para inferencia puntual, pero conviene una GPU moderna (RTX 4090, A10, L4) para procesar lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con ≥4 GB (GTX 1650 4GB, RTX 3050, RTX 4060, RTX 3060, etc.) en fp16.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (opción oficial documentada). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y no hay conversión GGUF publicada.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFM-FineWeb-520M (este) | 477M | 2048 | fill-mask / energy-based | MIT | Hub, código remoto |
| BERT-base-uncased | 110M | 512 | fill-mask | Apache 2.0 | Hub |
| RoBERTa-base | 125M | 512 | fill-mask | MIT | Hub |
| ModernBERT-base | 149M | 8192 | fill-mask | Apache 2.0 | Hub |

La diferencia clave frente a los modelos MLM clásicos (BERT, RoBERTa, ModernBERT) es el paradigma basado en energía y la mayor escala (477M frente a 110-150M). Los tres modelos de referencia cuentan con amplia documentación de benchmarks y despliegue estándar en Transformers sin código remoto, mientras que EBFM requiere `trust_remote_code=True`. No hay datos públicos de benchmarks para EBFM-FineWeb-520M que permitan comparar rendimiento numérico.

## Limitaciones y advertencias

- Modelo solo de preentrenamiento: no está ajustado para instrucciones ni diálogo, por lo que no debe emplearse como asistente conversacional.
- Riesgo de alucinación y predicciones erróneas: al ser un modelo de enmascarado, sus predicciones reflejan el corpus FineWeb (texto web en inglés) y pueden incluir sesgos y contenidos de baja calidad.
- Idioma: no hay declaración de multilingüismo; el dominio esperado es inglés web. El comportamiento en castellano no está verificado.
- Requiere código remoto (`trust_remote_code=True`): ejecuta Python del repositorio del autor, con los riesgos de seguridad que implica en entornos de producción.
- Licencia MIT: permite uso comercial, pero no se aportan garantías ni información sobre la procedencia de los datos de entrenamiento (FineWeb) para cuestiones de copyright.
- Arquitectura personalizada: sin soporte estándar en motores de inferencia optimizados (vLLM, TensorRT-LLM), lo que limita el despliegue a Transformers en PyTorch.
- Sin variantes cuantizadas ni mediciones de latencia/throughput publicadas.
- Contexto limitado a 2048 tokens, inferior a modelos MLM modernos como ModernBERT (8192).
- Inconsistencia de nomenclatura: el repositorio y la model card se refieren indistintamente a 520M y 477M parámetros; conviene usar el dato de los metadatos del Hub (477.519.360) como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFM-FineWeb-520M
- Repositorio OpenEBFM (GitHub): https://github.com/datamllab/openebfm
- Informe técnico (Paper page): https://huggingface.co/papers/2610.33005
- arXiv: https://arxiv.org/abs/2610.33005
