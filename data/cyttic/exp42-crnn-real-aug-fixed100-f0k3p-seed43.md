# cyttic/exp42-crnn-real-aug-fixed100-f0k3p-seed43

## Resumen

`exp42-crnn-real-aug-fixed100-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/HTR) desarrollado por el usuario `cyttic` dentro de una serie de experimentos denominada "Pinkas pilot (exp42)". Se trata de un lector CRNN con decodificación CTC entrenado desde cero (finetune from scratch) sobre el conjunto de datos Pinkas, un corpus de manuscritos hebreos históricos. La ejecución concreta corresponde a la semilla 43 y utiliza datos de 3 páginas de adaptación anotadas (108 líneas reales).

El modelo resuelve el problema de transcripción automática de líneas manuscritas en documentos históricos del corpus Pinkas, aplicando aumentación de datos en tiempo de entrenamiento (rotación A1, plegado 0) y un esquema fijo de 100 épocas. Su relevancia es limitada y experimental: se trata de un artefacto de investigación con 5,3 millones de parámetros y métricas de desarrollo modestas (CER 0,2619 y WER 0,7117 sobre 108 líneas en 3 páginas que el modelo no vio durante el entrenamiento).

La ficha se basa exclusivamente en la información pública disponible en el repositorio de Hugging Face; se indica "no disponible" en aquellos campos que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza CTC (lector de líneas) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, un diseño clásico en reconocimiento de texto en imagen: una pila de capas convolucionales extrae características visuales de la línea de texto y una capa recurrente modela la secuencia antes de la proyección CTC. El entrenamiento parte de cero ("finetune from scratch"), con la semilla 43, sobre 108 líneas reales procedentes de 3 páginas de adaptación del corpus Pinkas.

El entrenamiento incorpora aumentación de datos en tiempo de ejecución, definida en el módulo `exp42_pinkas/pinkas_augment.py`, con una rotación A1 y plegado 0. Se aplicó un esquema fijo de 100 épocas y se guardó el modelo final; según la model card, las páginas de desarrollo no participaron en ninguna decisión de selección (no hubo selección de checkpoint guiado por dev). Las páginas retenidas fueron: `Page 127_1`, `Page 122_2`, `Page 113_2`, `Page 121_1`, `Page 114_2` y `Page 116_1` del corpus Pinkas.

El conjunto de datos original es *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), publicado con licencia CC-BY-4.0. No consta en la información disponible el uso de RLHF, DPO ni técnicas de alineación.

## Capacidades

- Reconocimiento de texto manuscrito por línea sobre documentos del dominio Pinkas, con salida mediante decodificación CTC.
- Decodificación greedy en la evaluación de desarrollo.
- Robustez parcial a transformaciones geométricas leves gracias a la aumentación con rotación A1.
- No consta capacidad de razonamiento, generación de código, matemáticas, visión general ni diálogo.
- No consta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el dominio de entrenamiento es el corpus Pinkas, de escritura hebrea histórica, aunque el dato no se declara en la tarjeta).
- Capacidad especial: ninguna documentada.

## Casos de uso

- Transcripción asistida de manuscritos históricos: el modelo puede pretranscribir líneas aisladas de documentos del dominio Pinkas, sirviendo como borrador para revisión humana posterior dado su CER de 0,2619.
- Experimentación académica en HTR hebreo: útil como línea base de comparación para evaluar el efecto de aumentación con rotación y plegado sobre un corpus pequeño.
- Generación de datos anotados iniciales: las predicciones sobre páginas no vistas pueden usarse como preetiquetado para acelerar la anotación manual, siempre con verificación posterior.
- Investigación en decodificación CTC: el modelo y el `results.json` permiten reproducir análisis de CER/WER y comparar decodificadores greedy frente a decodificación por búsqueda.
- Nodo de un pipeline de digitalización de archivos: combinado con segmentación previa de líneas, puede enrutarse para transcripción de documentos cuyo estilo se asemeje al dominio Pinkas.
- Estudio de robustez de arquitecturas CRNN pequeñas: con 5,3 millones de parámetros, es un caso de estudio de modelos compactos para HTR con datos escasos.

## Benchmarks y rendimiento

Resultados de desarrollo declarados en la model card (3 páginas retenidas, 108 líneas, contraste estirado y decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2619 |
| WER (Word Error Rate) | 0,7117 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible, ya que no aplican a una tarea de HTR.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras declaradas. Para un modelo de 5,3 millones de parámetros en FP32, el peso ronda los 21 MB, por lo que la inferencia cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: no disponibles; no requiere GPU de datacenter (A100, H100) ni es necesaria una RTX 4090.
- Cabe en GPU de consumo: sí, presumiblemente en cualquier GPU con unos pocos MB de VRAM libre (dato no confirmado por el autor).
- Opciones de despliegue: no disponibles; el autor no especifica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f0k3p-seed43 | 5,33 M | no disponible | cc-by-nc-sa-4.0 | Hugging Face, 0 descargas |
| Modelos HTR genéricos (Kraken, Calamari) | no disponible | no disponible | generalmente open source | repositorios públicos |
| Modelos HTR específicos de hebreo histórico | no disponible | no disponible | no disponible | no disponible |

No se dispone de valores concretos de otros modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Uso comercial prohibido: la licencia CC-BY-NC-SA-4.0 excluye aplicaciones comerciales y obliga a compartir derivados con la misma licencia.
- Rendimiento limitado: CER de 0,2619 y WER de 0,7117 implican que una parte sustancial de las palabras no se transcribe correctamente; no es apto para producción sin revisión humana.
- Entrenamiento con datos mínimos: 108 líneas de 3 páginas; alto riesgo de sobreajuste al dominio y baja generalización fuera de él.
- Riesgo de alucinación en transcripción: CTC puede omitir, duplicar o sustituir caracteres ante entradas fuera de dominio o imágenes de baja calidad.
- Idioma exacto y cobertura lingüística no declarados en la tarjeta; no es posible verificar qué lenguas o escrituras cubre.
- No hay información sobre sesgos documentados ni sobre la composición completa del lots de entrenamiento.
- Reproducibilidad: el autor indica una semilla concreta (seed 43), pero no se documentan versiones de dependencias ni hiperparámetros completos más allá del número de épocas.
- Repositorio sin señales de uso (0 descargas, 0 likes) y sin pipeline declarado en el Hub; conviene verificar el estado del repositorio antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f0k3p-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019): no se proporciona la URL exacta en la información disponible
- Paper o blog del autor: no disponible
- Demo o repositorio adicional: no disponible
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv` y registro de entrenamiento (train log)
