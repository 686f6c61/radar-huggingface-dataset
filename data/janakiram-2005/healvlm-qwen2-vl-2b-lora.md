# Janakiram-2005/healvlm-qwen2-vl-2b-lora

## Resumen

HealVLM es un conjunto de adaptadores LoRA (QLoRA) publicados por Janakiram-2005 sobre el modelo base Qwen2-VL-2B-Instruct, un modelo de vision-lenguaje de 2.000 millones de parametros. Los adaptadores estan disenados especificamente para tareas de agente GUI (computer-use): interpretar capturas de pantalla, predecir acciones sobre elementos de interfaz y, de forma destacada, detectar estados de fallo en la interaccion. Forman parte del trabajo "HealVLM: A Multi-Tier Benchmark, Failure-Recovery Corpus, and QLoRA Student Distillation Study for GUI Agents".

El repositorio incluye tres brazos de adaptadores entrenados con distintas combinaciones de datos PASS/FAIL: uno solo con frames verificados como correctos, otro con frames correctos mas fallos sin fase de recuperacion, y un tercero con una ronda de recuperacion (heal) que el autor presenta como ablacion negativa. Cada adaptador pesa 73,9 MB y se entreno con rango r=16, alpha=32, sobre 7 proyecciones y cuantizacion 4-bit NF4.

La relevancia del proyecto reside en su enfoque en la deteccion de fallos en agentes GUI, un aspecto poco cubierto en adaptadores publicos de este tamano. El adaptador `pass_plus_fail_no_heal_adapter` reporta una tasa de deteccion de fallos del 82,86% en el conjunto TestFAIL (N=35) y un Hit@35 del 48,34%, que el autor compara estadisticamente con Gemini 2.5 Pro y UI-TARS-7B-SFT. El modelo es de licencia Apache 2.0 y esta pensado como estudiante destilado de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer vision-lenguaje Qwen2-VL-2B-Instruct |
| Parametros totales | 2B (modelo base); adaptadores LoRA de 73,9 MB por brazo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2-VL-2B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); inferencia segun modelo base (bfloat16 recomendado en el ejemplo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Rango LoRA | r=16, alpha=32, 7 proyecciones |
| Modelo base | Qwen/Qwen2-VL-2B-Instruct |
| Dataset de entrenamiento | Janakiram-2005/healvlm-dual-corpus-v4 |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA aplicado sobre Qwen2-VL-2B-Instruct, un transformer multimodal que procesa imagenes y texto para generar respuestas (pipeline image-text-to-text). El entrenamiento se realizo con QLoRA en 4-bit NF4, con rango r=16, alpha=32 y adaptadores insertados en 7 proyecciones del modelo base. Se publican tres brazos diferenciados por la composicion del corpus: `pass_only_adapter` (1.093 frames PASS verificados), `pass_plus_fail_no_heal_adapter` (1.093 PASS + 242 FAIL con heal=0) y `pass_plus_fail_adapter` (1.093 PASS + 242 FAIL + 1 ronda de heal).

El corpus proviene del dataset dual PASS/FAIL `healvlm-dual-corpus-v4`. El tercer brazo se describe como ablacion negativa: el autor reporta colapso de plantilla tras la fase de recuperacion (val_loss=0.7093) y una caida acusada del rendimiento (verb accuracy 62,25%, Hit@35 20,53%). No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. El procesador se configura con `min_pixels=256*28*28` y `max_pixels=560*28*28`.

## Capacidades

- Interpretacion de capturas de pantalla (image-text-to-text) para tareas de agente GUI.
- Prediccion de acciones sobre elementos de interfaz (verb accuracy medida sobre N=151).
- Grounding espacial de elementos mediante IoU (Mean IoU reportado entre 0,1365 y 0,2413 segun brazo).
- Deteccion de estados de fallo en la ejecucion del agente (TestFAIL detection hasta 82,86% en el brazo sin heal).
- Razonamiento de multiples pasos en bucle cerrado (closed-loop): el brazo `pass_only` reporta 30,0% (3/10) en Tier 3.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Monitorizacion de agentes GUI en produccion: el adaptador `pass_plus_fail_no_heal_adapter` puede clasificar si una accion ejecutada por un agente de computer-use ha fallado, con una tasa de deteccion reportada del 82,86% sobre TestFAIL, lo que permite disparar mecanismos de reintento o escalado.
- Grounding de elementos en interfaces: dado un objetivo en lenguaje natural y una captura de pantalla, el modelo localiza el elemento objetivo (Mean IoU hasta 0,2994 en el brazo sin heal), util para pipelines de automatizacion de pruebas de UI.
- Automatizacion de tests de regresion de interfaz: integrado en pipelines de CI, el adaptador puede verificar si la accion esperada sobre un formulario o boton se ejecuta correctamente y detectar regresiones visuales o de flujo.
- Asistente de accesibilidad: interpretar la pantalla y sugerir la siguiente accion al usuario en aplicaciones de escritorio, aprovechando la capacidad image-text-to-text del modelo base.
- Destilacion de bajo coste como estudiante de modelos mayores: el proyecto se plantea como QLoRA student distillation; el adaptador de 73,9 MB puede servir como sustituto ligero de modelos GUI de mayor tamano en entornos con recursos limitados.
- Investigacion en recuperacion de fallos: el corpus dual PASS/FAIL y los tres brazos permiten estudiar el efecto de incluir ejemplos de fallo y de recuperacion en el entrenamiento de agentes GUI, incluida la ablacion negativa documentada.
- Evaluacion comparativa de agentes: el conjunto de metricas (verb accuracy, Hit@35, Hit@50, Mean IoU, TestFAIL detection) permite comparar de forma estandarizada adaptadores GUI de distinto tamano.

## Benchmarks y rendimiento

Resultados reportados en la model card (N=151 para verb accuracy; TestFAIL N=35; Mean IoU sobre gt4=103 / validos):

| Brazo | Verb Acc (N=151) | Hit@35 (IC 95%) | Hit@50 | Mean IoU (gt4=103 / validos) | TestFAIL Det. (N=35) |
|---|---|---|---|---|---|
| `pass_only_adapter` | 85,43% | 48,34% [40,5; 56,3] | 52,98% | 0,2036 / 0,2255 | 0,00% |
| `pass_plus_fail_no_heal_adapter` | 78,15% | 48,34% [40,5; 56,3] | 51,66% | 0,2413 / 0,2994 | 82,86% (29/35) |
| `pass_plus_fail_adapter` | 62,25% | 20,53% [14,9; 27,7] | 27,15% | 0,1365 / 0,1528 | 0,00% |

Comparaciones citadas por el autor: paridad estadistica en Hit@35 frente a Gemini 2.5 Pro (50,33%, p=0,830) y +25,16 pp frente a UI-TARS-7B-SFT (p=1,48e-5) para el brazo `pass_plus_fail_no_heal_adapter`. El brazo `pass_only` alcanza 30,0% (3/10) en Tier 3 closed-loop. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2-VL-2B-Instruct en bfloat16 requiere aproximadamente 4-5 GB; en cuantizacion 4-bit puede situarse en torno a 1,5-2,5 GB. Los adaptadores LoRA anaden solo 73,9 MB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en bfloat16; A100, H100 o L40S para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en 4-bit puede caber en GPUs de 6-8 GB.
- Opciones de despliegue: transformers + peft (ejemplo oficial), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp (si se convierte el modelo base a GGUF; los adaptadores LoRA requieren fusion o soporte especifico).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HealVLM (este) | 2B (base) + LoRA | no disponible | Agente GUI + deteccion de fallos | Apache 2.0 | Hugging Face (adaptadores) |
| Qwen2-VL-2B-Instruct | 2B | no disponible en esta ficha | VLM generalista | Apache 2.0 | Hugging Face |
| UI-TARS-7B-SFT | 7B | no disponible en esta ficha | Agente GUI | no disponible en esta ficha | Referenciado en la model card |
| Gemini 2.5 Pro | no disponible | no disponible | VLM propietario | Propietaria | API |

La comparacion con UI-TARS-7B-SFT y Gemini 2.5 Pro se limita a la metrica Hit@35 citada por el autor; no se dispone de una comparativa completa de parametros, contexto y rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El brazo `pass_plus_fail_adapter` presenta colapso de plantilla tras la fase de recuperacion (val_loss=0,7093) y un rendimiento muy inferior; no debe usarse en produccion.
- El brazo `pass_only_adapter` no detecta fallos (TestFAIL detection 0,00%), por lo que no sirve para monitorizacion de errores.
- Los tamanos de evaluacion son reducidos: N=151 para verb accuracy y N=35 para TestFAIL, lo que limita la robustez estadistica de las conclusiones.
- El modelo es un adaptador LoRA: requiere cargar el modelo base Qwen2-VL-2B-Instruct, con las limitaciones y sesgos de este.
- No se documentan sesgos conocidos, cobertura idiomatica ni comportamiento fuera del dominio de interfaces GUI.
- Riesgo de alucinacion inherente a los modelos vision-lenguaje, especialmente en pantallas no vistas durante el entrenamiento.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del dataset utilizado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Janakiram-2005/healvlm-qwen2-vl-2b-lora
- Dataset dual PASS/FAIL: https://huggingface.co/datasets/Janakiram-2005/healvlm-dual-corpus-v4
- Repositorio de codigo y paper: https://github.com/Janakiram-2005/vlm-testing
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
