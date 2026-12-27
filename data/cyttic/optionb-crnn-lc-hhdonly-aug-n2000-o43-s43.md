# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o43-s43

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o43-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`. Se trata de una red convolucional recurrente (CRNN) con capa de salida CTC, estructurada al estilo de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. El modelo lee líneas completas de escritura manuscrita y devuelve la transcripción de la secuencia.

El modelo se ha entrenado desde cero sobre el *split* Option-B del conjunto HHD (`cyttic/hhd-optionb-split`), en el experimento `lc_hhdonly_n2000_o43_s43` con semilla 43. Su interés es fundamentalmente experimental: forma parte de una curva de aprendizaje (*learning curve*) con 2000 líneas de entrenamiento procedentes de 174 escritores, lo que permite estudiar el rendimiento del modelo en escenarios de datos limitados.

Los resultados publicados por el autor en la model card son un CER de 0,0822 y un WER de 0,3474 sobre un conjunto de test de 955 líneas, evaluado con decodificación voraz (*greedy*) sobre entrada con contraste estirado. El mejor *epoch* fue el 65, sobre el 20 % fijo de escritores de validación, sin fase 2 de refinamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de secuencia a secuencia para líneas de texto, no de contexto conversacional) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (entrenado sobre líneas manuscritas del dataset HHD) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), junto con `results.json`, `test_predictions.tsv` y registros de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: cinco bloques convolucionales que extraen características visuales de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una cabeza de salida CTC que permite alinear las predicciones con la transcripción sin segmentación caracter a caracter. El diseño sigue la convención de PyLaia, un *framework* habitual en HTR histórico.

El entrenamiento se realizó desde cero con 2000 líneas de entrenamiento pertenecientes a 174 escritores, seleccionadas mediante subconjuntos anidados de escritores con `SUBSET_SEED 43`. El mejor *epoch* fue el 65, evaluado sobre un 20 % fijo de escritores de validación, y no se aplicó fase 2. El autor indica que el entrenamiento incluyó aumento de datos (*augmentation*) en tiempo de entrenamiento, implementado en `exp42_pinkas/pinkas_augment.py`. No se proporcionan detalles sobre el número total de tokens, la composición completa del dataset ni sobre el uso de RLHF/DPO (no aplicable en este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea completa mediante decodificación CTC.
- Lectura de secuencias variables de caracteres a partir de imágenes de línea.
- Preprocesamiento con contraste estirado (*contrast-stretched input*) en la evaluación publicada.
- Evaluación con decodificación voraz (*greedy*).
- No dispone de *tool calling*, razonamiento multi-paso ni capacidades de agente.
- No se documentan capacidades multilingües específicas.
- No dispone de modo *thinking*, visión ni audio en el sentido de los LLM; su entrada es una imagen de línea manuscrita.

## Casos de uso

- Digitalización de archivos históricos manuscritos: el modelo puede transcribir líneas de documentos escaneados del dominio HHD, donde se ha entrenado con escritores reales, reduciendo el trabajo manual de transcripción.
- Evaluación de curvas de aprendizaje en HTR: al haberse entrenado con 2000 líneas y 174 escritores, sirve como punto de referencia para estudiar cuánto datos necesita una CRNN-CTC para alcanzar un CER dado.
- Investigación sobre aumento de datos: el modelo incorpora el esquema `pinkas_augment.py` y puede usarse como base para comparar técnicas de *augmentation* en reconocimiento manuscrito.
- Sistemas de lectura de formularios manuscritos con pocos datos: para dominios con miles de líneas etiquetadas, un modelo de 5,3 M de parámetros es ligero y desplegable en hardware modesto.
- *Benchmark* de modelos HTR en el *split* HHD Option-B: el autor publica `test_predictions.tsv` y `results.json`, lo que facilita la reproducción y comparación con otros experimentos.
- Prototipado de pipelines de OCR histórico: el modelo puede integrarse como componente de lectura de líneas dentro de un pipeline mayor que incluya detección de líneas y segmentación de páginas.
- Estudio de la degradación con escritores no vistos: al dividirse por escritores (20 % fijo de validación), permite analizar generalización *writer-independent*.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card sobre el conjunto de test de 955 líneas (decodificación voraz, entrada con contraste estirado):

| Métrica | Valor |
|---|---|
| CER | 0,0822 |
| WER | 0,3474 |
| Líneas de test | 955 |
| Mejor epoch | 65 |
| Líneas de entrenamiento | 2000 |
| Escritores de entrenamiento | 174 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros, el modelo en precisión completa (fp32) ocupa aproximadamente 21 MB de pesos, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: no disponible. El modelo se distribuye en safetensors y se asocia a una implementación estilo PyLaia, pero la model card no detalla *runtimes* como vLLM, llama.cpp, Ollama o TGI (ninguno de ellos es aplicable a una CRNN-CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia contextual, los modelos HTR de la familia PyLaia suelen tener arquitecturas CRNN-CTC similares, pero no se dispone de datos de parámetros, contexto ni rendimiento de alternativas concretas para esta ficha.

| Modelo | Parámetros | Contexto | CER (HHD test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o43-s43 | 5.329.926 | No aplica | 0,0822 | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado con solo 2000 líneas y 174 escritores: la generalización a escritores y dominios fuera del conjunto HHD es incierta.
- El WER de 0,3474 es elevado; el modelo comete errores frecuentes a nivel de palabra, aunque el CER sea moderado.
- No se documentan sesgos específicos, pero al proceder de un corpus histórico concreto puede heredar sesgos de ese corpus.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: la decodificación CTC puede producir caracteres espurios en imágenes de baja calidad.
- No se especifican idiomas soportados; la cobertura lingüística depende del dataset HHD.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del dataset HHD subyacente, no detalladas en la información disponible.
- No se proporcionan datos de cuantización, latencia ni *throughput*, por lo que las estimaciones de producción deben validarse empíricamente.
- El modelo no es un LLM: no soporta conversación, *tool calling* ni agentes; su uso está restringido a lectura de líneas manuscritas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o43-s43
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
