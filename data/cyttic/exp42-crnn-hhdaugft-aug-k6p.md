# cyttic/exp42-crnn-hhdaugft-aug-k6p

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-k6p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` como parte de su serie experimental "exp42" sobre el dataset Pinkas. El modelo está especializado en la lectura de líneas de texto manuscrito histórico, concretamente las procedentes del corpus Pinkas (manuscritos hebreos de registro comunitario), y se obtiene mediante ajuste fino (*finetune*) del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con 136 líneas reales de 6 páginas adaptadas y aumento de datos activado.

Con 5.329.926 parámetros, se trata de un modelo compacto orientado a una tarea muy específica de transcripción de líneas (line-level OCR) y no a un modelo de lenguaje generativo. Su relevancia radica en su carácter de experimento reproducible y trazable (semilla 42, log de entrenamiento, predicciones de validación incluidas en el repositorio), útil para investigadores que trabajan en reconocimiento de escritura histórica y en técnicas de aumento de datos para dominios con pocos datos. La licencia MIT facilita su reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica: una etapa convolucional que extrae características visuales de la imagen de la línea de texto, seguida de una etapa recurrente que modela la secuencia y una cabeza de salida con pérdida CTC (*Connectionist Temporal Classification*) para alinear la secuencia de caracteres sin necesidad de segmentación previa. El checkpoint parte del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` y se ajusta finamente con 136 líneas reales extraídas de 6 páginas adaptadas del corpus Pinkas, con semilla 42 y aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`.

Los datos de entrenamiento provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos históricos hebreos. El informe del autor indica que en las 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy) se obtiene un CER de 0.1657 y un WER de 0.5138. El repositorio incluye además `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite auditar el experimento.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción de imágenes de líneas a secuencias de caracteres).
- Decodificación CTC greedy sobre la salida de la red.
- Aumento de datos aplicado en tiempo de entrenamiento para mejorar la robustez frente a variaciones de contraste y estilo de escritura.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión generalista.
- No se documenta soporte de *tool calling*, agentes, modo *thinking* ni capacidades multilingües.
- Capacidad multilingüe: no disponible; el entrenamiento se limita al corpus Pinkas.

## Casos de uso

- Transcripción de manuscritos históricos hebreos: el modelo convierte imágenes de líneas del corpus Pinkas en texto, aprovechando su ajuste fino sobre 136 líneas reales de ese dominio concreto.
- Digitalización de archivos comunitarios: puede integrarse en pipelines de digitalización para procesar páginas segmentadas en líneas y producir transcripciones preliminares que luego se revisan manualmente.
- Investigación en OCR de baja disponibilidad de datos: sirve como línea base reproducible (semilla fija, log y predicciones incluidas) para comparar técnicas de aumento de datos.
- Evaluación de estrategias de *finetune*: al derivar de `optionb-crnn-hhdonly-aug-s42`, permite medir el efecto de añadir 136 líneas reales con aumento sobre el rendimiento en desarrollo.
- Prototipado de sistemas de búsqueda sobre textos históricos: las transcripciones generadas pueden indexarse para búsqueda por palabras clave en colecciones digitalizadas.
- Docencia y experimentación: su tamaño reducido (5,3 M de parámetros) y su licencia MIT lo hacen adecuado para demostraciones de CRNN+CTC en cursos de visión por computador.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0.1657 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0.5138 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (incluso en CPU).
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos cientos de MB de memoria libre es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no se documentan; al ser un modelo CRNN con pesos en safetensors, requeriría un *wrapper* de inferencia propio o el código de entrenamiento del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (CRNN+CTC para OCR de manuscritos históricos) con datos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre el corpus Pinkas; su rendimiento fuera de ese dominio (otros manuscritos, otras lenguas, texto impreso) no está documentado y previsiblemente será pobre.
- El WER de 0.5138 en desarrollo indica una tasa de error elevada a nivel de palabra, por lo que las transcripciones requieren revisión humana en producción.
- El CER de 0.1657 se obtiene con contraste estirado y decodificación greedy; no se documenta el rendimiento con otras configuraciones de preprocesado.
- No se especifican sesgos conocidos ni limitaciones de idioma más allá de las derivadas del corpus de entrenamiento.
- La licencia MIT permite uso comercial, pero el corpus subyacente (Pinkas Dataset) tiene licencia CC-BY-4.0, que exige atribución.
- No se documenta el pipeline de inferencia ni el preprocesado exacto, lo que dificulta la reproducción fuera del entorno del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k6p
- Modelo base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL directa no disponible en la información proporcionada.
