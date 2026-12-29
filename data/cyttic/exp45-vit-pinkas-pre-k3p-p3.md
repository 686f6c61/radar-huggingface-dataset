# cyttic/exp45-vit-pinkas-pre-k3p-p3

## Resumen

`exp45-vit-pinkas-pre-k3p-p3` es un modelo de Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto manuscrito (lectura OCR), desarrollado por el usuario cyttic. Pertenece a la familia experimental "Pinkas pilot (exp42)" y corresponde a la ejecución `pre_k3p_P3`, entrenada desde cero con la semilla 42 sobre un conjunto sintético de 50.000 muestras denominado `cyttic/heb-pinkasglyph-k3p-llmgen-50k`.

El modelo aborda la lectura de páginas manuscritas históricas del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), un corpus de registros manuscritos hebreos. Con 88.496.664 parámetros y un repositorio de 0,4 GB, se distribuye en formato safetensors bajo licencia MIT, lo que lo hace reutilizable en investigación y producción sin restricciones comerciales relevantes.

Su relevancia actual es acotada: se trata de un experimento inicial (pretrain from scratch, cero descargas y cero likes en el momento de la ficha) con métricas todavía lejos de un estado de producción (CER 0,3928 y WER 0,9033 sobre tres páginas de validación). Interesa principalmente como línea base reproducible para OCR de manuscritos históricos con aumento de datos y datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de decodificación CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no aplica (denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se han publicado versiones cuantizadas) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es manuscrito hebreo, no declarado como "idioma soportado" en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión tipo ViT combinada con una cabeza de reconocimiento de secuencia CTC (Connectionist Temporal Classification), lo que permite mapear la imagen de una línea o página manuscrita a una secuencia de caracteres sin alineación explícita a nivel de carácter. Se entrenó *from scratch* (sin inicialización desde un backbone preentrenado) con la semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-k3p-llmgen-50k` de 50.000 muestras, generado aparentemente con un LLM y glifos estilizados del corpus Pinkas.

El entrenamiento aplicó aumento de datos activado mediante el módulo `exp42_pinkas/pinkas_augment.py`. No se documenta en la información disponible el número de tokens, la composición exacta del dataset, ni el uso de RLHF o DPO (no aplica a una tarea de reconocimiento discriminativo como esta). Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de manuscritos, específicamente páginas del corpus Pinkas.
- Decodificación greedy de secuencias de caracteres mediante CTC.
- Lectura de páginas completas (la validación se ha realizado sobre páginas con contraste estirado).
- No dispone de generación de texto libre, razonamiento, matemáticas ni tool calling.
- No soporta agentes, multi-step reasoning ni function calling.
- Capacidades multilingües: no disponibles (entrenamiento restringido a glifos manuscritos hebreos según el corpus).
- Sin capacidades de visión general (no es un VLM conversacional), audio ni modo "thinking"; únicamente OCR de inscripción.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir páginas de manuscritos tipo Pinkas para alimentar bases de datos de investigación genealógica y archivos comunitarios, usando la salida CTC directamente como transcripción preliminar.
- Línea base reproducible para experimentos de OCR: al estar entrenado *from scratch* con semilla fija y datos sintéticos identificados, sirve como punto de partida controlado para comparar técnicas de aumento de datos o conjuntos sintéticos alternativos.
- Generación de datos y aumentación de pipelines: integrado en un flujo que use el CER como métrica de selección, puede filtrar o etiquetar automáticamente imágenes sintéticas del dataset `heb-pinkasglyph-k3p-llmgen`.
- Investigación académica sobre OCR con CTC: adecuado para estudiar el efecto del pretraining desde cero frente a fine-tuning de backbones ViT en manuscritos históricos.
- Prototipado en entornos de recursos moderados: con ~88 M de parámetros y pesos safetensors, puede ejecutarse en una GPU de consumo para evaluar quickly la viabilidad de un pipeline OCR antes de escalar a modelos mayores.
- Validación de pipelines de contraste y preprocesado: la model card indica que las páginas de dev se contrastaron (contrast-stretched), por lo que el modelo es útil para medir el impacto de distintas normalizaciones de imagen en OCR histórico.
- Reproducibilidad de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y log de entrenamiento, lo que permite auditorías y comparaciones internas en proyectos de investigación.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.3928 |
| WER (Word Error Rate) | 0.9033 |
| Páginas de evaluación | 3 |
| Líneas de evaluación | 108 |

No se han publicado comparaciones frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 88,5 M de parámetros en fp16, los pesos ocupan aproximadamente 0,18 GB; contando activaciones y buffers de imagen, cabe holgadamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060/4060 en adelante) es suficiente; GPU de datacenter (A100, H100) no son necesarias pero pueden usarse para batched inference.
- Cabe en GPU de consumo: sí, en todas las RTX actuales y en GPUs integradas con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: inferencia directa con `transformers` + `safetensors` (el pipeline no está declarado en el Hub, por lo que requiere cargar la arquitectura ViT/CTC manualmente); no se han publicado versiones GGUF, ONNX ni recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp45-vit-pinkas-pre-k3p-p3 (este) | 88,5 M | OCR CTC sobre manuscritos Pinkas | CER 0,3928 / WER 0,9033 (3 páginas dev) | MIT | Hugging Face, 0 descargas |
| TrOCR (Microsoft) | ~334 M (base) | OCR de texto impreso y manuscrito | No disponible en esta ficha | MIT (según versión publicada) | Hugging Face, ampliamente usado |
| CRNN + CTC clásico (líneas base OCR) | ~1-10 M típicos | OCR de líneas | No disponible en esta ficha | Variable | Múltiples implementaciones |
| Kraken / Calamari (OCR histórico) | ~5-50 M | OCR de manuscritos históricos | No disponible en esta ficha | MIT / Apache según herramienta | Repositorios públicos |

Advertencia: los valores de rendimiento de los modelos comparables no se han verificado en la información proporcionada y se listan únicamente como referencia de categoría; no se dispone de una comparativa cuantitativa directa.

## Limitaciones y advertencias

- Rendimiento todavía bajo: CER 0,3928 y WER 0,9033 sobre solo 3 páginas de desarrollo implican que aproximadamente 4 de cada 10 caracteres son erróneos, lo que descarta su uso en producción sin fine-tuning.
- Evaluación muy limitada: la métrica se calculó sobre 108 líneas y 3 páginas, con contraste estirado; no hay garantías de generalización a otras páginas, dominios o condiciones de imagen.
- Sesgo de dominio: entrenado sobre un conjunto sintético (`heb-pinkasglyph-k3p-llmgen-50k`) generado con LLM, por lo que puede estar sesgado hacia las distribuciones de glifos sintéticos y no reflejar variabilidad real de escritura.
- Idiomas: la model card no declara idiomas soportados; el corpus base es manuscrito hebreo, por lo que no debe asumirse capacidad para otros alfabetos.
- Riesgo de alucinación en OCR: como todo modelo CTC sin modelo de lenguaje de apoyo, los errores se manifiestan como sustituciones y omisiones de caracteres, sin señal de confianza calibrada.
- Licencia: MIT permite uso comercial sin restricciones significativas, pero el corpus subyacente Pinkas (Zenodo 2019) se distribuye bajo CC-BY-4.0, por lo que hay que mantener atribución sobre los datos originales.
- Sin versiones cuantizadas ni pipeline declarado en el Hub: requiere integrar manualmente la arquitectura y los scripts de inferencia; no hay demo ni space asociados.
- Baremo de madurez: 0 descargas y 0 likes en el momento de la consulta, con fecha de creación y actualización el mismo día (2026-12-29), lo que indica publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p3
- Dataset sintético asociado: `cyttic/heb-pinkasglyph-k3p-llmgen-50k` (referenciado en la model card)
- Corpus Pinkas original: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0 (referenciado en la model card; sin URL concreta en la información disponible)
- Artefactos incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada
