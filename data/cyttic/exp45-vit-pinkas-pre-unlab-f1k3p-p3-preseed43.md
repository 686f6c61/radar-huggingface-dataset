# cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43

## Resumen

exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43 es un modelo de visión por computador desarrollado por el usuario cyttic, orientado al reconocimiento de texto manuscrito (lectura CTC) sobre el conjunto de datos Pinkas. Se trata de un Vision Transformer (ViT) entrenado desde cero ("pretrain from scratch") con semilla 43, como parte del denominado "Pinkas pilot (exp42)". El modelo tiene 88.496.664 parámetros totales (aproximadamente 88,5 M), se distribuye en formato safetensors con un tamaño de repositorio de 0,4 GB y se publica bajo licencia MIT.

El modelo resuelve la tarea de reconocimiento de texto en imágenes de documentos históricos manuscritos, empleando una cabeza de decodificación CTC (Connectionist Temporal Classification) acoplada a un backbone ViT. Su interés radica en que forma parte de una línea experimental de lectura de manuscritos hebreos (conjunto Pinkas) con datos sintéticos generados por LLM, y en que proporciona métricas de evaluación concretas sobre páginas de desarrollo: CER 0,2809 y WER 0,8009 sobre 3 páginas y 108 líneas con contraste estirado y decodificación greedy.

El modelo se publica con fecha 30 de diciembre de 2026, sin descargas ni "likes" registrados en el momento de la consulta, y no dispone de pipeline declarado en el Hub. Es relevante como referencia experimental para tareas de OCR/HTR de manuscritos con pocos datos reales y abundante dato sintético, aunque sus métricas actuales indican un rendimiento aún limitado (WER del 80 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto |
| Parametros totales | 88.496.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el conjunto de datos Pinkas corresponde a manuscritos hebreos, pero el Hub no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,4 GB |
| Pipeline declarado | No disponible |
| Creado / actualizado | 2026-12-30 / 2026-12-30 |

## Arquitectura y entrenamiento

El modelo emplea un backbone de tipo Vision Transformer (ViT) con una cabeza de decodificación CTC, lo que lo sitúa en la familia de modelos de reconocimiento de texto en imágenes (HTR/OCR) que predicen secuencias de caracteres directamente a partir de la imagen sin necesidad de un módulo de atención autoregresiva. El entrenamiento se realizó desde cero ("pretrain from scratch") con semilla 43, dentro del denominado "Pinkas pilot (exp42)", en la ejecución `pre_unlab-f1k3p_P3_ps43`.

Los datos de entrenamiento provienen del conjunto sintético `cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k`, generado con LLM, junto con datos del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). Se aplicó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, concretamente un "A1 rotation fold 1". Las páginas reservadas para evaluación (held-out) son: pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. No se dispone de información sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO (no aplicable en un modelo CTC).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de documentos (lectura CTC) sobre el dominio Pinkas.
- Decodificación greedy de secuencias de caracteres a partir de la salida del ViT.
- Procesamiento de páginas y líneas de manuscritos (el conjunto de desarrollo consta de 3 páginas y 108 líneas).
- Entrenamiento y evaluación con datos sintéticos generados por LLM combinados con datos reales del Pinkas Dataset.
- Aumento de datos durante el entrenamiento (rotación A1, fold 1).
- No se declara soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües generales.
- No se declara modo de razonamiento ("thinking") ni capacidades de visión general más allá de la lectura de texto.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo puede procesar imágenes de páginas del Pinkas Dataset y producir transcripciones CTC, útil en proyectos de preservación documental donde se dispone de este corpus concreto.
- Evaluación de pipelines de HTR con datos sintéticos: sirve como referencia para medir cuánto aporta el conjunto sintético `heb-pinkasglyph-unlab-f1k3p-llmgen-50k` frente a entrenar solo con datos reales.
- Investigación en aumento de datos para OCR/HTR: la configuración concreta (rotación A1, fold 1) permite reproducir experimentos de ablación sobre augmentación en modelos ViT+CTC.
- Punto de partida para fine-tuning en dominios documentales similares: al ser un ViT de ~88,5 M de parámetros y licencia MIT, puede adaptarse a otros corpus de manuscritos con recursos moderados.
- Prototipado de lectura de líneas manuscritas: la salida CTC permite integrar el modelo en herramientas de anotación que sugieren transcripciones preliminares a revisores humanos.
- Análisis comparativo de semillas y configuraciones: al estar etiquetado con "seed 43" y "preseed43", facilita estudios de reproducibilidad y varianza entre semillas en la serie exp45.
- Validación de métricas CER/WER en documentos con contraste estirado: el modelo se evaluó en ese régimen, por lo que puede usarse para comprobar el efecto del preprocesado de imagen en la precisión.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,2809 | Dev, 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,8009 | Dev, 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no aplican a un modelo de lectura CTC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 88,5 M de parámetros en safetensors (0,4 GB de repositorio), la inferencia en precisión nativa requiere del orden de unos pocos cientos de MB de memoria, aunque no se especifica el tipo de dato.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPU de consumo (por ejemplo, RTX 4090 o inferiores), pero no hay datos confirmados.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del modelo, pero no está confirmado en la documentación.
- Opciones de despliegue: no se indican (vLLM, llama.cpp, Ollama o TGI no son aplicables directamente a un ViT+CTC; se requeriría un runtime de visión como PyTorch o ONNX, no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa con alternativas de HTR/OCR (por ejemplo, otros ViT+CTC para manuscritos) no está disponible en los datos consultados.

| Modelo | Parametros | Contexto | Rendimiento (CER/WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43 | 88,5 M | No aplica | CER 0,2809 / WER 0,8009 | MIT | Hugging Face (cyttic) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento limitado: un WER de 0,8009 y un CER de 0,2809 sobre el conjunto de desarrollo indican que la transcripción aún contiene un porcentaje elevado de errores, especialmente a nivel de palabra.
- Evaluación reducida: las métricas provienen de solo 3 páginas y 108 líneas, por lo que la generalización a otros documentos no está demostrada.
- Dominio restringido: el modelo está entrenado específicamente para el dominio Pinkas y datos sintéticos asociados; no hay evidencia de funcionamiento fuera de ese corpus.
- Sesgos conocidos: no disponibles en la documentación; al entrenarse con datos sintéticos generados por LLM, podrían heredarse sesgos o artefactos de generación no caracterizados.
- Riesgo de alucinación: en modelos CTC la salida está restringida al vocabulario de caracteres, pero no se documenta el vocabulario ni la política de caracteres desconocidos.
- Idiomas: el Hub no declara idiomas soportados; aunque el corpus Pinkas es de manuscritos hebreos, esto no se afirma explícitamente en la model card.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantía; el Pinkas Dataset subyacente es CC-BY-4.0 y requiere atribución a Rabaev, Kurar Barakat y El-Sana (Zenodo 2019).
- Caveat de producción: no hay pipeline declarado, ni datos de cuantización, ni latencia/throughput; se recomienda validación adicional antes de cualquier despliegue real.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta: no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43
- Conjunto de datos sintético citado: `cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k` (referenciado en la model card; no se proporciona URL directa)
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) (referenciado en la model card; no se proporciona URL directa)
- Paper: no disponible
- Blog: no disponible
- Repositorio de código: no disponible (se menciona `exp42_pinkas/pinkas_augment.py` sin URL)
- Demo: no disponible
