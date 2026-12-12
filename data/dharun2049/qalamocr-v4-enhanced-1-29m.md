# dharun2049/QalamOCR-V4-Enhanced-1.29M

## Resumen

QalamOCR V4 Enhanced es una red neuronal compacta de reconocimiento óptico de caracteres (OCR) para texto árabe, desarrollada por el usuario dharun2049. Con tan solo 1.294.134 parámetros, el modelo se entrena desde cero sobre 150.000 imágenes sintéticas de líneas de texto árabe y alcanza un 8,98 % de tasa de error de carácter (CER) en el subconjunto PATS-OCR del benchmark KITAB-Bench, según los datos declarados por el autor. El modelo no emplea ningún backbone preentrenado ni ajuste por refuerzo: es una línea base CTC pura pensada para estudiar los límites de las arquitecturas especializadas bajo presupuestos de cómputo y parámetros muy restrictivos.

La propuesta resulta relevante porque demuestra que un modelo de menos de 1,3 millones de parámetros, con un checkpoint de 2,54 MiB, puede superar en CER a sistemas comerciales como GPT-4o o Azure OCR en una tarea acotada de reconocimiento de líneas de texto árabe. Está orientado a despliegues en el borde (edge) y a pipelines OCR con detección de líneas externa, no a comprensión documental completa.

El modelo se distribuye como implementación personalizada de PyTorch (no es compatible con `AutoModel` de Transformers) e incluye un script de inferencia experimental. La licencia no está especificada en la información disponible, lo que condiciona cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC personalizada en PyTorch (implementación propia, sin backbone preentrenado) |
| Parametros totales | 1.294.134 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de 48 x 1024 píxeles) |
| Tipos de cuantizacion | No disponible (checkpoint en FP16; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Árabe (ar) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (2,54 MiB); no se indica safetensors ni GGUF |
| Clases de salida | 491 |
| Objetivo de entrenamiento | CTC (Connectionist Temporal Classification) |
| Decodificación | CTC greedy |
| Inicialización | Aleatoria (sin backbone preentrenado) |
| Muestras de entrenamiento | 150.000 |
| Pasos de entrenamiento | 30.000 |
| Huella FP16 | 2,47 MiB |

## Arquitectura y entrenamiento

QalamOCR V4 Enhanced es una red neuronal compacta inicializada de forma aleatoria y entrenada desde cero con el objetivo CTC, sin capa de atención ni backbone preentrenado. Procesa imágenes de líneas de texto con geometría fija de 48 x 1024 píxeles y produce secuencias sobre un vocabulario de 491 clases de salida mediante decodificación CTC greedy. El modelo gestiona texto árabe bidireccional y está diseñado específicamente para reconocimiento de líneas ya recortadas, no para detección ni segmentación.

El entrenamiento se realizó sobre 150.000 muestras del dataset sintético Hafith Synthetic 1M (revisión `25dfcab0bae466eb6e649f3d465eb5123c9a338d`, semilla 42, primer orden de shards válido), durante 30.000 pasos. No se ejecutaron actualizaciones de aprendizaje por refuerzo (RL), aunque estaban planificadas como extensión experimental; este checkpoint es la línea base CTC pura de 150K muestras para ablaciones controladas posteriores. La evaluación se hizo sobre las 500 imágenes del split de entrenamiento del dataset PATS-OCR (revisión `b43dcde0a749fef3ab49690fe07f855b420acff1`), usado exclusivamente para evaluación.

## Capacidades

- Reconocimiento de texto árabe en imágenes de líneas de texto recortadas (image-to-text).
- Manejo de texto árabe bidireccional.
- Decodificación CTC greedy sobre 491 clases de salida.
- Inferencia en GPU y CPU mediante script propio (`inference.py`).
- Inferencia por lotes de alta eficiencia: 237,84 imágenes/segundo en GPU con batch de 128 y FP16 AMP.
- Huella de memoria muy reducida: 572,57 MiB de memoria GPU pico asignada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multimodal en sentido amplio: solo entrada de imagen de línea de texto a texto.
- No incluye modo de razonamiento (thinking), visión general, audio ni generación de texto libre.

## Casos de uso

- Digitalización de documentos árabes en local: el modelo reconoce líneas de texto previamente recortadas por un detector externo, lo que permite montar un pipeline OCR completamente offline con una huella de memoria mínima (menos de 600 MiB de VRAM).
- Procesamiento por lotes de archivos escaneados: gracias a sus 237,84 imágenes/segundo en GPU con batch de 128, es adecuado para digitalizar grandes volúmenes de páginas una vez segmentadas en líneas.
- OCR en dispositivos de borde: con un checkpoint de 2,54 MiB y 1,29 M de parámetros, puede ejecutarse en CPU o en GPUs de gama baja integradas en sistemas empotrados.
- Extracción de texto en pipelines de archivo y gestión documental: se integra como etapa de reconocimiento tras un módulo de detección de líneas, aportando texto plano para indexación o búsqueda.
- Investigación en eficiencia de modelos: sirve como línea base reproducible para ablaciones controladas sobre arquitecturas compactas y presupuestos de cómputo reducidos.
- Prototipado rápido de aplicaciones de OCR árabe: el script de inferencia y el reducido tamaño del checkpoint permiten validar ideas sin infraestructura de GPU dedicada.
- Sistemas de accesibilidad o lectura asistida: reconocimiento de líneas de texto en capturas o imágenes para su conversión a texto en aplicaciones locales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el subconjunto PATS-OCR de KITAB-Bench, 500 imágenes:

| Modelo | CER (%) ↓ | WER (%) ↓ |
|:---|---:|---:|
| Qari | 0* | 0* |
| Gemini 2.0 Flash | 1 | 2 |
| Azure OCR | 3 | 10 |
| **QalamOCR V4 Enhanced** | **8,98** | **29,72** |
| Tesseract | 14 | 28 |
| OpenAI GPT-4o | 23 | 30 |
| AIN-7B | 26 | 36 |
| OpenAI GPT-4o mini | 53 | 71 |
| PaddleOCR | 77 | 100 |
| Qwen2.5-VL | 98 | 103 |
| Qwen2-VL | 102 | 102 |
| Surya | 466 | 467 |

\*Las puntuaciones de Qari aparecen redondeadas a cero en la publicación de origen. Las tasas de error pueden superar el 100 % por errores de inserción. Las puntuaciones de referencia provienen de la Tabla 9 de KITAB-Bench (arXiv:2502.14949v2).

Evaluación detallada del modelo:

| Métrica | Resultado |
|:---|---:|
| CER normalizado | 8,9827 % |
| WER normalizado | 29,7187 % |
| CER bruto | 10,4272 % |
| WER bruto | 31,1012 % |
| Exact match normalizado | 5,40 % |
| Exact match bruto | 0,00 % |
| Predicciones vacías | 0 |
| Imágenes evaluadas | 500 |
| Throughput GPU | 237,84 imágenes/s |
| Memoria GPU pico | 572,57 MiB |
| Batch size | 128 |
| Precisión | FP16 AMP |

El autor señala que la verificación independiente de las puntuaciones y la auditoría de solapamiento con los datos de entrenamiento están pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 572,57 MiB de memoria GPU pico con batch de 128 y FP16 AMP, según el autor.
- GPU recomendadas: cualquier GPU con al menos 1-2 GiB de VRAM libre; el modelo no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090 y GPUs de gama media o baja.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también se documenta inferencia en CPU.
- Opciones de despliegue: script propio `inference.py` (PyTorch); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de la familia Transformers estándar.
- Latencia y throughput: 237,84 imágenes/segundo en inferencia por lotes en GPU; el autor advierte que esta cifra mide throughput por lotes, no latencia extremo a extremo de una sola imagen ni rendimiento en CPU.
- Almacenamiento: checkpoint de 2,54 MiB, trivial para cualquier entorno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CER PATS-OCR (%) | Licencia | Disponibilidad |
|:---|---:|:---|---:|:---|:---|
| QalamOCR V4 Enhanced | 1,29 M | Línea 48 x 1024 | 8,98 | No disponible | Hugging Face |
| Tesseract | No disponible | Motor OCR clásico | 14 | Apache 2.0 (motor) | Amplia |
| Azure OCR | No disponible | Servicio en la nube | 3 | Propietaria | API comercial |
| OpenAI GPT-4o | No disponible | Multimodal general | 23 | Propietaria | API comercial |
| AIN-7B | 7 B | Modelo multimodal | 26 | No disponible | No disponible |

La comparación se limita al subconjunto PATS-OCR y no implica superioridad en razonamiento multimodal general ni en comprensión documental. Los datos de licencia y parámetros de los sistemas de referencia no están detallados en la información disponible.

## Limitaciones y advertencias

- Es un reconocedor de líneas de texto, no un sistema completo de comprensión documental: no incluye detección de layout, segmentación de líneas, extracción de tablas ni reconstrucción del orden de lectura.
- Requiere que la imagen de entrada sea una línea de texto ya recortada con geometría compatible (48 x 1024 píxeles).
- El exact match bruto es del 0,00 % y el normalizado del 5,40 %, lo que indica que rara vez reproduce la línea completa sin errores.
- El WER normalizado (29,72 %) es considerablemente alto en comparación con su CER, lo que sugiere errores que afectan a palabras completas.
- Las puntuaciones son declaradas por el autor y no han sido verificadas de forma independiente; la auditoría de solapamiento entre entrenamiento y evaluación está pendiente.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- Solo soporta árabe; no hay capacidades multilingües.
- No dispone de tool calling, agentes ni razonamiento multi-paso.
- El script de inferencia es experimental y no ha pasado pruebas de integración en tiempo de ejecución independientes.
- El rendimiento en producción requiere validación adicional según el propio autor.
- Riesgo de sesgos y alucinaciones no documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dharun2049/QalamOCR-V4-Enhanced-1.29M
- Dataset de entrenamiento (Hafith Synthetic 1M): https://huggingface.co/datasets/mdnaseif/hafith-synthetic-1m
- Dataset de evaluación (PATS-OCR): https://huggingface.co/datasets/ahmedheakl/arocrbench_patsocr
- Paper KITAB-Bench: https://arxiv.org/html/2502.14949v2
- Referencia arXiv: https://arxiv.org/abs/2502.14949
