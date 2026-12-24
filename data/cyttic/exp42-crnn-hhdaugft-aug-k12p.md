# cyttic/exp42-crnn-hhdaugft-aug-k12p

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-k12p` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC. Lo ha publicado la cuenta de Hugging Face `cyttic` como parte de una serie experimental denominada «Pinkas pilot (exp42)», en la que se investiga el reconocimiento de líneas manuscritas del corpus Pinkas (registros manuscritos hebreos históricos). El run concreto corresponde a `crnn_k12p_hhdaugft_aug_s42`, con semilla 42, ajuste fino a partir del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` sobre 326 líneas reales de Pinkas de 12 páginas de adaptación.

No es un modelo de lenguaje sino un reconocedor de texto manuscrito: procesa imágenes de líneas y produce transcripciones. Con 5.329.926 parámetros, resulta ligero y desplegable en CPU o GPU modesta. Es relevante ahora porque los corpus documentales históricos (Pinkas, manuscritos comunitarios) rara vez disponen de modelos OCR ajustados; este run documenta un resultado concreto en conjunto de desarrollo (CER 0,1210, WER 0,3932) y ofrece pesos, predicciones y log de entrenamiento de forma abierta bajo CC BY-NC-SA 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo histórico, según la documentación del dataset) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con CTC: extrae características de la imagen de la línea mediante capas convolucionales, modela la secuencia con capas recurrentes y decodifica mediante CTC en modo greedy en la evaluación publicada. Se trata de un ajuste fino del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 42, realizado sobre 326 líneas reales de Pinkas procedentes de 12 páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`).

Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0), un corpus de manuscritos hebreos. El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir la evaluación en el conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy). No se documentan detalles sobre la composición exacta del preentrenamiento base, ni sobre técnicas de RLHF/DPO (no son aplicables a un modelo discriminativo de OCR).

## Capacidades

- Reconocimiento de escritura manuscrita a nivel de línea mediante OCR secuencial (imagen a texto).
- Decodificación CTC con estrategia greedy en la evaluación reportada.
- Ajuste específico sobre el corpus Pinkas (manuscrito hebreo histórico).
- Augmentación de datos en entrenamiento para robustez a variaciones de captura.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo generativo conversacional ni multilingüe en sentido general: sus capacidades quedan acotadas al dominio de entrenamiento.
- No dispone de modo de pensamiento, visión generalista ni audio.

## Casos de uso

- Digitalización de libros de actas y registros comunitarios manuscritos: el modelo transcribe líneas de páginas escaneadas, acopian transcrito bruto sobre el que un revisor humano corrige, gracias a su ajuste específico sobre líneas Pinkas.
- Proyectos de humanidades digitales sobre manuscritos hebreos históricos: sirve como línea base reproducible (CER y WER documentados sobre 108 líneas de desarrollo) para comparar algoritmos de aumento de datos o arquitecturas alternativas.
- Preprocesado de corpus para motores de búsqueda documental: genera transcripciones iniciales que después se indexan; el CER ~0,12 indica que se requiere verificación humana o un segundo pase de corrección.
- Investigación en reconocimiento de texto manuscrito de bajos recursos: el repositorio incluye log de entrenamiento, `results.json` y `dev_predictions.tsv`, lo que permite auditar y replicar el procedimiento de ajuste fino con pocas líneas (326).
- Integración en pipelines de OCR documental como módulo ligero: con 5,3 M de parámetros y formato safetensors, puede ejecutarse en CPU para procesado por lotes de digitalizaciones de baja urgencia.
- Evaluación comparativa de estrategias de augmentación: al haberse entrenado con `pinkas_augment.py` y documentar el resultado en dev, sirve para medir el efecto del aumento de datos frente a checkpoints sin augmentación de la misma serie.
- Validación de protocolos de anotación: `dev_predictions.tsv` permite inspeccionar errores típicos (confusiones entre glifos) y afinar las guías de transcripción del equipo anotador.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (108 líneas) | CER | 0,1210 |
| Dev (108 líneas) | WER | 0,3932 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 5,33 M de parámetros y pesos en safetensors (precisión probable de 32 bits por defecto), la huella es del orden de decenas de MB, holgada para cualquier GPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo GTX/RTX serie 10 o superior) es suficiente, y también CPU.
- Cabe en GPU consumer: sí, con amplio margen; el tamaño del repo en el Hub figura como 0.0 GB.
- Opciones de despliegue: no se documentan; el modelo se distribuye como `model.safetensors` y no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (ninguna de ellas es aplicable a un CRNN CTC estándar). Se requeriría el código de inferencia del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-k12p` | CRNN + CTC para OCR manuscrito | 5.329.926 | no aplica | Dev: CER 0,1210 / WER 0,3932 | CC BY-NC-SA 4.0 | Hugging Face |
| `cyttic/optionb-crnn-hhdonly-aug-s42` | CRNN + CTC (modelo base del ajuste fino) | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Otros lectores OCR de manuscritos (por ejemplo, modelos tipo HTR basados en CRNN o TrOCR) | CRNN o transformer encoder-decoder | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de terceros en la información proporcionada; la comparación se limita al checkpoint base de la misma serie.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir derivados bajo la misma licencia con atribución; no es apta para productos comerciales sin autorización expresa.
- Los datos de entrenamiento del ajuste son escasos (326 líneas reales de 12 páginas); el modelo puede sobreajustar al dominio Pinkas y degradarse fuera de él.
- CER 0,1210 y WER 0,3932 en dev indican un rendimiento insuficiente para transcripción automática sin revisión humana.
- La evaluación se realizó con contraste estirado y decodificación greedy; el rendimiento en imágenes sin ese preprocesado no está documentado.
- No se declaran idiomas soportados en los metadatos del Hub; la única referencia al dominio es el corpus Pinkas (manuscrito hebreo).
- Riesgo de alucinación léxica en OCR: el decodificador CTC puede producir caracteres plausibles pero incorrectos, especialmente en glifos ambiguos o líneas degradadas.
- Sesgos potenciales derivados de la procedencia del corpus (manuscritos de una tradición concreta, estilos caligráficos específicos) y del número reducido de páginas.
- No se documentan requisitos de despliegue, versiones de dependencias ni scripts de inferencia en el repositorio; habrá que obtener esa información del código del autor o reconstruirla.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria del resultado publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k12p
- Checkpoint base del ajuste fino: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se dispone del enlace directo en la información proporcionada
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada
