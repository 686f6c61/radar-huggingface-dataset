# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s43

## Resumen

optionb-crnn-lc-hhdonly-aug-n2000-s43 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) entrenado por cyttic para leer líneas de texto completas. No es un modelo de lenguaje: es un sistema CRNN (red convolucional recurrente) con capa de salida CTC, construido al estilo PyLaia, que combina 5 bloques convolucionales para la extracción de rasgos visuales con una BiLSTM de 3 capas para modelar la secuencia temporal de la línea de texto.

El modelo se ha entrenado desde cero sobre el *split* Option-B del corpus HHD (`cyttic/hhd-optionb-split`), dentro de un experimento de curva de aprendizaje identificado como `lc_hhdonly_n2000_s43` con semilla 43. El conjunto de entrenamiento se limita a 2000 líneas procedentes de 177 escritores, seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42), y se valida sobre un 20 % fijo de escritores de desarrollo. La mejor época fue la 94, sin fase 2 de entrenamiento.

Su relevancia es acotada pero clara: sirve como punto de referencia reproducible para medir cuánto rinde un CRNN CTC clásico con pocos datos y aumento activado. En el conjunto de test (955 líneas, decodificación greedy, entrada con *contrast stretch*) alcanza un CER de 0,0799 y un WER de 0,3415, unas cifras que lo sitúan como línea base útil para comparar arquitecturas HTR modernas frente al enfoque convolucional-recurrente tradicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de líneas, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Reconocimiento de texto manuscrito a nivel de línea (HTR) |
| Conjunto de datos | `cyttic/hhd-optionb-split`, run `lc_hhdonly_n2000_s43` |
| Semilla de entrenamiento | 43 (SUBSET_SEED 42) |
| Mejor época | 94 |
| Aumento de datos | activado (`exp42_pinkas/pinkas_augment.py`) |
| Decodificación en test | greedy con *contrast stretch* de entrada |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema CRNN clásico de reconocimiento de líneas: una pila de 5 bloques convolucionales reduce la imagen de la línea a un mapa de rasgos, que se procesa secuencialmente por una BiLSTM de 3 capas. La salida pasa por una capa densa y una función de pérdida CTC, lo que permite alinear secuencias de caracteres sin segmentación previa a nivel de glifo. Es el diseño característico de PyLaia, orientado a manuscritos históricos y documentos escaneados.

El entrenamiento se realizó desde cero sobre 2000 líneas de 177 escritores, con subconjuntos anidados de escritores para construir la curva de aprendizaje y un 20 % fijo de escritores reservado para desarrollo. La mejor época fue la 94 y no hubo fase 2. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si se aplicaron técnicas de refinamiento posteriores.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea completa (transcripción de imágenes de líneas a cadenas de caracteres).
- Decodificación CTC greedy, adecuada para inferencia rápida sin modelos auxiliares de lenguaje.
- Manejo de variabilidad de escritura dentro de los 177 escritores del conjunto de entrenamiento.
- Robustez parcial a variaciones de contraste gracias al *contrast stretch* aplicado en la entrada durante la evaluación.
- Aumento de datos integrado en el pipeline de entrenamiento, reproducible mediante el script del autor.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen de línea.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas escaneadas, lo que permite indexar y buscar contenido en colecciones documentales. Su CER de 0,0799 lo hace viable para prototipos de transcripción asistida.
- Línea base en investigación HTR: sirve como referencia reproducible (semilla 43, 2000 líneas, 177 escritores) para comparar nuevas arquitecturas (Transformers, modelos híbridos) sobre el mismo *split* Option-B.
- Estudio de curvas de aprendizaje: al estar entrenado con subconjuntos anidados de escritores, permite analizar cómo escala el rendimiento con el número de escritores y líneas.
- Preetiquetado para anotación humana: las predicciones (disponibles en `test_predictions.tsv`) pueden servir como borrador que un transcriptor corrige, reduciendo el coste de anotación.
- Evaluación de técnicas de aumento de datos: al usar `pinkas_augment.py`, el modelo permite medir el impacto del aumento en un escenario de pocos datos.
- Docencia y formación: ejemplo didáctico y funcional de pipeline CRNN-CTC completo (entrenamiento, validación por escritor, test y métricas CER/WER).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 líneas, decodificación greedy, entrada con *contrast stretch*):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0799 |
| WER (Word Error Rate) | 0,3415 |
| Mejor época | 94 |
| Líneas de entrenamiento | 2000 |
| Escritores de entrenamiento | 177 |
| Líneas de test | 955 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa y menos aún en cuantización de 8 bits (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060 o superior sobra para lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, se puede servir con PyTorch nativo o TorchServe; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. Como referencia cualitativa, los CRNN-CTC estilo PyLaia son la alternativa clásica frente a arquitecturas Transformer para HTR (p. ej., TrOCR), pero no se aportan cifras que permitan una comparación rigurosa de parámetros, contexto o rendimiento con este modelo concreto.

| Modelo | Parámetros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n2000-s43 | 5,3 M | no aplica | 0,0799 | MIT | Hugging Face |
| Alternativas Transformer HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se entrenó solo con 2000 líneas de 177 escritores; es probable que generalice mal a escritores y estilos no vistos.
- El CER de 0,0799 y el WER de 0,3415 implican que aproximadamente una de cada tres palabras contiene algún error: no es apto para transcripción automática sin revisión humana.
- No se documentan los idiomas soportados; el conjunto HHD puede estar sesgado hacia un idioma y una caligrafía concretos.
- El WER elevado sugiere dificultades con palabras largas o poco frecuentes, típicas de un modelo de lenguaje ausente en la decodificación greedy.
- Riesgo de alucinación limitado al ámbito de la transcripción: puede producir caracteres o palabras plausibles pero incorrectos en zonas de baja legibilidad.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar la licencia del corpus HHD subyacente antes de desplegarlo en producción.
- Sin información sobre sesgos demográficos ni sobre el equilibrio de escritores por género, época o estilo.
- No se documentan limitaciones de contexto ni de longitud de línea más allá de las del propio conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s43
- Conjunto de datos referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Repositorio del autor: https://huggingface.co/cyttic
- PyLaia (framework de referencia para CRNN-CTC): https://github.com/jpuigcerver/PyLaia
