# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k` es un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenado por el usuario `cyttic` dentro de una serie de experimentos denominada "Pinkas pilot (exp42)". No es un modelo de lenguaje generativo pese a las siglas "llmgen" del identificador: se trata de un reconocedor de texto manuscrito entrenado para leer lineas del dataset Pinkas, un corpus de manuscritos hebreos historicos.

El modelo se entrena desde cero (sin inicializacion desde un backbone preentrenado) sobre un conjunto sintetico propio (`cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k`) y se evalua sobre paginas reservadas del dataset Pinkas. Su relevancia es acotada: es un checkpoint de investigacion con 0 descargas y 0 likes, publicado el 28 de diciembre de 2026, orientado a experimentacion con OCR de manuscritos hebreos y no a uso general.

El repo ocupa 0.0 GB y contiene `model.safetensors` con 5.329.926 parametros, junto con `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR por lineas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles en metadatos; el dataset de entrenamiento es de manuscritos hebreos (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN estandar para reconocimiento de texto en imagen: una pila convolucional que extrae caracteristicas de la linea de texto seguida de una capa recurrente que modela la secuencia y una cabeza CTC para alinear la salida con la transcripcion sin segmentacion a nivel de caracter. El entrenamiento parte de inicializacion aleatoria ("pretrain from scratch"), con semilla 42 y nombre de run `letters_f0_pre_s42`.

El conjunto de entrenamiento es el dataset sintetico `cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k`. Se aplica aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`, con un pliegue de rotacion A1 (fold 0). Las paginas reservadas para validacion son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se documenta el numero de tokens ni la composicion detallada del dataset, ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre lineas de texto manuscrito hebreo del corpus Pinkas.
- Decodificacion CTC greedy sobre la salida de la red, con transcripcion a nivel de caracter.
- Entrenado con aumento de datos (rotacion y transformaciones de la imagen de entrada).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: no es un modelo de lenguaje.
- No documenta soporte de tool calling, function calling ni agentes.
- No documenta capacidades multilingues mas alla del hebreo de los manuscritos de entrenamiento.
- No documenta modo "thinking", vision general ni audio; la vision se limita a la lectura OCR de lineas.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo transcribe lineas de paginas del corpus Pinkas mediante decodificacion CTC, adecuado para proyectos de patrimonio documental que trabajen con ese dataset concreto.
- Linea base de investigacion en OCR de escritura hebrea: sirve como referencia reproducible (semilla 42, configuracion documentada) para comparar arquitecturas CRNN o estrategias de aumento de datos.
- Generacion de datos sinteticos para entrenamiento: el checkpoint y su pipeline de aumento (`pinkas_augment.py`) permiten reproducir el experimento y evaluar el impacto del conjunto sintetico `heb-pinkasglyph-unlab-f0k3p-llmgen-50k`.
- Evaluacion de robustez a rotacion: al entrenarse con un pliegue de rotacion A1, es util para medir la degradacion del OCR ante variaciones de orientacion en paginas escaneadas.
- Prototipado de pipelines de transcripcion asistida: puede integrarse en un flujo de preprocesado (estiramiento de contraste, segmentacion de lineas) para generar transcripciones preliminares que un humano revise.
- Analisis de errores en OCR historico: los ficheros `dev_predictions.tsv` y `results.json` permiten estudiar patrones de confusion a nivel de caracter y palabra en las paginas de desarrollo.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son sobre el conjunto de desarrollo (3 paginas, 108 lineas, con estiramiento de contraste y decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.2911 |
| WER (Word Error Rate) | 0.8210 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.329.926 parametros en safetensors (aproximadamente 21 MB en fp32), el modelo cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1 GB de VRAM es suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un CRNN con pesos safetensors, requiere cargar la arquitectura en PyTorch u otro framework compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el modelo es un CRNN OCR de ~5,3 M de parametros para manuscritos hebreos; no se dispone de datos de otros lectores CRNN del mismo corpus Pinkas para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k | 5.329.926 | no aplica (OCR) | MIT | Hugging Face, 0 descargas |
| Alternativas CRNN para Pinkas | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un OCR especializado en lineas de manuscritos hebreos del corpus Pinkas; no es un modelo de lenguaje y no debe usarse para generacion de texto, codigo ni razonamiento.
- El rendimiento reportado es bajo: CER de 0.2911 y WER de 0.8210 en desarrollo, lo que implica que aproximadamente una de cada tres caracteres y cuatro de cada cinco palabras se transcriben incorrectamente en decodificacion greedy.
- La evaluacion se realizo sobre solo 3 paginas y 108 lineas, por lo que las metricas tienen alta varianza y no garantizan generalizacion a otras paginas o dominios.
- El modelo se entrena desde cero sobre un conjunto sintetico; no hay evidencia de transferencia a manuscritos reales fuera del corpus Pinkas.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de modelos generativos; el riesgo principal es la transcripcion erronea de caracteres.
- Licencia MIT: permite uso comercial y modificacion, pero el dataset Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que deben respetarse las condiciones de atribucion del corpus.
- No se documentan idiomas soportados en los metadatos del Hub; la unica evidencia de idioma es el hebreo de los manuscritos de entrenamiento.
- El identificador incluye "llmgen", pero el modelo no es un LLM; conviene no confundirlo en busquedas o catalogos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k
- Dataset sintetico citado: `cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k` (referenciado en la model card; enlace directo no disponible)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la informacion proporcionada
- Ficheros del repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento (dentro del repositorio de Hugging Face)
