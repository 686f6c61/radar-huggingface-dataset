# cyttic/exp42-crnn-real-aug-f0k3p

## Resumen

exp42-crnn-real-aug-f0k3p es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. Forma parte de una serie de experimentos piloto denominada "exp42" orientada al reconocimiento de texto manuscrito histórico en hebreo, concretamente sobre el corpus Pinkas, un conjunto de manuscritos hebreos del siglo XVIII anotados en el marco del proyecto *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

El modelo no es un modelo de lenguaje generativo ni un transformer: se trata de un lector CRNN especializado que recibe imágenes de líneas de texto manuscrito y emite secuencias de caracteres mediante CTC. Con 5.329.926 parámetros, es un modelo muy compacto, entrenado desde cero (finetune from scratch) sobre 108 líneas reales de 3 páginas del corpus Pinkas, con aumento de datos activado durante el entrenamiento.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline OCR histórico con licencia MIT, útil para investigadores que trabajen en reconocimiento de manuscritos hebreos y quieran partir de un baseline documentado con métricas CER/WER publicadas sobre páginas retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, entrada por lineas de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo manuscrito historico (corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | No disponible |
| Aumento de datos en entrenamiento | Activado (exp42_pinkas/pinkas_augment.py) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico CRNN: un extractor convolucional que procesa la imagen de la linea de texto, una capa recurrente que modela la secuencia de rasgos y una cabeza de salida con perdida CTC para alinear secuencias sin segmentacion previa a nivel de caracter. El entrenamiento se realizo "from scratch" (sin inicializacion desde pesos preentrenados), con semilla 42 y una particion de validacion cruzada de tipo fold: A1 rotation fold 0.

Los datos de entrenamiento son 108 lineas reales de 3 paginas del corpus Pinkas, con aumento de datos activado (modulo `pinkas_augment.py`). Las paginas retenidas para evaluacion son: Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2 y Page 116_1. El conjunto de desarrollo son 3 paginas (108 lineas) con contraste estirado y decodificacion greedy. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF/DPO, algo esperable en un modelo OCR.

## Capacidades

- Reconocimiento de texto manuscrito hebreo historico a nivel de linea de imagen.
- Transcripcion secuencial mediante decodificacion CTC (greedy en la evaluacion reportada).
- Entrenamiento con aumento de datos, lo que aporta cierta robustez a variaciones de rotacion y contraste.
- Salida de secuencia de caracteres alineada con la linea de entrada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades generativas de texto libre, matematicas, codigo ni vision general.
- Capacidades multilingues: limitadas al hebreo del corpus Pinkas; no se declaran otros idiomas.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo puede transcribir lineas de texto de documentos del corpus Pinkas, sirviendo como primer paso en un pipeline de humanidades digitales.
- Baseline de investigacion en OCR historico: util para comparar nuevas tecnicas de aumento de datos o arquitecturas contra un resultado reproducible con CER/WER publicados.
- Prototipado de lectores CTC: al ser un modelo compacto y con licencia MIT, sirve como punto de partida para experimentar con arquitecturas CRNN en otros corpus.
- Evaluacion de tecnicas de preprocesado: el uso de contraste estirado en el conjunto de desarrollo permite medir el impacto de mejoras de imagen sobre la tasa de error.
- Reproducibilidad academica: la publicacion de `results.json`, `dev_predictions.tsv` y el log de entrenamiento permite auditar y replicar el experimento.
- Docencia en vision por computador: ejemplo didactico de pipeline CRNN+CTC con particion fold y metricas CER/WER.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.2358 |
| WER (Word Error Rate) | 0.6690 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parametros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4090 y similares; tambien puede ejecutarse en CPU.
- Opciones de despliegue: al ser un modelo CRNN personalizado, requiere cargar los pesos con el codigo del autor (no es compatible directamente con vLLM, TGI ni Ollama). Se puede servir con un wrapper Python propio (PyTorch + safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (OCR historico hebreo con CRNN+CTC) con parametros, contexto y licencia verificables.

## Limitaciones y advertencias

- Entrenado sobre solo 108 lineas de 3 paginas: riesgo alto de sobreajuste y baja generalizacion a otros manuscritos o estilos caligraficos.
- CER de 0.2358 y WER de 0.6690 en desarrollo: el WER es especialmente alto, lo que limita su uso en produccion sin revision humana.
- Sesgos conocidos: no documentados; cabe esperar sesgo hacia el estilo y la ortografia del corpus Pinkas.
- Riesgo de alucinacion: en OCR se manifiesta como sustituciones o inserciones de caracteres, no como texto inventado libre; aun asi, requiere validacion.
- Limitaciones de idioma: solo hebreo manuscrito historico del corpus Pinkas; no se declaran otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, por lo que conviene atribuir el corpus.
- Caveat para produccion: el modelo es un experimento piloto (exp42) con 0 descargas y 0 likes; no hay garantia de mantenimiento ni de soporte.
- El pipeline no esta declarado en Hugging Face, lo que complica su uso con `transformers` de forma estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k3p
- The Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible en la informacion proporcionada como URL directa
- Paper asociado al corpus Pinkas: no disponible en la informacion proporcionada
- Repositorio de codigo del autor: no disponible en la informacion proporcionada
