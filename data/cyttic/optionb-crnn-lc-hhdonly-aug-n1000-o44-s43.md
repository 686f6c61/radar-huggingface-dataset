# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o44-s43

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o44-s43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`. Se trata de una red convolucional recurrente (CRNN) con capa de salida CTC, construida al estilo de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. El modelo está entrenado desde cero sobre el split "HHD Option-B" (`cyttic/hhd-optionb-split`), un conjunto de líneas manuscritas etiquetadas por escritor.

Con 5.329.926 parámetros, el modelo corresponde a un experimento de curva de aprendizaje (*learning curve*) con 1000 líneas de entrenamiento procedentes de 94 escritores, con aumentación de datos activada y semilla 43. Su relevancia es metodológica más que de producto: documenta el comportamiento de una arquitectura CRNN-CTC clásica en un régimen de datos reducido, con métricas de test publicadas (CER 0,1044 y WER 0,4297 sobre 955 líneas) y artefactos de evaluación incluidos en el repositorio.

No se trata de un modelo generativo de lenguaje: no tiene ventana de contexto en tokens, no soporta tool calling ni capacidades multilingües documentadas. Es un modelo especializado de transcripción de líneas de texto manuscrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen de línea de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio con `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de reconocimiento de líneas: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia y una cabeza de clasificación entrenada con pérdida CTC. Este esquema es el habitual en los modelos estilo PyLaia para HTR y permite decodificar transcripciones sin segmentación previa a nivel de carácter.

El entrenamiento se realizó desde cero sobre el split HHD Option-B, con 1000 líneas de entrenamiento de 94 escritores mediante subconjuntos anidados (`SUBSET_SEED 44`). Se aplicó aumentación de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y no se ejecutó una segunda fase. El mejor checkpoint corresponde a la época 57, evaluado sobre el 20 % fijo de escritores de validación (dev). En test (955 líneas, decodificación greedy con entrada con contraste ampliado) se obtuvieron CER 0,1044 y WER 0,4297. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC.
- Transcripción de secuencias de caracteres sin segmentación explícita previa.
- Robustez parcial a variabilidad de escritura gracias a la aumentación de datos aplicada en entrenamiento.
- Salida de predicciones por línea con métricas CER y WER evaluables (incluye `test_predictions.tsv`).
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No incluye modo de razonamiento, visión general fuera del dominio HTR ni audio.

## Casos de uso

- Digitalización de archivos históricos manuscritos: el modelo transcribe líneas de texto con CER de 0,1044 en el conjunto de test, adecuado para procesos de indexación donde se tolera revisión humana posterior.
- Línea base de investigación en HTR: sirve como referencia reproducible (semilla 43, 1000 líneas, 94 escritores) para comparar arquitecturas CRNN-CTC en regímenes de datos reducidos.
- Estudio de curvas de aprendizaje: el run `lc_hhdonly_n1000_o44_s43` permite analizar cómo escala una CRNN clásica al aumentar el número de líneas etiquetadas.
- Análisis de impacto de la aumentación: al estar activada (`pinkas_augment.py`), puede compararse frente a runs sin aumentación para medir su efecto en escritores no vistos.
- Evaluación de preprocesado de imagen: el uso de entrada con contraste ampliado en test permite medir la sensibilidad del modelo a técnicas de normalización de imagen.
- Integración en pipelines de transcripción con revisión humana: al ser un modelo pequeño (5,33 M de parámetros) y con licencia MIT, puede desplegarse en servidores modestos para asistir en tareas de catalogación documental.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1044 | Test (955 líneas, greedy, contraste ampliado) |
| WER | 0,4297 | Test (955 líneas, greedy, contraste ampliado) |
| Mejor época | 57 | Dev fijo (20 % de escritores) |

No se han publicado resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este dominio; las únicas métricas publicadas son CER y WER del conjunto de test.

## Requisitos de hardware

- Con 5,33 M de parámetros, la inferencia en precisión completa ocupa aproximadamente 21 MB de pesos (FP32) o ~10 MB en FP16; la VRAM efectiva la determina el tamaño del lote de imágenes de línea, no los parámetros.
- Cabe en cualquier GPU de consumo, incluidas tarjetas con 4 GB o menos (GTX 1650, RTX 3050, RTX 4090), así como en CPU para volúmenes moderados.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100, aunque el cuello de botella será el preprocesado de imagen y la decodificación CTC.
- Opciones de despliegue: al seguir el estilo PyLaia, el formato natural es el ecosistema PyLaia (`pylaia-htr-decode-ctc`) sobre PyTorch; no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o44-s43 | 5,33 M | no aplica (imagen de línea) | MIT | Hugging Face (0 descargas, 1 like) |
| Otros modelos CRNN-PyLaia del mismo autor | no disponible | no disponible | no disponible | no disponibles en la informacion |
| Modelos Transformer de HTR tipo TrOCR | no disponible en la informacion | no disponible | no disponible | no disponibles en la informacion |

No se dispone de datos de modelos comparables en la información proporcionada; la comparativa debería ampliarse consultando las colecciones públicas de HTR de Hugging Face y los repositorios de referencia de PyLaia y TrOCR.

## Limitaciones y advertencias

- Entrenado con solo 1000 líneas de 94 escritores: la generalización a escritores y estilos fuera de ese subconjunto está limitada por el tamaño de datos.
- El WER de 0,4297 indica que, aunque el CER es moderado (0,1044), la identificación exacta de palabras completas es sensible a errores en caracteres individuales.
- Las métricas de test se obtuvieron con decodificación greedy y entrada con contraste ampliado; el rendimiento puede degradarse con otras condiciones de captura.
- No hay datos documentados sobre sesgos por idioma, alfabeto o tipo de escritura; la información de idiomas del modelo no está disponible en los metadatos.
- Riesgo de alucinación en el sentido de sustituciones o inserciones de caracteres incoherentes propia de la decodificación CTC, especialmente en líneas ruidosas o cortadas.
- Uso comercial permitido por licencia MIT, aunque el estado experimental del run (curva de aprendizaje, sin fase 2) aconseja validación propia antes de llevarlo a producción.
- Repositorio con 0 descargas y tamaño reportado de 0,0 GB: conviene verificar la integridad de los artefactos al descargar.
- No se documentan compatibilidades con cuantización ni con motores de inferencia estándar de LLM; el soporte esperado es el de PyTorch/PyLaia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o44-s43
- Split de datos referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Script de aumentación referenciado: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL directa en la información disponible)
