# arkojit1/pi05_mjstackroy_bs128_20k_20k

## Resumen

El modelo `arkojit1/pi05_mjstackroy_bs128_20k_20k` es un ajuste fino de `lerobot/pi05_base`, la política robótica pi05 (pi-zero-point-five) desarrollada por Physical Intelligence y publicada a través de LeRobot. Se trata de un modelo de visión-lenguaje-acción (VLA) de 4.143 millones de parámetros que combina un codificador visual SigLIP, un backbone de lenguaje Gemma-2B y un experto de acción entrenado mediante flow matching. El ajuste fino se ha realizado sobre el conjunto de datos `arkojit1/mj_stack_red_on_yellow`, compuesto por 200 episodios de simulación MuJoCo con un brazo Franka Panda realizando una tarea de apilamiento.

El problema que resuelve es la generación de comandos de acción de bajo nivel para un robot manipulador a partir de observaciones visuales, estado propioceptivo e instrucciones en lenguaje natural. El modelo produce trozos (chunks) de 50 acciones a 50 Hz, es decir, 1 segundo de trayectoria por inferencia, con un esquema de acción cartesiano `[dx, dy, dz, gripper]` sin control de orientación.

Es relevante como ejemplo de ajuste fino de políticas VLA sobre hardware no convencional (AMD MI300X) y como referencia de entrenamiento con LeRobot 0.7.0, cuya representación del estado difiere de versiones anteriores. El checkpoint publicado es el paso 20.000 de 20.000, con una pérdida de evaluación de 0,0124 sobre 20 episodios retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) pi05: codificador visual SigLIP + backbone Gemma-2B + experto de accion con flow matching |
| Parametros totales | 4.143.404.816 (~4,14 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones del dataset son 4 formulaciones en ingles de "red on yellow") |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno pi05 de Physical Intelligence: un codificador de imagen SigLIP y un modelo de lenguaje Gemma-2B que permanecen congelados durante el ajuste fino, y un "experto de accion" entrenado con flow matching que genera chunks de 50 acciones. En este ajuste se activo `train_expert_only=true`, por lo que unicamente se entreno el experto de accion. El modelo consume tres imagenes (frontal, muneca y lateral) y un vector de estado de 4 dimensiones (x, y, z del efector final mas apertura de pinza), y produce acciones de 4 dimensiones en el esquema `cartesian_pos` (deltas de traslacion y comando de pinza, sin rotacion).

El entrenamiento se realizo con LeRobot 0.7.0 sobre 8 GPUs AMD MI300X (16 muestras por GPU, batch global 128), durante 20.000 pasos (29,9 epocas sobre 180 episodios de entrenamiento; 20 episodios retenidos como evaluacion). Se uso AdamW con LR pico 2,5e-5, betas (0,9, 0,95), weight decay 0,01, recorte de gradiente 1,0, schedule coseno con warmup de 666 pasos y suelo de 2,5e-6, en bf16. La normalizacion fue por cuantiles (q01-q99) para estado y accion, sin aumento de datos. La perdida de evaluacion final fue 0,0124 (objetivo de flow matching, no tasa de exito) y la de entrenamiento 0,007.

## Capacidades

- Generacion de acciones de control para un brazo Franka Panda en tarea de apilamiento (bloque rojo sobre bloque amarillo) en simulacion MuJoCo.
- Percepcion visual multi-camara: procesa tres vistas simultaneas (frontal, muneca, lateral) en el orden `observation.image.front`, `observation.image.wrist`, `observation.image.side`.
- Condicionamiento por lenguaje natural: acepta 4 formulaciones distintas de la instruccion "red on yellow".
- Generacion de chunks de accion de 50 pasos (1 segundo a 50 Hz) en esquema cartesiano de traslacion y pinza.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente mas alla de la politica reactiva.
- No soporta control de orientacion del efector final (las columnas de orientacion y deltas articulares del dataset no se usaron).
- Capacidades multilingues: no disponible; el dataset solo contiene instrucciones en ingles.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera del dominio robotico.

## Casos de uso

- Investigacion en aprendizaje por imitacion: servir como checkpoint de referencia para reproducir o comparar ajustes finos de pi05 sobre tareas de apilamiento en MuJoCo con Franka.
- Evaluacion de politicas VLA en simulacion: desplegar el modelo en el entorno MuJoCo correspondiente para medir tasas de exito de la tarea "red on yellow" y comparar con el modelo base.
- Estudio de esquemas de accion cartesianos: analizar el comportamiento de una politica que solo comanda traslacion y pinza, sin rotacion, en tareas de pick-and-place.
- Base para nuevos ajustes finos: partir de este checkpoint (o del base) para entrenar variantes sobre otros datasets de LeRobot con el mismo formato de observacion.
- Docencia y divulgacion: ejemplo didactico de pipeline completo LeRobot (dataset, entrenamiento distribuido, evaluacion por perdida de flow matching, publicacion en Hugging Face).
- Pruebas de infraestructura: validar flujos de entrenamiento e inferencia de LeRobot 0.7.0 en hardware AMD MI300X y en GPUs de consumo para inferencia.
- Integracion en simuladores de robotica: usar el modelo como controlador de alto nivel en entornos de simulacion que acepten comandos de delta cartesiano y pinza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni tasas de exito de tarea) en la informacion disponible. Los unicos numeros reportados son de la funcion de perdida del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de evaluacion (flow matching, 20 episodios retenidos) | 0,0124 |
| Perdida de entrenamiento | 0,007 |
| Pasos de entrenamiento | 20.000 (29,9 epocas) |
| Dispersión punto a punto de la perdida de evaluacion (fase final) | ~±0,0005 |

El autor advierte explicitamente que la perdida de evaluacion es un numero del objetivo de entrenamiento y no una tasa de exito de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,14 mil millones de parametros, en bf16 el modelo ocupa aproximadamente 8,3 GB de pesos, mas overhead de activaciones y las tres imagenes de entrada.
- GPU recomendadas: el entrenamiento se realizo en 8 AMD MI300X; para inferencia se puede usar cualquier GPU con suficiente memoria, si bien no se documentan requisitos minimos.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas (por ejemplo RTX 4080, RTX 4090) en bf16, aunque no esta confirmado por el autor.
- Opciones de despliegue: la via documentada es LeRobot 0.7.0 mediante `PI05Policy.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una politica robotica de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arkojit1/pi05_mjstackroy_bs128_20k_20k | 4,14 mil millones | no disponible | Apilamiento Franka en MuJoCo | no disponible | Hugging Face (29 descargas) |
| lerobot/pi05_base | no disponible en la informacion | no disponible | Politica VLA generalista | no disponible | Hugging Face (modelo base) |
| Otras politicas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Manipulacion robotica | no disponible | Hugging Face / LeRobot |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente para apilar un bloque rojo sobre uno amarillo en simulacion MuJoCo con Franka; no se espera generalizacion a otras tareas, objetos o morfologias.
- Sin control de orientacion: la politica solo comanda traslacion y pinza; no puede ejecutar tareas que requieran rotar el efector final.
- Dependencia estricta de LeRobot 0.7.0: la representacion del estado (4 dimensiones reales, sin relleno a 32) es incompatible con LeRobot 0.4.4; cargarlo con otra version puede producir resultados incorrectos.
- Orden de camaras fijo: las tres imagenes deben pasarse con las claves `observation.image.front`, `observation.image.wrist` y `observation.image.side`; alterar el orden rompe el mapeo a `base_0_rgb`, `left_wrist_0_rgb` y `right_wrist_0_rgb`.
- La perdida de evaluacion (0,0124) no es una tasa de exito; no hay evidencia publicada de rendimiento real de la tarea.
- Riesgo de alucinacion y sesgos: no evaluado por el autor; al ser una politica de accion, el fallo se manifiesta como comandos fisicamente invalidos o trayectorias erroneas.
- Licencia no declarada: no se puede confirmar el uso comercial; conviene contactar con el autor o consultar la licencia del modelo base `lerobot/pi05_base`.
- Solo instrucciones en ingles (4 formulaciones de "red on yellow"); no hay soporte multilingue verificado.
- Sin datos de cuantizacion ni de despliegue en hardware de consumo; el rendimiento en produccion no esta caracterizado.
- Entrenado en simulacion: la transferencia a un robot fisico no esta validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkojit1/pi05_mjstackroy_bs128_20k_20k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de ajuste fino: https://huggingface.co/datasets/arkojit1/mj_stack_red_on_yellow
- Documentacion de LeRobot: no disponible en la informacion proporcionada
- Paper de pi05: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
