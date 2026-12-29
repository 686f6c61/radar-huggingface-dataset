# cyttic/exp46-vit-pinkas-ft-h-k3p

## Resumen

`cyttic/exp46-vit-pinkas-ft-h-k3p` es un modelo de reconocimiento óptico de caracteres (OCR) para manuscrito histórico basado en Vision Transformer (ViT) con cabecera CTC, especializado en texto hebreo de manuscritos tipo *pinkas* (registros comunitarios). Lo publica el usuario `cyttic` como parte de una línea experimental (serie `exp46`) y se presenta como un ajuste fino (`ft_H_s42`) del checkpoint previo `cyttic/exp46-vit-pre-hhd`, entrenado con semilla 42 sobre 83 líneas reales del corpus Pinkas con aumento de datos activado.

Con 88.496.664 parámetros de pesos y un repositorio de 0,4 GB, el modelo se distribuye en `safetensors` bajo licencia MIT. Su interés radica en que aborda un dominio poco cubierto por los OCR genéricos (manuscritos hebreos de archivo) y lo hace con un enfoque ligero (ViT + CTC) que puede ejecutarse en hardware modesto, aunque sus métricas de validación son todavía limitadas: CER 0,2321 y WER 0,6853 sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy).

No se dispone de información sobre arquitectura exacta (profundidad, tamaño de parche, resolución de entrada), idiomas soportados declarados ni datos de benchmarks comparativos en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para OCR de líneas de texto |
| Parámetros totales | 88.496.664 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada por imagen de línea) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (dominio: hebreo manuscrito, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema ViT + CTC: un Vision Transformer codifica la imagen de una línea de texto manuscrito y una cabecera de Connectionist Temporal Classification (CTC) produce la secuencia de caracteres sin necesidad de segmentación previa. Es un ajuste fino del checkpoint `cyttic/exp46-vit-pre-hhd` con semilla 42, entrenado sobre 83 líneas reales de 3 páginas de adaptación del corpus Pinkas.

Durante el entrenamiento se aplicó aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se informa del número de tokens, composición detallada del dataset, ni de si se empleó RLHF, DPO u otras técnicas de alineación, que en un modelo OCR no resultan aplicables en el sentido habitual.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en líneas de manuscritos históricos tipo *pinkas*.
- Transcripción extremo a extremo de imagen de línea a secuencia de caracteres mediante decodificación CTC.
- Funciona con imágenes contrastadas (el conjunto de desarrollo se evaluó con contraste estirado).
- Robusto a variaciones de escritura gracias al aumento de datos aplicado en entrenamiento.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo fuera del dominio hebreo manuscrito.
- No se documenta modo de razonamiento (*thinking*) ni etiquetas think.

## Casos de uso

- Digitalización de archivos comunitarios hebreos: transcripción automática de líneas de *pinkas* para alimentar catálogos y bases de datos de archivo, aprovechando que el modelo está ajustado específicamente a ese tipo de manuscrito.
- Proyectos de humanidades digitales: procesamiento por lotes de colecciones escaneadas para generar transcripciones preliminares que luego revisan paleógrafos, reduciendo el tiempo de transcripción manual.
- Búsqueda full-text sobre manuscritos históricos: indexar las transcripciones generadas para permitir consultas textuales sobre documentos que antes solo eran imágenes.
- Preprocesado para pipelines de OCR de mayor alcance: usar el modelo como primer paso en un sistema que detecte líneas, transcriba con ViT+CTC y aplique corrección posterior con un modelo de lenguaje.
- Investigación en reconocimiento de escritura histórica: servir como línea base reproducible (semilla 42, scripts de aumento publicados) para comparar arquitecturas ViT+CTC en el corpus Pinkas.
- Experimentación en hardware modesto: al tratarse de un ViT de ~88 M de parámetros en safetensors, permite prototipos de inferencia en GPU de consumo para pruebas de concepto académicas.
- Validación de técnicas de aumento de datos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, útiles para analizar el impacto del aumento en CER/WER.

## Benchmarks y rendimiento

Métricas de validación reportadas por el autor sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2321 |
| WER (Word Error Rate) | 0,6853 |

No se han publicado resultados de benchmarks en la información disponible para comparar con otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo OCR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~88 M de parámetros en precisión completa (fp32) ocuparía del orden de 350 MB de pesos, y menos en fp16/bf16, aunque la memoria real depende de la resolución de entrada del ViT, que no se documenta.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con unos pocos GB de VRAM debería ser suficiente, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: probable en RTX 3060/4060 o superiores por el tamaño del modelo, si bien no está confirmado en la documentación.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de visión con safetensors, el despliegue habitual sería vía PyTorch/Transformers con código propio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían OCR genéricos (Tesseract, TrOCR) y modelos específicos de manuscrito hebreo, pero no se han aportado datos de parámetros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp46-vit-pinkas-ft-h-k3p` | 88.496.664 | No aplica (visión) | CER 0,2321 / WER 0,6853 (dev) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Métricas de validación modestas: CER 0,2321 y WER 0,6853 indican que aproximadamente uno de cada cuatro caracteres y dos de cada tres palabras se transcriben con error en el conjunto de desarrollo; no es apto para transcripción sin revisión humana.
- Conjunto de evaluación muy pequeño: solo 3 páginas y 108 líneas, lo que hace que las métricas tengan alta varianza y poca representatividad.
- Dominio muy restringido: ajustado a 83 líneas reales de *pinkas*; el rendimiento fuera de ese estilo de escritura, soporte o contraste es desconocido.
- Dependencia del preprocesado: la evaluación se hizo con contraste estirado; imágenes con distinto tratamiento pueden degradar los resultados.
- Sesgos: no documentados, pero al entrenarse con un corpus histórico limitado puede heredar sesgos de la colección de origen (manuscritos comunitarios concretos).
- Riesgo de alucinación: en OCR, el riesgo se traduce en sustituciones, omisiones e inserciones de caracteres; con WER 0,6853 es elevado.
- Licencia MIT: permite uso comercial y modificación con atribución; el corpus de entrenamiento (Pinkas Dataset) es CC-BY-4.0, por lo que conviene verificar obligaciones de atribución si se redistribuyen datos derivados.
- Metadatos escasos: no se documentan idiomas oficiales, resolución de entrada, ni pipeline de inferencia, lo que dificulta su integración reproducible en producción.
- Modelo experimental: el nombre (`exp46`, `ft_H_s42`) sugiere un checkpoint de investigación, no un modelo estable con soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-h-k3p
- Checkpoint base citado: https://huggingface.co/cyttic/exp46-vit-pre-hhd
- Pinkas Dataset (Zenodo, 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
