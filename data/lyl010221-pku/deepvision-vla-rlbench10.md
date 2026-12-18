# lyl010221-pku/deepvision-vla-rlbench10

## Resumen

DeepVision-VLA es un modelo de vision-language-action (VLA) desarrollado por el grupo de investigacion de Yulin Luo (PKU) que combina un backbone Qwen3-VL-4B-Instruct con un codificador visual DINOv3 afinado y una cabeza de accion para control robotico. El modelo presentado en este repositorio es el checkpoint especifico de politiqueo descendente afinado sobre las diez tareas del simulador RLBench, con un horizonte de accion de 1 paso.

La relevancia del trabajo, titulado *Look Before Acting: Enhancing Vision Foundation Representations for Vision-Language-Action Models* (ACM MM 2026), radica en que propone mejorar las representaciones visuales de los modelos VLA mediante el uso de caracteristicas de una base visual como DINOv3 antes de predecir acciones, en lugar de depender unicamente de las representaciones del backbone multimodal. El modelo recibe una imagen RGB frontal de 224x224 y emite una accion de 7 dimensiones (delta XYZ del efector final, angulos de Euler absolutos y comando de pinza).

Este checkpoint concreto esta orientado a la evaluacion en RLBench-10 y no sustituye a un modelo de proposito general: el propio autor advierte que no debe inferirse seguridad en robots reales ni seguimiento amplio de instrucciones composicionales a partir de estas pruebas en simulador. El repositorio ocupa 11,4 GB e incluye 20 archivos de checkpoint, el tokenizador de Qwen3-VL, el codificador DINOv3 afinado, el aligner, la cabeza de accion y las estadisticas de normalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con backbone Qwen3-VL-4B-Instruct + codificador DINOv3 afinado + aligner + cabeza de accion |
| Parametros totales | no disponible (el backbone Qwen3-VL-4B-Instruct tiene 4B; el total del bundle no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-apache2-and-dinov3 (mixta: Apache 2.0 para pesos derivados de Qwen3-VL + DINOv3 License para pesos derivados de DINOv3) |
| Formato de pesos | safetensors (20 archivos bajo `checkpoint-299-39300/`, con inventario SHA256 en `H1_INVENTORY.json`) |

## Arquitectura y entrenamiento

DeepVision-VLA combina un backbone multimodal Qwen3-VL-4B-Instruct con un codificador visual DINOv3 afinado de extremo a extremo, un modulo aligner y una cabeza de accion con 7 queries de accion desacopladas. La entrada es una imagen RGB frontal de 224x224 procesada con un protocolo de crop compartido de 0,9 (procesamiento Qwen a 256x256 y DINOv3 a 512x512). La salida es una accion de 7 dimensiones: delta XYZ en marco mundo del efector final, angulos de Euler XYZ extrinsecos absolutos en radianes y comando de pinza, con normalizacion por cuantiles sin recorte. El estado del robot no se introduce en el modelo; solo se usa la posicion XYZ medida para formar el objetivo absoluto de ejecucion.

El entrenamiento parte de una inicializacion H16 de preentrenamiento encarnado (32 GPUs) y continua con 300 epocas / 39.300 actualizaciones de afinado H1 sobre RLBench (semilla 42, learning rate 2e-5, crop compartido 0,9, afinado completo de DINOv3 y 7 queries de accion desacopladas). Los componentes de la inicializacion H16 no son necesarios para la inferencia. No se incluyen imagenes de entrenamiento, estados de optimizador ni estados de reanudacion exacta en el repositorio.

## Capacidades

- Generacion de acciones roboticas de 7 dimensiones (delta XYZ, angulos de Euler, pinza) a partir de una imagen RGB frontal.
- Percepcion visual potenciada mediante caracteristicas de DINOv3 afinadas, orientada a tareas de manipulacion.
- Ejecucion de tareas especificas de RLBench-10 (por ejemplo, `close_fridge` y `sweep_to_dustpan` verificadas de forma independiente).
- Inferencia de un solo paso (horizonte de accion 1), pensada para politicas reactivas en bucle cerrado.
- No soporta tool calling, agentes multi-paso ni razonamiento textual generico: es una politica VLA de proposito especifico.
- Capacidades multilingues: no disponibles (el modelo no esta orientado a generacion de lenguaje).

## Casos de uso

- Investigacion en manipulacion robotica simulada: usar el checkpoint como linea base reproducible en RLBench-10 para comparar metodos VLA con horizonte de accion 1.
- Evaluacion de representaciones visuales: medir el impacto de sustituir o complementar las caracteristicas del backbone multimodal con DINOv3 en tareas de control.
- Desarrollo de politicas reactivas en bucle cerrado: el horizonte de 1 paso y la salida de 7D permiten integrar el modelo en controladores que recalculan la accion en cada frame.
- Reproduccion de resultados del paper: el repositorio incluye configuracion de entrenamiento, estadisticas de normalizacion e inventario SHA256 para validar la carga de pesos.
- Prototipado de pipelines de evaluacion en simulador: las pruebas de aceptacion (`close_fridge` 46/50 y `sweep_to_dustpan` 49/50) sirven como smoke tests de integracion end-to-end.
- Estudio de transferencia sim-a-real: aunque el autor advierte que no debe inferirse seguridad en robot real, el checkpoint puede usarse como punto de partida para experimentos controlados de transferencia.
- Analisis de ablaciones sobre el codificador visual: al permitir afinado completo de DINOv3, es util para estudiar cuanta capacidad visual aporta frente al backbone Qwen3-VL.

## Benchmarks y rendimiento

| Tarea / metrica | Resultado | Notas |
|---|---|---|
| RLBench-10 (paper) | 83,0% | Media de diez tareas y tres semillas |
| RLBench-10 (historico) | 83,4% | Resultado historico reportado |
| RLBench-10 (historico, pesos guardados) | 82,4% | Evaluacion con pesos guardados |
| `close_fridge` (aceptacion independiente) | 46/50 = 92% | 49 intentos reales, 3 fallos del modelo, 1 fallo de reset del simulador, 0 missing |
| `sweep_to_dustpan` (aceptacion independiente) | 49/50 = 98% | 50 intentos reales, 1 fallo del modelo, 0 missing |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que la reevaluacion completa de diez tareas y multiples semillas en el entorno independiente queda pendiente para futuras actualizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 11,4 GB, por lo que se requiere al menos ese espacio en disco y VRAM suficiente para cargar el backbone Qwen3-VL-4B, el codificador DINOv3 y la cabeza de accion.
- GPU recomendadas: no disponible en la informacion proporcionada; el entrenamiento se realizo en 32 GPUs, pero no se especifica el modelo.
- Cabe en GPU consumer: no disponible; no se confirma ni descarta.
- Opciones de despliegue: el autor indica explicitamente que se use la CLI de DeepVision-VLA en lugar de un pipeline generico de generacion de texto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RLBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepVision-VLA (RLBench-10) | 4B (backbone) + DINOv3 + cabeza | no disponible | 83,0% (paper, 10 tareas / 3 semillas) | qwen-apache2-and-dinov3 | Hugging Face (este repo) |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos VLA de la misma categoria.

## Limitaciones y advertencias

- El modelo esta afinado especificamente para las diez tareas de RLBench y su perfil de accion/camara; no es un modelo de proposito general.
- El autor advierte explicitamente de no inferir seguridad en robots reales ni seguimiento amplio de instrucciones composicionales a partir de las pruebas en simulador.
- La licencia es mixta: los pesos derivados de Qwen3-VL conservan Apache 2.0 y los derivados de DINOv3 conservan la DINOv3 License, con terminos separados. No debe relabelarse todo el bundle como Apache 2.0.
- Los terminos del simulador RLBench/CoppeliaSim aplican por separado al ejecutar la evaluacion.
- El horizonte de accion es 1, lo que limita la planificacion a largo plazo sin un controlador externo.
- No se incluyen imagenes de entrenamiento, estados de optimizador ni estados de reanudacion exacta.
- Los metadatos de entrenamiento en `training_config.json` conservan rutas historicas del cluster; la inferencia no depende de ellas.
- La verificacion independiente cubre solo dos tareas; la reevaluacion completa de diez tareas y multiples semillas queda pendiente.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/lyl010221-pku/deepvision-vla-rlbench10
- Pagina del proyecto: https://deepvision-vla.github.io/
- Paper (arXiv): https://arxiv.org/abs/2603.15618
- DOI ACM MM 2026: https://dl.acm.org/doi/10.1145/3767308.3835774
- Codigo y setup: https://github.com/yulin-luo/deepvision-vla
- Coleccion Hugging Face: https://huggingface.co/collections/lyl010221-pku/deepvision-vla-6b030965d2acd95487d39617
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://huggingface.co/lyl010221-pku/deepvision-vla-rlbench10/blob/main/LICENSES/DINOv3_LICENSE.md
