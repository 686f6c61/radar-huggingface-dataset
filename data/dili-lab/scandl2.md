# DiLi-Lab/ScanDL2

## Resumen

ScanDL 2.0 es un modelo generativo de movimientos oculares durante la lectura, desarrollado por el grupo DiLi-Lab. No es un modelo de lenguaje al uso: su tarea es sintetizar *scanpaths* (secuencias de fijaciones oculares) y sus duraciones de fijación asociadas a partir de un texto de entrada, ya sea una oración o un párrafo. El artículo asociado se publicó en ACM (DOI 10.1145/3725830) y este repositorio de Hugging Face contiene los pesos preentrenados junto con una reorganización del código original bajo el paquete `ScanDL2`, un `handler.py` para endpoints y una interfaz Gradio en `app.py`.

El modelo se distribuye en dos variantes preentrenadas: una a nivel de oración, entrenada sobre el corpus CELER, y otra a nivel de párrafo, entrenada sobre EMTeC. Ambas generan localizaciones de fijación y duraciones en milisegundos sin necesidad de reentrenamiento. La relevancia práctica está en la investigación sobre cognición lectora, el diseño de experimentos de eye-tracking y la generación de datos sintéticos de mirada cuando no es posible registrar participantes reales.

El repositorio ocupa 2,0 GB y emplea PyTorch con dependencias de Hugging Face (BERT y GPT-2 como componentes auxiliares). La licencia es CC0-1.0, lo que permite uso sin restricciones, incluido el comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo generativo de scanpaths basado en difusión, con módulo de localización de fijaciones y módulo seq2seq de duración de fijación; componentes auxiliares BERT y GPT-2 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la longitud de entrada y de scanpath está acotada por la configuración del modelo; los documentos largos deben dividirse) |
| Tipos de cuantización | no disponible (pesos en `.pt` de PyTorch; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (los corpus de entrenamiento, CELER y EMTeC, son de lectura en inglés, pero la model card no declara idiomas) |
| Licencia | CC0-1.0 |
| Formato de pesos | `.pt` (PyTorch), con `training_args.json`, `hyperparameters.json` y `min_max_scaler.pkl` |

## Arquitectura y entrenamiento

ScanDL 2.0 combina dos módulos entrenados por separado. El módulo ScanDL genera las localizaciones de fijación mediante un proceso de difusión; la model card advierte de que la inferencia por difusión puede ser lenta en CPU. El módulo de duración de fijación es un modelo seq2seq que predice duraciones en milisegundos, con un escalador min-max serializado en `min_max_scaler.pkl`. El pipeline completo encadena ambos módulos: primero se sintetiza la secuencia de fijaciones y después se estiman sus duraciones.

El preentrenamiento se realizó sobre EMTeC para la variante de párrafo y sobre CELER para la de oración. Los pesos del módulo ScanDL se guardan con media móvil exponencial (`ema_0.9999_080000.pt`), lo que sugiere un entrenamiento largo con EMA de coeficiente 0,9999. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicaron etapas de RLHF o DPO. La generación es estocástica, por lo que dos llamadas con la misma entrada pueden producir scanpaths distintos.

## Capacidades

- Generación de scanpaths: produce secuencias de palabras en orden de fijación (`predicted_sp_words`) con sus índices de posición (`predicted_sp_ids`).
- Predicción de duraciones de fijación en milisegundos (`predicted_fix_durs`).
- Dos modos de operación: `text_type="sentence"` y `text_type="paragraph"`, cada uno con sus propios módulos preentrenados.
- Procesamiento por lotes: acepta una cadena o una lista de cadenas, con tamaño de lote configurable mediante `bsz`.
- Salida estructurada en diccionario con identificador por entrada (`unique_idx`), lo que facilita el emparejamiento de resultados en lotes.
- Exportación a JSON mediante los parámetros `save` y `filename`.
- Interfaz web Gradio (`app.py`) y adaptador de endpoint (`handler.py`) con entrada en `inputs` y parámetros en `parameters`.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; no es un modelo conversacional.

## Casos de uso

- Investigación en psicolingüística: generar scanpaths sintéticos para contrastar hipótesis sobre estrategias de lectura sin reclutar participantes, usando la variante de párrafo entrenada sobre EMTeC.
- Diseño de experimentos de eye-tracking: estimar de antemano qué palabras recibirán más fijaciones y planificar regiones de interés y duración del experimento.
- Aumento de datos para modelos de predicción de mirada: producir muestras sintéticas de fijaciones y duraciones para preentrenar o regularizar modelos de saliency de lectura.
- Evaluación de legibilidad de textos: comparar las duraciones de fijación predichas entre versiones de un texto para detectar fragmentos con carga cognitiva alta.
- Simulación de lectores en entornos educativos: generar trazas de lectura plausibles para tutores inteligentes que modelan la atención del alumno sobre un texto.
- Pruebas de pipelines de análisis de eye-tracking: usar las salidas JSON como datos de prueba reproducibles en el desarrollo de herramientas de procesamiento, dado que el formato de salida está bien definido.
- Docencia y demostraciones: la interfaz Gradio permite mostrar en clase cómo varía el patrón de fijaciones según el texto y el modo oración o párrafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio pesa 2,0 GB, por lo que los pesos caben holgadamente en GPUs de consumo, pero el pico de memoria durante la difusión depende del tamaño de lote y de la longitud de entrada.
- GPU recomendadas: cualquier GPU con CUDA compatible; la implementación selecciona CUDA si está disponible y, en caso contrario, CPU.
- GPU de consumo: previsiblemente viable en tarjetas con 8 GB o más, aunque no se documenta una cifra oficial.
- CPU: funciona, pero la model card advierte de que la inferencia por difusión puede ser lenta.
- Despliegue: ejecución local con PyTorch, interfaz Gradio en el puerto 7860 (configurable con `PORT`, bind a `0.0.0.0`) y adaptador `EndpointHandler` que no arranca un servidor HTTP por sí mismo.
- Dependencias: BERT y GPT-2 deben estar disponibles desde Hugging Face o en la caché local; la inicialización distribuida requiere un socket local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScanDL 2.0 | Scanpaths y duraciones de fijación en lectura | Difusión + seq2seq | Acotado por configuración | CC0-1.0 | Pesos en Hugging Face y releases de GitHub |
| Eyettention | Predicción de fijaciones en lectura | no disponible en la información | no disponible | no disponible | Repositorio de los mismos autores, citado en la model card |
| Modelos de saliency visual genéricos | Predicción de atención visual | no disponible | no disponible | no disponible | no disponible |

La model card solo menciona Eyettention como implementación relacionada de los mismos autores, con versiones de dependencias incompatibles que obligan a usar entornos separados. No se dispone de datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas; cualquier uso conversacional es un error de aplicación.
- La generación es estocástica, por lo que la reproducibilidad exacta requiere fijar la semilla, algo que la model card no documenta.
- Los índices de palabra (`predicted_sp_ids`) provienen de la secuencia interna con tokens especiales y no son offsets base cero sobre `original_sn`; usarlos como tales produce desalineaciones.
- La longitud de entrada y de scanpath está acotada por la configuración; los documentos largos deben dividirse antes de la inferencia.
- El modo párrafo asume una línea por párrafo en la interfaz Gradio; los saltos de línea internos se interpretan como entradas separadas.
- La inferencia por difusión es lenta en CPU y requiere una compilación de PyTorch con CUDA para un uso práctico.
- Las dependencias tienen versiones antiguas fijadas y exigen una versión de Python compatible; además, la inicialización distribuida necesita un socket local, lo que puede fallar en contenedores restringidos.
- No se documentan sesgos, cobertura idiomática ni evaluación fuera de los corpus CELER y EMTeC; extrapolar a otros idiomas o géneros no está validado.
- Riesgo de alucinación en el sentido de generar scanpaths plausibles pero no fieles a la mirada humana real; deben validarse contra datos registrados antes de usarse como sustituto.
- La licencia CC0-1.0 no impone restricciones de uso comercial, pero tampoco ofrece garantías.

## Enlaces

- Hugging Face: https://huggingface.co/DiLi-Lab/ScanDL2
- Artículo (DOI): https://doi.org/10.1145/3725830
- Repositorio original: https://github.com/DiLi-Lab/ScanDL-2.0
- Releases con `models.zip`: https://github.com/DiLi-Lab/ScanDL-2.0/releases
