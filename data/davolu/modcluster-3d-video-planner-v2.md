# davolu/modcluster-3d-video-planner-v2

## Resumen

ModCluster 3D Video Scene Planner v2 es un modelo de lenguaje especializado de 135 millones de parámetros desarrollado por el usuario davolu dentro del proyecto ModCluster. Su función no es generar vídeo, sino convertir indicaciones en lenguaje natural (desde frases casuales cortas hasta descripciones de varios pasos) en un código de escena 3D muy compacto que la aplicación 3D Video Studio expande a un plan completo VideoSpec 3.0.0 y a partir del cual se renderiza un vídeo 3D animado.

El modelo deriva de SmolLM2-135M-Instruct de HuggingFaceTB mediante ajuste fino supervisado sobre 3.194 ejemplos validados por esquema. Es relevante porque sustituye al planificador v1 más grande y está diseñado para ejecutarse íntegramente en el navegador (WebAssembly con GGUF q4_k_m) una vez descargado y cacheado, lo que permite generación de escenas 3D offline sin servidor ni GPU.

El formato de salida es un código de dos líneas con cabecera (entorno, clima, cámara y duración) y actores (tipo, color y acciones), restringido a un vocabulario cerrado de entornos, efectos, personajes y acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q4_k_m (105,46 MB) y GGUF q8_0 (144,82 MB); pesos nativos en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 269,06 MB) y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de SmolLM2-135M-Instruct, un transformer decoder-only denso de 134,5 millones de parámetros con tokenizador tipo GPT-2 (vocab.json, merges.txt). No se introduce en la información disponible ninguna modificación arquitectónica respecto al modelo base; la especialización consiste en el formato de entrada/salida y en un vocabulario cerrado de escena.

El ajuste fino se realizó durante 8 épocas con AdamW, planificación de tasa de aprendizaje coseno, learning rate 3e-4 y tamaño de lote 32, sobre un único NVIDIA H100 (87,7 segundos). El conjunto de datos consta de 3.194 ejemplos de planificación 3D validados por esquema (3.032 de entrenamiento y 162 de validación), que cubren 5 categorías, 5 entornos, 5 tipos de clima y 3 estilos de prompt. La inferencia recomendada es con decodificación greedy, hasta 96 tokens nuevos y parada en `<|im_end|>` o en el token de fin de secuencia del tokenizador.

## Capacidades

- Conversión de prompts en lenguaje natural a código de escena 3D compacto en el formato: cabecera (`env`, `weather`, `camera`, `duration`) y uno o más actores (`[count] kind [color] [action ...]`).
- Vocabulario cerrado de escena: entornos `golden`, `neon`, `mars`, `beach`, `park`; clima `clear`, `rain`, `dust`, `smoke`, `sparks`; cámaras `wide`, `side`, `chase`, `orbit`, `front`; duraciones de 6 u 8 segundos.
- Actores de vehículos, animales, aeronaves, personas, robots y props (por ejemplo, `sedan`, `fox`, `drone`, `astronaut`, `barrier`, `rock`), con colores predefinidos y acciones como `drive`, `speed`, `drift`, `jump`, `fly`, `hover`, `walk`, `run`, `wave`, `idle`, `across` o `beside`.
- Soporte para prompts de un paso y de varios pasos en 3 estilos distintos de redacción.
- Generación conversacional con plantilla de chat (`<|im_start|>system`, `<|im_start|>user`, `<|im_start|>assistant`).
- Ejecución offline en navegador mediante WebAssembly a partir del GGUF q4_k_m, y en CPU nativa.
- No genera píxeles de vídeo: produce el código de escena que 3D Video Studio expande a VideoSpec 3.0.0.
- No dispone de tool calling, function calling, modo razonamiento ni capacidades de visión o audio según la información disponible.

## Casos de uso

- Generación de vídeos 3D en el navegador sin conexión: el modelo se descarga una vez y se cachea localmente; el usuario escribe una frase como "a red sports car drifts through a rainy neon city at night" y obtiene el código de escena que renderiza la escena animada de 6 u 8 segundos.
- Creación rápida de prototipos de escenas 3D para animación: conviene para equipos que necesitan previsualizar conceptos de cámara, clima y actores sin instalar un entorno de generación de vídeo ni usar GPU.
- Producción de contenido de baja latencia en aplicaciones web ligeras: al ocupar 105,46 MB en q4_k_m y ejecutarse con decodificación greedy de hasta 96 tokens, encaja en aplicaciones cliente que no pueden depender de una API externa.
- Herramientas educativas y demos interactivas: la salida estructurada de dos líneas hace que el resultado sea fácil de mostrar, inspeccionar y explicar en un aula o taller sobre IA embebida y generación estructurada.
- Generación de escenas controladas por vocabulario: en aplicaciones donde el catálogo de entornos, actores y acciones ya está fijado, el modelo mapea el lenguaje natural a ese vocabulario y garantiza compatibilidad con el renderizador.
- Planificación de escenas multi-paso en pipelines de creación de storyboards: el modelo acepta descripciones con varias acciones y las serializa en una secuencia de actores y acciones que VideoSpec expande, aunque con las limitaciones de consistencia descritas abajo.
- Sustitución de un planificador mayor en entornos de recursos limitados: reemplaza al v1 más grande y reduce el peso en disco y en memoria, lo que facilita su empaquetado en clientes web o de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica una evaluación propia de fidelidad al esquema:

| Conjunto | Escenas válidas (esquema) | Conforme a licencias abiertas | Consistencia estricta con el prompt | Fidelidad de color |
|---|---|---|---|---|
| Validación retenida | 162/162 (100%) | 162/162 (100%) | 162/162 (100%) | 60/60 (100%) |
| Prompts nuevos no vistos | 24/24 (100%) | 24/24 (100%) | 18/24 (75%) | 18/20 (90%) |

Las coincidencias exactas de cadena con el código de escena de referencia fueron 78/162 en el conjunto de validación retenida. La consistencia estricta mide si la escena expandida coincide con el prompt.

## Requisitos de hardware

- Inferencia en navegador: GGUF q4_k_m de 105,46 MB vía WebAssembly, ejecutable en cualquier navegador moderno, sin GPU dedicada.
- Inferencia en CPU nativa: GGUF q4_k_m (105,46 MB) o q8_0 (144,82 MB); los pesos en bfloat16 (269,06 MB) están pensados para CPU nativa.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos, el uso de memoria es de unos cientos de MB en bfloat16 y por debajo de 150 MB en q4_k_m.
- GPU: no se recomiendan modelos concretos en la información disponible; el entrenamiento se realizó con 1 NVIDIA H100, pero la inferencia está orientada a CPU.
- Cabe en GPU de consumo (RTX 4060, RTX 4090 y similares) con holgura, aunque no es el escenario previsto.
- Despliegue: llama.cpp (GGUF) y WebAssembly en navegador; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica hasta 96 tokens nuevos generados con decodificación greedy por escena.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModCluster 3D Video Scene Planner v2 | 134,5 M | No disponible | Planificación de escenas 3D (código compacto) | Apache-2.0 | GGUF y safetensors en Hugging Face |
| SmolLM2-135M-Instruct (modelo base) | 135 M | No disponible | Instrucciones generales de texto | No disponible | Hugging Face |
| ModCluster 3D Video Scene Planner v1 | No disponible | No disponible | Planificación de escenas 3D (versión anterior, mayor) | No disponible | Hugging Face (enlace en la model card) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- En prompts de varios pasos puede omitir una acción secundaria, por ejemplo un salto de rampa cuando se pide a un vehículo que salte y después se detenga.
- En ocasiones omite un prop solicitado, como una barrera (`barrier`).
- No puede asignar color a un vehículo secundario, por ejemplo el rover blanco en "an astronaut waves beside a white rover on Mars".
- El color se aplica al cuerpo completo; no admite patrones como rayas.
- El modelo es solo en inglés y está limitado a los entornos, efectos, personajes, props y acciones de su vocabulario de escena; cualquier petición fuera de ese vocabulario no se representa.
- La consistencia estricta con el prompt baja al 75% en prompts nuevos no vistos (18/24), por lo que en producción conviene validar la salida o incluir comprobaciones de esquema.
- Riesgo de alucinación: no se reporta explícitamente, pero el formato libre de generación (hasta 96 tokens) puede producir tokens fuera del vocabulario esperado en prompts atípicos.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso que establece la licencia. Todos los recursos 3D usados por el renderizador son de licencia abierta (CC0/MIT).
- El modelo no genera píxeles de vídeo; el resultado solo es válido dentro del renderizador 3D Video Studio y del esquema VideoSpec 3.0.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/modcluster-3d-video-planner-v2
- Versión anterior (v1): https://huggingface.co/davolu/modcluster-3d-video-planner-v1
- 3D Video Studio: https://modcluster.com/dashboard/3d-video-studio
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
