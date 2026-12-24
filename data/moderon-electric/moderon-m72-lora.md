# MODERON-ELECTRIC/moderon-m72-lora

## Resumen

moderon-m72-lora es un adaptador LoRA/QLoRA sobre la base Qwen/Qwen2.5-7B-Instruct, desarrollado por MODERON-ELECTRIC para asistir en la programacion de controladores MODERON M72 mediante el lenguaje EEPL dentro del entorno MODERON LOGIC y Visual Studio Code. El adaptador se ha entrenado sobre el dataset MODERON-ELECTRIC/moderon-eepl-sft, compuesto por 132 pares de instruccion y respuesta centrados en EEPL, Modbus y la gama de producto MODERON.

El modelo resuelve un nicho concreto: la generacion asistida de codigo y respuestas tecnicas en un lenguaje propietario de automatizacion industrial, con instrucciones y documentacion en ruso. Al estar construido como adaptador PEFT sobre un modelo denso de 7.000 millones de parametros, permite un despliegue ligero y un ajuste rapido frente a un reentrenamiento completo.

Su relevancia actual es limitada pero clara para el ecosistema industrial: demuestra un flujo reproducible de instruction tuning (LoRA r=16, alpha=32, QLoRA en 4 bits con TRL SFTTrainer) publicado junto al dataset y las recetas de entrenamiento. No obstante, el propio autor advierte de que el repositorio es un contenedor preparado para recibir los pesos tras el entrenamiento, por lo que la disponibilidad efectiva de los pesos debe verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | ruso (ru) declarado |
| Licencia | Apache-2.0 (heredada del modelo base); datos bajo CC BY 4.0 |
| Formato de pesos | adaptador PEFT/LoRA (safetensors, segun el formato estandar de PeftModel); pesos no publicados segun la model card |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.000 millones de parametros. El ajuste se realiza mediante LoRA con rango r=16 y alpha=32 en configuracion QLoRA 4-bit, usando SFTTrainer de TRL sobre el dataset MODERON-ELECTRIC/moderon-eepl-sft, que contiene 132 pares de instruccion-respuesta dedicados al lenguaje EEPL, controladores M72, comunicacion Modbus y productos MODERON.

La receta de entrenamiento es reproducible: el autor publica finetune_recipe.py para ejecutar el ajuste y publish_weights.py para subir los pesos, y recomienda opcionalmente fusionar el adaptador con merge_and_unload. El uso previsto incluye un system prompt propio y un componente RAG alojados en el espacio MODERON-ELECTRIC/MODERON. No se documentan detalles sobre composicion del dataset, proceso de anotacion ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ruso sobre automatizacion industrial.
- Generacion y correccion de codigo en EEPL para controladores MODERON M72.
- Respuestas sobre comunicacion Modbus y configuracion de entornos MODERON LOGIC / VS Code.
- Instrucciones sobre productos de la gama MODERON.
- Soporte de plantillas de chat heredadas de Qwen2.5-7B-Instruct (apply_chat_template).
- Capacidades generales de razonamiento y codigo heredadas del modelo base (no verificadas especificamente en el adaptador).
- Tool calling / function calling: no disponible en esta ficha; depende del modelo base y no esta documentado para el adaptador.
- Capacidades de agente multi-paso: no documentadas para el adaptador.

## Casos de uso

- Asistencia a tecnicos de automatizacion: el adaptador responde en ruso a preguntas sobre configuracion de salidas analogicas, entradas y parametros de controladores M72, usando el system prompt y el componente RAG de MODERON-ELECTRIC/MODERON.
- Autocompletado y generacion de codigo EEPL en MODERON LOGIC: el modelo puede proponer bloques de codigo EEPL en el editor o en VS Code a partir de una descripcion funcional en lenguaje natural.
- Documentacion tecnica y manuales: generacion de explicaciones sobre configuracion de Modbus y de dispositivos MODERON, con la terminologia propia del fabricante.
- Soporte interno de posventa: respuestas iniciales a consultas tecnicas en ruso antes de escalar a un ingeniero, con contexto acotado al catalogo MODERON.
- Generacion de ejemplos de formacion: produccion de ejercicios y explicaciones EEPL para formacion de personal en plantas industriales.
- Base para ajuste adicional: el flujo LoRA/QLoRA documentado (finetune_recipe.py, publish_weights.py) permite replicar el adaptador sobre datasets propios de automatizacion con un coste de computo reducido.
- Evaluacion de instruction tuning en nicho: caso de estudio para comparar el efecto de 132 pares de datos especializados sobre Qwen2.5-7B-Instruct en tareas tecnicas en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo base Qwen2.5-7B-Instruct en BF16: aproximadamente 14-16 GB de VRAM para pesos, mas memoria para KV cache.
- En cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4_K_M): aproximadamente 4-6 GB de VRAM, lo que permite ejecucion en GPU de consumo como RTX 3070/4070/4090; esta estimacion corresponde al modelo base, ya que la model card no publica cifras del adaptador.
- GPU recomendadas: A100, H100 o L40S para produccion con multiples peticiones concurrentes; RTX 4090 para desarrollo y prototipado local.
- Despliegue: compatible con argparse Llama con PeftModel y con merge_and_unload para exportar a formatos GGUF y servir en llama.cpp u Ollama; vLLM y TGI no estan documentados para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moderon-m72-lora | Base 7B + LoRA | No disponible en la model card | EEPL / Modbus / MODERON, ruso | Apache-2.0 | Adaptador; pesos pendientes segun la model card |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en la model card | Generación general, multilingüe | Apache-2.0 | Publicado en Hugging Face |
| Adaptadores LoRA industriales publicos | No disponible | No disponible | Variable segun fabricante | Variable | No disponible |

La comparativa con alternativas especializadas en lenguajes propietarios de automatizacion industrial no esta disponible en la informacion consultada.

## Limitaciones y advertencias

- La model card indica que el repositorio es un contenedor preparado para recibir los pesos tras el entrenamiento; no hay confirmacion de que los pesos del adaptador esten subidos, por lo que el despliegue puede fallar si no se ejecuta previamente la receta.
- Dataset de entrenamiento muy pequeno (132 pares), lo que aumenta el riesgo de sobreajuste y de respuestas incompletas fuera del dominio EEPL.
- El modelo esta orientado al idioma ruso; no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos: no se ha documentado ningun analisis de sesgos; la herencia del modelo base implica sesgos propios de Qwen2.5-7B-Instruct.
- Riesgo de alucinacion en codigo EEPL, direcciones Modbus o parametros tecnicos no documentados; se recomienda el componente RAG y validacion humana en produccion.
- Restricciones de licencia: el adaptador hereda Apache-2.0 y los datos son CC BY 4.0, que exige atribucion a MODERON (https://moderon-electric.ru/).
- No se documentan capacidades de tool calling, agentes ni cuantizaciones de inferencia para el adaptador.
- Para el uso comercial en produccion, conviene fusionar el adaptador y aplicar pruebas de regresion antes del despliegue.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/MODERON-ELECTRIC/moderon-m72-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/MODERON-ELECTRIC/moderon-eepl-sft
- Espacio y sistema de prompts/RAG del autor: https://huggingface.co/MODERON-ELECTRIC/MODERON
- Sitio del fabricante: https://moderon-electric.ru/
- Paper: no disponible
- Demo: no disponible
