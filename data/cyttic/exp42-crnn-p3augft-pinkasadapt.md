# cyttic/exp42-crnn-p3augft-pinkasadapt

## Resumen

exp42-crnn-p3augft-pinkasadapt es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) desarrollado por cyttic dentro de su serie experimental "exp42" sobre el corpus Pinkas. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, afinada a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` con semilla 42 sobre 564 líneas reales del Pinkas repartidas en 18 páginas de adaptación. Con 5.329.926 parámetros, es un modelo compacto orientado a transcribir texto manuscrito histórico en hebreo, no un modelo de lenguaje generativo.

El problema que resuelve es concreto: la transcripción automática de manuscritos históricos del Pinkas (registros comunitarios judíos) con un vocabulario y una caligrafía específicos. El ajuste fino sobre líneas reales tras un preentrenamiento con glifos generados por LLM sugiere una estrategia de adaptación de dominio en dos fases. El modelo reporta un CER de 0,0978 y un WER de 0,3367 sobre un conjunto de desarrollo de 3 páginas (108 líneas) con contraste estirado y decodificación voraz.

Es relevante para investigadores en HTR histórica porque documenta una receta reproducible (checkpoint base, semilla, número de líneas, ausencia de aumento en tiempo de entrenamiento) y publica predicciones de desarrollo y log de entrenamiento junto a los pesos, lo que facilita la auditoría y la comparación. No obstante, se trata de un experimento piloto con un conjunto de evaluación muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de lineas de texto manuscrito: una pila convolucional extrae caracteristicas de la imagen de la linea, una capa recurrente modela la secuencia y la cabeza CTC alinea caracteres sin segmentacion explicita. El modelo es un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`, que a su vez parece haberse preentrenado con glifos generados por LLM, segun el nombre del repositorio base.

El ajuste se realizo con semilla 42 sobre 564 lineas reales del Pinkas procedentes de 18 paginas de adaptacion, sin aumento de datos en tiempo de entrenamiento (*train-time augmentation: off*). El conjunto de desarrollo consta de 3 paginas (108 lineas) con contraste estirado y decodificacion voraz. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir la evaluacion. No se especifica el numero de tokens ni la composicion detallada del dataset de preentrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre lineas de imagen del corpus Pinkas.
- Transcripcion a nivel de caracter con decodificacion CTC (voraz en la evaluacion reportada).
- Adaptacion de dominio a caligrafia y vocabulario especificos del Pinkas.
- Evaluacion reproducible mediante predicciones de desarrollo publicadas (`dev_predictions.tsv`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingue de proposito general; su alcance es el corpus de entrenamiento.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Transcripcion asistida de manuscritos del Pinkas: el modelo convierte imagenes de lineas en texto hebreo, sirviendo como primera pasada para que un revisor humano corrija sobre las predicciones publicadas.
- Investigacion en HTR historica: permite reproducir el experimento con semilla 42 y comparar CER/WER frente a otros checkpoints de la serie exp42.
- Generacion de transcripciones de referencia para anotacion: las predicciones de desarrollo pueden usarse como preanotacion en herramientas de etiquetado, reduciendo el esfuerzo manual.
- Evaluacion de estrategias de adaptacion de dominio: al comparar este ajuste con su checkpoint base se puede medir el efecto de 564 lineas reales frente al preentrenamiento con glifos generados.
- Analisis de calidad por pagina: el `results.json` y las predicciones permiten identificar paginas con mayor tasa de error y priorizar la revision.
- Docencia en reconocimiento de escritura: el modelo compacto (5,3 M de parametros) y la licencia MIT lo hacen adecuado para demostraciones y practicas de CTC en entornos academicos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0978 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,3367 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para pesos en precision completa (5,3 M de parametros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050, RTX 4090 y similares.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura del autor (no es un modelo de transformers estandar); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros modelos de HTR sobre el corpus Pinkas ni comparaciones con alternativas de la misma categoria.

## Limitaciones y advertencias

- Conjunto de evaluacion muy reducido (3 paginas, 108 lineas): el CER y el WER reportados tienen alta incertidumbre estadistica.
- Entrenado sobre un dominio muy especifico (Pinkas); el rendimiento fuera de ese corpus o con otras caligrafias no esta documentado.
- Sin aumento de datos en tiempo de entrenamiento, lo que puede limitar la robustez ante variaciones de contraste, ruido o inclinacion.
- Riesgo de errores de transcripcion y confusion de caracteres propios de la decodificacion CTC voraz; el WER de 0,3367 indica que aproximadamente un tercio de las palabras presentan algun error.
- No se documentan sesgos especificos, pero al tratarse de un corpus historico puede heredar sesgos de la muestra de 18 paginas.
- Licencia MIT para los pesos; los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, por lo que su reutilizacion requiere atribucion.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, razonamiento ni tareas conversacionales.
- El repositorio figura con 0 descargas y 0 likes, y la fecha de creacion es 2026-12-03; verificar la integridad y vigencia del checkpoint antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-pinkasadapt
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se proporciona URL directa en la informacion disponible.
