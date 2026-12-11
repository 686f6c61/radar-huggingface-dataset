# exalandru/Stylus-4B-GGUF

## Resumen

Stylus 4B es un modelo de lenguaje especializado en la reescritura de prompts para modelos generativos de imagen, vídeo, audio y música. Lo desarrolla el autor independiente exalandru y se distribuye como cuantizaciones GGUF del modelo base `exalandru/Stylus-4B`. Su función es concreta: recibe una idea expresada en lenguaje natural, en cualquier idioma, junto con el nombre del modelo de destino, y devuelve únicamente el prompt formateado que ese destino espera (párrafo descriptivo, lista de etiquetas, caption estructurado o JSON).

El modelo se presenta como una herramienta de 4B parámetros pensada para ejecutarse en local, incluso en un portátil, y está integrado en las aplicaciones Quantum Image Studio y Quantum Music Composer como reescritor de prompts. Cubre 34 destinos distintos entre modelos de imagen, vídeo, canción y música, cada uno con sus propias reglas de formato.

La relevancia práctica está en eliminar la fricción entre la intención del usuario y la sintaxis específica de cada generador: en lugar de memorizar el formato de cada modelo, el usuario describe lo que quiere y Stylus produce la cadena final. Esta ficha cubre la variante GGUF, publicada bajo licencia Apache 2.0, con pesos cuantizados listos para llama.cpp, LM Studio y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base declarada: `gemma4` en los tags; no se detalla en la model card) |
| Parametros totales | 7.518.069.290 (dato real de safetensors del modelo base); la model card lo describe como "4B" |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (imatrix) |
| Idiomas soportados | No disponible (la model card afirma aceptar entrada "en cualquier idioma") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 30,4 GB con cinco ficheros) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna más allá de la etiqueta `gemma4` y del pipeline de text-generation. El recuento real de parámetros del modelo base (7.518.069.290) difiere del "4B" que usa el autor en el nombre comercial, por lo que conviene tratar la cifra de 4B como denominación de producto y no como recuento exacto. No hay información publicada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

El rasgo técnico diferencial no es la arquitectura sino el formato de interacción: un system prompt fijo que define el rol de reescritor, un mensaje de usuario con la línea `Target: <modelo>` seguida de la idea, y una salida restringida al prompt final, sin preámbulo ni explicación. La model card recomienda desactivar el modo de razonamiento (etiquetas think) y fija una temperatura de 0,2 con top_p 0,95 y top_k 64, además de presupuestos de tokens por tipo de destino (700 para prosa de imagen y etiquetas, 1.800 para JSON, 1.100 para vídeo, 1.400 para música y canciones).

## Capacidades

- Reescritura de prompts para 34 destinos de generación, con reglas de formato específicas por modelo.
- Producción de prosa descriptiva para destinos como `krea-2`, `flux-3-klein`, `midjourney`, `seedream`, `gpt-image` o `image` genérico.
- Producción de listas de etiquetas para `anima`.
- Producción de JSON estructurado para `qwen-image-2.1`, `ideogram-4`, `ideogram-4.6` y `fibo-2`.
- Prompts de vídeo con opciones de duración (por ejemplo `8 s`) para `seedance`, `veo`, `gemini-omni`, `kling`, `minimax-h3-video`, `magi-2`, `wan`, `ltx`, `skyreels` o `grok-imagine-video`.
- Prompts de música y canción para los destinos de audio del conjunto Quantum.
- Entrada multilingüe: acepta la idea en cualquier idioma y emite el prompt en el formato del destino.
- Salida estrictamente limitada al prompt, sin texto conversacional adicional.
- Modo conversacional secundario: sin línea `Target:`, responde preguntas sobre sí mismo y sobre la suite Quantum.
- Compatibilidad con API de estilo OpenAI a través de llama.cpp, LM Studio y Ollama.

## Casos de uso

- Generación de imágenes con modelos de API: el usuario describe la escena en su idioma y Stylus devuelve el párrafo descriptivo que espera `midjourney`, `gpt-image` o `seedream`, evitando iteraciones de prueba y error sobre el formato.
- Pipelines de vídeo automatizados: para `ltx`, `wan` o `veo`, Stylus genera el prompt con la duración indicada en las opciones, lo que permite encadenar generación por lotes desde un script sin intervención manual.
- Producción musical asistida: en Quantum Music Composer, Stylus actúa como reescritor integrado y convierte una idea en lenguaje natural en el prompt que espera el modelo de canción o música.
- Herramientas de autoría para artistas no técnicos: una interfaz que solo pida "qué quieres ver" y delegue en Stylus la sintaxis del modelo de destino, reduciendo la curva de aprendizaje.
- Enrutamiento multi-modelo: un servicio que reciba la petición, seleccione el destino adecuado y use Stylus para adaptar el prompt al formato de cada backend (prosa, etiquetas o JSON) de forma uniforme.
- Generación de captions estructurados para datasets: con los destinos JSON (`qwen-image-2.1`, `ideogram-4`, `fibo-2`) se pueden producir metadatos consistentes para catalogar o aumentar datasets de imagen.
- Despliegue en local para privacidad: al ejecutarse con llama.cpp u Ollama en un portátil, las ideas del usuario no salen del equipo, lo que encaja en flujos con contenido sensible.
- Integración en aplicaciones de escritorio: el modelo se sirve por API compatible con OpenAI en `localhost`, de modo que cualquier cliente existente puede apuntar al servidor local sin cambios de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 8,03 GB en disco; Q6_K 6,22 GB; Q5_K_M 5,76 GB; Q4_K_M 5,34 GB; IQ4_XS 5,07 GB. La recomendación del autor es elegir el fichero más grande que quepa en memoria con varios GB de margen.
- GPU recomendadas: no se especifican modelos concretos. Por tamaño, las cuantizaciones Q4 y Q5 caben en GPUs de consumo con 8 GB o más; Q8_0 requiere alrededor de 10 GB o más para dejar margen al contexto.
- GPU de consumo: sí, el autor afirma explícitamente que "runs on a laptop". Una RTX 4090, 4080 o 3090 puede ejecutar cualquier cuantización del conjunto con holgura.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y Ollama, todos con API compatible con OpenAI en los puertos 8080, 1234 y 11434 respectivamente.
- Latencia y throughput: no disponibles. El modelo es pequeño y las cuantizaciones Q4-Q5 deberían ofrecer generación interactiva en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus 4B GGUF | 7,52 mil millones (nominal 4B) | No disponible | Reescritura de prompts para 34 destinos generativos | Apache 2.0 | GGUF en Hugging Face |
| Modelos de instrucción generales (p. ej. familias Gemma, Qwen, Llama) | Variable | Variable | Asistente generalista; requieren prompting cuidadoso para reescribir prompts | Diversas | Amplia |
| Reescritores de prompts integrados en plataformas comerciales | No disponible | No disponible | Reescritura propietaria ligada a un servicio | Propietaria | Solo vía API del proveedor |

La comparativa directa con alternativas de la misma categoría (reescritores de prompts dedicados) no está disponible en la información proporcionada. Frente a un modelo de instrucción general, la ventaja de Stylus es la especialización: salida restringida al prompt, reglas de formato por destino y presupuestos de tokens definidos.

## Limitaciones y advertencias

- El recuento real de parámetros (7,52 mil millones) no coincide con el "4B" del nombre; conviene dimensionar el hardware según el tamaño real del fichero GGUF.
- No hay información publicada sobre sesgos, composición del dataset ni evaluación de calidad; el riesgo de alucinación existe y el autor advierte que con temperatura alta "empieza a inventar detalles".
- La ventana de contexto no está documentada, lo que dificulta planificar entradas largas o conversaciones multi-turno.
- Los idiomas soportados no están listados formalmente; la afirmación de "cualquier idioma" es del autor y no está respaldada por evaluación publicada.
- La salida está deliberadamente restringida al prompt: no sirve como asistente general ni para tareas fuera de la reescritura (salvo el modo de preguntas sobre la suite Quantum).
- Los parámetros de generación (relación de aspecto, duración, semilla) no se escriben en el prompt; deben pasarse al modelo de destino por separado, lo que exige orquestación externa.
- Para el destino `anima` se requiere una penalización de repetición de 1,1 sobre los últimos 64 tokens; omitirla degrada la calidad.
- Los ficheros GGUF no incluyen valores de muestreo por defecto: hay que configurarlos en la aplicación, y el autor desaconseja el valor por defecto de 1 de muchos chats.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías del autor sobre exactitud de los prompts generados para cada destino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/exalandru/Stylus-4B-GGUF
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
