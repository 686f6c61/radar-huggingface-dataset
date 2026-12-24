# cyttic/exp42-crnn-hhdaugft-aug-k1p-seed43

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-k1p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/HTR) basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenado por el autor `cyttic` para leer líneas de texto manuscrito del conjunto de datos Pinkas. Se trata de un ajuste fino (*fine-tuning*) del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, realizado sobre 12 líneas reales de Pinkas correspondientes a una página de adaptación.

El modelo no es un modelo de lenguaje generativo, sino un lector de líneas de texto: recibe una imagen de una línea manuscrita y produce la transcripción de caracteres mediante decodificación CTC voraz (*greedy*). Su relevancia es acotada y de investigación: forma parte de una serie de experimentos de adaptación de dominio con aumento de datos (*train-time augmentation*) sobre un corpus histórico manuscrito.

Los pesos ocupan unos 5,33 millones de parámetros, con un tamaño de repositorio de en torno a 0,0 GB según los metadatos del Hub. La información pública es muy escasa: no hay *pipeline* declarado, no se especifican idiomas soportados y la model card se limita a referenciar la ejecución, la configuración de aumento de datos y las métricas de desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema CRNN clásico para reconocimiento de texto en imágenes: un extractor de características convolucional seguido de una capa recurrente y una cabeza de clasificación por carácter con pérdida CTC, que permite alinear secuencias de longitud variable sin segmentación previa por carácter. La model card no detalla el número de capas convolucionales, el tipo de celda recurrente (LSTM/GRU) ni las dimensiones internas.

El entrenamiento parte del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` y se ajusta con 12 líneas reales del conjunto Pinkas en una página de adaptación, con semilla 43. Se activa aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. El conjunto de desarrollo consta de 3 páginas y 108 líneas, normalizadas con estiramiento de contraste y evaluadas con decodificación voraz: CER 0,3811 y WER 0,8807. Los datos de Pinkas provienen de *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). Los artefactos publicados incluyen `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen: transcripción de una línea a secuencia de caracteres mediante CTC voraz.
- Adaptación a dominio específico sobre manuscritos históricos del corpus Pinkas.
- Robustez parcial ante variaciones mediante aumento de datos en entrenamiento.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general.
- No hay soporte documentado de *tool calling* ni de agentes.
- No hay indicación de capacidades multilingües; los idiomas soportados figuran como no disponibles.
- No dispone de modo de razonamiento (*thinking*) ni de capacidades de audio.

## Casos de uso

- Digitalización de registros históricos manuscritos: aplicar el modelo sobre líneas recortadas de páginas escaneadas del corpus Pinkas para obtener transcripciones preliminares que después se revisan manualmente, dado el CER de 0,3811.
- Investigación en HTR con pocos datos: utilizar el modelo como línea base en experimentos de adaptación de dominio con 12 líneas etiquetadas, replicando el protocolo del autor con `exp42_pinkas/pinkas_augment.py`.
- Evaluación de técnicas de aumento de datos: comparar esta ejecución (aumento activado, semilla 43) frente a otras semillas y configuraciones del mismo autor para medir el efecto del aumento sobre CER y WER.
- Análisis de errores en reconocimiento CTC: el fichero `dev_predictions.tsv` permite inspeccionar las predicciones en las 108 líneas de desarrollo y localizar patrones de error característicos.
- Generación de datos de entrenamiento asistida: usar las transcripciones del modelo como preetiquetado para acelerar la anotación de nuevas páginas, aceptando una tasa de error elevada que exige revisión.
- Búsqueda aproximada en archivos históricos: indexar las salidas del modelo para localizar posibles apariciones de nombres o términos en páginas no transcritas, como filtro inicial antes de verificación humana.
- Docencia en visión por computador: ejemplo práctico de segmentación secuencial con CTC y de ajuste fino con pocos ejemplos en un dominio real.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo del propio autor:

| Conjunto | Páginas | Líneas | CER | WER | Decodificación |
|---|---|---|---|---|---|
| Dev Pinkas (contraste estirado) | 3 | 108 | 0,3811 | 0,8807 | Voraz (*greedy*) |

No se han publicado resultados de benchmarks en la información disponible (no hay comparación con MMLU, HumanEval, GSM8K ni con otros sistemas HTR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 5,33 millones de parámetros y pesos en `safetensors`, la huella de pesos es de decenas de megabytes, aunque la model card no indica el tamaño del repositorio (0,0 GB en los metadatos).
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, aunque no hay datos oficiales de memoria pico.
- Cabe en GPU de consumo: probablemente sí por el número de parámetros, pero no hay confirmación oficial ni instrucciones de ejecución.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI; al ser un CRNN de visión con salida CTC, no es compatible con servidores de LLM habituales. No hay código de inferencia publicado en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-k1p-seed43` | CRNN + CTC | 5.329.926 | no aplica | CC-BY-NC-SA 4.0 | Hugging Face |
| `cyttic/optionb-crnn-hhdonly-aug-s42` (modelo base) | CRNN + CTC | no disponible | no aplica | no disponible en la información | Hugging Face |
| Otros sistemas HTR históricos | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos verificados sobre modelos comparables de la misma categoría ni de sus métricas, por lo que no se puede establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Rendimiento bajo en las métricas publicadas: CER 0,3811 y WER 0,8807 sobre 108 líneas de desarrollo implican que aproximadamente una de cada tres letras se reconoce de forma incorrecta, lo que descarta el uso directo en producción sin revisión humana.
- Conjunto de entrenamiento muy reducido: el ajuste fino se realiza con solo 12 líneas reales, lo que limita la generalización y aumenta el riesgo de sobreajuste a la página de adaptación.
- Evaluación sobre un conjunto de desarrollo pequeño (3 páginas), por lo que las métricas tienen alta varianza y no son extrapolables.
- Sesgos conocidos: no documentados, si bien el corpus Pinkas es de un dominio histórico concreto y el modelo puede degradarse en otros estilos de escritura o idiomas.
- Riesgo de alucinación: no aplica en sentido generativo, pero el decodificador CTC puede producir caracteres espurios o suprimirlos en líneas con contraste bajo o ruido.
- Idiomas soportados no especificados; no se garantiza ninguno.
- No hay `pipeline` de Hub declarado ni código de inferencia documentado, lo que dificulta la reproducibilidad.
- Uso en producción no recomendado: la documentación es mínima y no consta validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/cyttic/exp42-crnn-hhdaugft-aug-k1p-seed43 (URL indicada en la información: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k1p-seed43)
- Modelo base citado: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información.
