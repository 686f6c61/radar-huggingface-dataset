# cyttic/exp42-crnn-p3augft-aug-fixed100-f2k3p

## Resumen

`exp42-crnn-p3augft-aug-fixed100-f2k3p` es un modelo de reconocimiento óptico de caracteres de documentos (OCR de línea completa) basado en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC. Ha sido desarrollado por el usuario `cyttic` dentro de la serie experimental "exp42" centrada en el *Pinkas Dataset*, un corpus de manuscritos hebreos históricos publicado en Zenodo por Rabaev, Kurar Barakat y El-Sana.

Se trata de un fine-tuning del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, ejecutado con semilla 42 sobre 83 líneas reales de 3 páginas de adaptación, con aumento de datos activado y un calendario fijo de 100 épocas. No es un modelo de lenguaje generalista: su propósito es transcribir líneas de manuscrito Pinkas a texto, y su tamaño reducido (5,3 millones de parámetros) refleja que la arquitectura CRNN está diseñada para visión por computador de documentos, no para generación de lenguaje.

El modelo es relevante porque ejemplifica una tendencia de especialización en modelos OCR pequeños ajustados con datasets históricos de bajo volumen, donde el aumento de datos y el ajuste fino controlado sustituyen al entrenamiento masivo. Su licencia MIT permite reutilización sin restricciones de tipo copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo OCR de línea, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el corpus Pinkas es manuscrito hebreo; el autor no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN, que combina capas convolucionales para extraer rasgos visuales de la línea de imagen con capas recurrentes (típicamente LSTM o GRU) que modelan la secuencia temporal de rasgos, y una salida CTC para alinear la secuencia de caracteres sin segmentación previa. El nombre del run (`crnn_f2k3p_p3augft_aug_fixed100_s42`) indica que se parte de un modelo preentrenado (`exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`) y se aplica fine-tuning con aumento de datos.

El entrenamiento se realizó sobre el *Pinkas Dataset* (Rabaev et al., Zenodo 2019, CC-BY-4.0), con 83 líneas reales de 3 páginas de adaptación. El aumento de datos se gestionó mediante el módulo `exp42_pinkas/pinkas_augment.py` y una rotación con partición (fold 2). Las páginas retenidas para evaluación (held-out) son `pinkas:Page 112_2`, `Page 127_2`, `Page 131_1`, `Page 116_2`, `Page 105_2` y `Page 113_1`. El calendario de entrenamiento fue fijo a 100 épocas, y el autor indica explícitamente que las páginas de desarrollo no realizaron selección de checkpoint: se usó el modelo final.

## Capacidades

- Reconocimiento de texto en imágenes de líneas de manuscrito histórico (dominio Pinkas).
- Decodificación CTC para alineamiento de secuencia sin segmentación explícita.
- Transcripción de líneas completas de documento, no de texto impreso moderno.
- Aumento de datos integrado en el entrenamiento (rotación, variaciones de contraste según la descripción del autor).
- Evaluación sobre páginas de desarrollo con contraste estirado y decodificación greedy.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Transcripción de manuscritos hebreos históricos del corpus Pinkas: el modelo está entrenado específicamente para líneas de este dataset y puede usarse para digitalizar volúmenes de actas comunitarias del período moderno temprano.
- Digitalización de archivos de actas comunitarias: con CER de desarrollo de 0,1752, es adecuado para pretranscripción asistida por humanos en archivos históricos donde la revisión manual posterior es viable.
- Investigación en humanidades digitales: permite obtener transcripciones preliminares de líneas para estudios textuales antes de validación experta.
- Punto de partida para fine-tuning en otros corpora de manuscritos hebreos: su tamaño reducido (5,3 M de parámetros) facilita el ajuste en recursos limitados.
- Integración en pipelines de OCR histórico para comparación de arquitecturas CRNN frente a modelos transformer OCR.
- Análisis de líneas concretas de los fondos indicados por el autor (`Page 112_2`, `Page 127_2`, `Page 131_1`, `Page 116_2`, `Page 105_2`, `Page 113_1`): al estar retenidas como held-out, sirven para reproducir la evaluación publicada.

## Benchmarks y rendimiento

El autor publica métricas sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1752 |
| WER (Word Error Rate) | 0,5358 |

No se han publicado resultados adicionales de benchmarks en la informacion disponible que permitan comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,3 M de parámetros, la huella de pesos es de pocos megabytes (el tamaño del repo es 0,0 GB en el Hub), por lo que debería caber en cualquier GPU de consumo o incluso en CPU, aunque el autor no especifica requisitos.
- GPU recomendadas: no disponible en la información del modelo; por tamaño, una GPU de consumo estándar sería suficiente.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos (todos los parámetros totales son 5,3 M).
- Opciones de despliegue: no se documentan en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-fixed100-f2k3p` | 5,3 M | Línea de imagen (sin ventana textual) | CER 0,1752; WER 0,5358 en 3 páginas dev | MIT | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` (preentrenado del que parte) | No disponible en esta ficha | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos OCR historic hebreo (CRNN/Transformer) | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para ofrecer una comparativa numérica robusta con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre el *Pinkas Dataset* (manuscrito hebreo histórico); su uso fuera de ese dominio no está validado.
- Los errores reportados son altos (CER 0,1752; WER 0,5358 en desarrollo), por lo que no es apto para transcripción automática sin revisión humana en producción.
- No se declara lista de idiomas ni de caracteres admitidos; la cobertura fuera de los símbolos del corpus Pinkas es desconocida.
- La evaluación se hizo sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy; los resultados pueden variar con otras condiciones de imagen.
- No hay documentación de cuantización, despliegue ni latencia, lo que limita su integración directa en sistemas productivos.
- La licencia MIT permite uso comercial, pero el dataset base (Pinkas) está bajo CC-BY-4.0, por lo que conviene verificar las atribuciones correspondientes si se redistribuye contenido derivado.
- Riesgo de alucinación propio de OCR: en líneas degradadas o con caligrafía fuera de la distribución de entrenamiento pueden generarse transcripciones erróneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-fixed100-f2k3p
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; no se proporciona enlace directo en la información disponible)
- Ficheros incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.
