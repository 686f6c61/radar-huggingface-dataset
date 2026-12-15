# cyttic/exp42-crnn-hhdaugft-aug-k3p-seed43

## Resumen

`exp42-crnn-hhdaugft-aug-k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un ajuste fino (finetune) del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, entrenado sobre 83 líneas reales del dataset Pinkas procedentes de 3 páginas de adaptación, con aumento de datos activado durante el entrenamiento.

El modelo está orientado a la lectura de texto manuscrito histórico del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos hebreos. Con 5.329.926 parámetros, es un modelo pequeño y ligero, adecuado para experimentos de investigación en reconocimiento de escritura histórica más que para despliegues de propósito general.

Su relevancia es limitada y experimental: se trata de una ejecución piloto (`exp42`) con métricas de desarrollo modestas (CER 0.1981, WER 0.5848 sobre 108 líneas de 3 páginas), sin pipeline declarado ni idiomas especificados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un esquema clásico para reconocimiento de texto en imágenes: capas convolucionales para extraer características visuales, capas recurrentes para modelar la secuencia y una cabeza CTC para alinear la salida con la transcripción sin necesidad de segmentación carácter a carácter. El modelo parte de un checkpoint previo (`cyttic/optionb-crnn-hhdonly-aug-s42`) y se ajusta con semilla 43.

El entrenamiento se realizó sobre 83 líneas reales del dataset Pinkas extraídas de 3 páginas de adaptación, con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. No se dispone de información sobre el número total de tokens, la composición completa del dataset ni el uso de técnicas de alineación preferencial (RLHF/DPO), que en un modelo OCR no resultan aplicables. El dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito histórico en imágenes de líneas de texto (OCR a nivel de línea).
- Decodificación CTC greedy sobre las salidas del modelo.
- Entrenado específicamente sobre el corpus Pinkas (manuscritos hebreos), por lo que su dominio es muy acotado.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni modo de pensamiento.
- No se documentan capacidades de visión más allá del OCR de líneas.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo puede transcribir líneas de texto de páginas escaneadas del dataset Pinkas, aprovechando su entrenamiento específico sobre 83 líneas reales de ese corpus.
- Investigación en OCR histórico: sirve como punto de partida para experimentos de ajuste fino sobre manuscritos hebreos, dado su tamaño reducido (5,3 M de parámetros) y su licencia MIT.
- Evaluación comparativa de aumentos de datos: el modelo forma parte de una serie de ejecuciones (`exp42`) con semillas y configuraciones distintas, útil para medir el efecto del data augmentation en CER/WER.
- Prototipado rápido en entornos con recursos limitados: al ser un modelo pequeño en safetensors, puede cargarse en CPU o en GPU consumer para pruebas de inferencia sobre líneas individuales.
- Generación de transcripciones preliminares para revisión humana: con un CER de 0,1981 en desarrollo, las salidas pueden usarse como borrador que un transcriptor corrige.
- Análisis de líneas de manuscritos en pipelines de investigación: integrable en scripts de procesamiento por lotes que alimenten imágenes de líneas y recojan las predicciones CTC.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0.1981 | Dev: 3 paginas, 108 lineas, contrast-stretched |
| WER (greedy) | 0.5848 | Dev: 3 paginas, 108 lineas, contrast-stretched |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 5,3 M de parámetros; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: carga directa con la librería `transformers` o `safetensors`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna de la misma serie, el modelo parte de `cyttic/optionb-crnn-hhdonly-aug-s42`, pero no se han publicado métricas de ese checkpoint en la información disponible para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-k3p-seed43 | 5.329.926 | no disponible | 0.1981 | MIT | Hugging Face |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 83 líneas reales de 3 páginas del corpus Pinkas; su generalización a otros manuscritos o dominios no está demostrada.
- Métricas de desarrollo modestas: CER 0.1981 y WER 0.5848 indican que aproximadamente una de cada cinco caracteres y más de la mitad de las palabras se predicen incorrectamente en el conjunto de desarrollo.
- Conjunto de evaluación pequeño (108 líneas de 3 páginas), por lo que las métricas tienen alta varianza y no deben extrapolarse.
- Riesgo de alucinación en OCR: la decodificación CTC greedy puede producir caracteres espurios o saltos en líneas con ruido, contraste deficiente o escritura atípica.
- Sesgos conocidos: no documentados, pero el modelo hereda los sesgos del corpus Pinkas y de la escritura hebrea histórica.
- Restricciones de licencia: el modelo se publica bajo MIT, pero el dataset Pinkas subyacente está bajo CC-BY-4.0, por lo que su uso debe respetar la atribución del corpus.
- Caveat para producción: no hay pipeline declarado, ni idiomas, ni cuantizaciones documentadas; el modelo está pensado para experimentación, no para despliegue en producción sin validación adicional.
- No se documenta soporte multilingüe ni de otros alfabetos distintos del hebreo del corpus Pinkas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
