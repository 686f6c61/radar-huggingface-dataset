# cyttic/exp42-crnn-real-aug-k1p

## Resumen

exp42-crnn-real-aug-k1p es un modelo de reconocimiento óptico de caracteres sobre línea (line-level OCR) publicado por el usuario cyttic en Hugging Face. Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC, entrenado desde cero (finetune from scratch) sobre un subconjunto del dataset Pinkas de manuscritos hebreos históricos, correspondiente al experimento 42 del autor, ejecución `crnn_real_aug_k1_s42` con semilla 42.

El modelo se construye con una base muy reducida: 12 líneas reales de una única página adaptada, con aumento de datos activado en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). Es, por tanto, un artefacto de investigación de nicho, no un modelo generalista, y su utilidad está restringida a tareas de lectura de línea manuscrita en dominio Pinkas.

Su relevancia es limitada: cuenta con 0 descargas y 0 likes en el momento de la consulta, el repositorio ocupa 0.0 GB según los metadatos del Hub y los resultados propios reportados por el autor son modestos (CER 0.6981 y WER 1.0465 sobre 3 páginas de desarrollo con 108 líneas, aplicando estiramiento de contraste y decodificación greedy). Sirve como referencia reproducible de un experimento concreto de OCR histórico con licencia CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (red convolucional recurrente) |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR por linea, no de texto generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (dominio: manuscrito hebreo Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "crnn CTC reader", es decir, una red neuronal convolucional recurrente que procesa la imagen de una línea de texto y emite una secuencia de logits de caracteres que se decodifica mediante CTC. El tamaño de 5.329.926 parámetros, coherente con el de un CRNN pequeño, corresponde a una arquitectura pensada para entrenar con pocos datos y ejecutar en hardware modesto.

El entrenamiento parte desde cero (finetune from scratch), con semilla 42, sobre 12 líneas reales extraídas de una página adaptada del dataset Pinkas. Se aplicó aumentado de datos durante el entrenamiento, implementado en `exp42_pinkas/pinkas_augment.py`. Los datos proceden de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento; no se documentan detalles adicionales sobre capas, optimizador, número de épocas ni composición exacta de las páginas.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (line-level OCR) mediante decodificación CTC.
- Salida de transcripción de una línea de imagen, sin generación de texto libre.
- Evaluación sobre el conjunto de desarrollo del propio experimento (3 páginas, 108 líneas) con estiramiento de contraste y decodificación greedy.
- Entrenado y adaptado al dominio Pinkas, manuscritos históricos en hebreo.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión general, audio, vídeo ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües no documentadas: la model card no enumera idiomas soportados.

## Casos de uso

- Digitalización de libros de actas y registros comunales (Pinkas) en archivos históricos: el modelo está entrenado específicamente sobre ese dominio, por lo que puede usarse como detector base en un pipeline de transcripción asistida de líneas de manuscrito hebreo.
- Investigación en OCR histórico: verificar y reproducir el experimento `crnn_real_aug_k1_s42` con la semilla 42 y los artefactos `results.json`, `dev_predictions.tsv` y el log de entrenamiento incluidos en el repositorio.
- Punto de partida para fine-tuning de bajo coste: con solo 5,3 M de parámetros, un investigador puede reentrenarlo sobre un subconjunto propio de líneas manuscritas sin necesitar GPUs de alta gama.
- Evaluación de técnicas de aumentado de datos: el script `exp42_pinkas/pinkas_augment.py` permite reproducir y comparar la contribución del aug sobre 12 líneas reales.
- Línea base mínima en benchmarks internos de lectura de líneas: por su tamaño y licencia, encaja como comparador de referencia en experimentos con recursos limitados.
- Educación y demostraciones sobre OCR con CTC: el paquete es pequeño (0,0 GB según el Hub) y carga en safetensors, lo que facilita su uso en notebooks formativos sobre transcripción de líneas.

## Benchmarks y rendimiento

Los únicos resultados publicados son los del propio autor sobre el conjunto de desarrollo (3 páginas, 108 líneas, estiramiento de contraste, decodificación greedy):

| Conjunto | CER | WER | Notas |
|---|---|---|---|
| Dev (3 paginas, 108 lineas) | 0.6981 | 1.0465 | Evaluacion greedy con estiramiento de contraste |

No se han publicado resultados de benchmarks comparables (MMLU, HumanEval, GSM8K y otros no aplican ni aparecen en la informacion disponible).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 5.329.926 parametros el modelo es lo bastante pequeno para ejecutarse en CPU, aunque no se documentan requisitos oficiales.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la model card.
- GPU de consumo: por el tamano de los pesos, es presumible que quepa en practicamente cualquier GPU de consumo, aunque este dato no esta publicado.
- Opciones de despliegue: no se documenta ninguna (ni vLLM, ni llama.cpp, ni Ollama, ni TGI, ni servidor de inferencia especifico).
- Latencia y throughput: no disponibles.
- Nota: los metadatos del Hub indican un tamano de repositorio de 0.0 GB; conviene verificar el contenido real del repositorio antes de planificar el despliegue.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables documentados (mismo tamano, misma tarea de OCR de linea o mismo dominio Pinkas).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-real-aug-k1p | 5.329.926 | no aplica | cc-by-nc-sa-4.0 | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy limitado: CER 0.6981 y WER 1.0465 en el propio conjunto de desarrollo segun el autor; no es un modelo apto para produccion sin un ajuste sustancial.
- Entrenamiento con solo 12 lineas reales de una unica pagina adaptada: alto riesgo de sobreajuste y de generalizacion pobre a otras paginas, manos o condiciones de escaneo.
- Dependencia del preprocesamiento: los resultados reportados exigen estiramiento de contraste y decodificacion greedy; sin ese preprocesado el rendimiento puede degradarse.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: como todo lector CTC sobre datos escasos, existe riesgo de transcripciones incorrectas y de caracteres espurios; no se cuantifica.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial, exige atribucion y obliga a compartir derivados bajo la misma licencia (share-alike contra copyleft condicional). No apta para productos o servicios de pago sin permiso adicional.
- Idiomas y contexto: no se lista ningun idioma soportado; no es un modelo de texto generativo, por lo que no admite prompts, tool calling ni ventana de contexto.
- Repositorio sin actividad: 0 descargas, 0 likes y fechas de creacion (2026-12-04) y actualizacion (2026-12-17) recientes para un experimento de investigacion; no hay señal de mantenimiento.
- Los datos de entrenamiento provienen de The Pinkas Dataset con licencia CC-BY-4.0; conviene verificar la compatibilidad de esa licencia con la relicencia CC BY-NC-SA 4.0 del modelo antes de usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k1p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la informacion proporcionada.
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
