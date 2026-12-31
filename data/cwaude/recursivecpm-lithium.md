# Cwaude/RecursiveCPM-Lithium

## Resumen

RecursiveCPM-Lithium es un adaptador LoRA (r=32, alpha=64) publicado por el usuario Cwaude sobre el modelo base openbmb/MiniCPM5-2B, orientado especificamente a la generacion de scripts Python de Blender (`bpy`) que construyen escenas 3D completas. El modelo recibe una descripcion textual de una escena y devuelve un script autocontenido con objetos, materiales, iluminacion y camara, listo para ejecutarse en la pestana de scripting de Blender.

Se trata de la tercera ronda de ajuste supervisado (SFT) de la linea RecursiveCPM, sucesora de RecursiveCPM-alpha y de las iteraciones Blender v3, v4 y v5. El entrenamiento se realizo con scripts verificados mediante ejecucion real en Blender 4.0.2, lo que reduce la tasa de alucinaciones de API respecto a un modelo generico y permite que el checkpoint sea util con solo 2B parametros.

Su relevancia practica radica en que demuestra un flujo de trabajo de generacion de codigo especializado con verificacion determinista a bajo coste computacional: el adaptador ocupa 0,2 GB en el repositorio y puede desplegarse sobre el modelo base en GPUs de consumo. La licencia Apache-2.0, heredada del modelo base, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (r=32, alpha=64) sobre openbmb/MiniCPM5-2B |
| Parametros totales | 2B (modelo base); el adaptador LoRA se publica como pesos PEFT separados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor recomienda permitir mas de 3.072 tokens generados por escena) |
| Tipos de cuantizacion | no disponible (repositorio con safetensors; no se publican versiones GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 32 y alpha 64 entrenado sobre MiniCPM5-2B, un transformer decoder-only de 2B parametros. El adaptador se distribuye en formato PEFT y requiere cargar primero el modelo base. El prompt del sistema con el que se evaluo incluye la indicacion "Thinking effort: high" y pide un unico script Python autocontenido con `bpy`, materiales, luces y camara.

El proceso de entrenamiento parte de un experimento de mejora recursiva: el modelo genera, verificadores deterministas comprueban la salida, las trazas verificadas se incorporan al conjunto de datos y una suite fijada de evaluacion controla cada promocion. El autor reconoce que las rondas puras de auto-mejora fueron lentas y poco eficaces para esta tarea, por lo que la linea Blender es realmente SFT sobre datos verificados en Blender real: 800 ejemplos para v4, 1.400 para v5 (atacando los tipos de fallo de v4) y 1.608 para Lithium (atacando color y densidad de escena). Cada script de entrenamiento se ejecuto en Blender antes de admitirse en el dataset.

## Capacidades

- Generacion de codigo Python para la API `bpy` de Blender: crea mallas, materiales, iluminacion y camara en un unico script autocontenido.
- Generacion de texto conversacional y codigo en general, heredadas del modelo base MiniCPM5-2B.
- Composicion de escenas con densidad variable: en la evaluacion del autor se observaron escenas de entre 7 y 55 objetos de malla y entre 6 y 17 colores de material distintos.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito con etiquetas think; el prompt de sistema usa la cadena "Thinking effort: high".
- Capacidades multilingues: no disponibles (no se declaran idiomas en la model card ni en los metadatos).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido de escenas 3D en Blender: el usuario describe una escena (por ejemplo, una cabana nevada o un oasis desierto) y obtiene un script `bpy` ejecutable que genera geometria, materiales y camara sin escribir codigo a mano. El modelo fue entrenado exactamente para esta tarea con datos verificados en Blender 4.0.2.
- Generacion de fondos y escenarios low-poly para pipelines de videojuegos o animacion indie: las escenas de 7 a 55 objetos y hasta 17 materiales del benchmark son adecuadas como base bloqueada que luego se refina manualmente.
- Educacion y formacion en scripting de Blender: el script generado sirve como ejemplo didactico de uso combinado de `bpy.ops`, `bpy.data.meshes` y `bpy.data.materials`, con la ventaja de que el modelo produce codigo autocontenido y facil de leer.
- Automatizacion de variaciones de escena: al tratarse de un modelo de 2B parametros, se pueden generar decenas de variantes de una misma escena (cambios de iluminacion, paleta de colores o disposicion) en lotes sobre una sola GPU de consumo y filtrar las que pasen la ejecucion en Blender.
- Creacion de datasets sinteticos de codigo `bpy`: los scripts generados que se ejecutan correctamente pueden servir como datos de entrenamiento adicionales para otros adaptadores, replicando el ciclo de verificacion determinista descrito por el autor.
- Integracion en asistentes de Blender como add-ons o chats locales: el modelo puede empaquetarse junto con el modelo base en un flujo local (por ejemplo, llama.cpp o vLLM) para sugerir scripts dentro de la propia aplicacion, siempre con ejecucion supervisada en un archivo nuevo.
- Generacion de escenas de referencia para pruebas de renderizado y benchmarking de motores graficos: al fijar objetos, camara y luces en el script, la salida es reproducible y sirve como escena de prueba estandarizada.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 12 prompts de escena ejecutados en Blender 4.0.2 real. Una escena cuenta como ejecutable solo si el script termina sin errores, crea al menos 5 objetos de malla y define una camara; la comprobacion de color exige ademas al menos 5 colores de material distintos en la escena ejecutada.

| Checkpoint | Ejecuta | Ejecuta + color |
|---|---|---|
| Blender-v3 | 0/12 | 0/12 |
| v4 (SFT ronda 1) | 7/12 | no disponible |
| v5 (SFT ronda 2) | 8/12 | 6/12 |
| Lithium (v6, SFT ronda 3) | 7/12 | 7/12 |

Escenas funcionales de Lithium con su numero de mallas y colores: cabana (19, 13), faro (7, 6), cohete (14, 7), oasis desierto (29, 13), casa encantada (18, 10), cafeteria (55, 17) y taller de robots (23, 12). Fallos: castillo y volcan alucinaron una llamada `bpy.ops.mesh.cube_add` inexistente, la ciudad produjo un error de sintaxis, el jardin japones fallo con un error de tipos antes de fijar la camara y el tema navideno supero el limite de generacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 2B parametros; en fp16 se situa en torno a 4-5 GB de VRAM (estimacion orientativa), y en cuantizacion de 4 bits (si se convierte a GGUF, no publicada) alrededor de 1,5-2 GB. El adaptador LoRA anade una fraccion minima.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16, como RTX 3060 Ti, RTX 4060 Ti o superiores; A100 y H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con 8 GB o mas en fp16, y en GPUs de 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA PEFT; Hugging Face Transformers con `peft`; llama.cpp u Ollama solo si se fusiona el adaptador con el modelo base y se convierte a GGUF (proceso no documentado por el autor).
- Latencia y throughput: no disponibles. Como referencia cualitativa, el autor senala que cada escena requiere entre 1.200 y 3.000 tokens generados y que un limite de 3.072 tokens trunco la escena mas larga, por lo que conviene configurar un limite de generacion superior en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RecursiveCPM-Lithium | 2B + LoRA r=32 | no disponible | 7/12 escenas ejecutables y coloreadas en benchmark propio | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| RecursiveCPM-v5 (mismo autor) | 2B + LoRA | no disponible | 8/12 ejecutables, 6/12 con color | Apache-2.0 | Hugging Face |
| MiniCPM5-2B (modelo base) | 2B | no disponible | no disponible para generacion de `bpy` especifica | Apache-2.0 | Hugging Face |
| RecursiveCPM-alpha (predecesor) | 2B + LoRA | no disponible | no disponible (linea anterior a la serie Blender) | Apache-2.0 | Hugging Face |

No se dispone de datos publicados de otros modelos comparables especializados en generacion de scripts de Blender con verificacion real en el motor.

## Limitaciones y advertencias

- Tamano de 2B parametros: las escenas resultantes son low-poly, dispersas y de aspecto "encantador", no activos de calidad de produccion; en ocasiones los objetos quedan pequenos en el encuadre.
- Alucinacion de API: siguen apareciendo llamadas `bpy` inexistentes, en especial con prompts de tipo castillo (por ejemplo, `bpy.ops.mesh.cube_add`). Es imprescindible ejecutar el script en un archivo nuevo de Blender antes de usarlo.
- Errores de sintaxis y de tipos detectados en el propio benchmark (ciudad y jardin japones), lo que indica que la tasa de fallo real ronda 5 de cada 12 escenas en el conjunto de evaluacion del autor.
- Longitud de generacion: las escenas largas pueden superar el limite de tokens; con 3.072 tokens el autor trunco la escena navidena. Hay que dar margen de generacion.
- Idiomas: no se declaran idiomas soportados; el entrenamiento y los prompts de referencia estan en ingles, por lo que el comportamiento en castellano no esta verificado.
- Contexto maximo: no documentado.
- Licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base MiniCPM5-2B, cuyas condiciones deben respetarse igualmente (misma licencia Apache-2.0 segun la model card).
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes) y actualizacion el mismo dia de creacion: no hay evidencia externa de robustez fuera del benchmark del autor.
- La model card no documenta restricciones de uso adicionales ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cwaude/RecursiveCPM-Lithium
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Predecesor RecursiveCPM-alpha: https://huggingface.co/Cwaude/RecursiveCPM-alpha
- Ejemplos renderizados citados en la model card (rutas relativas al repositorio): `examples/cabin.png`, `examples/oasis.png`, `examples/haunted.png`, `examples/coffee-shop.png`, `examples/contact-sheet.png`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
