# naazimsnh02/qwen3-4b-blender-bpy-lora

## Resumen

`naazimsnh02/qwen3-4b-blender-bpy-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, entrenado para transformar peticiones en lenguaje natural en scripts de Python para Blender 5.3 mediante la API `bpy`. Lo publica el usuario naazimsnh02 como participación en la competición White Circle Halo (track `ft-hf`), y su propósito es resolver un problema muy concreto: que un modelo de 4.000 millones de parámetros genere código ejecutable de Blender que corra sin errores en modo headless y produzca escenas con objetos, materiales, luces, cámaras y animaciones correctos.

El adaptador no es un modelo independiente: requiere cargar el base Qwen3-4B-Instruct-2507 y aplicar el LoRA, con un system prompt específico que fija las convenciones (escena vacía, unidades en metros, ángulos en grados, colores en RGB lineal, salida en un único bloque de código). El salto de rendimiento reportado por el autor es notable: del 9,4% de scripts correctos con el modelo base al 92,7% con el adaptador en peticiones generadas, y del 6,3% al 74,0% en peticiones escritas a mano.

Es relevante porque demuestra que un fine-tuning LoRA de rango 64 sobre un modelo pequeño puede especializarse de forma muy eficaz en un dominio de código con API concreta, con un coste de entrenamiento de una sola H100 y un repositorio de solo 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA de rango 64 sobre modelo base de 4B; tamano del repo 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max length 4.096) |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El LoRA tiene rango 64 y alpha 128, aplicado sobre las proyecciones q/k/v/o y gate/up/down del modelo base, lo que cubre tanto la atención como el MLP. El entrenamiento se realizó con Halo SFT, con learning rate 1e-4, schedule coseno, 32 conversaciones por paso, 2 épocas y longitud máxima de 4.096 tokens, en una única GPU H100.

Los datos de entrenamiento son tres conjuntos: 6.675 filas de peticiones generadas por un generador en 12 tipos de tarea (mayoritariamente reformuladas en voces de usuario variadas), 3.468 filas de peticiones libres escritas junto con sus comprobaciones por Qwen4-35B-A3B, y 1.461 filas de self-replay con prompts generales respondidos por el modelo base. Todos los scripts de entrenamiento fueron escritos por Qwen4-35B-A3B y solo se conservaron tras pasar las comprobaciones en Blender; además, se eliminaron las peticiones de entrenamiento cercanas a las de test. El dataset asociado es `naazimsnh02/blender-bpy-scripts`.

## Capacidades

- Generación de scripts Python para Blender 5.3 usando la API `bpy`, a partir de peticiones en inglés.
- Creación de escenas desde cero en modo headless (`blender -b --python`): objetos, materiales, colecciones, modificadores, luces, cámaras, keyframes y ajustes de render.
- Cumplimiento de nombres exactos de objetos, materiales y colecciones solicitados en la petición.
- Generación de código con estructura de bucle y aritmética (escenas repetitivas, patrones, espirales, hélices) con buena tasa de éxito.
- Respuesta en un único bloque de código, sin texto adicional, cuando se usa el system prompt de entrenamiento.
- Capacidad general preservada parcialmente: en GSM8K el adaptador obtiene 91,5% frente al 93,0% del base, lo que indica que no hay una degradación severa en razonamiento matemático general.
- No soporta tool calling, agentes multi-paso ni capacidades multimodales según la información disponible.

## Casos de uso

- Generación automatizada de escenas de prueba en Blender: el modelo convierte descripciones como "una escena con tres cubos alineados y una luz puntual" en scripts ejecutables, útil para pipelines de renderizado por lotes o generación de datasets sintéticos de imágenes.
- Prototipado rápido de assets 3D en estudios pequeños: un artista describe la escena en inglés y obtiene un script que puede pegar en el Text Editor de Blender o ejecutar en headless, reduciendo el tiempo de configuración manual de objetos, materiales y luces.
- Docencia y formación en `bpy`: el adaptador produce scripts comentados y ejecutables que sirven como ejemplos para enseñar la API de Blender a estudiantes, con la ventaja de que el código pasa comprobaciones de escena.
- Automatización de tareas repetitivas de escena: creación de configuraciones de iluminación, cámaras y render settings mediante peticiones parametrizadas, integrable en scripts de CI que validen que la escena se construye sin errores.
- Generación de escenas geométricas procedimentales: patrones con bucles y aritmética (espirales, hélices, rejillas) donde el adaptador muestra buena tasa de éxito, adecuado para visualizaciones científicas o demos técnicas.
- Benchmarking y evaluación de fine-tuning: el repositorio incluye un pipeline de evaluación reproducible (`run_eval.py`) que descarga Blender 5.3.1, genera scripts con vLLM, los ejecuta en headless y valida la escena, útil como referencia para comparar adaptadores LoRA en dominios de código con API concreta.
- Filtrado previo en pipelines de generación 3D: usar el adaptador para producir un primer borrador de script que luego un humano revisa y ajusta, aprovechando que el 92,7% de las peticiones generadas pasan las comprobaciones.

## Benchmarks y rendimiento

Resultados reportados por el autor. Una petición cuenta como correcta solo si el script se ejecuta en Blender 5.3.1 headless sin error y la escena resultante pasa todas las comprobaciones (nombres y tipos de objeto, tamaños y posiciones, materiales, modificadores, luces, cámaras, keyframes y ajustes de render). Muestreo a temperatura 0,7 y top-p 0,8; donde se ejecutaron tres semillas, se reporta media ± desviación estándar.

| Conjunto | n | Base | Este adaptador |
|---|---|---|---|
| Peticiones generadas held-out | 300 | 9,4% ± 0,5% | 92,7% ± 0,6% |
| Mismas peticiones reformuladas | 227 | 9,8% ± 1,0% | 91,2% ± 1,6% |
| Peticiones escritas a mano (dos conjuntos) | 32 | 6,3% | 74,0% |
| GSM8K (comprobación general) | 200 | 93,0% | 91,5% |

En 12 peticiones más grandes sin calificar (bloque de ciudad, escalera de caracol, hélice de ADN, casa, noria y otras, de 60 a 200 líneas de código cada una), los scripts del modelo base se ejecutaron 0 de 12 veces y los del adaptador 19 de 36 (3 intentos cada una); Qwen4-35B-A3B obtuvo 8 de 12. Las escenas con bucles y aritmética salen bien; los objetos multiparte mayoritariamente no.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador pesa 0,3 GB; el modelo base Qwen3-4B en fp16 requiere aproximadamente 8 GB de VRAM, y en cuantizaciones de 4 bits alrededor de 2,5-3 GB, aunque estos valores no están confirmados en la model card.
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: no confirmado en la información disponible, pero un modelo base de 4B en cuantización de 4 bits es compatible con GPUs consumer de 8 GB o más.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64` y `--lora-modules blender=naazimsnh02/qwen3-4b-blender-bpy-lora`; la evaluación usa la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.1`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 9,4% en peticiones generadas; 6,3% en escritas a mano | Apache 2.0 | Hugging Face |
| Este adaptador (Qwen3-4B + LoRA) | 4B + LoRA rango 64 | No disponible | 92,7% en generadas; 74,0% en escritas a mano | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | 35B (MoE) | No disponible | 84% en escritas a mano; 8/12 en peticiones grandes | No disponible | No disponible |

El adaptador supera ampliamente al modelo base en la tarea específica y, en peticiones escritas a mano, también a Qwen4-35B-A3B (74,0% frente a 84% en el conjunto de 32 peticiones, aunque el dato de Qwen4-35B-A3B es superior; en las 12 peticiones grandes el adaptador obtiene 19/36 frente a 8/12 del modelo mayor). No se dispone de comparativas con otros adaptadores LoRA para Blender.

## Limitaciones y advertencias

- Escribe scripts para una escena vacía; no edita archivos existentes.
- Las comprobaciones miden el contenido de la escena, no su aspecto visual.
- Quedan fuera de alcance los geometry nodes, grafos de shaders complejos, rigging, física y add-ons.
- Está orientado a Blender 5.3; otras versiones pueden requerir ajustes.
- Las peticiones escritas a mano son más difíciles que las generadas: 74% frente a 92,7%.
- Los objetos multiparte grandes (una casa, una noria, un puente arqueado) suelen salir mal.
- Genera código que el usuario debe ejecutar: conviene revisar el script antes de ejecutarlo sobre archivos importantes.
- El modelo está entrenado solo en inglés; las peticiones en castellano no están cubiertas.
- Riesgo de alucinación en APIs de `bpy` no vistas durante el entrenamiento, especialmente en geometría compleja.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen3-4B-Instruct-2507.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/naazimsnh02/qwen3-4b-blender-bpy-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/naazimsnh02/blender-bpy-scripts
- Writeup del autor: https://huggingface.co/spaces/naazimsnh02/blender-bpy-writeup
- Código del proyecto: https://github.com/Naazimsnh02/halo/tree/ft-hf/competition/blender_bpy
- Herramienta Halo: https://github.com/whitecircle/halo
- Competición White Circle Halo: no se proporciona enlace directo en la información disponible.
