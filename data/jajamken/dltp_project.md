# jajamken/DLTP_project

## Resumen

DLTP_project es un conjunto de adaptadores LoRA publicados por el usuario jajamken sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. El proyecto corresponde a un trabajo de curso (IE 643, equipo Tired Perceptron) centrado en la edicion de programas CAD en lenguaje natural: el modelo recibe una instruccion en lenguaje natural junto con un programa CadQuery y debe devolver una modificacion del mismo. Se publican dos variantes iniciales: `patch_lora`, que responde con un diff unificado que edita el programa, y `rewrite_lora`, que reescribe el programa completo como linea base.

Sobre esa base se anaden cuatro adaptadores de segunda etapa (`patch_lora_v2`, `patch_lora_v2_sft`, `patch_lora_v2_grpo` y el propio `patch_lora` original) entrenados con programas reestilizados para parecerse a los de BenchCAD, incluyendo una rama optimizada con GRPO frente a una rama de control con SFT. El interes actual reside en que documenta un pipeline completo de ajuste fino con PEFT sobre un modelo de codigo de 7B, con evaluacion cuantitativa mediante IoU normalizado de solidos CAD y una comparacion controlada entre SFT y GRPO sobre los mismos prompts.

El repositorio es de tipo adapter (0,8 GB), no contiene pesos completos del modelo base y no declara licencia ni idiomas. Es un artefacto de investigacion academica, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7B en el modelo base; los adaptadores LoRA no declaran recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (los adaptadores se cargan en bf16 segun el ejemplo; cuantizacion del base no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT); requiere el modelo base Qwen/Qwen2.5-Coder-7B-Instruct |

Detalles del entrenamiento LoRA: r=16, alpha=32, dropout 0,05, aplicado a las proyecciones q/k/v/o/gate/up/down.

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parametros orientado a codigo. Sobre el se aplican adaptadores LoRA de rango 16 y alpha 32 con dropout 0,05 en las proyecciones de atencion y MLP (q, k, v, o, gate, up, down). La etapa 1 entrena sobre 27.839 tripletas (instruccion, programa original, programa editado) durante 1 epoca, con learning rate 2e-4, scheduler coseno, 3% de warmup, batch efectivo 32, precision bf16 y calculo de perdida unicamente sobre la respuesta. La variante `patch_lora` produce un diff unificado; `rewrite_lora` produce el programa completo como linea base.

La etapa 2 parte de `patch_lora` y reentrena sobre programas reestilizados al formato de BenchCAD (valores dentro de las llamadas, nombres de parametros solo en una cabecera de comentario y `show_object(result)` al final). `patch_lora_v2` hace SFT sobre 2.871 programas durante 2 epocas; `patch_lora_v2_sft` hace SFT sobre 1.503 prompts durante 2 epocas; `patch_lora_v2_grpo` aplica GRPO sobre esos mismos 1.503 prompts durante 2 epocas (188 pasos de 16 prompts con 8 respuestas muestreadas, lr 2e-5 constante, sin KL). La recompensa combina 0,5 x IoU normalizado del solido editado respecto al objetivo mas 0,5 si la forma es correcta. Los 1.503 prompts se seleccionan porque las 8 respuestas muestreadas de `patch_lora_v2` no obtienen todas la misma recompensa, condicion necesaria para que GRPO aporte senal.

## Capacidades

- Edicion de programas CadQuery a partir de instrucciones en lenguaje natural, devolviendo un diff unificado (`patch_lora` y variantes) o el programa completo (`rewrite_lora`).
- Generacion y comprension de codigo Python en el dominio de modelado CAD parametrico.
- Razonamiento de multiples pasos implicito en la tarea de edicion: localizar la parte del programa que hay que cambiar, aplicar el cambio y mantener la coherencia sintactica del resto.
- Alineacion geometrica con el objetivo: las variantes de etapa 2 se optimizan para maximizar el IoU del solido resultante, no solo la similitud textual del codigo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles (no declaradas).
- Capacidades especiales: ninguna declarada (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Edicion asistida de modelos CAD en un editor: el adaptador `patch_lora_v2_grpo` recibe el programa CadQuery actual y una instruccion como "anade un taladro pasante de 5 mm en el centro" y devuelve un diff aplicable, lo que permite integrarlo en un flujo de revision donde el usuario acepta o rechaza el parche.
- Automatizacion de variantes de diseno: dado un programa base, generar ediciones parametrizadas (cambiar radios, alturas, numero de nervios) y validar el solido resultante con OpenCascade antes de aceptar el cambio.
- Evaluacion de metodos de ajuste fino: el par `patch_lora_v2_sft` / `patch_lora_v2_grpo` sirve como caso de estudio reproducible de SFT frente a GRPO con la misma receta de prompts, util para investigadores que comparan tecnicas de RL sobre modelos de codigo.
- Generacion de parches de codigo verificables: el formato de diff unificado facilita la aplicacion automatica y el rechazo limpio cuando el parche no aplica, lo que encaja en pipelines de CI que ejecutan tests sobre el programa editado.
- Prototipado docente: el repositorio documenta el pipeline completo (dataset de tripletas, prompts, receta LoRA, evaluador con IoU exacto) y puede reutilizarse como material de practicas en cursos de ajuste fino.
- Investigacion en recompensas geometricas: el esquema de recompensa basado en IoU normalizado y forma correcta es reutilizable para entrenar con RL otros modelos que generen geometria o codigo con salida verificable.
- Linea base para edicion de codigo estructurado: la variante `rewrite_lora` permite comparar reescritura completa frente a parcheo en tareas donde el diff reduce el coste de validacion.

## Benchmarks y rendimiento

Resultados publicados en la model card con decodificacion greedy y IoU exacto normalizado (mayor es mejor). La metrica propia es clip((IoU(editado, objetivo) - IoU(original, objetivo)) / (1 - IoU(original, objetivo)), 0, 1); un parche o programa que falla cuenta como 0.

| Adaptador | BenchCAD edit-bench (748) | T1 | T2 | T3 | T4 | T5 | Test split propio (2.800) |
|---|---|---|---|---|---|---|---|
| `patch_lora/` | 0,119 | 0,401 | 0,010 | 0,035 | 0,039 | 0,017 | 0,947 |
| `patch_lora_v2/` | 0,314 | 0,450 | 0,855 | 0,300 | 0,117 | 0,053 | 0,831 |
| `patch_lora_v2_sft/` | 0,314 | 0,414 | 0,795 | 0,378 | 0,139 | 0,043 | 0,879 |
| `patch_lora_v2_grpo/` | 0,469 | 0,742 | 0,878 | 0,513 | 0,277 | 0,080 | 0,936 |

El autor advierte que la puntuacion se obtiene con su propio evaluador, no con el harness de BenchCAD: usa IoU exacto de OpenCascade en lugar del IoU voxelizado de BenchCAD y toma como pieza el solido que el programa renderiza (el ultimo objeto pasado a `show_object`), mientras que el harness de BenchCAD exporta la variable `result`. Por tanto, estos numeros no son comparables con la tabla del paper de BenchCAD. La comparacion pareada GRPO frente a SFT sobre los mismos prompts da 172 tareas mejores y 44 peores (test de signos p = 4,5e-19).

## Requisitos de hardware

- VRAM estimada para inferencia: los adaptadores se cargan sobre Qwen2.5-Coder-7B-Instruct en bf16, lo que requiere aproximadamente 14-16 GB de VRAM para los pesos del base mas overhead de activaciones y contexto. Con cuantizacion de 4 bits del base (no documentada por el autor) se podria bajar a unos 5-6 GB, pero no se ha validado en la model card.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servir con vLLM o TGI; una RTX 4090 (24 GB) es suficiente para inferencia en bf16 de una sola instancia.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion, en GPUs de 8-12 GB, aunque sin datos publicados de calidad tras cuantizar.
- Opciones de despliegue: transformers + peft (unica ruta documentada, con `PeftModel.from_pretrained` y `subfolder`), potencialmente fusionando el adaptador con el base para servir con vLLM o TGI; llama.cpp y Ollama requeririan conversion a GGUF del modelo fusionado, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLTP_project (este) | 7B base + LoRA r=16 | no disponible | Edicion de CAD via diff o reescritura, SFT y GRPO | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens (segun su model card publica) | Modelo de codigo generalista | Apache 2.0 (segun su model card publica) | Ampliamente disponible |
| Adaptadores LoRA de codigo sobre Qwen2.5-Coder | 7B base + LoRA | depende del base | Ajuste especifico de dominio | variable | Hugging Face |

La comparativa directa con otros adaptadores de edicion CAD no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia relevante es la especializacion en el dominio CadQuery y el formato de salida en diff, a costa de perder generalidad fuera de esa tarea.

## Limitaciones y advertencias

- Artefacto de curso academico: no hay licencia declarada, lo que impide asumir permisos de uso comercial; hay que consultar la licencia del modelo base (Apache 2.0 segun su model card publica) y la del adaptador, que no consta.
- El repositorio no incluye los pesos completos: requiere descargar Qwen2.5-Coder-7B-Instruct por separado y cargar el adaptador con PEFT.
- Evaluacion con harness propio y metrica distinta a la de BenchCAD: los numeros no son comparables con la literatura publicada sobre ese benchmark.
- El rendimiento en el test split propio cae al pasar de `patch_lora` (0,947) a las variantes de etapa 2 (0,831-0,936), lo que sugiere un cierto sobreajuste al estilo de BenchCAD en detrimento de la distribucion original.
- Las tareas T2 y T5 muestran valores bajos incluso en la mejor variante (0,878 y 0,080), lo que indica que ciertos tipos de edicion siguen siendo fragiles.
- Riesgo de alucinacion en la generacion de codigo: un diff sintacticamente valido puede producir geometria incorrecta; es imprescindible validar ejecutando el programa y midiendo el solido resultante.
- Sin datos sobre sesgos, idiomas soportados ni comportamiento fuera del dominio CAD.
- Sin informacion sobre latencia, throughput ni calidad tras cuantizacion, lo que limita la planificacion de un despliegue en produccion.
- El uso de `dtype="bfloat16"` en el ejemplo de carga requiere hardware con soporte bf16; en GPUs anteriores a Ampere habria que adaptar el tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jajamken/DLTP_project
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset referenciado en la model card: https://huggingface.co/datasets/jajamken/DLTP_project
- Paper de BenchCAD: no disponible en la informacion proporcionada
- Repositorio de codigo del proyecto (prompts.py): no disponible en la informacion proporcionada
- Demo: no disponible
