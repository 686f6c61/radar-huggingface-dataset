# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o44-s42

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o44-s42` es un modelo de reconocimiento óptico de caracteres (OCR) de línea de texto en escritura manuscrita, publicado por el usuario de Hugging Face `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, formada por 5 bloques convolucionales y una BiLSTM de 3 capas, siguiendo el estilo de la librería PyLaia. El modelo tiene 5.329.926 parámetros totales y está orientado a la transcripción de líneas sueltas de escritura manuscrita, no a lenguaje natural generalista.

El modelo es un experimento de curva de aprendizaje sobre el corpus de líneas manuscritas HHD (split Option-B, referenciado como `cyttic/hhd-optionb-split`): se entrenó con solo 100 líneas de entrenamiento procedentes de 7 escritores, partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La mejor época fue la 23 sobre el conjunto fijo de validación del 20 % de escritores, sin fase 2, y se reporta un CER de 0.1430 y un WER de 0.5579 en el conjunto de test de 955 líneas.

Su relevancia es de tipo metodológico: sirve como punto de referencia (baseline) para analizar cómo escala el rendimiento de un lector de líneas CRNN con pocos datos etiquetados, y no como modelo listo para producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con decodificación CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de línea, no generativo) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en precisión original) |
| Idiomas soportados | No disponible (transcripción de escritura manuscrita; no se declara idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

Datos adicionales del repositorio: tamaño del repo 0.0 GB, creado y actualizado el 2026-12-27, región `us`.

## Arquitectura y entrenamiento

La arquitectura es una CRNN de dos etapas: un extractor convolucional de 5 bloques que procesa la imagen de la línea de texto y una BiLSTM de 3 capas que modela la secuencia de características extraídas, con salida CTC para alinear la secuencia de caracteres sin segmentación previa. Es la topología de lector de líneas estándar de PyLaia.

El entrenamiento se realizó sobre el split Option-B del dataset HHD (`cyttic/hhd-optionb-split`), con la configuración `lc_wgsaug_n100_o44_s42`, semilla 42, partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La curva de aprendizaje usa 100 líneas de entrenamiento de 7 escritores seleccionados mediante subconjuntos anidados (SUBSET_SEED 44). La mejor época fue la 23, evaluada sobre el 20 % fijo de escritores de validación, sin fase 2. Se activó aumentación de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). En test (955 líneas, decodificación greedy, entrada con contraste estirado) se obtienen CER 0.1430 y WER 0.5579.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción completa de una imagen de línea).
- Salida a nivel de caracteres mediante CTC, sin necesidad de segmentación previa.
- Robustez parcial a variaciones mediante aumentación de datos en entrenamiento.
- No incorpora tool calling ni function calling.
- No incorpora capacidades de agente ni razonamiento multi-paso.
- No se declara soporte multilingüe ni lista de idiomas.
- No dispone de modo de razonamiento, visión general fuera del OCR ni audio.
- No es un modelo generativo de texto: no responde a prompts libres.

## Casos de uso

- Transcripción de líneas manuscritas en archivos históricos o formularios escaneados, donde el modelo recorta cada línea y devuelve la secuencia de caracteres con un CER de 0.1430 en el conjunto de test de 955 líneas.
- Línea base de investigación para curvas de aprendizaje en OCR manuscrito: con 100 líneas de entrenamiento el modelo ofrece un punto de referencia medible frente a configuraciones con más escritores o más datos.
- Etiquetado asistido (pre-anotación) de corpus manuscritos: al tener un WER de 0.5579, puede usarse como borrador que un revisor humano corrige, reduciendo trabajo manual en lotes grandes.
- Experimentos de ajuste fino con pocos datos: al ser un modelo pequeño de 5,3 M de parámetros y licencia MIT, se puede reentrenar sobre escritura o formularios específicos sin requisitos de GPU elevados.
- Construcción de pipelines OCR ligeros en entornos con recursos limitados: los 5,3 M de parámetros permiten ejecución en CPU o en GPU de consumo para volúmenes moderados.
- Evaluación comparativa de técnicas de aumentación y preentrenamiento: el repositorio incluye logs de entrenamiento, `results.json` y predicciones de test (`test_predictions.tsv`) para reproducir la comparación con otros modelos del mismo autor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (test de 955 líneas, decodificación greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER | 0.1430 |
| WER | 0.5579 |
| Lineas de entrenamiento | 100 (7 escritores) |
| Mejor epoca | 23 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5.329.926 parámetros, los pesos en FP32 ocupan aproximadamente 21 MB, de modo que el modelo cabe en cualquier GPU de consumo actual e incluso en CPU.
- GPU recomendadas: no hay restricción; cualquier GPU moderna (desde una GPU integrada a una RTX 4090, A100 o H100) es suficiente.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con capacidad para unos pocos cientos de MB de memoria durante la inferencia.
- Opciones de despliegue: no se declara soporte explícito para vLLM, llama.cpp, Ollama o TGI (son frameworks de modelos generativos). Al tratarse de una CRNN PyLaia con pesos safetensors, el despliegue natural es mediante el propio entorno PyLaia o una implementación del grafo CRNN + CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (`optionb-crnn-lc-...`) | 5,3 M | No aplica | MIT | Hugging Face (`cyttic`) |
| Preentrenado base `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` | No disponible | No aplica | No disponible en esta ficha | Hugging Face (`cyttic`) |
| Otros modelos OCR manuscrito de referencia | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 100 líneas de 7 escritores: es un experimento de curva de aprendizaje, no un modelo generalizable a escritura arbitraria.
- WER de 0.5579 y CER de 0.1430 en test: la tasa de error a nivel de palabra es muy alta para uso automático sin revisión humana.
- No se declara idioma ni conjunto de caracteres; no se puede asumir soporte para alfabetos concretos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: en un modelo CTC no generativo el riesgo es de transcripciones incorrectas (sustituciones, omisiones y confusiones de caracteres) en lugar de fabricación de contenido.
- Restricciones de licencia: MIT permite uso comercial y modificaciones con atribución; verificar los términos de las imágenes y datasets de entrenamiento (HHD y `cyttic/hhd-optionb-split`) para uso en producción.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- Dependencia de la pipeline de preprocesado (contraste estirado, recorte de líneas) usada en la evaluación: sin replicar ese preprocesado el rendimiento puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-o44-s42
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split del dataset: https://huggingface.co/cyttic/hhd-optionb-split

No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
