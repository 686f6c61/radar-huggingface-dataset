# myx160/pi05-pap-rtc

## Resumen

Pi05-pap-rtc es una política robótica de tipo vision-language-action (VLA) publicada por el usuario myx160, derivada mediante fine-tuning completo del modelo base Physical-Intelligence/pi05_base. El modelo está entrenado para controlar un robot manipulador de dos brazos con tres cámaras, recibiendo observaciones visuales y un prefijo de acciones ya comprometido, y generando un postfijo de acciones en coordenadas absolutas del robot. La innovación principal es el uso de RTC (real-time chunking) en tiempo de entrenamiento: el modelo aprende a mantener fijo un prefijo limpio de 12 pasos y predecir únicamente los 12 pasos siguientes, lo que facilita el despliegue en controladores que ya tienen un plan de acción en curso.

El modelo se distribuye como un release de inferencia completo en JAX, con pesos Orbax, normalización local al checkpoint, tokenizador incluido, dependencias fijadas mediante uv y un servidor WebSocket msgpack/NumPy compatible con OpenPI. No se trata de un modelo de propósito general ni de un LLM: es una política robótica especializada en un dataset concreto (myx160/pap_1112) y un robot concreto, y su uso fuera de ese entorno requiere recalibración y validación.

Con 3.353.433.872 parámetros totalmente entrenables y un tamaño de repositorio de 164,1 GB, el modelo está pensado para despliegue en GPUs de datacenter (A100 80 GB durante el entrenamiento) y no para inferencia en hardware de consumo. La licencia es la de OpenPI, con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi05, implementada en JAX/Orbax |
| Parámetros totales | 3.353.433.872 (totalmente entrenables) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; longitud máxima del prompt de texto: 200 tokens |
| Tipos de cuantización | no disponible; el release se distribuye en BF16/FP32 (cómputo BF16, parámetros maestros FP32 en entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | runtime/OPENPI_LICENSE |
| Formato de pesos | Orbax OCDBT (directorio params/), cargado por OpenPI/Orbax, no por AutoModel.from_pretrained |

## Arquitectura y entrenamiento

El modelo parte de la inicialización oficial pi05_base y se somete a un fine-tuning completo de 30.000 pasos sobre el dataset myx160/pap_1112 (181 episodios, 47.629 frames). La arquitectura es la de pi05: un modelo vision-language-action que combina tres cámaras (cam_left_high, cam_left_wrist, cam_right_wrist) redimensionadas con padding a 224×224, una representación del robot de 14 articulaciones de brazo más dos pinzas (dimensión interna 32), y un horizonte de acción fijo de 24 pasos compuesto por 12 pasos de prefijo limpio más 12 pasos de postfijo predichos. La pérdida de entrenamiento se calcula únicamente sobre el postfijo.

El entrenamiento se realizó en dos A100 80 GB con paralelismo de datos puro, batch global 96 (48 por GPU), recomputación de activaciones, cómputo BF16, parámetros maestros y estado Adam en FP32, EMA desactivado y optimizador AdamW (beta1=0,9, beta2=0,95, epsilon=1e-8, weight decay=1e-10, clipping global de gradiente 1,0). El learning rate hace warmup de 1.000 pasos hasta 2,5e-5 y decae con coseno hasta 2,5e-6 en el paso 30.000. Las acciones de brazo se representan internamente como delta respecto al estado actual y se restauran a objetivos absolutos en la salida; las acciones de pinza permanecen absolutas. El estado se discretiza en el prompt de texto tras normalización, con longitud máxima de 200 tokens. La innovación destacable es el RTC en tiempo de entrenamiento: el prefijo de 12 pasos se mantiene fijo durante el muestreo y el ejecutor solo añade el postfijo devuelto en los índices temporales correspondientes.

## Capacidades

- Generación de acciones robóticas absolutas para un manipulador de dos brazos con 14 articulaciones y dos pinzas.
- Procesamiento de tres flujos visuales simultáneos (cámara alta izquierda y dos cámaras de muñeca).
- Condicionamiento por estado del robot discretizado en el prompt de texto (máximo 200 tokens).
- Predicción de postfijo de 12 pasos manteniendo fijo un prefijo de 12 pasos ya comprometido (RTC en tiempo de entrenamiento).
- Integración mediante servidor WebSocket msgpack/NumPy con endpoint /healthz y metadatos de política al conectar.
- Inferencia con 10 pasos de integración de flujo por defecto (configurable mediante seed).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni razonamiento simbólico; es una política robótica especializada.

## Casos de uso

- Control de manipulación bimanual en laboratorio: el modelo recibe las tres cámaras y el estado articular y devuelve objetivos absolutos de 24 pasos, adecuado para tareas de pick-and-place sobre el mismo robot y dataset de entrenamiento.
- Despliegue en controladores con planificación previa: al requerir un prefijo comprometido de 12 pasos, encaja en arquitecturas de control que ya mantienen una cola de acciones y solo necesitan el postfijo para completar el horizonte.
- Investigación en políticas VLA: sirve como referencia reproducible de fine-tuning completo de pi05_base con hiperparámetros y dataset documentados.
- Evaluación de RTC en tiempo de entrenamiento: permite comparar el comportamiento de un prefijo fijo frente a políticas que regeneran todo el horizonte en cada paso.
- Servicio de inferencia remoto: el servidor WebSocket incluido permite separar el cómputo en una GPU de datacenter del controlador del robot en red local.
- Pruebas de integración y CI: el ejemplo sintético offline y verify_preprocessing.py permiten validar la carga de pesos y el pipeline de preprocesado sin robot ni datos de entrenamiento.
- Reentrenamiento sobre nuevos datasets: la receta (AdamW, batch 96, 30.000 pasos, BF16 con maestros FP32) es reutilizable para adaptar la política a otras tareas del mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el ejemplo sintético es una prueba de carga e interfaz, no una evaluación de éxito en tareas robóticas, y que la validación de runtime registrada corresponde al paso 3.000, no al checkpoint step-030000 publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.353 millones de parámetros, en BF16 los pesos ocupan aproximadamente 6,7 GB, pero el release completo (164,1 GB) incluye múltiples artefactos y el runtime JAX puede requerir memoria adicional para compilación y buffers.
- GPU de entrenamiento: 2× A100 80 GB (documentado).
- GPU recomendadas para inferencia: A100 o H100 por compatibilidad con los wheels CUDA 12 fijados; no se documenta soporte en GPUs de consumo.
- ¿Cabe en GPU de consumo?: no confirmado; el entorno exige Linux x86_64, Python 3.11 y driver NVIDIA compatible con CUDA 12, y selecciona una única GPU visible.
- Opciones de despliegue: runtime propio basado en uv con JAX (JAX_PLATFORMS=cpu para verificación), servidor WebSocket msgpack/NumPy de OpenPI (runtime/serve.py) y cliente de ejemplo (runtime/client_example.py). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card advierte que la primera petición incluye compilación JIT y recomienda calentar con una petición offline antes de medir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| myx160/pi05-pap-rtc | 3.353.433.872 | no disponible (prompt máx. 200 tokens) | runtime/OPENPI_LICENSE | Hugging Face, release JAX/Orbax |
| Physical-Intelligence/pi05_base | no disponible en la información | no disponible | no disponible en la información | Hugging Face (modelo base) |
| Otras políticas VLA comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es una política especializada en un robot y dataset concretos (myx160/pap_1112, 181 episodios, 47.629 frames); su generalización fuera de ese entorno no está validada.
- Requiere un prefijo de 12 pasos comprometido en coordenadas absolutas del robot; no funciona como política autónoma sin ese contrato de interfaz.
- El rango de las pinzas ([0,000015554427591268905, 5,400000095367432]) es un rango empírico de comandos, no una calibración física; debe validarse en el robot real.
- La validación de runtime registrada corresponde al paso 3.000; el checkpoint step-030000 no ha sido revalidado con inferencia completa en GPU.
- El ejemplo incluido es sintético y no ejecuta actuación robótica; no constituye una evaluación de éxito de tarea.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación en el sentido de LLM; el riesgo principal es la ejecución de acciones incorrectas en el robot.
- La licencia runtime/OPENPI_LICENSE debe revisarse antes de uso comercial; no se especifican aquí sus términos.
- El formato Orbax OCDBT no es compatible con AutoModel.from_pretrained; requiere el stack OpenPI/Orbax y mantener la estructura de params/.
- El repositorio es de 164,1 GB y las dependencias están fijadas (uv.lock); actualizar dependencias no está soportado por el autor.
- No se documenta soporte para cuantización, lo que limita el despliegue en hardware de menor capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/myx160/pi05-pap-rtc
- Modelo base: https://huggingface.co/Physical-Intelligence/pi05_base
- Dataset: https://huggingface.co/datasets/myx160/pap_1112
- Releases del repositorio: https://huggingface.co/myx160/pi05-pap-rtc/blob/main/releases.json
- Interfaz: https://huggingface.co/myx160/pi05-pap-rtc/blob/main/INTERFACE.md
- Validación de runtime: https://huggingface.co/myx160/pi05-pap-rtc/blob/main/runtime/validation.json
- Información del checkpoint: https://huggingface.co/myx160/pi05-pap-rtc/blob/main/checkpoint_info.json
- Ejemplos de runtime: https://huggingface.co/myx160/pi05-pap-rtc/tree/main/runtime/examples
- Licencia: https://huggingface.co/myx160/pi05-pap-rtc/blob/main/runtime/OPENPI_LICENSE
