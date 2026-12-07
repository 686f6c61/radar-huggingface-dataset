# jackvuturo/insertion-lm-roberta-base

## Resumen

`insertion-lm-roberta-base` es un modelo de lenguaje de inserción de dominio general desarrollado por el usuario jackvuturo. Se construye sobre el encoder de RoBERTa-base y añade una puerta de palabras clave *hard-concrete* y un decodificador bidireccional en lienzo (*canvas decoder*) de 6 capas que genera texto insertando subwords en huecos de forma no autorregresiva. El modelo está pensado para fine-tuning en generación condicional corta, como la creación de eslóganes a partir de descripciones de empresas.

La relevancia de este modelo radica en su enfoque no autorregresivo: en lugar de predecir el siguiente token de izquierda a derecha, aprende a rellenar huecos mediante un mecanismo de inserción, lo que permite generar secuencias completas en menos pasos y con una estructura de control explícita sobre qué posiciones necesitan contenido. Con 183.971.421 parámetros, se entrenó sobre 1.000.017.787 tokens de fuente procedentes de muestras de FineWeb y FineWeb-Edu, en una sola GPU A100 de 80 GB durante 162 minutos.

Se distribuye bajo licencia MIT, con pesos en safetensors y un checkpoint adicional en formato PyTorch (`torch.save`). El modelo está etiquetado únicamente para inglés y su uso principal documentado es la generación de eslóganes, aunque su preentrenamiento general permite adaptarlo a otras tareas de generación corta condicionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder híbrido: encoder RoBERTa-base, puerta de palabras clave hard-concrete y decodificador bidireccional de inserción de 6 capas |
| Parámetros totales | 183.971.421 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256 subwords en la fuente (ventana de frases consecutivas); objetivo de 4 a 32 subwords |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint PyTorch (`insertion_pretrained.pt`) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base` como encoder. El decodificador de 6 capas se inicializa copiando capas alternas de RoBERTa y añadiendo cross-attention con pesos inicializados a cero. Incorpora una puerta de palabras clave *hard-concrete* con pérdidas L0 y de anclaje, un cabezal de inserción que decide qué huecos necesitan una palabra y un cabezal de reemplazo, además de un cabezal de puntero/copia sobre la fuente. La decodificación es no autorregresiva por inserción: el modelo escribe subwords en huecos de un lienzo de forma iterativa.

El preentrenamiento sigue una tarea de generación de frase-hueco al estilo PEGASUS pero decodificada por inserción. La fuente es una ventana de hasta 256 subwords de frases consecutivas de una página web con una frase eliminada (marcada con `<mask>` la mitad de las veces); el objetivo es la frase eliminada, de 4 a 32 subwords, que la mitad de las veces es la frase "principal" de la ventana (mayor solapamiento léxico) y la otra mitad una frase aleatoria. Los lienzos de entrenamiento son subconjuntos aleatorios del objetivo, y el modelo aprende qué huecos requieren palabra y qué subword colocar en cada uno mediante objetivos ponderados por span. Se entrenó sobre un shard parquet de FineWeb sample-10BT y otro de FineWeb-Edu sample-10BT intercalados, con 35.102 pasos de batch 128, 1.000.017.787 tokens de fuente vistos y 162 minutos en una A100 80GB. El texto se pasa a minúsculas y se añade el token especial `<company>`. Las pérdidas de validación retenida son 4,6764 (inserción), 0,3418 (puerta) y 0,8582 (reemplazo).

## Capacidades

- Generación de texto no autorregresiva mediante inserción de subwords en huecos.
- Generación condicional corta: producción de frases de 4 a 32 subwords a partir de una fuente.
- Generación de eslóganes a partir de descripciones de empresas (caso de uso documentado, con token `<company>`).
- Mecanismo de copia/puntero sobre la fuente para reutilizar material léxico del contexto.
- Puerta de palabras clave para seleccionar términos relevantes de la entrada.
- Cabezal de reemplazo para sustituir contenido existente en el lienzo.
- Capacidad de fine-tuning sobre el checkpoint preentrenado mediante el repositorio `slogan_gen`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de eslóganes publicitarios: el modelo se fine-tunea con descripciones de empresas como fuente y produce eslóganes cortos, aprovechando el token `<company>` y el decodificador por inserción para generar frases de longitud controlada.
- Completado de titulares o frases eliminadas: dado un contexto de hasta 256 subwords con un hueco, el modelo rellena la frase faltante, útil para restauración de texto o generación de resúmenes de una línea.
- Generación de respuestas cortas en asistentes conversacionales: al producir frases de 4 a 32 subwords de forma no autorregresiva, reduce la latencia frente a decodificación token a token en respuestas breves.
- Aumento de datos para dominios con pocos ejemplos: fine-tuning sobre un corpus pequeño de pares contexto-objetivo para generar variaciones de frases cortas.
- Creación de copys para marketing y branding: adaptación del checkpoint a catálogos de productos o descripciones de servicios para generar claims breves.
- Prototipado de investigación en modelos de inserción: base preentrenada para experimentar con decodificación no autorregresiva y mecanismos de puerta, con pesos y código disponibles.
- Generación de subtítulos o pies de foto cortos: dado un texto descriptivo como fuente, producir una frase condensada de longitud acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de validación retenida:

| Métrica | Valor |
|---|---|
| Pérdida de inserción (held-out) | 4,6764 |
| Pérdida de puerta (held-out) | 0,3418 |
| Pérdida de reemplazo (held-out) | 0,8582 |
| Tokens de fuente vistos | 1.000.017.787 |
| Pasos x batch | 35.102 x 128 |
| Hardware / tiempo de entrenamiento | 1x A100 80GB, 162,0 minutos |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,74 GB solo para pesos (183,97 M de parámetros x 4 bytes), más memoria para activaciones y el encoder.
- VRAM estimada en fp16/bf16: aproximadamente 0,37 GB para pesos, más activaciones.
- GPU recomendadas: A100 80GB para entrenamiento (configuración usada por el autor); para inferencia basta una GPU consumer moderna.
- Cabe en GPU consumer: sí, en tarjetas con al menos 4-8 GB de VRAM según precisión y longitud de contexto.
- Opciones de despliegue: el modelo requiere código propio (`pretrained_insertion_model.py` incluido en el repo); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| insertion-lm-roberta-base | 183,97 M | 256 subwords (fuente) | Inserción no autorregresiva | MIT | Hugging Face |
| RoBERTa-base | 125 M | 512 tokens | Masked LM autorregresivo no causal | MIT | Hugging Face |
| PEGASUS (base) | ~568 M | 512 tokens | Seq2seq con gap-sentence generation | Apache 2.0 | Hugging Face |

La comparación con RoBERTa-base es directa por herencia del encoder, pero el modelo añade decodificador y mecanismos de inserción, lo que explica el mayor número de parámetros. Frente a PEGASUS, comparte la tarea de gap-sentence generation pero difiere en el mecanismo de decodificación (inserción frente a seq2seq autorregresivo). No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El texto se pasa a minúsculas, lo que puede perder información de capitalización y formato.
- La longitud objetivo está acotada a 4-32 subwords, lo que limita la generación de textos largos.
- El contexto de fuente está limitado a 256 subwords.
- Riesgo de alucinación inherente a un modelo preentrenado en texto web; no se documentan evaluaciones de fidelidad.
- No se documentan sesgos conocidos, pero el entrenamiento sobre FineWeb y FineWeb-Edu puede heredar sesgos de esos corpus.
- El uso comercial está permitido por la licencia MIT, pero el modelo se distribuye sin garantías y requiere código propio para inferencia.
- No hay soporte documentado para tool calling, agentes ni modos de razonamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su comportamiento en producción.
- Requiere cargar código Python del repositorio (`pretrained_insertion_model.py`), lo que implica revisar el código antes de ejecutarlo en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/jackvuturo/insertion-lm-roberta-base
- Repositorio de fine-tuning para eslóganes: https://github.com/jack-vuturo/slogan_gen
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
