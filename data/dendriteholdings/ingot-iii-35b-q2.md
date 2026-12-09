# dendriteholdings/Ingot-III-35B-Q2

## Resumen

Ingot-III-35B-Q2 es una cuantización de 2 bits del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen4. El modelo no ha sido entrenado por el autor del repositorio, sino que es el resultado de un proceso de competición en la subred Ingot de Bittensor, donde los mineros compiten por producir la cuantización que más se aproxima al modelo profesor original en BF16. La copia ganadora se publica como espejo público, con los pesos del minero subidos byte a byte.

El interés de este artefacto es doble: por un lado, ofrece una versión de 18,1 GB (frente a los aproximadamente 110 GB que ocuparía el modelo en BF16) de un MoE de 55.500 millones de parámetros totales, lo que lo hace desplegable en hardware mucho más modesto. Por otro, documenta una metodología de cuantización evaluada con divergencia KL frente al profesor, con un resultado de 0,32227 en la evaluación ganadora, frente al 0,34605 del modelo que destronó.

Es importante señalar que el archivo no funciona con llama.cpp estándar: requiere un fork específico de DendriteLabs con un commit concreto, y utiliza una rotación de Hadamard y un layout propios heredados de Ingot-genesis-35B-Q2. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (2 bits), con rotación de Hadamard y layout propietario; archivo principal Ingot-III-35B-PQ2_0.gguf |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (18,1 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 55,5 mil millones de parámetros totales. Sobre esa base, Ingot-III-35B-Q2 no añade entrenamiento nuevo: es una cuantización a 2 bits producida por un minero de la subred Ingot de Bittensor, donde el validador puntúa cada cuantización por su divergencia KL respecto al profesor en BF16, calculada token a token sobre las respuestas y ponderada por dominio. El modelo ganador (uid 88, hotkey 5HMt75WFRuJutbDp1NSYVMydCt4SfyyPUWpsiq5oCLup1DiW) obtuvo KL 0,32227 frente a 0,34605 del modelo reinante en la misma evaluación.

Técnicamente, el GGUF emplea el layout, el tokenizer y la rotación de Hadamard de Ingot-genesis-35B-Q2, lo que implica que no es un GGUF estándar de llama.cpp. La inferencia requiere el fork de DendriteLabs de llama.cpp en el commit 40e2018, con flags específicos como `--spec-type ngram-mod` para decodificación especulativa basada en n-gramas. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (text-generation, tag conversational).
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B, aunque no verificados en esta cuantización.
- Soporte de tool calling y function calling a través de `--jinja` en llama-server (plantillas de chat compatibles con el modelo base).
- Capacidades de agente y razonamiento multi-paso, presumiblemente heredadas del modelo base; no documentadas específicamente.
- Entrada de imágenes opcional mediante el proyector mmproj de Ingot-genesis-35B-Q2 (Q8_0 o BF16), aunque la calidad visual no está probada para estos pesos.
- Capacidades multilingües no declaradas en la información disponible.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Despliegue en hardware de gama alta para consumo: con 18,1 GB en disco y cuantización de 2 bits, el modelo puede caber en una GPU consumer de 24 GB (RTX 3090/4090) con offload parcial, permitiendo servir un MoE de 55B en una sola máquina.
- Evaluación de técnicas de cuantización extrema: investigadores que estudien el impacto de la cuantización a 2 bits sobre MoE pueden usar este modelo como referencia con métrica KL publicada frente al profesor.
- Experimentación con decodificación especulativa n-gram: el flag `--spec-type ngram-mod` del fork permite medir ganancias de throughput en cargas de texto repetitivo o con prompts largos.
- Prototipado de asistentes conversacionales con tool calling: usando llama-server con `--jinja`, se puede exponer una API compatible con OpenAI para pruebas de agentes sin coste de API externa.
- Investigación en subredes Bittensor: el repositorio sirve como caso de estudio de cómo se publican y verifican los pesos ganadores de una competición de cuantización.
- Pruebas de pipelines multimodales experimentales: añadiendo el mmproj de genesis se puede evaluar la viabilidad de visión en un modelo cuantizado a 2 bits, asumiendo calidad no garantizada.
- Benchmarking de infraestructura: útil para medir latencia y throughput de llama.cpp con modelos MoE grandes en configuraciones de VRAM ajustada.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo reinante que destrono |
|---|---|---|
| KL(profesor ‖ modelo) en evaluacion ganadora | 0,32227 | 0,34605 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 18,1 GB; con overhead de contexto y KV cache, se recomienda al menos 24 GB de VRAM para carga completa con contexto moderado, o 20-22 GB con offload parcial a CPU.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, A100 40/80 GB, H100. En GPUs de 16 GB será necesario offload de capas a RAM.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) y en RTX 5090 (32 GB); en 16 GB solo con offload parcial.
- Opciones de despliegue: exclusivamente el fork de DendriteLabs de llama.cpp en el commit 40e2018 (llama-server, llama-cli). No es compatible con llama.cpp estándar, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; dependen del hardware, del número de capas offloaded y del uso de decodificación especulativa n-gram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ingot-III-35B-Q2 | 55,5B totales (MoE) | no disponible | no disponible | GGUF Q2 propietario | Requiere fork de llama.cpp; KL 0,32227 |
| Qwen/Qwen4-35B-A3B (profesor) | 55,5B totales (MoE) | no disponible | no disponible | safetensors BF16 | Modelo de referencia; ~110 GB en BF16 |
| Ingot-genesis-35B-Q2 | 55,5B totales (MoE) | no disponible | no disponible | GGUF Q2 propietario | Mismo layout y tokenizer; incluye torre de visión mmproj |

La comparación con cuantizaciones estándar (por ejemplo, GGUF Q2_K de llama.cpp) no está disponible porque este formato no es compatible con el runtime estándar y no se han publicado métricas cruzadas.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce degradación medible: KL de 0,32227 frente al profesor, lo que implica divergencia en la distribución de siguiente token y posible pérdida de calidad en tareas sensibles.
- No funciona con llama.cpp estándar; requiere el fork de DendriteLabs en un commit concreto, lo que limita la portabilidad y la integración con herramientas del ecosistema.
- La licencia no está declarada, por lo que el uso comercial es incierto y requiere contactar con el autor o con el titular del modelo base.
- Los idiomas soportados no están documentados; el comportamiento multilingüe es una incógnita.
- La torre de visión no está entrenada para estos pesos; la calidad de imagen es explícitamente no probada según la model card.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización agresiva.
- Sesgos conocidos del modelo base no documentados en esta ficha.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.
- La fecha de creación (2026-12-09) es futura respecto a la información habitual de modelos; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-III-35B-Q2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de referencia de layout: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector de visión Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de referencia: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
