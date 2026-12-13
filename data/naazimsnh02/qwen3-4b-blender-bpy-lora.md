# naazimsnh02/qwen3-4b-blender-bpy-lora

## Resumen

Qwen3-4B Blender script writer es un adaptador LoRA sobre el modelo Qwen/Qwen3-4B-Instruct-2507 que transforma peticiones en lenguaje natural (en ingles) en scripts Python ejecutables para Blender 5.3 mediante la API `bpy`. Lo desarrolla el usuario naazimsnh02 en el marco de la competicion White Circle Halo (pista `ft-hf`), empleando el framework de ajuste supervisado Halo. El adaptador resuelve un problema muy concreto: la generacion fiable de codigo de automatizacion 3D que se ejecute sin errores en Blender en modo headless sobre una escena vacia.

El modelo base es un transformer denso de 4.000 millones de parametros con capacidad de instruccion, y el adaptador anade conocimiento especifico del dominio de Blender sin alterar el modelo subyacente. La relevancia practica esta en el salto de calidad medido: la tasa de scripts correctos pasa del 9,4% en el modelo base al 92,7% con el adaptador en peticiones generadas reservadas para evaluacion, lo que convierte una tarea practicamente inviable en produccion en una herramienta utilizable.

El adaptador es pequeno (repo de 0,3 GB), se distribuye bajo licencia Apache 2.0 y esta pensado para servirse junto al modelo base mediante vLLM con soporte de LoRA. Su alcance es deliberadamente acotado: escenas vacias, nombres exactos de objetos y materiales, y verificacion automatica del contenido de la escena resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA anade un conjunto reducido de pesos de bajo rango no cuantificado en la informacion disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens de longitud maxima de entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros, mediante LoRA de rango 64 y alpha 128 sobre las proyecciones q/k/v/o y gate/up/down. El entrenamiento se realizo con Halo SFT: learning rate 1e-4, schedule coseno, 32 conversaciones por paso, 2 epocas y longitud maxima de 4.096 tokens, en una unica GPU H100. La configuracion exacta esta en `competition/blender_bpy/configs/qwen3-4b-blender-lora.yaml`.

El conjunto de datos combina tres fuentes: 6.675 peticiones de generador repartidas en 12 tipos de tarea y en su mayoria reformuladas con voces de usuario variadas; 3.468 peticiones libres redactadas junto con sus comprobaciones por Qwen4-35B-A3B; y 1.461 filas de auto-replay con prompts generales respondidos por el modelo base. Todos los scripts de entrenamiento fueron escritos por Qwen4-35B-A3B y se conservaron solo tras pasar las comprobaciones en Blender. Ademas, se eliminaron las peticiones de entrenamiento cercanas a peticiones de test para evitar filtracion.

La innovacion principal no esta en la arquitectura sino en el pipeline de evaluacion: cada script se ejecuta en Blender 5.3.1 headless y se valida el contenido de la escena (nombres y tipos de objetos, tamanos y posiciones, materiales, modificadores, luces, camaras, keyframes y ajustes de render). Una peticion solo cuenta como correcta si el script se ejecuta sin error y la escena pasa todas las comprobaciones.

## Capacidades

- Generacion de codigo Python para la API `bpy` de Blender 5.3 a partir de peticiones en lenguaje natural.
- Creacion de escenas desde cero: objetos, colecciones, materiales, luces y camaras con nombres exactos.
- Configuracion de modificadores, keyframes y ajustes de render.
- Respeto de convenciones de unidades (metros), angulos (grados) y colores en RGB lineal.
- Salida estructurada: un unico bloque de codigo ```python y nada mas, segun el system prompt de entrenamiento.
- Capacidad general de instruccion heredada del modelo base (Qwen3-4B-Instruct-2507), incluyendo razonamiento y matematicas basicas.
- No soporta edicion de archivos .blend existentes ni trabaja sobre escenas no vacias.
- No cubre geometry nodes, grafos de shaders complejos, rigging, fisica ni add-ons.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible; el diseno es de una peticion a un script.

## Casos de uso

- Generacion automatizada de escenas de prueba: un pipeline de CI puede enviar peticiones de escena al adaptador, ejecutar el script en Blender headless y validar la salida, gracias a la tasa de exito del 92,7% en peticiones generadas.
- Prototipado rapido de escenas 3D: un artista describe la escena en ingles y obtiene un script que genera objetos, materiales y luces con los nombres solicitados, reduciendo el trabajo manual de montaje inicial.
- Creacion de assets repetibles: al generar scripts deterministas en lugar de archivos binarios, los equipos pueden versionar en Git la receta de cada escena y regenerarla cuando cambie el modelo o los parametros.
- Docencia y formacion en `bpy`: el adaptador produce ejemplos ejecutables de API de Blender que sirven como material de aprendizaje verificable.
- Pruebas de render automatizadas: la generacion de camaras, luces y ajustes de render permite montar escenas de prueba estandarizadas para validar configuraciones de renderizado.
- Generacion de datos sinteticos de escenas: combinado con el modelo base para variar peticiones, permite producir lotes de escenas con estructura controlada para entrenar otros sistemas.
- Asistencia en herramientas internas: integrado via vLLM con `--enable-lora`, un servicio interno puede ofrecer generacion de scripts de Blender a varios usuarios compartiendo una sola instancia del modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor. Una peticion cuenta como correcta solo si el script se ejecuta en Blender 5.3.1 headless sin error y la escena pasa todas las comprobaciones. Muestreo con temperatura 0,7 y top-p 0,8; donde se ejecutaron tres semillas, se reporta media ± desviacion estandar.

| Conjunto | n | Base | Adaptador |
|---|---|---|---|
| Peticiones de generador reservadas | 300 | 9,4% ± 0,5% | 92,7% ± 0,6% |
| Mismas peticiones, reformuladas | 227 | 9,8% ± 1,0% | 91,2% ± 1,6% |
| Peticiones escritas a mano (dos conjuntos) | 32 | 6,3% | 74,0% |
| GSM8K (comprobacion general) | 200 | 93,0% | 91,5% |

El autor senala ademas que en peticiones escritas a mano Qwen4-35B-A3B alcanza el 84%, frente al 74,0% de este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4.000 millones de parametros en precision completa (BF16) requiere del orden de 8-10 GB; en cuantizacion de 4 bits puede situarse en torno a 3-4 GB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en una H100. Para inferencia con vLLM se recomienda una GPU con al menos 16 GB de VRAM (A100, H100, L40S, RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070), aunque las cifras exactas no estan publicadas.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules blender=naazimsnh02/qwen3-4b-blender-bpy-lora`, segun la model card. Otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno de evaluacion: imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.1`, con un unico GPU y sin cuentas externas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Blender script writer (este adaptador) | 4.000 M + LoRA | 4.096 en entrenamiento | 92,7% en peticiones de generador; 74,0% en manuales | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | 9,4% en peticiones de generador; 6,3% en manuales | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (usado como generador de datos) | no disponible | no disponible | 84% en peticiones manuales | no disponible | no disponible |

No se dispone de comparativas con otros adaptadores especializados en generacion de scripts de Blender en la informacion proporcionada.

## Limitaciones y advertencias

- Escribe scripts para una escena vacia; no edita archivos .blend existentes.
- Las comprobaciones miden el contenido de la escena, no su aspecto visual: un script puede ser correcto y aun asi producir un resultado esteticamente pobre.
- Quedan fuera de alcance geometry nodes, grafos de shaders complejos, rigging, fisica y add-ons.
- Esta orientado especificamente a Blender 5.3; otras versiones pueden romper la compatibilidad de la API.
- Las peticiones escritas a mano son mas dificiles que las de generador: 74,0% frente a 92,7%.
- Genera codigo que el usuario ejecuta despues; el propio autor recomienda leer el script antes de ejecutarlo sobre archivos importantes.
- Solo entrenado y evaluado en ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en APIs o parametros de `bpy` no vistos en entrenamiento; la validacion automatica en Blender mitiga pero no elimina este riesgo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y el adaptador se distribuyen por separado; conviene verificar las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naazimsnh02/qwen3-4b-blender-bpy-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/naazimsnh02/blender-bpy-scripts
- Writeup de la competicion: https://huggingface.co/spaces/naazimsnh02/blender-bpy-writeup
- Codigo (rama ft-hf, competition/blender_bpy): https://github.com/Naazimsnh02/halo/tree/ft-hf/competition/blender_bpy
- Framework Halo: https://github.com/whitecircle/halo
