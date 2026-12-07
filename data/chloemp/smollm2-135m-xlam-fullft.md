# Chloemp/smollm2-135m-xlam-fullft

## Resumen

smollm2-135m-xlam-fullft es un ajuste fino completo (todos los parámetros) del modelo base SmolLM2-135M de HuggingFaceTB, especializado en function calling y uso de herramientas. Lo desarrolla el usuario Chloemp como parte de un estudio comparativo sobre qué aporta realmente el ajuste fino según el tamaño del modelo, y se publica como referencia negativa: un ejemplo limpio de techo de capacidad en el que el modelo aprende la forma de la tarea pero no puede ejecutarla con fiabilidad.

El modelo parte de SmolLM2-135M, un transformer decoder-only de 134.515.008 parámetros, y se entrena sobre el dataset Salesforce/xlam-function-calling-60k con un único epoch de ajuste fino supervisado (SFT) mediante TRL. Alcanza un 21,80% de exact match sobre 2.395 ejemplos retenidos y descontaminados, frente al 1,60% de la mejor condición de prompting sin ajuste al mismo tamaño: el ajuste funciona, pero el modelo es demasiado pequeño para la tarea.

Su relevancia es metodológica más que práctica. Documenta con precisión dónde falla un modelo de 135M en function calling (la cardinalidad de las llamadas, no la sintaxis JSON) y sirve como punto de partida de una familia de adaptadores LoRA sobre SmolLM2-1.7B que alcanzan entre el 72% y el 83% de exact match. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), modelo base SmolLM2-135M |
| Parámetros totales | 134.515.008 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (longitud máxima de entrenamiento); ventana nativa del base no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, probablemente bf16) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del SmolLM2-135M original: un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos. El ajuste es completo, no un adaptador: se actualizan los 135M de parámetros con learning rate 5e-5, un epoch (3.563 pasos), batch size 16, precisión bf16 y longitud máxima de 2.048 tokens, sobre una única GPU A10G. Como el modelo base carece de plantilla de chat, se clonó la plantilla ChatML de SmolLM2-135M-Instruct.

El dataset de entrenamiento es Salesforce/xlam-function-calling-60k, orientado a generar llamadas a funciones en formato JSON a partir de una lista de herramientas disponibles y una consulta de usuario. No se aplicó RLHF ni DPO: es SFT puro. El hallazgo técnico destacable es que las curvas de pérdida de entrenamiento y validación se mantuvieron dentro de 0,02 durante toda la ejecución, sin sobreajuste, y la métrica de tarea se estabilizó a partir del paso 2.000: el 44% restante del entrenamiento no aportó nada medible. La evaluación se hizo con decodificación greedy, padding a la izquierda y max_new_tokens=512 sobre una revisión fijada del repositorio (050f71474648a88c470640c1b820aff9b8aa6113), tras eliminar 105 filas contaminadas del conjunto retenido.

## Capacidades

- Generación de llamadas a funciones en JSON a partir de una descripción de herramientas en el mensaje de sistema.
- Producción de JSON válido: 93,07% de las generaciones del conjunto de evaluación son JSON parseable.
- Respeto del esquema `[{name, arguments}]`: 92,99% de acierto en la estructura esperada.
- Restricción a herramientas conocidas: 91,69% de las generaciones no inventan una herramienta inexistente.
- Generación de texto conversacional básico en inglés, heredada del modelo base.
- Soporte de tool calling mediante plantilla ChatML con las herramientas inyectadas en el turno de sistema.
- No dispone de modo de razonamiento explícito, visión, audio ni capacidades multimodales.
- Capacidad multilingüe muy limitada: solo se declara inglés y no hay evaluación en otros idiomas.

## Casos de uso

- Referencia metodológica en estudios de escalado: sirve como línea base para medir cuánto mejora el function calling al pasar de 135M a 1.7B parámetros, con +53 puntos de exact match documentados en la misma familia.
- Evaluación de técnicas de ajuste: al ser un fine-tune completo con receta y revisión fijadas, permite reproducir experimentos y comparar contra LoRA o QLoRA sobre el mismo dataset.
- Docencia y divulgación: ilustra de forma cuantificada el concepto de techo de capacidad, con desglose por niveles de dificultad que localiza el fallo en la cardinalidad de las llamadas.
- Pruebas de pipelines de evaluación: su tamaño reducido permite ejecutar suites de validación de function calling en una sola GPU consumer con bajo coste.
- Filtrado y enrutado previo en prototipos: puede clasificar consultas sencillas con una única llamada a herramienta cuando la latencia importa más que la precisión, aceptando que fallará en torno al 78% de los casos complejos.
- Generación de JSON estructurado en entornos controlados: útil para producir borradores de payloads que luego valida un esquema formal, aprovechando su 93% de JSON válido.
- Investigación sobre decodificación restringida: buen sujeto de pruebas para medir cuánto recupera una gramática forzada sobre un modelo que ya domina la sintaxis pero falla en el contenido.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), sobre 2.395 ejemplos retenidos y descontaminados de xLAM-function-calling-60k, decodificación greedy:

| Modelo | Exact match | IC 95% |
|---|---|---|
| smollm2-1.7b-instruct-xlam-lora | 83,47% | [81,92; 84,90] |
| smollm2-1.7b-xlam-lora | 75,11% | [73,34; 76,81] |
| smollm2-1.7b-xlam-qlora | 72,61% | [70,79; 74,36] |
| SmolLM2-1.7B-Instruct, few-shot, sin ajuste | 39,58% | [37,64; 41,56] |
| smollm2-135m-xlam-fullft | 21,80% | [20,19; 23,49] |
| SmolLM2-1.7B-Instruct, prompt de entrenamiento, sin ajuste | 0,13% | [0,04; 0,37] |

Desglose por niveles del modelo de 135M frente al LoRA de 1.7B:

| Nivel | 135M full FT | 1.7B LoRA |
|---|---|---|
| 1. JSON válido | 93,07% | 99,21% |
| 2. Esquema `[{name, arguments}]` | 92,99% | 99,21% |
| 3. Sin herramienta alucinada | 91,69% | 98,87% |
| 4. Número de llamadas correcto | 48,14% | 97,04% |
| 5. Nombres de herramienta correctos | 41,54% | 95,62% |
| 6. Valores de argumentos correctos (exact match) | 21,80% | 75,11% |

Como referencia adicional, Qwen3-235B-A22B-Instruct con el mismo formato obtiene 78,33% sobre un subconjunto fijo de 300 ejemplos. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3 GB en bf16 (2 bytes por parámetro) y menos de 0,2 GB en cuantización de 8 bits; el repositorio ocupa 2,2 GB por incluir artefactos de entrenamiento además de los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una A10G y la evaluación en una A100, pero el modelo es sobredimensionado para ese hardware.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers (receta oficial), vLLM, TGI, llama.cpp y Ollama previa conversión a GGUF; la model card menciona compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles de forma medida; por tamaño, la generación de 512 tokens debería completarse en decenas de milisegundos en GPU moderna, pero no hay cifras publicadas.
- Nota operativa: para generación por lotes hay que fijar `tok.padding_side = "left"`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exact match (xLAM held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-135m-xlam-fullft | 135M | 2.048 (entrenamiento) | 21,80% | Apache 2.0 | Hugging Face |
| smollm2-1.7b-xlam-lora | 1.7B | no disponible | 75,11% | no disponible | Hugging Face |
| smollm2-1.7b-instruct-xlam-lora | 1.7B | no disponible | 83,47% | no disponible | Hugging Face |
| SmolLM2-1.7B-Instruct (sin ajuste, few-shot) | 1.7B | no disponible | 39,58% | Apache 2.0 | Hugging Face |
| Qwen3-235B-A22B-Instruct (prompting) | 235B totales / 22B activos | no disponible | 78,33% (subconjunto de 300) | no disponible | Hugging Face |

La comparación relevante es interna a la familia: el salto de 135M a 1.7B con LoRA multiplica por casi cuatro el exact match, lo que confirma que el límite es de capacidad y no de datos ni de receta de entrenamiento.

## Limitaciones y advertencias

- Techo de capacidad demostrado: acierta el número de llamadas solo el 48,14% de las veces y los nombres de herramienta el 41,54%, lo que lo invalida para producción real de agentes.
- Bucles de generación: 114 de sus 2.395 generaciones alcanzaron el límite de 512 tokens sin emitir token de fin, frente a 12 en el modelo de 1.7B.
- Solo herramientas conocidas: el split aleatorio de xLAM hace que casi todas las herramientas de evaluación aparezcan en entrenamiento, por lo que las métricas no miden generalización a herramientas nuevas.
- Riesgo de alucinación de argumentos: aunque rara vez inventa herramientas, los valores de los argumentos son incorrectos en la mayoría de los casos complejos.
- Idioma: únicamente inglés declarado; sin evaluación ni garantías en castellano.
- Contexto corto: 2.048 tokens de entrenamiento limitan conversaciones multi-turno largas y listas de herramientas extensas.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento no justifica su uso en flujos críticos sin validación externa del esquema y de los valores generados.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; las cifras se asocian a una revisión concreta del repositorio y no a la rama principal.
- Sin datos publicados de sesgos, toxicidad o robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chloemp/smollm2-135m-xlam-fullft
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Adaptador de referencia de 1.7B (Instruct): https://huggingface.co/Chloemp/smollm2-1.7b-instruct-xlam-lora
- Adaptador de referencia de 1.7B (base): https://huggingface.co/Chloemp/smollm2-1.7b-xlam-lora
- Adaptador QLoRA de 1.7B: https://huggingface.co/Chloemp/smollm2-1.7b-xlam-qlora
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Espacio de seguimiento de experimentos: https://huggingface.co/spaces/Chloemp/huggingface-static-47aef7
