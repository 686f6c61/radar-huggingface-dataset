# cyttic/exp42-crnn-real-aug-fixed100-f0k3p

## Resumen

`exp42-crnn-real-aug-fixed100-f0k3p` es un modelo OCR (reconocimiento óptico de caracteres) basado en una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, desarrollado por el usuario `cyttic` como parte de una serie de experimentos piloto denominada "Pinkas pilot (exp42)". El modelo está entrenado para leer líneas de texto manuscrito del conjunto de datos Pinkas, un corpus de manuscritos históricos en hebreo publicado en Zenodo en 2019.

Se trata de un modelo pequeño (5.329.926 parámetros) entrenado desde cero durante 100 épocas sobre 108 líneas reales de 3 páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento (rotación, fold 0). En las páginas de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) alcanza un CER de 0,2543 y un WER de 0,6922.

Su relevancia es limitada y experimental: no es un modelo de propósito general ni un LLM, sino un artefacto de investigación para transcripción de manuscritos históricos. La licencia MIT y el formato safetensors facilitan su reutilización, pero el rendimiento reportado (CER ~25 %) indica que está lejos de ser apto para producción sin más entrenamiento o ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (Convolutional Recurrent Neural Network) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión/OCR, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del dataset Pinkas, presumiblemente hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificación CTC, un diseño clásico para reconocimiento de texto en imágenes: una componente convolucional extrae características visuales de la línea de texto y una componente recurrente modela la secuencia antes de que la capa CTC produzca la transcripción. El entrenamiento se realizó desde cero ("finetune from scratch") con semilla 42, sobre 108 líneas reales de 3 páginas de adaptación del dataset Pinkas.

El entrenamiento utilizó aumento de datos activado (`exp42_pinkas/pinkas_augment.py`), con rotación (A1, fold 0). El calendario fue fijo: 100 épocas hasta el modelo final, sin selección de modelo basada en las páginas de desarrollo ("the dev pages chose nothing"). Las páginas retenidas para evaluación fueron `pinkas:Page 127_1`, `Page 122_2`, `Page 113_2`, `Page 121_1`, `Page 114_2` y `Page 116_1`. No se reporta información sobre número de tokens de entrenamiento, composición del dataset más allá de las 108 líneas citadas, ni uso de RLHF/DPO (no aplicable a un modelo OCR).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR a nivel de línea).
- Decodificación CTC con estrategia greedy en la evaluación reportada.
- Aumento de datos en entrenamiento (rotación) para robustez frente a variaciones geométricas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible; el entrenamiento se limita al corpus Pinkas.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades más allá de la lectura de imágenes de texto.

## Casos de uso

- Transcripción de manuscritos históricos del corpus Pinkas: el modelo puede procesar líneas segmentadas de páginas del dataset Pinkas y producir transcripciones candidatas, útil como línea base en proyectos de digitalización de archivos históricos.
- Investigación en OCR de escritura manuscrita: sirve como punto de partida reproducible (semilla 42, calendario fijo, aumento documentado) para comparar técnicas de aumento de datos o arquitecturas CRNN alternativas.
- Generación de pseudoetiquetas para preentrenamiento: dado su CER de ~0,25, las salidas pueden filtrarse por confianza y usarse para preetiquetar líneas adicionales antes de un ajuste supervisado.
- Evaluación de pipelines de segmentación de líneas: al operar a nivel de línea, permite medir el impacto de errores de segmentación en el CER final dentro de un pipeline OCR completo.
- Prototipado académico de bajo coste: con ~5,3 M de parámetros, puede ejecutarse en CPU o GPU de gama baja para experimentos rápidos de validación de ideas.
- Benchmark interno de referencia: el par CER/WER reportado (0,2543 / 0,6922) puede emplearse como línea base frente a modelos OCR comerciales o modelos más grandes en el mismo subconjunto de páginas de desarrollo.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,2543 | Páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, greedy) |
| WER | 0,6922 | Páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 M de parámetros en precisión completa (fp32) el peso ocupa aproximadamente 21 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1 GB de VRAM es suficiente para los pesos, aunque el coste dominante será el procesamiento de las imágenes de entrada.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no disponible; al ser un modelo CRNN con pesos safetensors, requeriría un script de inferencia propio (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos OCR ni referencias a alternativas como TrOCR, Kraken o modelos específicos de manuscritos hebreos.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,2543 y WER de 0,6922 en desarrollo indican que aproximadamente una de cada cuatro letras y siete de cada diez palabras se transcriben incorrectamente; no es apto para producción sin más entrenamiento o ajuste.
- Entrenamiento con muy pocos datos: solo 108 líneas reales de 3 páginas de adaptación, lo que limita la generalización a otras páginas, estilos de escritura o dominios.
- Evaluación restringida: las métricas provienen de 3 páginas de desarrollo con contraste estirado y decodificación greedy; no hay evaluación en un conjunto de test independiente ni con otras condiciones de imagen.
- Sesgos conocidos: no disponible; al estar entrenado sobre un corpus histórico concreto (Pinkas), el modelo puede estar sesgado hacia ese estilo de escritura y ese idioma.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de transcripciones erróneas o caracteres espurios por la decodificación CTC.
- Limitaciones de idioma: no se declara el conjunto de idiomas soportados; el entrenamiento se limita al corpus Pinkas (manuscritos históricos, presumiblemente en hebreo).
- Restricciones de licencia: licencia MIT para el modelo; el dataset Pinkas se distribuye bajo CC-BY-4.0, por lo que su uso debe respetar la atribución correspondiente.
- Caveat para producción: el calendario de entrenamiento fue fijo (100 épocas) sin selección por desarrollo, lo que sugiere que el modelo no está optimizado para el mejor punto de validación.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f0k3p
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): referencia citada en la model card, sin URL directa en la información disponible.
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
