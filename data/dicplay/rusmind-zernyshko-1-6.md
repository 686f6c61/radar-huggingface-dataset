# DICPlay/RusMind-Zernyshko-1.6

## Resumen

RusMind Зёрнышко 1.6 es un modelo de generacion de texto de 83 millones de parametros desarrollado por DICPlay, entrenado desde cero sobre un corpus propio en ruso y con un tokenizador BPE propio de 16.000 tokens. Forma parte de la familia RusMind, una linea de modelos rusos de distintos tamanos (Зёрнышко, Малыш, Моментум, Вспышка, Сокол, Знание) que comparten filosofia: entrenamiento nativo en ruso, sin partir de un modelo base multilingue.

El modelo resuelve el problema de disponibilidad de modelos ligeros especializados en ruso que puedan ejecutarse en hardware muy limitado. Con un peso de aproximadamente 167 MB y una ventana de contexto de 1.024 tokens, esta disenado para inferencia totalmente offline en dispositivos de bajos recursos. Su arquitectura es un transformer de 10 capas con dimension oculta de 768, implementado con codigo propio (requiere `trust_remote_code=True`).

Su relevancia actual radica en los resultados que declara en el benchmark ruso MERA 2.0: un score global de 0,049, identico al de SmolLM-3B pese a ser 36 veces mas pequeno, y superando a modelos mucho mayores en subcategorias de especificidad cultural rusa como RUBIN (0,282 frente a 0,259 de Qwen3.5-4B). Es un caso de estudio de especializacion linguistica frente a escala bruta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura propia RusMind AI, requiere `trust_remote_code=True`) |
| Parametros totales | 83.083.008 (83 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (existe version GGUF en repositorio aparte; niveles concretos no especificados) |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay) — licencia propia, no comercial sin contrato |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas con dimension oculta de 768, entrenado completamente desde cero ("from scratch") sobre un corpus ruso propio. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. El tokenizador es un BPE propio de 16.000 tokens, optimizado para ruso, y el formato de dialogo es ChatML.

La innovacion principal no es arquitectonica sino de eficiencia y especializacion: un modelo de 83 M de parametros con tokenizador nativo ruso que, segun el autor, alcanza en MERA 2.0 resultados comparables a modelos decenas de veces mayores en tareas de conocimiento cultural ruso, refranes, personajes y puntuacion. El uso de codigo propio implica que la carga del modelo depende de la implementacion del autor y no de una arquitectura estandar de `transformers`.

## Capacidades

- Generacion de texto conversacional en ruso, con formato de dialogo ChatML.
- Razonamiento basico y respuesta a preguntas (subcategoria Reasoning de MERA 2.0 con 0,119).
- Conocimiento de cultura rusa: refranes, sabiduria popular, personajes y referencias culturales (RUBIN 0,282; Characters 0,186; LIMUR 0,222).
- Puntuacion y ortografia en ruso (SAGE PUNCT_F1 0,267).
- Inferencia totalmente offline en hardware de muy bajos recursos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ruso.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistentes conversacionales rusos en dispositivos embebidos: el modelo cabe en ~167 MB y puede ejecutarse en microcontroladores o telefonos antiguos, permitiendo chatbots de bolsillo sin conexion.
- Correccion ortografica y de puntuacion en ruso: su PUNCT_F1 de 0,267 en SAGE lo hace util como corrector ligero en pipelines de preprocesado de texto ruso.
- Generacion de contenido cultural ruso: refranes, descripciones de personajes y referencias folkloricas, aprovechando su alto rendimiento en RUBIN y Characters.
- Prototipado rapido de aplicaciones NLP en ruso: al ser tan pequeno, permite iterar en local sin GPU y validar ideas antes de escalar a modelos mayores de la familia RusMind.
- Educacion y demostraciones: util para ensenar conceptos de entrenamiento desde cero y tokenizacion BPE especifica de un idioma.
- Filtrado y clasificacion de texto ruso en entornos con restricciones de recursos: por su baja latencia y huella minima, puede desplegarse en edge computing para tareas de generacion acotada.
- Investigacion en especializacion linguistica: referencia para comparar el efecto de la curacion de datos frente a la escala en modelos multilingues.

## Benchmarks y rendimiento

Resultados declarados por el autor en el leaderboard publico MERA 2.0 (Exact match):

| Benchmark | Зёрнышко 1.6 (83M) | SmolLM-3B (3B) |
|---|---|---|
| Score global | 0,049 | 0,049 |
| Reasoning | 0,119 | 0,063 |
| Culture Specific | 0,103 | 0,090 |
| RUBIN (refranes) | 0,282 | 0,042 |
| LIMUR | 0,222 | 0,102 |
| Characters | 0,186 | 0,116 |

Comparativas adicionales citadas por el autor:

| Benchmark | Зёрнышко 1.6 | Modelo comparado |
|---|---|---|
| RUBIN | 0,282 | Qwen3.5-4B: 0,259; gemma-4-E2B: 0,249; GFusion-10B-A1.8B: 0,183 |
| Characters | 0,186 | GFusion-10B-A1.8B: 0,166 |
| LIMUR | 0,222 | GFusion-10B-A1.8B: 0,217 |
| Culture Specific | 0,103 | Qwen3.5-4B: 0,057 |
| SAGE PUNCT_F1 | 0,267 | Qwen3.5-4B: 0,032; gemma-4-E2B: 0,159 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~332 MB para 83 M de parametros) y en torno a 170-200 MB en cuantizacion de 8 bits o inferior.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; funciona en CPU. Una RTX 4090 o A100 no aportan ventaja practica por el tamano del modelo.
- Cabe en cualquier GPU consumer, incluida GTX 1050 o inferiores, y en CPU de un solo nucleo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; llama.cpp, Ollama y LM Studio mediante el GGUF del repositorio `DICPlay/RusMind-Zernyshko-1.6-GGUF`. vLLM y TGI no estan confirmados para esta arquitectura propia.
- Latencia y throughput: no disponibles de forma oficial; por el tamano, se espera latencia de milisegundos por token en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA 2.0 global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Зёрнышко 1.6 | 83 M | 1.024 | 0,049 | RusMind License (no comercial) | Hugging Face |
| SmolLM-3B | 3 B | no disponible | 0,049 | no disponible | Hugging Face |
| Qwen3.5-4B | 4 B | no disponible | no disponible | no disponible | Hugging Face |
| gemma-4-E2B | ~2 B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los datos publicados por el autor en MERA 2.0. No se dispone de resultados comparables en benchmarks estandar para el resto de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ruso; no hay capacidades multilingues.
- Riesgo elevado de alucinacion y respuestas incoherentes por el reducido numero de parametros, especialmente fuera de tareas culturales o de puntuacion.
- Los benchmarks declarados son unicamente de MERA 2.0; no hay validacion independiente en benchmarks estandar como MMLU o GSM8K.
- La licencia RusMind License restringe el uso comercial, la reventa, la distribucion de versiones modificadas y la integracion en productos sin contrato escrito con DICPlay.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar la implementacion antes de usarla en produccion.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni procesos de alineacion.
- El modelo se ofrece "tal cual", sin garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.6
- Version GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.6-GGUF
- Version mas reciente de la familia: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo Малыш: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo Моментум: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo Вспышка: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo Сокол: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo Знание: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
