# cyttic/exp42-ctc-b3-p0ft-k1p

## Resumen

`exp42-ctc-b3-p0ft-k1p` es un modelo de reconocimiento de texto manuscrito (HWR/OCR) basado en Vision Transformer con cabecera CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un experimento de ajuste fino (run `b3_k1_s42`, semilla 42) derivado de `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, entrenado con 12 líneas reales del corpus Pinkas (documentos manuscritos históricos sefardíes) procedentes de una página de adaptación.

El modelo resuelve el problema de lectura automática de manuscritos históricos en hebreo/escritura cursiva sefardí, un dominio de baja disponibilidad de datos anotados donde los modelos genéricos de OCR rinden mal. Su relevancia radica en que documenta un intento de adaptación de dominio con muy pocas líneas etiquetadas y publica métricas de desarrollo explícitas (CER 0,5890 y WER 1,0258 en 3 páginas, 108 líneas), lo que permite evaluar la viabilidad del enfoque.

Los pesos suman 87.279.756 parámetros (formato safetensors, repositorio de 0,3 GB). No se declara pipeline, idiomas soportados ni tipo de cuantización en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC ("vit CTC reader") |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada por imagen de línea/página) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es manuscrito histórico tipo Pinkas, escritura hebrea cursiva) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema de un lector CTC sobre Vision Transformer: la imagen de la línea o página se codifica con un ViT y se decodifica secuencialmente mediante Connectionist Temporal Classification, sin necesidad de alineamiento carácter a carácter. Es un ajuste fino del checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, del que hereda el backbone y el vocabulario de salida.

El entrenamiento de este run concreto (`b3_k1_s42`, semilla 42) utiliza 12 líneas reales del corpus Pinkas sobre 1 página de adaptación. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). No se documenta en la información disponible el número total de tokens, la composición completa del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en modelos CTC de OCR). Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito (OCR/HWR) sobre imágenes de líneas o páginas, mediante decodificación CTC codiciosa (greedy).
- Lectura de manuscritos históricos del dominio Pinkas (documentos sefardíes en escritura hebrea cursiva).
- Adaptación de dominio con pocas muestras etiquetadas (12 líneas en este run).
- Evaluación reproducible: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles según los metadatos.

## Casos de uso

- Digitalización de archivos históricos sefardíes: transcripción automática de páginas de libros de registro (pinkasim) para construir corpus consultables, aprovechando que el modelo está ajustado al dominio Pinkas.
- Procesamiento por lotes de colecciones manuscritas: integración en un pipeline de OCR que segmenta páginas en líneas y pasa cada recorte al modelo para generar transcripciones preliminares revisables por paleógrafos.
- Investigación en HWR de baja recursos: uso del checkpoint como línea base reproducible para experimentos de adaptación de dominio con pocas líneas etiquetadas, comparando frente a `exp39-ctc-human10bi-hhdgeom-llmgen-50k`.
- Extracción de metadatos en proyectos de humanidades digitales: localización de nombres, fechas o importes en transcripciones preliminares para indexación y búsqueda.
- Evaluación comparativa de decodificadores CTC: el modelo permite medir CER/WER con decodificación greedy sobre el conjunto de desarrollo publicado (3 páginas, 108 líneas) y contrastar variantes de preprocesado como el estirado de contraste (*contrast-stretched*).
- Prototipado académico de lectura de manuscritos: validación de enfoques ViT+CTC antes de invertir en anotación a mayor escala, dado el bajo coste de adaptación observado (12 líneas).

## Benchmarks y rendimiento

Métricas de desarrollo publicadas por el autor (3 páginas, 108 líneas, preprocesado con estirado de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,5890 |
| WER (Word Error Rate) | 1,0258 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros en fp32 los pesos ocupan aproximadamente 0,35 GB, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es suficiente; también es viable en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libres para el modelo y los tensores de activación de imagen.
- Opciones de despliegue: no se documentan integraciones específicas (vLLM, llama.cpp, Ollama, TGI); al ser un modelo de visión con pesos safetensors, requeriría un servidor de inferencia con soporte ViT+CTC o un script propio con PyTorch/Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-ctc-b3-p0ft-k1p` | 87,3 M | imagen de línea/página | CER 0,5890, WER 1,0258 (dev, 108 líneas) | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` (modelo base) | no disponible | imagen de línea/página | no disponible en esta ficha | no disponible | Hugging Face |
| OCR genéricos (Tesseract, TrOCR) | variable | imagen | no comparable en el dominio Pinkas con los datos disponibles | variable | pública |

No hay datos suficientes para una comparación numérica fiable con alternativas; la única referencia directa es el checkpoint base `exp39`, del que este modelo es un ajuste fino.

## Limitaciones y advertencias

- Calidad de transcripción baja en el conjunto de desarrollo: CER de 0,5890 y WER superior a 1,0 indican que la salida requiere revisión humana en la mayoría de los casos.
- Entrenamiento muy reducido para este run (12 líneas reales en 1 página de adaptación), con riesgo de sobreajuste a esas muestras y escasa generalización a otras manos, épocas o estilos.
- Sesgos conocidos: no documentados; el dominio Pinkas está sesgado hacia un tipo documental y una escritura concretos.
- Riesgo de alucinación: propio de modelos CTC (inserciones, sustituciones y omisiones de caracteres), especialmente fuera del dominio de entrenamiento.
- Idiomas: no se declaran idiomas soportados; no debe asumirse multilingüismo.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial, exige atribución y obliga a compartir derivados bajo la misma licencia (ShareAlike).
- Repositorio sin descargas ni likes en el momento de la consulta y sin pipeline declarado, lo que sugiere un artefacto de investigación más que un modelo listo para producción.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que puede dificultar el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k1p
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
