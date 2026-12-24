# cyttic/exp42-crnn-real-k6p-seed44

## Resumen

`cyttic/exp42-crnn-real-k6p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte del "Pinkas pilot (exp42)", una serie de experimentos de lectura automática sobre el Pinkas Dataset (manuscritos históricos hebreos), y corresponde a la ejecución `crnn_real_k6_s44`: un ajuste fino desde cero con semilla 44 sobre 136 líneas reales de 6 páginas adaptadas.

El modelo resuelve la transcripción de líneas de texto manuscrito del dataset Pinkas mediante una arquitectura secuencia-a-secuencia ligera (CRNN + CTC), con 5.329.926 parámetros totales. Su relevancia es acotada pero útil como referencia reproducible de experimentación en OCR histórico: el autor publica el log de entrenamiento, las predicciones de validación y los resultados en el repositorio, lo que facilita la comparación de variantes del piloto.

El rendimiento reportado es modesto: CER 0,3287 y WER 0,8078 sobre 3 páginas de validación (108 líneas, con contraste estirado y decodificación voraz). No obstante, el propósito declarado es experimental y no de producción, por lo que debe interpretarse como un punto de partida dentro de una línea de trabajo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre texto manuscrito del Pinkas Dataset) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma CRNN: capas convolucionales que extraen características de la imagen de la línea de texto, seguidas de capas recurrentes que modelan la secuencia y una cabeza CTC para alinear la salida con la transcripción sin necesidad de segmentación carácter a carácter. La decodificación utilizada en la evaluación de validación es voraz (greedy), sin modelo de lenguaje ni decodificación por haz.

El entrenamiento se realizó "from scratch" (sin pesos preentrenados) con semilla 44, sobre 136 líneas reales correspondientes a 6 páginas adaptadas del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). La validación se efectuó sobre 3 páginas (108 líneas) con contraste estirado. El repositorio incluye el log de entrenamiento y las predicciones de validación (`dev_predictions.tsv`), lo que permite auditar la evolución y los errores del experimento.

## Capacidades

- Reconocimiento de texto manuscrito en líneas aisladas: lectura automática (OCR/HTR) de líneas de manuscritos del dataset Pinkas.
- Transcripción secuencia a secuencia mediante CTC, con alineación automática entre imagen y texto.
- Decodificación voraz (greedy), suficiente para prototipado y diagnóstico de errores.
- Evaluación cuantitativa integrada: el repositorio incluye `results.json` y predicciones de validación para comparar variantes.
- No se documentan capacidades de tool calling, agentes, visión general más allá de OCR, audio, ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de HTR histórico: el modelo sirve como línea base reproducible para medir el efecto de mejoras (preprocesado, arquitectura, aumento de datos) en la transcripción de líneas del Pinkas Dataset, gracias a la inclusión del log y las predicciones.
- Investigación académica en OCR de manuscritos: permite reproducir el experimento `crnn_real_k6_s44` y compararlo con otros runs del mismo piloto bajo idéntica partición de validación.
- Preprocesado de corpus documentales: usar las transcripciones para construir índices aproximados o etiquetas iniciales que se revisen manualmente, dado el CER de 0,33.
- Análisis de error dirigido: las predicciones por línea permiten identificar patrones de fallo sistemáticos (caracteres confundidos, problemas de contraste) antes de escalar a un modelo mayor.
- Banco de pruebas de despliegue ligero: con ~5,3 millones de parámetros puede ejecutarse en CPU para validar pipelines de inferencia y formatos de integración sin coste de GPU.
- Docencia en visión por computador: ejemplo compacto y completo de CRNN + CTC con artefactos de evaluación publicados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,3287 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,8078 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

Datos de entrenamiento reportados: 136 líneas reales de 6 páginas adaptadas. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 5,3 millones de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB libres (GTX serie 10 o superiores, RTX 3060/4090, A100/H100 son innecesarias para este tamaño).
- Cabe en GPU de consumo: sí, prácticamente cualquier modelo actual; también es viable en inferencia por CPU.
- Opciones de despliegue: el repositorio contiene únicamente `model.safetensors`; debe cargarse con el código de entrenamiento/inferencia del autor (no se publica pipeline en el Hub). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se incluyen modelos comparables del mismo piloto ni resultados frente a otros sistemas de HTR/OCR.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-real-k6p-seed44 | 5.329.926 | no aplica (vision) | CER 0,3287 / WER 0,8078 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas del piloto exp42 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir igual; no apta para productos comerciales sin autorización.
- Rendimiento bajo en producción: WER de 0,8078 y CER de 0,3287 implican que la mayoría de las palabras presentan al menos un error; no debe usarse para transcripción final sin revisión humana.
- Evaluación muy limitada: solo 3 páginas y 108 líneas de validación, lo que produce estimaciones de error con alta varianza y poca generalización garantizada a otros documentos.
- Sesgo de dominio: entrenado únicamente sobre el Pinkas Dataset (manuscritos hebreos históricos); el comportamiento sobre otros idiomas, tipografías o fondos es desconocido.
- Riesgo de alucinación en la transcripción: en modelos CTC sobre texto histórico, patrones de ruido o contraste pueden generar caracteres inexistentes; sin decodificación con modelo de lenguaje la corrección es nula.
- Idiomas soportados no declarados en los metadatos del Hub.
- Sin pipeline ni documentación de inferencia en el Hub: la integración requiere obtener el código de preprocesado y la arquitectura del autor.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema mínimo, lo que reduce la probabilidad de soporte o mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k6p-seed44
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/ (referencia citada en la model card; no se proporciona URL directa en la información disponible)
