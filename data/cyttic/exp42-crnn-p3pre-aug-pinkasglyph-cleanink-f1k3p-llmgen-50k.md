# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f1k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f1k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con capa CTC, desarrollado por el usuario `cyttic`. No es un modelo de lenguaje generativo pese a la terminación "llmgen" del identificador: se trata de un lector CRNN entrenado desde cero (seed 42) sobre un conjunto sintético denominado `cyttic/heb-pinkasglyph-cleanink-f1k3p-llmgen-50k`, orientado a la lectura de manuscritos hebreos del corpus Pinkas.

El modelo resuelve la transcripción de líneas de texto manuscrito en hebreo mediante reconocimiento secuencia-a-secuencia con CTC. Su relevancia es acotada: es un experimento de investigación (run `ink_f1_pre_s42` del piloto Pinkas, exp42) con 5.329.926 parámetros y resultados modestos (CER 0,2670 y WER 0,7726 en tres páginas de desarrollo), publicado con licencia MIT y sin descargas ni likes en el momento de la consulta.

La información disponible es limitada: la model card no detalla arquitectura interna, longitud de contexto, cuantizaciones ni idiomas, por lo que varios campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (el corpus de entrenamiento es manuscrito hebreo del Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "crnn CTC reader", es decir, una CRNN que combina capas convolucionales para extracción de características visuales con capas recurrentes y una cabeza CTC para alinear la secuencia de salida sin segmentación previa. El entrenamiento se realizó desde cero (pretrain from scratch) con semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleanink-f1k3p-llmgen-50k`.

Se aplicó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, con un "A1 rotation fold 1". Las páginas retenidas para evaluación son `pinkas:Page 130_2`, `115_1`, `121_2`, `130_1`, `107_1` y `122_1`. Los datos Pinkas proceden de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo 2019, CC-BY-4.0). No se especifican número de tokens, composición del dataset ni uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de línea mediante decodificación CTC.
- Lectura de páginas del corpus Pinkas con imágenes preprocesadas (se menciona "contrast-stretched" en la evaluación de desarrollo).
- Decodificación greedy (según la model card).
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión general: es un modelo OCR especializado.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidad especial: ninguna declarada más allá del aumento de datos con rotación.

## Casos de uso

- Transcripción de manuscritos hebreos históricos: el modelo puede procesar líneas del corpus Pinkas y producir transcripciones para digitalización de archivos, aunque su CER de 0,2670 exige revisión humana posterior.
- Investigación en OCR de escritura hebrea: sirve como línea base reproducible (seed 42, pesos safetensors, licencia MIT) para comparar mejoras en aumento de datos o arquitecturas CRNN.
- Prototipado de pipelines OCR con CTC: útil para validar etapas de preprocesado (contraste, rotación) antes de escalar a modelos mayores.
- Generación de datos sintéticos de entrenamiento: su identificador referencia un conjunto sintético, por lo que puede emplearse para estudiar el impacto de datos sintéticos en OCR de hebreo.
- Evaluación comparativa de aumento de datos: el script `pinkas_augment.py` y el fold de rotación permiten medir experimentalmente el efecto del aumento sobre CER/WER.
- Docencia y reproducción de experimentos: al ser un modelo pequeño (5,3 M de parámetros) y con licencia MIT, es adecuado para laboratorios que quieran reproducir pipelines CRNN+CTC sin requisitos de hardware elevados.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| CER | 0,2670 | 3 páginas de desarrollo, 108 líneas, contrast-stretched, greedy |
| WER | 0,7726 | 3 páginas de desarrollo, 108 líneas, contrast-stretched, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; esos benchmarks no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,3 M de parámetros, la huella de memoria es mínima (del orden de decenas de MB en fp32), aunque la model card no la cifra.
- GPU recomendadas: no disponible; cualquier GPU consumer o incluso CPU es suficiente por el tamaño del modelo.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU.
- Opciones de despliegue: no se especifican en la model card; al publicarse en safetensors, requiere cargar los pesos con PyTorch o un framework compatible. No se indica soporte de llama.cpp, Ollama ni vLLM (no aplicables a un CRNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f1k3p-llmgen-50k | CRNN CTC OCR | 5.329.926 | No disponible | CER 0,2670 / WER 0,7726 (dev, 3 páginas) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,2670 y WER de 0,7726 implican que aproximadamente una de cada cuatro caracteres y más de tres de cada cuatro palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Evaluación reducida: las métricas provienen de solo 3 páginas (108 líneas) de desarrollo, lo que limita la fiabilidad estadística.
- Dominio restringido: entrenado sobre un conjunto sintético específico (`heb-pinkasglyph-cleanink-f1k3p-llmgen-50k`) y evaluado en páginas Pinkas; no hay evidencia de generalización a otros manuscritos o idiomas.
- Preprocesado dependiente: los resultados de desarrollo se obtuvieron con imágenes "contrast-stretched" y decodificación greedy; otros preprocesados pueden degradar el rendimiento.
- Idiomas no declarados: la model card no lista idiomas soportados; el uso con hebreo se infiere del corpus, no de una declaración explícita.
- Sin datos de sesgo, alucinación o latencia: no disponibles.
- Licencia MIT: permite uso comercial, pero el corpus fuente Pinkas tiene licencia CC-BY-4.0, por lo que conviene verificar atribución si se redistribuyen derivados.
- Modelo con 0 descargas y 0 likes: sin validación externa de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f1k3p-llmgen-50k
- Conjunto sintético referenciado: `cyttic/heb-pinkasglyph-cleanink-f1k3p-llmgen-50k` (no se proporciona URL directa)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) (no se proporciona URL directa)
- Script de aumento: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL directa)
