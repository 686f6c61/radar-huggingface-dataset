# GZC-unoffical/night-watch-lora

## Resumen

Night-watch-lora (守夜人 · LoRA v2) es un adaptador LoRA de bajo rango publicado por el usuario GZC-unoffical sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su propósito es muy concreto: adaptar el registro lingüístico del modelo base para que genere texto narrativo en chino con un estilo clínico y de "registro de patrulla", dentro de un universo de ficción propio denominado "Zoo Patrol Plan" (动物园巡逻计划). No se trata de un modelo de propósito general, sino de un componente de capa de lenguaje para un sistema mayor donde los hechos (números, estados del recinto, decisiones) los aporta una capa simbólica externa.

El adaptador se entrenó con QLoRA de 4 bits, rango 16, alpha 32, sobre siete capas de proyección, con 1.135 muestras y tres épocas. El resultado es un adaptador de apenas 0,1 GB que se carga sobre el modelo base de 1,5 mil millones de parámetros. La relevancia de esta ficha es acotada: es un ejemplo de adaptación estilística muy especializada, útil como referencia metodológica para quien quiera construir adaptadores de dominio con recursos mínimos (se entrenó en una RTX 5060 Ti de 8 GB en 869 segundos).

Conviene subrayar que el modelo no está pensado para uso general: su model card reconoce que inventa cifras en aproximadamente el 50% de las generaciones libres y que debe ir acompañado de un filtro de hechos (whitelist gate) que elimine frases con números o entidades no autorizadas. Su licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; base de 1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | adaptador en safetensors; base entrenada con QLoRA de 4 bits |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador utiliza la técnica LoRA de bajo rango sobre el transformer decoder-only del modelo base Qwen2.5-1.5B-Instruct. Los hiperparámetros declarados son rango r=16, alpha α=32 y adaptación sobre 7 capas de proyección. El entrenamiento se realizó con QLoRA de 4 bits, tres épocas y 192 pasos, sobre un conjunto de 1.135 ejemplos que combinan preguntas y respuestas sobre la mecánica del universo, instrucciones verdaderas y falsas, entradas de manual y pares estado→narrativa. El entrenamiento consumió 869 segundos en una RTX 5060 Ti de 8 GB con un pico de 4,18 GiB de memoria asignada, y la pérdida de evaluación final fue de 0,79.

La innovación técnica no está en la arquitectura, sino en el planteamiento de diseño: el adaptador se concibe como una capa puramente lingüística que "solo escribe frases, no decide hechos". Los valores numéricos y el estado del recinto los proporciona una capa simbólica externa, y la salida del modelo debe pasar por un filtro de hechos que descarta oraciones con cifras o entidades fuera de la lista blanca; si tras el filtrado queda menos de la mitad del texto, se recurre a una plantilla. El adaptador no contiene texto original de la obra: los datos de entrenamiento son estados estructurados y plantillas escritas por el autor.

## Capacidades

- Generación de texto narrativo en chino con un registro clínico y de registro de patrulla: primera línea con hora y valores, estilo contenido.
- Adaptación de estilo sobre el modelo base: transforma descripciones de estado estructuradas en párrafos de 80 a 140 caracteres.
- Generación de entradas de manual y respuestas sobre la mecánica interna del universo de ficción.
- Diferenciación entre instrucciones verdaderas y falsas dentro del dominio entrenado.
- Inserción ocasional de una "voz humana" (la del patrullero anterior) en el texto generado, según el estilo entrenado.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al chino; no se declara soporte de otros idiomas.

## Casos de uso

- Generación de registros de patrulla en un videojuego narrativo: el adaptador recibe un estado estructurado (noche, hora, estado del recinto, porcentaje, ubicación) y produce un párrafo de 80 a 140 caracteres en el estilo del juego, siempre que se aplique el filtro de hechos posterior.
- Capa de ambientación en un motor de ficción interactiva: el sistema simbólico decide los hechos y el adaptador solo redacta, lo que permite separar lógica y presentación.
- Prototipado rápido de estilos narrativos con recursos mínimos: sirve como referencia para entrenar adaptadores de dominio en una GPU de consumo de 8 GB en menos de 15 minutos.
- Generación de entradas de manual ficticias: a partir de pares estado→texto, el adaptador produce descripciones de recintos y protocolos coherentes con el tono entrenado.
- Evaluación de pipelines de filtrado de hechos: el propio modelo, con su tasa de invención de cifras del 50%, es un banco de pruebas útil para validar un whitelist gate antes de llevarlo a producción.
- Docencia y experimentación con QLoRA: por su tamaño reducido y su model card detallada (hiperparámetros, tiempos, memoria), es un caso de estudio práctico para aprender a adaptar modelos pequeños.

## Benchmarks y rendimiento

La model card incluye una evaluación sobre un conjunto de 8 muestras reservadas (留出集):

| Metrica | Base | Adaptador | Adaptador + filtro |
|---|---:|---:|---:|
| Formato correcto de primera linea | 0,00 | 1,00 | 1,00 |
| Cifras fuera de la base de conocimiento | 0,38 | 0,50 | 0,00 |
| Entidades fuera del canon | 0,75 | 0,00 | 0,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es de 0,1 GB; el modelo base de 1,5B en fp16 requiere del orden de 3 GB, y en 4 bits alrededor de 1 GB. El entrenamiento se realizó con 4,18 GiB de pico en una RTX 5060 Ti de 8 GB.
- GPU recomendadas: cualquier GPU de consumo con al menos 4-8 GB de VRAM es suficiente para inferencia; para entrenamiento, una RTX 3060/4060/5060 Ti de 8 GB basta según los datos del autor.
- Cabe en GPU de consumo: sí, con holgura, al tratarse de un adaptador sobre un modelo de 1,5B.
- Opciones de despliegue: transformers con peft (según el ejemplo de la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Night-watch-lora | Adaptador LoRA sobre 1,5B | no disponible | Apache-2.0 | Adaptación estilística en chino para ficción |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible | Apache-2.0 | Modelo instructivo generalista multilingüe |
| Adaptadores LoRA de dominio genéricos | Variable | Heredado del base | Variable | Ajuste de estilo o tarea sobre un base |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Invención de cifras: en generación libre, aproximadamente el 50% de las muestras contienen valores numéricos fuera de la base de conocimiento. Es obligatorio aplicar un filtro de lista blanca y, si tras el filtrado queda menos de la mitad del texto, recurrir a la plantilla.
- Invención de especies: el modelo puede introducir animales no previstos (por ejemplo, "faisán de cara azul" o "búho"); debe bloquearse mediante un filtro de vocabulario.
- Capacidad limitada de seguimiento de instrucciones: con 1,5B de parámetros y prompts largos, puede repetir el contenido del propio prompt.
- El adaptador no contiene material original de la obra; los datos de entrenamiento son estados estructurados y plantillas del autor.
- Idioma restringido al chino; no se declara soporte de castellano ni de otros idiomas.
- El adaptador no decide hechos: usarlo sin la capa simbólica y el filtro de hechos produce salidas no fiables.
- Licencia Apache-2.0, compatible con uso comercial, pero deben revisarse los avisos de terceros del repositorio (THIRD_PARTY_NOTICES.md).
- Riesgo de alucinación elevado en cualquier uso fuera del dominio entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GZC-unoffical/night-watch-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de PEFT: https://github.com/huggingface/peft
