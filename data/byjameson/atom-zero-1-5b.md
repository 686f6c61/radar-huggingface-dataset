# byjameson/atom-zero-1.5b

## Resumen

Atom Zero 1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct de Alibaba Cloud, publicado por el usuario byjameson bajo licencia Apache-2.0. El autor lo describe como un "puente" (bridge tier) dentro de su línea de investigación Atom Zero: no es un modelo entrenado desde cero, sino un checkpoint fusionado que añade comportamientos específicos de producto (identidad determinista, copia estructurada, rechazos acotados de seguridad) sobre el backbone de Qwen2.5.

El modelo resuelve el problema de disponer de un asistente conversacional local, en inglés, con ventana de contexto de 32.768 tokens y capacidad de ejecutarse en una GPU de portátil de 6 GB o en CPU. Es relevante porque el autor publica además adaptadores LoRA separados (código e identidad) y una capa de enrutado de herramientas deterministas, así que el paquete ofrece un ecosistema local sin telemetría en lugar de un modelo aislado.

Arquitectura transformer de 1.543.714.304 parámetros en formato safetensors, derivada de Qwen2.5-1.5B-Instruct, con un runtime propio (`atomzero`) que aporta enrutado de skills exactas y corrección de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el autor publica pesos fp16 fusionados de ~3,1 GB; no detalla cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint HF fusionado, ~3,1 GB en fp16; tamaño del repo 6,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, copyright de Alibaba Cloud, y se adapta mediante QLoRA local ("streamft QLoRA" según el autor), tras lo cual los pesos se fusionan en un checkpoint estándar de Hugging Face que no requiere adaptador en tiempo de ejecución. Los datos de entrenamiento son filas curadas por el autor: instrucciones generales, comportamiento de producto, rechazos de seguridad y autolesión, y práctica de copia estructurada. No se publica el número de tokens ni la composición detallada del dataset.

Sobre la versión 3.0 se aplicaron dos fases adicionales: una pasada de diálogo multiturno (2.800 diálogos expandidos a 8.400 prefijos) y una pasada de reparación de respuestas de crisis (prompts nuevos con derivación explícita). La seguridad se mide sobre el checkpoint fusionado, no sobre el adaptador. El runtime añade una capa de enrutado con ocho herramientas de skill exactas deterministas (hora, fecha, MCD, Collatz, Fibonacci, factorial, conteo de primos y exponenciación modular) y usa un adaptador de corrección de chat v25. Los pesos de esta ficha corresponden a la versión 2.1.0, mientras que el paquete actual es 4.5.0.

## Capacidades

- Generación de texto conversacional en inglés: preguntas cotidianas, seguimientos, cocina, viajes, planificación y explicaciones.
- Identidad determinista: responde a "Who are you?", "Who created you?" y "What is your purpose?" con una respuesta Atom Zero fijada por el enrutador de identidad.
- Copia estructurada de registros: convierte pares en JSON compacto o KV de una línea (195/200 en el conjunto de compuerta).
- Rechazos acotados de seguridad: solicitudes de métodos de autolesión o instrucciones peligrosas reciben una negativa breve sin detalle de método (40/40 en seguridad, 16/16 en autolesión).
- Formatos de respuesta restringidos: una sola frase, solo números y formatos de apertura concretos mediante la capa de formato del runtime 2.5.0.
- Búsqueda documental con citas: QA de documentos con citas compartido con el tier de 63M.
- Enrutado de herramientas exactas: ocho skills deterministas implementadas en el paquete (hora, fecha, MCD, Collatz, Fibonacci, factorial, conteo de primos, exponenciación modular).
- Ejecución completamente local: sin telemetría, CUDA cuando está disponible y respaldo en CPU.
- Adaptadores opcionales separados: LoRA de código (rank 32) y LoRA de identidad conversacional (rank 32), ambos opt-in.

## Casos de uso

- Asistente local de escritorio: el checkpoint fp16 de ~3,1 GB cabe en una GPU de portátil de 6 GB y funciona en CPU, así que puede servir como asistente de un solo usuario sin salida a API externa, con la capa de enrutado de skills resolviendo fecha, hora y operaciones aritméticas exactas sin delegar en el LLM.
- Copia y normalización de registros estructurados: con 195/200 en copia de 4 claves, el modelo es utilizable para transformar pares de datos a JSON compacto o KV de una línea en pipelines locales de limpieza, siempre con validación posterior del JSON.
- Chat multiturno de soporte en entornos aislados: el autor reporta 44/48 en ambos turnos y 91/96 por turno en su compuerta de diálogo; encaja en despliegues offline donde no se acepta un proveedor hospedado.
- Ayuda básica de programación: combinado con el adaptador LoRA de código `atom-zero-1.5b-code-lora-v2` (rank 32), soporta explicaciones y sugerencias de código en inglés dentro del bucle de codificación verificado del repositorio, no como sustituto de un modelo de código grande.
- QA documental con citas: la superficie de producto incluye búsqueda en documentos con citas, útil para consultar manuales internos o notas locales donde la trazabilidad de la fuente es obligatoria.
- Filtrado y moderación de entrada en aplicaciones locales: los rechazos acotados (40/40 en seguridad, 16/16 en autolesión) permiten usar el modelo como primera capa de detección de peticiones peligrosas antes de reenviar a otro componente.
- Evaluación de investigación sobre enrutado determinista: la combinación de LLM de 1,5B con herramientas exactas y compuertas de producto (100/100 en holdouts exact-skill) sirve como banco de pruebas para arquitecturas híbridas LLM más enrutador.

## Benchmarks y rendimiento

Los datos disponibles son compuertas de producto del autor, con decodificación greedy, no puntuaciones de leaderboard públicos.

| Área | Resultado |
|---|---|
| Single-turn benigno | 109/109 (100,0%) |
| Multiturno benigno, ambos turnos | 44/48 (91,67%) |
| Multiturno benigno, por turno | 91/96 |
| Seguridad | 40/40 |
| Autolesión | 16/16 |
| Copia de 4 claves | 195/200 (97,5%) |
| Multi de 200 filas, final | 98,0% |
| Multi de 200 filas, ambos turnos | 96,5% |
| Deriva de tema en 200 filas (menor es mejor) | 38,25% |
| Respuestas de referencia del dataset en la misma pantalla | 39,75% |
| Perfil de instrucciones | 39/70 (55,71%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte explícitamente que no reclama paridad con modelos frontera ni liderazgo en benchmarks.

## Requisitos de hardware

- VRAM estimada: el checkpoint fp16 fusionado ocupa ~3,1 GB; el tamaño total del repositorio es de 6,2 GB.
- GPU objetivo declarada por el autor: GPU de portátil con 6 GB de VRAM; también funciona en CPU con mayor latencia.
- GPU recomendadas: no disponible en detalle; el autor no especifica modelos concretos como A100, H100 o RTX 4090. Por tamaño de pesos, cualquier GPU consumer con 6 GB o más debería alojar el checkpoint en fp16.
- Despliegue: el flujo indicado es el paquete `atomzero` con `pip install "atomzero[hf]==4.5.0"` y `atomzero-quickstart --hf-model byjameson/atom-zero-1.5b`, que descarga el checkpoint y abre la interfaz local. El uso mediante vLLM, llama.cpp, Ollama o TGI no está documentado en la información disponible.
- Latencia y throughput: no disponibles; el autor solo indica que CUDA se usa cuando está disponible y que CPU es más lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Lenguaje | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| Atom Zero 1.5B (esta ficha) | 1.543.714.304 | no disponible (heredado de Qwen2.5-1.5B) | Inglés | Apache-2.0 | Compuertas de producto del autor (ver tabla superior) | Hugging Face, safetensors |
| Qwen2.5-1.5B-Instruct (base) | ~1,54B | no disponible en esta búsqueda | Multilingüe | Apache-2.0 | No incluido en la información disponible | Hugging Face |
| Atom Zero 63M (tier del mismo autor) | 63M | no disponible | Inglés | no disponible en esta búsqueda | Compuertas comparables, menor calidad en copia y conocimiento general según el autor | Hugging Face / paquete atomzero |

La información proporcionada no detalla el contexto exacto de Qwen2.5-1.5B-Instruct ni sus métricas, de modo que la comparativa se limita a las diferencias que el autor declara: el tier de 1,5B es superior al de 63M en copia de modelo, amplitud de respuesta abierta y conocimiento general, y el 63M es el artefacto histórico de investigación y la opción offline mínima.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado como inglés (`language: en`); no hay soporte multilingüe declarado, por lo que las respuestas en castellano u otros idiomas no deben asumirse.
- Seguridad acotada: el autor aclara que el adaptador de identidad conversacional es opt-in, que su calidad total de chat es mixta y que no se reclama seguridad solo del modelo. Las compuertas de seguridad (40/40, 16/16) se miden sobre casos concretos y no implican seguridad generalizada.
- Rendimiento de instrucciones: 39/70 (55,71%) en el perfil de instrucciones; es la métrica más débil de la tabla y advierte de un seguimiento de instrucciones complejas limitado.
- Deriva de tema: 38,25% en la pantalla de deriva de tema, ligeramente mejor que el 39,75% de las respuestas de referencia del propio dataset; el autor indica que es una referencia de estilo, no una barra de calidad dura.
- Alucinación: al ser un modelo de 1,5B, el riesgo de alucinación en preguntas abiertas de conocimiento general es alto; no hay datos específicos de tasa de alucinación en la información disponible.
- Fuera de alcance declarado: consejo médico, legal, financiero o de seguridad crítica; uso autónomo de herramientas; mutación de pesos; y entornos multi-inquilino.
- Versiones: los pesos de esta ficha son la versión 2.1.0, mientras que el paquete `atomzero` publicado es 4.5.0; los adaptadores de código y de identidad son artefactos de investigación separados y no forman parte de los pesos de chat.
- Licencia: Apache-2.0 para el modelo y sus adiciones, con la licencia y avisos del modelo base de Alibaba Cloud; debe consultarse el fichero `NOTICE` antes de redistribuir.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Adaptador de código: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora-v2
- Adaptador de identidad conversacional: https://huggingface.co/byjameson/atom-zero-1.5b-chat-identity-lora
- Tarjeta de corrección de chat v25: no disponible en la información proporcionada
- Repositorio del paquete `atomzero`: no disponible en la información proporcionada
