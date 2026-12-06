# Anya23/udm_mbart_sft_ocr_sents_v1

## Resumen

El modelo `Anya23/udm_mbart_sft_ocr_sents_v1` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario Anya23, construido sobre el modelo base `facebook/mbart-large-50-many-to-many-mmt`. Se trata, por tanto, de un ajuste fino ligero sobre un transformer encoder-decoder multilingüe de gran cobertura idiomática, orientado por el nombre del repositorio a tareas de traducción o procesamiento de frases procedentes de OCR (reconocimiento óptico de caracteres). El nombre sugiere un ajuste supervisado (SFT) sobre oraciones extraídas por OCR, probablemente para un idioma ugrofinesa como el udmurto (prefijo "udm").

El modelo base mbart-large-50-many-to-many-mmt es un transformer encoder-decoder de aproximadamente 610 millones de parámetros, entrenado por el equipo de Facebook AI (Meta) para traducción automática multilingüe entre 50 idiomas. El adaptador LoRA publicado ocupa unos 0,1 GB en el repositorio, lo que es coherente con un conjunto de pesos de bajo rango sobre un modelo de ese tamaño.

La relevancia de esta ficha es limitada por la escasez de documentación: la model card es una plantilla sin completar, no hay métricas publicadas, ni licencia declarada, ni idiomas especificados, ni descargas o interacciones registradas. Se trata de un artefacto de investigación de nicho, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (base: mBART-large-50) con adaptador LoRA |
| Parametros totales | No disponible (modelo base ~610 M; el adaptador LoRA añade un número no especificado de parámetros de bajo rango) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base mBART-large-50 admite hasta 1024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo base soporta 50 idiomas, pero el adaptador no declara cuáles cubre) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se apoya en la arquitectura del modelo base `facebook/mbart-large-50-many-to-many-mmt`, un transformer encoder-decoder con atención completa, preentrenado con objetivos de denoising multilingüe (mBART) y ajustado para traducción many-to-many entre 50 idiomas. Sobre esa base, el autor aplica un ajuste fino con PEFT (versión 0.21.2 declarada en la model card) mediante LoRA, lo que congela los pesos originales e introduce matrices de bajo rango entrenables en las capas de atención.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del corpus OCR, si hubo etapas de RLHF o DPO, ni los hiperparámetros utilizados. La model card es una plantilla estándar de Hugging Face sin rellenar en todas sus secciones (descripción, datos, procedimiento, evaluación). El único dato técnico concreto es la mención a PEFT 0.21.2 y la referencia genérica al paper de LoRA (arXiv:1910.09700) en las etiquetas.

## Capacidades

- Traducción automática multilingüe heredada del modelo base mBART-large-50 (hasta 50 idiomas), aunque el adaptador no declara explícitamente qué pares cubre.
- Procesamiento de frases procedentes de OCR, según indica el nombre del repositorio, presumiblemente para normalización, corrección o traducción de texto extraído de imágenes.
- Generación de texto condicionada (seq2seq), propia de un encoder-decoder.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara modo thinking, visión ni audio.
- Capacidades multilingües: no disponibles a nivel de adaptador; el modelo base sí es multilingüe.

## Casos de uso

- Traducción de texto extraído por OCR: el adaptador podría emplearse para traducir frases reconocidas ópticamente en documentos escaneados, aprovechando la base mBART para pares de idiomas con poco corpus paralelo.
- Normalización de transcripciones OCR: corrección de errores típicos de OCR (caracteres confundidos, espaciado) antes de alimentar un pipeline de traducción o indexación.
- Digitalización de documentos históricos o de baja calidad: preprocesado de texto OCR en idiomas minoritarios, si el adaptador fue entrenado para ello (no confirmado).
- Investigación en adaptadores de bajo rango: servir como ejemplo reproducible de ajuste LoRA sobre mBART-large-50 para experimentos académicos.
- Prototipado de pipelines de traducción de bajo coste: al ser un adaptador de 0,1 GB, permite experimentar sin desplegar el modelo completo en múltiples variantes.
- Evaluación comparativa de adaptadores PEFT: útil para estudiar el efecto del ajuste SFT sobre frases OCR frente al modelo base sin ajustar.

En todos los casos, la idoneidad real no puede confirmarse sin métricas ni documentación del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa ~0,1 GB, pero requiere cargar el modelo base mBART-large-50 (~610 M de parámetros). En fp16, el modelo base necesita del orden de 1,2-1,5 GB de VRAM; en fp32, unos 2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 no son necesarias para este tamaño, pero aceleran el throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el modelo base); conversión a GGUF para llama.cpp u Ollama no está documentada para este adaptador; TGI y vLLM requerirían fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Anya23/udm_mbart_sft_ocr_sents_v1 | Base ~610 M + LoRA | No disponible | No disponible | Hugging Face (0 descargas) |
| facebook/mbart-large-50-many-to-many-mmt | ~610 M | 1024 tokens | MIT (según el modelo base) | Hugging Face, ampliamente usado |
| Helsinki-NLP/opus-mt-* | ~70-300 M | 512 tokens | Apache 2.0 / CC-BY 4.0 (variable) | Hugging Face, muy extendido |
| facebook/nllb-200-distilled-600M | ~600 M | 1024 tokens | CC-BY-NC 4.0 | Hugging Face |

La comparación es aproximada: no hay datos de rendimiento del adaptador para contrastar. El modelo base mBART-large-50 y NLLB-200 son las alternativas naturales para traducción multilingüe de tamaño similar; los modelos OPUS-MT son más ligeros y especializados por par de idiomas.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo elevado de alucinación y de traducciones incorrectas, especialmente en idiomas de bajos recursos, al no haber métricas publicadas.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; el modelo base mBART-large-50 es MIT, pero el adaptador no hereda necesariamente esa licencia.
- El adaptador no especifica qué idiomas cubre; asumir cobertura multilingüe completa es arriesgado.
- Sin descargas ni likes, no hay evidencia de uso comunitario ni validación externa.
- El nombre sugiere un dominio muy específico (OCR en udmurto), lo que limita su aplicabilidad general.
- No hay información sobre el contexto efectivo tras el ajuste; podría diferir del modelo base.
- Para producción, se recomienda validar el adaptador contra el modelo base en el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Anya23/udm_mbart_sft_ocr_sents_v1
- Modelo base: https://huggingface.co/facebook/mbart-large-50-many-to-many-mmt
- Paper de LoRA (referenciado en las etiquetas): https://arxiv.org/abs/1910.09700
- Paper de mBART (referencia del modelo base): https://arxiv.org/abs/2001.08210
- Documentación de PEFT: https://huggingface.co/docs/peft
