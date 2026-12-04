# cyttic/exp42-ctc-b2-p3ft-k3p-seed43

## Resumen

exp42-ctc-b2-p3ft-k3p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR/HTR) desarrollado por el usuario cyttic dentro de una serie de experimentos denominada "exp42" (piloto Pinkas). Se trata de un lector CTC basado en Vision Transformer (ViT) afinado a partir del modelo `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k`, con semilla 43 y entrenado sobre 83 líneas reales de manuscritos Pinkas distribuidas en 3 páginas adaptadas.

El modelo no es un modelo de lenguaje generativo: es un sistema de transcripción de texto manuscrito histórico (hebreo sefardí, según la fuente de datos citada) que emite secuencias de caracteres mediante Connectionist Temporal Classification. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, está pensado para investigación en transcripción de documentos históricos, no para despliegue general.

Su relevancia es acotada y experimental: los resultados publicados por el autor (CER 0,3559 y WER 0,8844 sobre el conjunto de desarrollo) indican un rendimiento todavía muy limitado, propio de un piloto con pocos datos de ajuste fino. La ficha se basa únicamente en la información disponible en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto manuscrito |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datos de entrenamiento en manuscrito Pinkas, presumiblemente hebreo sefardí) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | no disponible |
| Tamano del repositorio | 0,3 GB |
| Semilla de entrenamiento | 43 |
| Modelo base | cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer con decodificación CTC (Connectionist Temporal Classification), un esquema habitual en reconocimiento de texto en imágenes porque permite alinear secuencias de caracteres con la imagen sin necesidad de segmentación explícita a nivel de carácter. El autor lo describe como "vit CTC reader", es decir, un lector ViT con salida CTC.

El entrenamiento consiste en un ajuste fino (finetune) desde el checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k`, con la semilla 43, sobre 83 líneas reales de manuscritos Pinkas procedentes de 3 páginas adaptadas. Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El conjunto de desarrollo consta de 3 páginas y 108 líneas, con contraste estirado y decodificación greedy. No se detalla el número de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo CTC de OCR).

## Capacidades

- Transcripción de texto manuscrito en imágenes de documentos históricos (líneas de manuscritos Pinkas).
- Reconocimiento de secuencias de caracteres mediante decodificación CTC (greedy en la evaluación publicada).
- Procesamiento de imágenes de páginas completas adaptadas y con contraste estirado.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el entrenamiento se limita a manuscritos Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del OCR/HTR.

## Casos de uso

- Investigación en transcripción de manuscritos históricos: el modelo sirve como punto de partida experimental para digitalizar líneas de documentos Pinkas, aunque su CER actual exige revisión humana.
- Reproducción de experimentos de la serie exp42: permite replicar el ajuste fino con semilla 43 y comparar frente a otros checkpoints de la misma familia.
- Generación de líneas base (baselines) en HTR: útil para medir la mejora de modelos posteriores sobre el mismo conjunto de desarrollo de 108 líneas.
- Estudio de técnicas de aumento de contraste en preprocesado: el autor aplica contraste estirado, por lo que el modelo puede emplearse para evaluar el impacto de ese preprocesado.
- Análisis de errores en OCR histórico: el archivo `dev_predictions.tsv` incluido en el repositorio facilita el estudio cualitativo de fallos de transcripción.
- Docencia y experimentación con arquitecturas ViT+CTC: el tamaño reducido (0,3 GB) permite cargar el modelo en entornos modestos para prácticas de reconocimiento de texto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3559 |
| WER (Word Error Rate) | 0,8844 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 millones de parámetros y pesos safetensors en fp32 (aproximadamente 0,35 GB), la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna serían suficientes.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: al ser un modelo ViT+CTC, requiere un pipeline personalizado de OCR (carga de safetensors con PyTorch/Transformers o código propio); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia contextual de la misma familia, existe el checkpoint base `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k`, del que este modelo es un ajuste fino, pero no se han publicado comparativas numéricas entre ambos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k3p-seed43 | 87,3 M | no disponible | MIT | Hugging Face |
| cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas HTR genericas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3559 y WER de 0,8844 sobre el conjunto de desarrollo indican que la transcripción requiere corrección humana sustancial.
- Entrenamiento con muy pocos datos: solo 83 líneas reales de 3 páginas, lo que limita la generalización a otros documentos o estilos de escritura.
- Sesgo de dominio: el modelo está especializado en manuscritos Pinkas con contraste estirado; su comportamiento fuera de ese dominio no está documentado.
- Idiomas: no se declaran idiomas soportados; no debe asumirse cobertura multilingüe.
- Riesgo de alucinación: en un modelo CTC el riesgo se traduce en sustituciones, omisiones e inserciones de caracteres, no en texto inventado de forma generativa, pero el efecto práctico es igualmente problemático para transcripciones fieles.
- Licencia MIT: permite uso comercial según los términos de la licencia, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, por lo que conviene verificar las obligaciones de atribución.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.
- No apto para producción sin validación adicional: es un piloto experimental, no un sistema OCR listo para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k3p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
