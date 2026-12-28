# muni501/qwen4-blender-craft-r1-baked

## Resumen

`muni501/qwen4-blender-craft-r1-baked` es un ajuste fino (LoRA fusionado en BF16) de Qwen/Qwen4-35B-A3B orientado a la automatizacion de Blender mediante el protocolo MCP (Model Context Protocol). Ante una peticion de escena en ingles o ruso, el modelo responde con una unica llamada a la herramienta `execute_blender_code` cuyo argumento es un script de Python autocontenido para Blender 5.3, sin texto adicional ni activos externos.

El modelo parte de la arquitectura MoE de Qwen4-35B-A3B (35B parametros totales, ~3B activos, 40 capas y 1.048.576 tokens de contexto nativo) y anade 10,9 millones de parametros entrenables mediante una LoRA de rango 16 aplicada sobre las proyecciones de atencion lineal y completa. El conjunto de datos de SFT combina 528 ejemplos de Blender-MCP con 120 ejemplos sintetizados de reglas de creacion procedural (PBR procedural, iluminacion de estudio con Cycles AgX, vidrio, fluidos, rigging, macros y reglas de seguridad de la API de Blender 5.x).

Es relevante porque cubre un nicho poco habitual: la generacion de codigo Python para modelado procedural 3D en un formato estrictamente estructurado (una sola tool call, script completo, sin dependencias externas), con soporte bilingue en ingles y ruso. Conviene senalar que el propio autor declara que se trata de una ejecucion corta de validacion del pipeline (16 pasos de optimizacion), por lo que se debe evaluar con cautela antes de llevarlo a produccion. El repositorio publica los pesos completos fusionados (113,7 GB) y existe un release alternativo solo con el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (`qwen4_exp` / `qwen4_moe_text`): 40 capas (30 de atencion lineal + 10 de atencion completa), 256 expertos (8 activos por token), hidden 2048, experto compartido 512, capa MTP |
| Parametros totales | 35B declarados por el autor / 56.823.261.843 segun metadatos del Hub |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | 1.048.576 tokens (nativo, sin YaRN) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos BF16 sin cuantizar) |
| Idiomas soportados | Ingles y ruso en los datos de entrenamiento; el modelo base es multilingue |
| Licencia | Apache 2.0 para los pesos base y la fusion; MIT para el ajuste LoRA, la receta de fusion y los ejemplos SFT de blender-craft |
| Formato de pesos | Safetensors BF16 (33 shards, 105,87 GiB, 1.466 tensores) + `tokenizer-compat/` |

Otros datos tecnicos del ajuste: LoRA con PEFT 0.20.0, `r=16`, `lora_alpha=32`, `lora_dropout=0.0`, `bias=none`; modulos objetivo `self_attn.{q_proj,v_proj,o_proj}` y `linear_attn.{in_proj_qkv,out_proj}` en todas las capas del modelo de lenguaje; vocabulario de 248.320 tokens; modalidades de entrada texto (el config base incluye torre de vision) y salida texto.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion hibrida: 30 capas usan atencion lineal y 10 usan atencion completa, distribuidas a lo largo de 40 capas totales. Cada capa MoE dispone de 256 expertos con 8 activos por token, dimension oculta de 2048 y un experto compartido de 512 dimensiones, ademas de una capa de prediccion multipaso (MTP). Los pesos base son BF16 y proceden de la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8` de Qwen/Qwen4-35B-A3B.

El ajuste se realizo mediante SFT con objetivo de entropia cruzada sobre los tokens de la llamada a herramienta `execute_blender_code` del asistente, enmascarando los tokens del prompt. Se uso AdamW con tasa de aprendizaje 5e-5 con decaimiento coseno hasta 9e-6, betas (0.9, 0.95), weight decay 0.01, batch de 8, semilla 274 y precision BF16 con gradient checkpointing. En total se registraron 1.606.444 tokens, de los cuales 1.245.102 fueron tokens supervisados, con longitud maxima de 7.999. El entrenamiento se ejecuto en una NVIDIA DGX Spark GB10 con 128 GB de memoria unificada y un bucle de entrenamiento PEFT propio sobre transformers 5.27.1. Los datos se dividen en 371 prompts en ingles y 277 en ruso, repartidos en 73 familias de tareas (648 filas: 584 de entrenamiento y 64 de validacion, con un tope de longitud de 8.000 tokens que dejo 550 filas de entrenamiento usadas durante 2 epocas, es decir, 1.100 secuencias). De ellas, 528 filas son ejemplos de Blender-MCP y 120 son filas sintetizadas a partir de `blender-craft/SKILL.md` usando DeepSeek-V4.1-Flash-1214 y hy4.1-flash, con validacion de sintaxis mediante `ast.parse` y cribado de llamadas prohibidas.

La fusion del adaptador se hizo a nivel de tensor con la operacion `W + (alpha/r)·B·A`, calculada en float32 y convertida de vuelta a BF16, shard a shard sobre los 33 fragmentos del modelo base. El entrenamiento consistio en 16 pasos de optimizacion, lo que el autor describe explicitamente como una ejecucion corta de validacion del pipeline.

## Capacidades

- Generacion de codigo Python para Blender 5.3 en modo background, con scripts completos y autocontenidos.
- Llamada a herramientas (tool calling) en formato MCP: exactamente una llamada a `execute_blender_code` por turno, sin prose.
- Creacion procedural de escenas: sombreado PBR procedural, iluminacion de estudio con Cycles AgX, materiales de vidrio, fluidos, rigging y tomas macro.
- Cumplimiento de reglas de seguridad de la API de Blender 5.x derivadas de `blender-craft/SKILL.md`.
- Capacidad multilingue en ingles y ruso para las peticiones de escena.
- Razonamiento de multiples pasos implicito dentro del script generado (construccion de geometria, materiales, luces y camara en una sola pieza de codigo).
- Sin capacidad de vision declarada para este ajuste (el config base incluye torre de vision, pero las modalidades activas son texto a texto).
- No se documentan modos especiales de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Generacion de escenas de producto para catalogos: el modelo recibe una descripcion de la pieza, los materiales y la iluminacion, y devuelve un script que construye la escena completa con PBR procedural y luces de estudio, listo para renderizar en lote por linea de comandos.
- Automatizacion de render por lotes en pipelines de CI: cada solicitud produce una llamada a herramienta parseable y un script deterministico, lo que permite integrar Blender en un pipeline de construccion y generar miniaturas o vistas consistentes sin intervencion manual.
- Prototipado rapido de activos 3D en estudio: un artista describe una maceta, un mueble o un objeto de vidrio y obtiene en un paso un generador procedural parametrizable que puede ajustar despues a mano.
- Generacion de escenas para simulacion y entrenamiento sintetico: resultados de iluminacion y materiales repetibles con Cycles AgX facilitan la produccion de datasets de imagenes anotadas para vision por computador.
- Asistencia a usuarios noveles de Blender en ruso o ingles: el modelo traduce una peticion en lenguaje natural a un script funcional, evitando la curva de aprendizaje de la API Python y de la creacion procedural de materiales.
- Banca de pruebas para agentes MCP: al responder siempre con una unica llamada a herramienta y un schema fijo, sirve como referencia para validar orquestadores de agentes que gestionan tool calling y errores de ejecucion.
- Generacion de escenarios para visualizacion arquitectonica o de interiorismo: la combinacion de rigging, fluidos y camaras macro permite pedir variantes de una escena base sin rehacer el codigo desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 110-120 GB, coherente con un repositorio de 113,7 GB y un checkpoint de 105,87 GiB repartido en 33 shards.
- GPU recomendadas en BF16: multiples aceleradores o un nodo con memoria unificada; el entrenamiento se ejecuto en una NVIDIA DGX Spark GB10 con 128 GB de memoria unificada.
- Inferencia en GPU de consumo: no es viable en BF16; con cuantizacion a 4 bits el peso rondaria los 18-20 GB, pero el repositorio no publica versiones cuantizadas y el dato de cuantizacion no esta disponible.
- Opciones de despliegue: transformers (biblioteca declarada) y endpoints compatibles segun los tags del Hub; vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muni501/qwen4-blender-craft-r1-baked | 35B totales / ~3B activos | 1.048.576 | SFT Blender MCP + reglas procedurales | Apache 2.0 (base y fusion) / MIT (LoRA y SFT) | Hugging Face, pesos BF16 |
| Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA | Base 35B / ~3B activos | 1.048.576 | LoRA de Blender MCP sin reglas de craft | No disponible en la informacion | Hugging Face, adaptador |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | 1.048.576 | Modelo base generalista | Apache 2.0 | Hugging Face |

Frente al modelo base, el ajuste anade la especializacion en Blender MCP y las reglas de craft, a costa de un comportamiento mas rigido (una unica tool call, sin prose). Frente al adaptador de Asilarkness, este release incorpora las 120 filas de reglas procedurales y publica los pesos ya fusionados, lo que simplifica el despliegue.

## Limitaciones y advertencias

- Ejecucion de validacion corta: el autor indica que son 16 pasos de optimizacion, por lo que la calidad y la generalizacion no estan garantizadas.
- Solo ingles y ruso en los datos de entrenamiento; en otros idiomas el comportamiento no esta verificado.
- Riesgo de alucinacion de API: el modelo puede emitir llamadas a funciones de Blender inexistentes o incompatibles con versiones distintas de Blender 5.3; conviene ejecutar el script en un entorno aislado.
- Restriccion de formato: el objetivo de entrenamiento fuerza una unica llamada a `execute_blender_code` sin explicaciones, lo que limita su uso como asistente conversacional.
- Tamano del repositorio (113,7 GB) y ausencia de cuantizaciones publicadas dificultan el despliegue en hardware de consumo.
- Licencias mixtas: los pesos base y la fusion son Apache 2.0, pero el LoRA, la receta de fusion y los ejemplos SFT son MIT, y las habilidades de `3d-craft-skills` tambien son MIT con atribucion a giBiLatoR; revise la atribucion antes de redistribuir.
- Exclusion de activos externos: las peticiones que dependan de texturas, HDRIs o modelos externos no estan cubiertas por el entrenamiento.
- Sesgos e inexactitudes derivados del conjunto de datos sintetizado con modelos externos (DeepSeek-V4.1-Flash-1214 y hy4.1-flash) no han sido auditados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/muni501/qwen4-blender-craft-r1-baked
- Adaptador LoRA: https://huggingface.co/muni501/qwen4-blender-craft-r1-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de Blender MCP LoRA: https://huggingface.co/Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/Asilarkness/blender-agent-sft
- Habilidades 3D craft: https://github.com/giBiLatoR/3d-craft-skills
- Implementacion Blender MCP: https://github.com/ahujasid/blender-mcp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
