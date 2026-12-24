# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/OCR de línea) desarrollado por el usuario `cyttic`, correspondiente al experimento 42 (`run crnn_p3pre_aug_k1`) de su serie "Pinkas pilot". Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC entrenada desde cero sobre un conjunto sintético de glifos hebreos generado por LLM (`cyttic/heb-pinkasglyph-k1p-llmgen-50k`), orientada a la lectura de documentos históricos manuscritos del corpus Pinkas.

El modelo cuenta con 5.329.926 parámetros (aproximadamente 5,3 M) y se distribuye en formato `safetensors` bajo licencia CC-BY-NC-SA-4.0, lo que restringe su uso a fines no comerciales. Su relevancia es acotada: no es un modelo de lenguaje general, sino un componente especializado de un pipeline de transcripción documental histórica, útil para investigadores que trabajen con manuscritos hebreos antiguos y quieran reproducir o continuar el experimento.

Los resultados publicados por el autor son modestos: sobre tres páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy) obtiene CER 0.5315 y WER 0.9698, lo que indica un reconocimiento todavía muy parcial y lejos de ser utilizable en producción sin una fase posterior de entrenamiento o corrección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificación CTC orientada a OCR de líneas |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (entrenamiento centrado en glifos hebreos del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con cabeza CTC. El autor indica un preentrenamiento "from scratch" con semilla 42 y un conjunto sintético de 50.000 muestras (`cyttic/heb-pinkasglyph-k1p-llmgen-50k`) compuesto por glifos hebreos generados mediante LLM para simular estilos manuscritos. Durante el entrenamiento se aplicó *augmentation* definida en `exp42_pinkas/pinkas_augment.py` (`aug` en el nombre del run), lo que presumiblemente introduce variaciones de ruido, contraste o deformaciones geométricas.

Los datos de evaluación proceden del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): tres páginas de desarrollo con 108 líneas procesadas con estiramiento de contraste y decodificación greedy. No se documenta en la información disponible el número de épocas, la composición exacta del dataset sintético, la profundidad de la CNN ni el tamaño de las capas recurrentes.

## Capacidades

- Reconocimiento de líneas de texto manuscrito en glifos hebreos del dominio Pinkas.
- Decodificación CTC a nivel de carácter sobre secuencias de imagen.
- Entrenamiento con datos sintéticos generados por LLM, pensado para compensar la escasez de anotaciones reales.
- Evaluación con métricas CER y WER a nivel de línea.
- No soporta *tool calling*, agentes, visión general ni generación de texto libre.
- No se documentan capacidades multilingües adicionales más allá del alfabeto hebreo objetivo.

## Casos de uso

- **Transcripción experimental de manuscritos históricos hebreos**: el modelo puede servir como línea base (baseline) para medir el impacto de datos sintéticos en OCR histórico, comparando su CER de 0.5315 frente a modelos entrenados con datos reales del corpus Pinkas.
- **Generación de etiquetas sintéticas para preentrenamiento**: útil como primera fase de un pipeline en el que se preentrena un CRNN con glifos generados y después se ajusta con manuscritos anotados, aprovechando el bajo coste computacional de un modelo de 5,3 M de parámetros.
- **Investigación en data augmentation para OCR histórico**: el script `pinkas_augment.py` y el run `crnn_p3pre_aug_k1` permiten reproducir ablaciones sobre el efecto de la augmentation en la tasa de error de caracteres.
- **Prototipado en entornos con recursos limitados**: con 5,3 M de parámetros el modelo cabe en cualquier GPU consumer, e incluso en CPU, por lo que resulta adecuado para experimentos rápidos de tesis o validación de hipótesis.
- **Componente auxiliar de un pipeline de humanidades digitales**: puede integrarse como módulo de transcripción aproximada previa a una etapa de corrección manual o de un modelo lingüístico que refine la salida CTC.
- **Evaluación reproducible del corpus Pinkas**: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita réplicas y comparaciones con otros runs de la serie exp42.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor | Condiciones |
|---|---|---|---|
| Dev Pinkas (3 páginas, 108 líneas) | CER | 0.5315 | Contraste estirado, decodificación greedy |
| Dev Pinkas (3 páginas, 108 líneas) | WER | 0.9698 | Contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks adicionales (MLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un CRNN de 5,3 M de parámetros en `safetensors`, el peso ocupa del orden de decenas de MB; la VRAM real depende del tamaño de las imágenes de entrada y del *batch*, pero cabe holgadamente en GPUs consumer (RTX 3060, RTX 4090) y previsiblemente también en CPU.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; no requiere A100 ni H100.
- **Despliegue**: no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo de texto). La inferencia debe hacerse con el código de entrenamiento del autor o un wrapper PyTorch propio.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k | CRNN + CTC (OCR hebreo) | 5.329.926 | CC-BY-NC-SA-4.0 | Hugging Face |
| CRNN clásico (Shi et al., 2015) | CRNN + CTC | variable | código abierto / paper | Referencia académica |
| TrOCR / modelos ViT+Transformer OCR | Transformer encoder-decoder | decenas a cientos de millones | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- **Rendimiento bajo**: CER 0.5315 y WER 0.9698 son métricas compatibles con un modelo en fase experimental, no apto para producción sin entrenamiento adicional.
- **Dominio muy restringido**: entrenado sobre glifos hebreos sintéticos del corpus Pinkas; no se espera generalización a otros alfabetos o estilos.
- **Evaluación mínima**: solo tres páginas y 108 líneas de desarrollo, con contraste estirado; la varianza de la métrica puede ser alta.
- **Licencia**: CC-BY-NC-SA-4.0 prohíbe el uso comercial y obliga a compartir derivados bajo la misma licencia.
- **Sin documentación de sesgos ni riesgos de alucinación**: al no ser un modelo generativo, el riesgo principal es la transcripción errónea, no la fabricación de texto.
- **Falta de información sobre idiomas, cuantizaciones y pipeline**: no se documentan en la ficha del Hub.
- **Repositorio sin descargas ni likes**: modelo de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k
- Corpus Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): referencia citada en la model card (enlace directo no disponible en la información proporcionada)
- Conjunto sintético `cyttic/heb-pinkasglyph-k1p-llmgen-50k`: referencia citada en la model card (enlace directo no disponible en la información proporcionada)
