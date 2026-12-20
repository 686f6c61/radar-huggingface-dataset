# kodaduo/Ollma-1B-Instruct

## Resumen

Ollma-1B-Instruct es un ajuste fino por instrucciones de un modelo Llama de 1.240 millones de parámetros orientado al idioma uzbeko, desarrollado por el usuario kodaduo a partir del modelo base `uzlm/alloma-1B-Instruct`. Se ha entrenado mediante LoRA con Unsloth, con pérdida aplicada solo sobre las respuestas del asistente, y se distribuye tanto como adaptador PEFT en safetensors como en GGUF cuantizado Q4_K_M y F16.

El objetivo principal del proyecto es corregir un problema de tokenización del modelo base: el tokenizador de `uzlm/alloma-1B-Instruct` descarta apóstrofos Unicode (`‘`, `’`, `ʻ`, `ʼ`) y guiones largos, de modo que las salidas en uzbeko pierden caracteres ortográficamente necesarios. La versión Ollma-1B-Instruct entrena los objetivos del asistente con puntuación ASCII para que runners autónomos como Ollama generen apóstrofos correctos sin envoltorios externos.

Es relevante porque el ecosistema de modelos abiertos para uzbeko es muy reducido y este modelo demuestra una mejora sustancial en pruebas propias: pasa de 9/30 (30,0 %) en el modelo base con envoltorio APST a 26/30 (86,7 %) en el ajuste fino. El tamaño reducido (1,24B) permite ejecutarlo en GPU de consumo y en CPU mediante GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama |
| Parametros totales | 1.258.360.832 (1,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF), F16 (GGUF), fp16 (adaptador LoRA) |
| Idiomas soportados | uzbeko (uz), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M y F16) |

## Arquitectura y entrenamiento

El modelo parte de `uzlm/alloma-1B-Instruct`, un transformer de arquitectura Llama con 1.258.360.832 parámetros totales. El ajuste se realizó con LoRA de rango 32 y alpha 64 en fp16, con pérdida de tipo completion-only (solo se calcula sobre los tokens de la respuesta del asistente), entrenando 22.544.384 parámetros, es decir, el 1,79 % del total. El entrenamiento se ejecutó con Unsloth durante 2 épocas (142 pasos), tasa de aprendizaje 0,0002 con planificación coseno, optimizador adamw_8bit y una pérdida media final de 0,9222.

El conjunto de datos consta de 1135 ejemplos tokenizados: 700 procedentes de `behbudiy/alpaca-cleaned-uz` tras filtrado y 435 ejemplos uzbekos curados manualmente, con 777 objetivos que conservan apóstrofos ASCII. La innovación técnica principal es precisamente el tratamiento de la puntuación: al entrenar con apóstrofos ASCII (`'`) y guiones estándar, el modelo aprende a emitir caracteres que el tokenizador base no elimina, resolviendo la pérdida de ortografía que afectaba a las salidas del modelo original. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Generación de texto conversacional en uzbeko e inglés.
- Corrección ortográfica y normalización de apóstrofos en uzbeko (casos `o'`, `g'`, `'`).
- Generación de código en Python y SQL, con ejemplos verificados en las pruebas del autor.
- Razonamiento básico y matemáticas elementales.
- Salidas estructuradas (formato JSON y similares).
- Seguimiento de instrucciones de un solo turno.
- Traducción entre uzbeko e inglés.
- Resistencia parcial a alucinaciones en preguntas de conocimiento.
- Identificación propia y atribución al desarrollador.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección ortográfica de textos en uzbeko: el modelo puede recibir frases con errores de apóstrofos o puntuación y devolver la versión normalizada, aprovechando que fue entrenado específicamente para emitir caracteres ASCII que sobreviven al tokenizador.
- Asistentes conversacionales en uzbeko para aplicaciones locales: con 1,24B de parámetros y una versión GGUF Q4_K_M de unos 0,75 GB, puede desplegarse en portátiles o servidores modestos para atención básica en uzbeko sin depender de APIs externas.
- Generación de fragmentos de código en Python y SQL dentro de herramientas de desarrollo: las pruebas del autor muestran 3/3 en la categoría de programación, por lo que es adecuado para autocompletado o generación de funciones sencillas en entornos con recursos limitados.
- Traducción asistida uzbeko-inglés en pipelines de contenido: el modelo cubre ambos idiomas declarados y puede integrarse en flujos de localización de documentación o interfaces.
- Generación de respuestas estructuradas para extracción de datos: la categoría de salidas estructuradas obtiene 3/3 en las pruebas, lo que permite usarlo para tareas de formateo JSON en aplicaciones de back-office.
- Prototipado de chatbots específicos para uzbeko: al estar disponible en formato GGUF y ser compatible con Ollama, se puede desplegar rápidamente como servicio local para pruebas de concepto o demos.
- Filtrado y clasificación de preguntas frecuentes en uzbeko: su tamaño reducido permite ejecutar inferencias con baja latencia (0,51 s por prompt en Tesla T4 según las pruebas del autor) en entornos de producción con tráfico moderado.

## Benchmarks y rendimiento

El autor publica una evaluación propia de 30 pruebas (10 dominios × 3 pruebas) ejecutada en una Tesla T4 con decodificación greedy (`do_sample=False`) y `add_special_tokens=False`, comparando el modelo base con y sin envoltorio APST frente al ajuste fino:

| Metrica | alloma-1B (raw) | alloma-1B (APST) | Ollma-1B-Instruct |
|---|---|---|---|
| Puntuacion global (30 pruebas) | 7/30 (23,3 %) | 9/30 (30,0 %) | 26/30 (86,7 %) |
| Apóstrofos reales en salida | 0/30 | 21/30 | 17/30 |
| Fugas literales de APST | 145 | 0 | 1 |
| Fugas de cirílico | 0 | 0 | 0 |
| Repetición media de 4-gramas | 0,031 | 0,056 | 0,000 |
| Tasa de parada EOS limpia | 93,3 % | 90,0 % | 100,0 % |
| Longitud media de salida (tokens) | 53,0 | 58,7 | 29,4 |
| Latencia media por prompt (s) | 0,68 | 0,75 | 0,51 |
| Rendimiento (tok/s) | 77,9 | 78,5 | 57,9 |
| VRAM pico asignada (GB) | 4,85 | 4,85 | 3,0 |

Desglose por dominio (3 pruebas por dominio):

| Dominio | alloma-1B (raw) | alloma-1B (APST) | Ollma-1B-Instruct |
|---|---|---|---|
| Identidad y atribución | 0/3 | 0/3 | 2/3 |
| Ortografía uzbeka | 0/3 | 1/3 | 3/3 |
| Conocimiento y hechos | 2/3 | 2/3 | 2/3 |
| Razonamiento y matemáticas | 2/3 | 2/3 | 3/3 |
| Programación (Python y SQL) | 0/3 | 0/3 | 3/3 |
| Salida estructurada | 1/3 | 1/3 | 3/3 |
| Seguimiento de instrucciones | 1/3 | 1/3 | 3/3 |
| Traducción | 0/3 | 1/3 | 2/3 |
| Resistencia a alucinaciones | 0/3 | 0/3 | 2/3 |
| Seguridad y preguntas cotidianas | 1/3 | 1/3 | 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores proceden exclusivamente de la evaluación propia del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en Q4_K_M (peso de 0,75 GB más overhead), en torno a 2,5 GB en F16 (peso de 2,31 GB). El autor reporta un pico de 3,0 GB durante la evaluación con el adaptador LoRA sin fusionar.
- GPU recomendadas: Tesla T4 (usada en la evaluación), cualquier GPU con al menos 4 GB de VRAM para Q4_K_M, y 8 GB o más para F16.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 3060, RTX 4060 o superiores, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (el modelo se distribuye con GGUF Q4_K_M y F16 específicamente para este fin), transformers con el adaptador LoRA, y cualquier runtime compatible con GGUF. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y rendimiento: en Tesla T4, 0,51 s por prompt y 57,9 tok/s en la evaluación del ajuste fino; el modelo base alcanza 77,9–78,5 tok/s, aunque con salidas de mayor longitud media (53–58,7 tokens frente a 29,4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en pruebas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ollma-1B-Instruct | 1,24B | no disponible | 26/30 (86,7 %) | no disponible | Hugging Face, GGUF y safetensors |
| uzlm/alloma-1B-Instruct (base) | 1,24B | no disponible | 7/30 raw / 9/30 con APST | no disponible | Hugging Face |
| uzlm/alloma-1B-Instruct con envoltorio APST | 1,24B | no disponible | 9/30 (30,0 %) | no disponible | Requiere envoltorio externo |

No se dispone de información sobre otros modelos comparables de tamaño similar especializados en uzbeko en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- El modelo se entrenó con solo 1135 ejemplos y 2 épocas, por lo que su cobertura de dominios es limitada y puede degradarse en tareas fuera de la distribución de entrenamiento.
- La longitud de contexto no está documentada; no se recomienda asumir ventanas largas.
- La evaluación es propia del autor (30 pruebas), sin validación independiente ni benchmarks estándar; los resultados deben interpretarse con cautela.
- El modelo puede alucinar en preguntas de conocimiento factual: en el dominio de conocimiento y hechos solo obtiene 2/3, y en resistencia a alucinaciones 2/3.
- El idioma principal es el uzbeko; el inglés está declarado pero no se detalla su calidad.
- La salida en uzbeko depende de que el runner no altere los apóstrofos ASCII; en algunos casos se observó una fuga literal de APST (1 caso en 30).
- El throughput del ajuste fino (57,9 tok/s) es inferior al del modelo base (77,9 tok/s) en la evaluación con el adaptador sin fusionar.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en flujos complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kodaduo/Ollma-1B-Instruct
- Modelo base: https://huggingface.co/uzlm/alloma-1B-Instruct
- Repositorio GGUF F16: https://huggingface.co/kodaduo/Ollma-1B-Instruct-F16-GGUF
- Archivo central de GGUF: https://huggingface.co/kodaduo/kodaduo-models
- Notebook de demostración en Colab: https://colab.research.google.com/github/kodaduo/colab/blob/main/Ollma_1B_Instruct_Demo.ipynb
- Repositorio GitHub del autor: https://github.com/kodaduo/colab
