# Aivis-Project/amatelas-models

## Resumen

Amatelas (acrónimo de *Acoustic Mora Accent Tone Estimator for Labeling Aligned Speech*) es un conjunto de modelos acústicos publicados por Aivis-Project, un proyecto de código abierto centrado en la síntesis de voz en japonés. El repositorio no contiene un modelo generativo de lenguaje, sino los ficheros de pesos que emplea internamente la herramienta AivisBuilder para estimar la estructura moraica y los patrones de acento tonal (pitch accent) a partir de audio alineado, un paso previo imprescindible para construir voces sintéticas con prosodia correcta en japonés.

El modelo se construye mediante fine-tuning sobre `imprt/kushinada-hubert-large`, un codificador basado en HuBERT de tipo large adaptado al japonés. La librería declarada es PyTorch y el repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un conjunto de pesos compacto, coherente con una tarea de clasificación/etiquetado acústico más que con un modelo de gran escala.

Su relevancia es acotada pero específica: cubre la fase de etiquetado prosódico dentro del pipeline de AivisBuilder, una cadena de herramientas para generar modelos de voz (estilo VOICEVOX/Aivis) a partir de corpus de voz. El autor advierte explícitamente de que estos ficheros deben consumirse a través de AivisBuilder y no cargarse de forma directa, lo que condiciona cualquier uso fuera de ese ecosistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `imprt/kushinada-hubert-large`, codificador tipo HuBERT) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería PyTorch; probablemente `.pt`/`.bin`/`.safetensors`, sin confirmar) |

## Arquitectura y entrenamiento

El modelo parte de `imprt/kushinada-hubert-large`, un checkpoint HuBERT de tamaño *large* ajustado al japonés. HuBERT es un codificador auto-supervisado que aprende representaciones de audio mediante predicción de unidades discretas enmascaradas; sobre esa base, Aivis-Project ha realizado un fine-tuning específico para la tarea de estimación de moras y acentos tonales sobre habla alineada.

No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de ajuste fino supervisado con anotaciones prosódicas manuales o automáticas. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.), algo esperable en un modelo de etiquetado acústico y no de generación. La única referencia arquitectónica fiable es el modelo base citado en los metadatos.

## Capacidades

- Estimación de la estructura moraica del habla japonesa alineada (segmentación en moras).
- Estimación de patrones de acento tonal (pitch accent) a nivel acústico.
- Etiquetado de habla alineada para su uso en la construcción de modelos de voz.
- Procesamiento exclusivo de audio en japonés.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni razonamiento multi-paso.
- No se documenta modo *thinking* ni capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Construcción de modelos de voz en japonés: AivisBuilder emplea estos pesos para derivar etiquetas prosódicas que alimentan el entrenamiento de voces sintéticas; es el uso previsto por el autor.
- Etiquetado automático de corpus de voz: permite anotar moras y acentos en grabaciones alineadas sin intervención manual, reduciendo el coste de preparar datasets de TTS.
- Control de prosodia en pipelines de síntesis: las etiquetas generadas pueden guiar la entonación de un sintetizador para que respete el acento tonal del japonés estándar.
- Investigación en prosodia japonesa: sirve como extractor de características acústicas para estudiar patrones de acento en corpus lingüísticos.
- Reentrenamiento de voces personalizadas: dentro del flujo de AivisBuilder, facilita la creación de voces a partir de muestras de un hablante concreto.
- Verificación de calidad de anotaciones: comparar las etiquetas automáticas con anotaciones humanas para auditar corpus existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (0,1 GB) sugiere un modelo compacto que probablemente quepa en GPU de consumo, aunque no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada, pero plausible por el tamaño del repositorio.
- Opciones de despliegue: el autor indica usar AivisBuilder en lugar de cargar los ficheros directamente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Amatelas models | Etiquetado prosódico (HuBERT fine-tuned) | ja | Apache 2.0 | no disponible | Hugging Face |
| `imprt/kushinada-hubert-large` | Codificador HuBERT large | ja | no disponible | no disponible | Hugging Face |
| HuBERT large original | Codificador auto-supervisado | en (principalmente) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor desaconseja cargar los ficheros directamente: deben usarse a través de AivisBuilder, lo que limita su integración en otros pipelines.
- Solo soporta japonés; no hay evidencia de funcionamiento en otros idiomas.
- No es un modelo generativo: no puede emplearse para texto, código ni conversación.
- No se documentan sesgos específicos, pero al derivar de un codificador entrenado con corpus de voz japonesa puede heredar sesgos de acento, género o variedad dialectal de dichos datos.
- Riesgo de etiquetado incorrecto en habla con ruido, solapamientos o acentos no estándar; no se documenta su robustez.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre el modelo base y los datos de entrenamiento introduce incertidumbre sobre la cadena de licencias.
- No hay información sobre benchmarks, latencia ni requisitos de hardware, lo que dificulta evaluar su idoneidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aivis-Project/amatelas-models
- Modelo base: https://huggingface.co/imprt/kushinada-hubert-large
- AivisBuilder (GitHub): https://github.com/Aivis-Project/AivisBuilder
