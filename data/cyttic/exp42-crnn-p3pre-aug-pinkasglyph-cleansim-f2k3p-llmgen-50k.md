# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f2k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f2k3p-llmgen-50k` es una red neuronal recurrente convolucional (CRNN) con cabeza CTC para reconocimiento óptico de texto manuscrito (HTR), desarrollada por el usuario `cyttic`. Forma parte del "Pinkas pilot" (experimento exp42, ejecución `sim_f2_pre_s42`) y está entrenada desde cero (pretrain from scratch) sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleansim-f2k3p-llmgen-50k`, derivado del Pinkas Dataset (documentos manuscritos hebreos históricos).

El modelo no es un LLM: pese a que el identificador del repositorio incluye la cadena "llmgen", el modelo es un lector CRNN-CTC especializado en transcripción de líneas manuscritas, con 5.329.926 parámetros en total. En el conjunto de desarrollo de 3 páginas (108 líneas, contraste estirado, decodificación greedy) obtiene un CER de 0.2502 y un WER de 0.7412, unas métricas propias de un modelo de investigación en fase temprana más que de un sistema listo para producción.

Su relevancia es limitada y acotada a la investigación en HTR sobre hebreo manuscrito: publica con licencia MIT, pesos en `safetensors`, registro de entrenamiento y predicciones de desarrollo, lo que permite reproducir y auditar el experimento, pero no hay evidencia de uso en producción ni resultados de benchmarks estándar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos (el dataset de entrenamiento es de manuscrito hebreo, Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo también con `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN con decodificación CTC: capas convolucionales para extraer características de la imagen de la línea manuscrita, seguidas de capas recurrentes y una proyección final a clases CTC. Se entrena desde cero (sin inicialización a partir de un modelo preentrenado) con semilla 42 (run `sim_f2_pre_s42`) sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleansim-f2k3p-llmgen-50k`, generado a partir del Pinkas Dataset.

La ejecución emplea aumentación de datos durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`, configuración A1, fold 2), con páginas reservadas para evaluación: `pinkas:Page 112_2`, `127_2`, `131_1`, `116_2`, `105_2` y `113_1`. No se indica número de tokens/pasos de entrenamiento, composición exacta del dataset sintético, ni uso de técnicas de alineación como RLHF o DPO (no aplicables a un modelo CTC de reconocimiento). La única innovación destacable documentada es el pipeline de datos sintéticos `cleansim` con generación asistida por LLM (`llmgen`) y el esquema de aumentación A1.

## Capacidades

- Reconocimiento de texto manuscrito (line-level HTR) sobre imágenes de líneas de documentos históricos en hebreo.
- Decodificación CTC greedy para producir transcripciones a nivel de línea.
- Entrenado sobre datos sintéticos generados con simulación de limpieza (`cleansim`) y aumentación A1, lo que lo hace sensible a condiciones de imagen similares a las de entrenamiento.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, function calling, agentes ni modo de razonamiento extendido.
- Soporte multilingüe no documentado.
- No dispone de archivo de configuración de pipeline en el Hub (`pipeline: no disponible`).

## Casos de uso

- **Investigación en HTR hebreo histórico**: reproducción del experimento exp42 sobre el Pinkas Dataset para comparar variantes de aumentación (A1, fold 2) y pipelines de datos sintéticos. Adecuado por publicar log de entrenamiento, `results.json` y predicciones de desarrollo.
- **Transcripción asistida de manuscritos hebreos con revisión humana**: uso en un flujo de pre-anotación donde un transcriptor corrige las salidas del modelo; el CER de 0.2502 en dev implica que la corrección manual sigue siendo necesaria.
- **Generación de líneas sintéticas para entrenamiento**: el modelo sirve como referencia para validar la calidad del conjunto `heb-pinkasglyph-cleansim-f2k3p-llmgen-50k` mediante la curva de error en dev.
- **Evaluación de pipelines de decodificación CTC**: comparar decodificación greedy frente a beam search o corrección con modelo de lenguaje sobre `dev_predictions.tsv`.
- **Estudio de robustez a aumentación**: análisis de cómo la rotación (fold 2) y el contraste estirado afectan al CER/WER en páginas retenidas.
- **Prototipado académico en HTR**: base ligera (5.33 M parámetros) para experimentar en entornos con recursos limitados.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0.2502 | Dev: 3 páginas, 108 líneas | Contraste estirado, decodificación greedy |
| WER | 0.7412 | Dev: 3 páginas, 108 líneas | Contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni comparativas frente a otros sistemas HTR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en `safetensors`, la huella de pesos en fp32 es de aproximadamente 21 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos cientos de MB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni formatos GGUF/ONNX).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f2k3p-llmgen-50k | 5.329.926 | no disponible | CER 0.2502 / WER 0.7412 en dev | MIT | Hugging Face |
| Alternativas CRNN-CTC para HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Métricas pobres**: CER 0.2502 y WER 0.7412 en un dev de solo 3 páginas (108 líneas) indican un modelo no apto para producción sin revisión humana.
- **Evaluation set muy pequeño**: las métricas se calculan sobre 3 páginas, por lo que su fiabilidad estadística es baja.
- **Sesgo de dominio**: entrenado únicamente con datos sintéticos derivados del Pinkas Dataset; el rendimiento fuera de ese dominio (otras manos, otros documentos, otras condiciones de escaneo) no está caracterizado.
- **Riesgo de alucinación**: en modelos CTC la salida se restringe al vocabulario del alfabeto de entrenamiento, pero pueden producirse transcripciones incorrectas en regiones de baja calidad de imagen.
- **Idioma**: no se documenta soporte multilingüe; el entrenamiento es sobre hebreo manuscrito.
- **Licencia**: MIT para el modelo; el dataset fuente Pinkas está bajo CC-BY-4.0, por lo que el uso debe mantener la atribución correspondiente.
- **Ambigüedad del nombre**: el identificador incluye "llmgen", pero el modelo no es un LLM; no debe confundirse con un modelo generativo de texto.
- **Sin pipeline declarado**: el Hub no expone `pipeline`, lo que puede complicar la carga automática con `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f2k3p-llmgen-50k
- Dataset sintético: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleansim-f2k3p-llmgen-50k (referenciado en la model card)
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
