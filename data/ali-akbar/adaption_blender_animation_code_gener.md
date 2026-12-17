# Ali-Akbar/adaption_blender_animation_code_gener

## Resumen

`adaption_blender_animation_code_gener` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-9B` para la generacion de codigo de animacion en Blender. Lo publica el usuario Ali-Akbar y ha sido entrenado mediante SFT (supervised fine-tuning) con AutoScientist, la plataforma de Adaption Labs, sobre un conjunto de datos especifico de generacion de codigo de animacion de Blender.

El adaptador no modifica la arquitectura del modelo base: se aplica como pesos LoRA sobre las proyecciones de atencion y MLP de Qwen3.5-9B. Su interes practico reside en la especializacion vertical: el autor reporta una tasa de victoria del 88 % frente al modelo base en el dominio de codigo, lo que indica una mejora medible en la generacion de scripts de animacion para Blender sin necesidad de reentrenar el modelo completo.

El repositorio ocupa 0,3 GB y contiene unicamente los pesos del adaptador en formato safetensors, con licencia "other" y sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen/Qwen3.5-9B (transformer decoder-only del modelo base) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se guarda en FP32; el modelo base admite cuantizacion segun su propia documentacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT sobre el modelo base Qwen3.5-9B usando LoRA con rango 32 y alpha 64, dropout 0, sobre los modulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento se ejecuta en precision mixta BF16, manteniendo los pesos entrenables como master weights en FP32, y el adaptador se guarda directamente desde esos master weights en FP32 sin cuantizacion.

Los hiperparametros registrados en la configuracion de AutoScientist son: 4 epocas, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0, max grad norm 1, `train_on_inputs` desactivado y batch size "max". El conjunto de entrenamiento consta de 4.612 filas en formato chat, con una distribucion de dominio del 100 % codigo (0 % arquitectura-diseno, arte, ciencia y juegos). No se especifica el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de codigo de animacion para Blender, especialidad principal del adaptador.
- Generacion de texto general heredada del modelo base Qwen3.5-9B.
- Razonamiento y resolucion de problemas de programacion en el dominio de codigo.
- Soporte de conversaciones en formato chat (el adaptador se entreno con `data_format: chat`).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de scripts de animacion en Blender: el adaptador produce codigo Python para la API de Blender (bpy) orientado a animacion, aprovechando el ajuste fino sobre 4.612 ejemplos del dominio.
- Asistencia a artistas tecnicos: integracion en un asistente conversacional que traduce descripciones en lenguaje natural a scripts de animacion ejecutables en Blender.
- Automatizacion de tareas repetitivas de animacion: generacion de keyframes, curvas de interpolacion y configuracion de modificadores mediante codigo.
- Prototipado rapido de pipelines de animacion: el modelo puede generar esqueletos de scripts que el artista revisa y ajusta manualmente.
- Educacion y formacion: generacion de ejemplos de codigo comentado para ensenar la API de animacion de Blender.
- Integracion en herramientas de generacion asistida: el adaptador puede fusionarse con el modelo base (`merge_and_unload`) para servir como modelo unico en un pipeline de generacion de codigo especializado.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre un conjunto de test held-out en distribucion y un conjunto de test especifico de dominio. El unico resultado publicado es la tasa de victoria frente al modelo base:

| Dominio | Tasa de victoria vs. modelo base |
|---|---|
| code | 88 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; el requisito real de VRAM lo determina el modelo base Qwen3.5-9B.
- Para inferencia con el modelo base en BF16 se estima un requisito de VRAM en torno a 18-20 GB, no confirmado en la informacion disponible.
- Con cuantizacion del modelo base a 8 bits o 4 bits el requisito puede reducirse a rangos de 6-12 GB, segun la herramienta de cuantizacion empleada (no disponible en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, GPUs con 24 GB o mas (RTX 4090, A6000, A100, H100) son las candidatas habituales.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` + `peft` + `accelerate`, con fusion del adaptador mediante `merge_and_unload`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador es especifico para generacion de codigo de animacion en Blender y no se han identificado alternativas equivalentes en la informacion disponible.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en codigo de animacion para Blender; su rendimiento fuera de ese dominio no esta evaluado.
- El conjunto de entrenamiento es pequeno (4.612 filas) y de un unico dominio (100 % codigo), lo que limita la generalizacion.
- El idioma soportado es unicamente ingles segun la model card.
- La licencia es "other": no se especifican los terminos exactos de uso comercial, por lo que es necesario consultar el repositorio antes de usarlo en produccion.
- Riesgo de alucinacion en la API de Blender: el modelo puede generar llamadas a funciones o parametros inexistentes; se recomienda validar el codigo generado antes de ejecutarlo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El adaptador debe combinarse con el modelo base Qwen3.5-9B; no es un modelo autonomo.
- No hay descargas ni likes registrados, lo que sugiere que el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Ali-Akbar/adaption_blender_animation_code_gener
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaption Labs: https://adaptionlabs.ai
