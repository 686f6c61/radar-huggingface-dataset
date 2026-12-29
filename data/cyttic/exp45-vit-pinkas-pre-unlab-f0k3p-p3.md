# cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3

## Resumen

exp45-vit-pinkas-pre-unlab-f0k3p-p3 es un modelo de reconocimiento de texto manuscrito histórico construido sobre una arquitectura Vision Transformer (ViT) con cabeza CTC, desarrollado por el usuario cyttic en el contexto de una serie de experimentos (denominada "Pinkas pilot", exp42). El modelo se entrena desde cero sobre un conjunto sintético propio, `cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k`, generado con un LLM, y se evalúa sobre páginas reales del dataset Pinkas (manuscritos hebreos históricos anotados).

Con 88.496.664 parámetros y un repositorio de apenas 0,4 GB en formato safetensors, el modelo está orientado a la transcripción línea a línea de manuscritos hebreos. Su relevancia radica en que explora el entrenamiento puramente sintético (pretrain from scratch) como alternativa a la dependencia de grandes corpus anotados reales en paleografía y HTR (Handwritten Text Recognition). El rendimiento reportado por el autor en el conjunto de desarrollo es de CER 0,3223 y WER 0,8706, lo que indica un modelo experimental y embrionario, no listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin cuantizaciones GGUF) |
| Idiomas soportados | no disponibles (el dataset de evaluación es hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de HTR moderno: un Vision Transformer procesa la imagen de una línea de texto y una cabeza CTC genera la secuencia de caracteres sin necesidad de alineación previa por token. Se trata de un entrenamiento desde cero (pretrain from scratch), sin inicialización desde un ViT preentrenado en ImageNet ni ajuste de un modelo base.

Los datos de entrenamiento provienen del conjunto sintético `cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k`, generado con un LLM sobre glifos hebreos ("pinkasglyph"). Durante el entrenamiento se aplicó aumento de datos (train-time augmentation, fichero `exp42_pinkas/pinkas_augment.py`) con una configuración denominada A1 rotation fold 0. La validación se realizó sobre páginas retenidas del dataset Pinkas (Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1), con una semilla fija (seed 42). No se documenta el número total de tokens ni la composición detallada del dataset en la información disponible.

## Capacidades

- Reconocimiento de texto manuscrito hebreo línea a línea mediante decodificación greedy sobre salidas CTC.
- Transcripción de documentos históricos (páginas del corpus Pinkas) con contraste estirado como preprocesado.
- Aprendizaje a partir de datos puramente sintéticos, lo que permite generar modelos específicos de dominio sin corpus anotados reales masivos.
- No se documenta soporte de tool calling, agentes, multimodalidad más allá de visión-a-texto, ni capacidades multilingües.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas de manuscritos (pinkas, registros comunitarios) a texto plano, sirviendo como primer paso en pipelines de digitalización de fondos documentales.
- Investigación en HTR con datos sintéticos: permite validar hasta qué punto un corpus generado con LLM puede sustituir anotaciones humanas en el entrenamiento de lectores CTC.
- Prototipado de preprocesados de imagen: su sensibilidad al contraste permiten estudiar técnicas de normalización (contrast-stretching) en documentos degradados.
- Cold-start para nuevos alfabetos o estilos: al entrenar desde cero sobre glifos sintéticos, se puede replicar el pipeline con otros alfabetos históricos (occidentales, árabes) si se dispone de un generador equivalente.
- Herramienta docente en paleografía: útil para clases y talleres donde se comparan aproximaciones sintéticas frente a modelos entrenados con datos reales.
- Benchmark experimental para métricas CER/WER en hebreo histórico: al publicar `dev_predictions.tsv` y `results.json`, sirve como referencia reproducible para comparaciones futuras.

## Benchmarks y rendimiento

El autor reporta métricas sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | Lineas | CER | WER |
|---|---|---|---|
| Dev (3 pagina, 108 lineas) | 108 | 0.3223 | 0.8706 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp32: ~354 MB de pesos (88,5 M × 4 bytes). En fp16/bf16: ~177 MB.
- Es viable en cualquier GPU consumer, incluso integradas, dado el tamaño reducido.
- GPU recomendadas: RTX 3060, RTX 4090, A100 o H100 para inferencia por lotes de alta concurrencia; el modelo no requiere VRAM específica destacable.
- Despliegue: compatible con PyTorch estándar y exportación a ONNX/TorchScript. No se publican cuantizaciones GGUF, por lo que llama.cpp/Ollama no están soportados de forma inmediata.
- Latencia y throughput: no disponibles; por el tamaño, se espera inferencia en decenas de milisegundos por línea en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables con resultados en HTR hebreo histórico. Modelos conocidos en la literatura como Kraken o Calamari son marcos generales; Transkribus es un servicio propietario; no hay datos del autor que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Modelo experimental con métricas bajas: un WER de 0,8706 implica que la mayoría de las palabras transcritas no coinciden exactamente con la referencia. No es apto para uso en producción sin revisión humana significativa.
- Entrenamiento sobre datos sintéticos: existe una brecha de dominio potencial respecto a manuscritos reales del corpus Pinkas, que sólo se ha medido de forma limitada (3 páginas, 108 líneas).
- Decodificación greedy: no se reportan resultados con beam search ni modelos de lenguaje para re-ranking, que suelen mejorar HTR.
- Sesgo y dominio restringido al hebreo histórico del corpus Pinkas; no hay evidencia de generalización a otros alfabetos, épocas o caligrafías.
- No se documentan idiomas soportados ni cobertura multilingüe.
- Riesgo de alucinación léxica inherente a CTC: puede producir secuencias plausibles pero incorrectas en líneas degradadas.
- Licencia MIT: permite uso comercial sin restricciones, pero los datos fuente (Pinkas Dataset, Zenodo 2019, CC-BY-4.0) requieren atribución en productos derivados.
- No se publican cuantizaciones; desplegar en entornos CPU edge requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL explícita en la información disponible.
- Conjunto sintético referenciado: `cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k` (no se proporciona URL en la información disponible).
