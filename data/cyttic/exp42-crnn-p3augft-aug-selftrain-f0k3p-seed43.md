# cyttic/exp42-crnn-p3augft-aug-selftrain-f0k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-selftrain-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HWR/OCR de línea completa) desarrollado por el usuario `cyttic` dentro de la serie experimental "exp42" o "Pinkas pilot", orientada al reconocimiento de manuscritos históricos en hebreo del *Pinkas Dataset*. Se trata de una red neuronal convolucional recurrente (CRNN) con cabeza de clasificación CTC, afinada a partir del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` con semilla 43.

El modelo resuelve el problema de transcripción automática de líneas manuscritas cuando los transcriptos reales son escasos: combina 108 líneas anotadas de 3 páginas de adaptación con 160 líneas adicionales de otras páginas cuyas etiquetas provienen de las predicciones de un modelo previo de 3 páginas (autoentrenamiento, *self-training*), y aplica aumento de datos durante el entrenamiento (rotación, *fold* 0). Con unos 5,33 millones de parámetros, es un modelo pequeño y desplegable en CPU o en GPU de gama de consumo.

Su relevancia radica en el paradigma de adaptación de bajo recurso para patrimonio documental: en lugar de fine-tuning supervisado masivo, emplea pseudoetiquetado y aumentación geométrica sobre un dominio muy específico (filigranas/glyph de Pinkas). Los resultados publicados en la model card reportan CER 0,1372 y WER 0,4529 sobre un conjunto de desarrollo de 108 líneas (3 páginas, con estiramiento de contraste y decodificación greedy).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de imagen de línea, sin contexto de lenguaje natural) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; se podría cuantizar a fp16/int8, pero no se documenta) |
| Idiomas soportados | no disponible; por el dataset de entrenamiento (Pinkas) corresponde a hebreo manuscrito histórico |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para OCR de líneas: un extractor convolucional procesa la imagen de la línea de texto y un módulo recurrente modela la secuencia de características, que se decodifica con pérdida CTC sin alineación carácter a carácter. El modelo parte del checkpoint `exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` y se afina en una fase de adaptación con datos limitados.

El entrenamiento de esta ejecución (`lines_f0_s43`, semilla 43) utiliza 108 líneas reales de 3 páginas de adaptación más 160 líneas de otras páginas etiquetadas con las predicciones de un modelo de 3 páginas (autoentrenamiento, sin transcriptos humanos para esas 160 líneas). Se activa aumento de datos implementado en `exp42_pinkas/pinkas_augment.py`, con rotación y *fold* 0, y se reservan como páginas de evaluación `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. Los datos provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito por línea completa (transcripción secuencial con CTC).
- Especialización en manuscritos históricos del corpus Pinkas (hebreo).
- Adaptación a dominio mediante autoentrenamiento y aumentación geométrica.
- Inferencia sobre líneas preprocesadas con estiramiento de contraste (según la configuración de desarrollo).
- Generación de texto libre, razonamiento, código: no disponible / no aplica, no es un modelo de lenguaje.
- Tool calling, agentes, modo thinking: no disponible / no aplica.
- Capacidades multimodales más allá de imagen de línea: no disponible.

## Casos de uso

- Digitalización de manuscritos históricos en hebreo: el modelo transcribe líneas del corpus Pinkas y sirve de base para pipelines de OCR de archivos comunitarios con anotación muy escasa.
- Etiquetado asistido (pseudoetiquetado): las predicciones del modelo pueden alimentar rondas adicionales de autoentrenamiento sobre páginas no anotadas, reduciendo el coste de transcripción manual.
- Reentrenamiento incremental por página o por escriba: su tamaño de 5,33 M de parámetros permite afinar con decenas de líneas y validar en páginas reservadas, como hace la propia model card.
- Despliegue en recursos limitados: al ser un modelo pequeño, puede ejecutarse en CPU o GPU de consumo para proyectos de digitalización sin infraestructura de gran escala.
- Evaluación de técnicas de aumento de datos: sirve como caso de estudio controlado comparando runs con y sin aumentación (variable `aug`), rotación y semilla.
- Investigación en reconocimiento de escritura histórica de bajo recurso: referencia reproducible con semilla fijada (43), páginas de test explícitas y métricas CER/WER documentadas.

## Benchmarks y rendimiento

| Conjunto | CER | WER | Configuración |
|---|---|---|---|
| Dev (3 páginas, 108 líneas) | 0,1372 | 0,4529 | Estiramiento de contraste, decodificación greedy |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU viable: con 5,33 M de parámetros el modelo es muy ligero y no requiere GPU dedicada para transcripción por línea.
- VRAM estimada en GPU: del orden de decenas o cientos de MB en fp32/fp16, muy por debajo de los 4 GB de cualquier GPU de consumo (estimación orientativa; no documentada por el autor).
- GPUs recomendadas: cualquiera de gama de consumo (GTX/RTX), así como A100/H100 si se integra en un pipeline de digitalización a gran escala.
- Opciones de despliegue: formato safetensors; el autor no documenta recetas específicas para vLLM, llama.cpp, Ollama o TGI (ninguno de ellos es estándar para CRNN CTC). Requiere cargar el modelo con el código de entrenamiento correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-selftrain-f0k3p-seed43 | CRNN CTC (OCR línea manuscrita, hebreo histórico) | 5,33 M | no aplica | MIT | safetensors en Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k | CRNN CTC (checkpoint base) | no disponible | no aplica | no disponible | Hugging Face |
| Otros modelos OCR de manuscritos históricos (p. ej., Kraken, Transkribus basados en CRNN/Transformer) | CRNN/HTR | no disponible | no aplica | variable | repositorios propios |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación/mal transcrito: el WER de 0,4529 en dev es elevado; el modelo puede producir caracteres o secuencias incorrectas en líneas mal segmentadas o con contraste bajo.
- Dominio muy restringido: entrenado para manuscritos Pinkas en hebreo; no se garantiza generalización a otros alfabetos, escrites o idiomas.
- Dependencia de etiquetas pseudo-anotadas: 160 de las 268 líneas usan etiquetas predichas por otro modelo, lo que puede propagar errores sistemáticos.
- Preprocesamiento sensible: las métricas reportadas asumen estiramiento de contraste y decodificación greedy; otro preprocesamiento puede degradar el rendimiento.
- Sin pipeline declarado en el Hub (`pipeline: no disponible`), por lo que la carga implica conocer la arquitectura CRNN del autor.
- Licencia MIT en los pesos; los datos de origen (Pinkas Dataset) tienen licencia CC-BY-4.0 y requieren atribución.
- Sin documentación de cuantizaciones ni de despliegue estándar (vLLM, Ollama, etc.).
- Descargas y likes nulos en el Hub en la fecha de la ficha; ecosistema de código mínimo fuera del autor.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-selftrain-f0k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se incluido en la información proporcionada.
