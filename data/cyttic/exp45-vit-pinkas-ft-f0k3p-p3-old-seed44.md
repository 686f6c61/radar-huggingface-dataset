# cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-seed44

## Resumen

`exp45-vit-pinkas-ft-f0k3p-p3-old-seed44` es un modelo de reconocimiento de texto manuscrito (HWR/OCR) de la colección experimental del usuario `cyttic`, pensado para transcribir las líneas de los manuscritos históricos del dataset Pinkas. Se trata de un ajuste fino (finetune) de un modelo previo del mismo autor, `cyttic/exp45-vit-pinkas-pre-f0k3p-p3`, con la semilla 44 y 108 líneas reales de tres páginas de adaptación.

El modelo emplea un codificador de tipo Vision Transformer (ViT) con decodificación CTC: la imagen de la línea manuscrita entra por el ViT y la salida se alinea directamente con la secuencia de caracteres mediante Connectionist Temporal Classification, sin mecanismo de atención autorregresivo. El checkpoint contiene 88.496.664 parámetros en formato safetensors y ocupa 0,4 GB en el repositorio.

Su relevancia es acotada pero concreta: documenta un experimento reproducible de ajuste fino de bajo recurso sobre manuscritos históricos en hebreo antiguo (Pinkas), con métricas de desarrollo publicadas (CER 0,2970; WER 0,7908). Es relevante como referencia metodológica para quienes trabajan en reconocimiento de escritura histórica con presupuesto de datos muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de líneas manuscritas |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen por línea; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible en metadatos; dominio de entrenamiento: hebreo histórico (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC basado en ViT: procesa la imagen de una línea de texto manuscrito y emite una secuencia de caracteres mediante alineamiento CTC. Deriva de `cyttic/exp45-vit-pinkas-pre-f0k3p-p3` y se ha ajustado con la configuración `ft_f0k3p_P3_old_s44` (semilla 44) sobre 108 líneas reales extraídas de tres páginas de adaptación del corpus Pinkas.

El entrenamiento incluyó aumentación de datos activada, definida en `exp42_pinkas/pinkas_augment.py`, con una rotación del tipo A1 plegado 0. Las páginas retenidas (held-out) fueron pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1, y el conjunto de desarrollo se compuso de tres páginas (108 líneas) con estiramiento de contraste y decodificación greedy. No se indica en la información disponible el número de tokens de entrenamiento (no aplica en un modelo de visión) ni si se emplearon técnicas de refinamiento como DPO o RLHF, que no constan.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea en imágenes de documentos históricos (dominio Pinkas).
- Transcripción de manuscritos en hebreo histórico, según el corpus de entrenamiento (no confirmado en metadatos).
- Decodificación CTC greedy sobre las puntuaciones del ViT.
- Robustez parcial a rotaciones y variaciones de contraste gracias a la aumentación de entrenamiento incluida.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión general de imágenes naturales ni audio.
- No se ha verificado capacidad multilingüe fuera del dominio de los manuscritos Pinkas.

## Casos de uso

- Digitalización de registros de la comunidad judía (Pinkas): transcribir líneas manuscritas página a página para construir ediciones digitales consultables, aprovechando que el modelo está ajustado específicamente sobre ese corpus.
- Investigación en humanidades digitales: generar transcripciones preliminares de manuscritos históricos que investigadores puedan corregir manualmente, reduciendo el coste de transcripción.
- Evaluación de métodos de bajo recurso: servir como línea base reproducible (108 líneas de adaptación, semilla 44) para comparar estrategias de ajuste fino en OCR histórico.
- Pipeline de preprocesado documental: integrar el lector CTC en un flujo que recorte líneas de manuscritos y las transcriba secuencialmente antes de aplicar corrección lingüística posterior.
- Recuperación de información en archivos: indexar transcripciones aproximadas para permitir búsquedas sobre colecciones manuscritas no digitalizadas previamente.
- Benchmark interno de infraestructura: modelo de 88,5 M de parámetros y 0,4 GB que permite validar despliegues de inferencia de imagen (GPU o CPU) y medir latencia por línea en entornos modestos.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, decodificacion greedy) | CER | 0.2970 |
| Dev (3 paginas, 108 lineas, contraste estirado, decodificacion greedy) | WER | 0.7908 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35-0,4 GB en fp32 para los 88,5 M de parámetros, más el coste de las activaciones de imagen por línea; el peso del checkpoint es de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; incluso GPU de gama de entrada (GTX 1650, RTX 3050) o inferencia en CPU.
- Cabe en GPU de consumo: sí, ampliamente, incluidas RTX 4090, RTX 3090 y modelos de gama baja.
- Opciones de despliegue: PyTorch (`AutoModel`/`transformers` o el código del autor, si está publicado) para exportar a ONNX; no hay variantes GGUF, vLLM ni TGI publicadas.
- Latencia y throughput: no disponible en la información proporcionada; se espera baja por línea dado el tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-seed44` | 88,5 M | imagen de línea | MIT | Hugging Face (0 descargas, 0 likes) |
| `cyttic/exp45-vit-pinkas-pre-f0k3p-p3` | no disponible | imagen de línea | no disponible | Hugging Face (modelo base del finetune) |
| Modelos ViT+CTC genéricos (p. ej. TrOCR) | ~60-334 M | imagen de línea | no disponible | no disponible en la información proporcionada |

No se dispone de una comparativa cuantitativa fiable: no hay resultados de benchmarks publicados de este checkpoint frente a alternativas, ni datos de modelos comparables en la información facilitada.

## Limitaciones y advertencias

- Modelo muy especializado: ajustado sobre 108 líneas de tres páginas del corpus Pinkas; la generalización fuera de ese dominio (otros manuscritos, tipografías o idiomas) es previsiblemente pobre.
- Métricas de desarrollo no altas: CER 0,2970 y WER 0,7908, por lo que las transcripciones requieren revisión humana antes de su uso final.
- Riesgo de alucinación de caracteres: los modelos CTC pueden emitir secuencias incorrectas en regiones de imagen borrosas o con artefactos; no hay puntuación de confianza documentada.
- Sesgo de dominio: el vocabulario y las convenciones ortográficas provienen del hebreo histórico de Pinkas; los metadatos no declaran idiomas, por lo que no se garantiza soporte multilingüe.
- Licencia MIT: permisiva para uso comercial, pero el corpus de entrenamiento (Pinkas Dataset, Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0) impone atribución; conviene revisar la combinación de licencias en productos derivados.
- Sin pipeline declarado en el Hub: no hay `pipeline_tag` ni documentación de inferencia estándar, lo que añade fricción para reutilizarlo.
- Señales de proyecto experimental: 0 descargas, 0 likes, creado y actualizado el 29 de diciembre de 2026; no hay historial de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-seed44
- Modelo base del finetune: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-f0k3p-p3
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3351771 (enlace de referencia del corpus; no incluido en la información proporcionada)
- Archivos del repositorio: model.safetensors, results.json, dev_predictions.tsv, log de entrenamiento (en la raíz del repo de Hugging Face)
