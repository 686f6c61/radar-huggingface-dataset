# anatolicvs/qwen3-vl-2b-construction-policy-lora

## Resumen

`anatolicvs/qwen3-vl-2b-construction-policy-lora` es un conjunto de tres adaptadores LoRA (PEFT) para el modelo base Qwen/Qwen3-VL-2B-Instruct, orientados a tareas de visión-lenguaje aplicadas a maquinaria de construcción. Desarrollado por el usuario anatolicvs, resuelve un problema concreto: dado un par de fotogramas separados un segundo (de una cámara de obra), devuelve un único objeto JSON con la fase de trabajo de la máquina y las cajas delimitadoras de la máquina, el cúmulo, la descarga y el cazo.

Cada adaptador aprende por destilación de un profesor Qwen3.5-397B-A17B-FP8 que etiquetó 238 clips de dos vídeos públicos; con rango 16 y 69,8 MB por adaptador, se obtiene una mejora sustancial frente al modelo sin entrenar (fase correcta de 0,09 a entre 0,38 y 0,42; IoU medio de cajas de 0,00 a 0,64-0,65). Es relevante ahora porque reutiliza un VLM de 2B accesible y lo especializa con LoRA baratos para un nicho hasta ahora dominado por modelos mucho mayores (el profesor de 397B logra 0,52 de fase y 0,67 de IoU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (base Qwen3-VL-2B-Instruct) + adaptadores LoRA PEFT (rango 16) |
| Parametros totales | 2B en el modelo base + adaptador de 69,8 MB por seed |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; el uso documentado es bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (solo sobre los archivos del adaptador) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El VLM de entrada es Qwen3-VL-2B-Instruct en formato bfloat16; encima se cargan tres adaptadores LoRA (uno por seed: seed0, seed1 y seed2) con rango 16. Cada adaptador se ha entrenado con 238 clips etiquetados por el profesor Qwen3.5-397B-A17B-FP8, con learning rate 2e-4 y batch 32. Se reservaron dos planos completos de cámara (59 clips) como conjunto de validación y el checkpoint elegido por seed es el de menor pérdida en esa validación.

La entrada es un par de fotogramas separados un segundo, redimensionados a 640x360, y la plantilla de chat incluye el tipo de máquina (`wheel_loader` o `excavator`). La salida es un único objeto JSON con la fase de trabajo y cuatro cajas delimitadoras normalizadas a escala 0-1000 (`x1, y1, x2, y2`). La evaluación de las métricas del autor se hizo con vLLM y decodificación guiada (*guided decoding*). El código y la configuración del entrenamiento viven en el repositorio del proyecto (`integrations/policy_api`, script `slurms/policy_api_dl.sh`; trabajos Slurm 26245055 y 26239142).

## Capacidades

- Predicción de fase de trabajo de un wheel loader o una excavadora a partir de dos fotogramas consecutivos.
- Detección de cuatro entidades con cajas delimitadoras: máquina, cúmulo, descarga y cazo.
- Salida estructurada en JSON con esquema fijo, pensada para parsing determinista (`schema.messages`, `schema.parse`).
- Razonamiento multi-frame (dos imágenes en la misma llamada al modelo).
- Integración con `transformers` y `peft` mediante `AutoProcessor` y `AutoModelForImageTextToText`.
- Compatible con decodificación guiada en vLLM para forzar el formato JSON.
- Capacidades del modelo base Qwen3-VL-2B-Instruct no documentadas en esta ficha (texto general, QA visual, etc.) disponibles por herencia, aunque no han sido evaluadas aquí.

## Casos de uso

- Etiquetado automático de vídeo de obra: el adaptador convierte cada par de fotogramas en una anotación JSON (fase + cajas), útil para generar datasets anotados en nuevos sitios antes de revisarlos manualmente.
- Análisis de productividad de maquinaria: la fase de trabajo y la posición de la máquina permiten estimar tiempos de ciclo (carga, descarga, excavación) a partir de secuencias de clips.
- Monitorización de seguridad y ocupación: las cajas del cazo y del cúmulo permiten detectar si la máquina está invadiendo zonas restringidas o si el cúmulo crece.
- Investigación en destilación de VLMs: los tres seeds y los resultados publicados (0,38-0,42 de fase, 0,64-0,65 de IoU) sirven como referencia reproducida para estudiar LoRA sobre un VLM de 2B frente a un profesor de 397B.
- Prototipado de robots de obra en laboratorio: como componente de percepción para un pipeline de alto nivel que clasifica el estado actual de la máquina antes de planificar (con las restricciones de la sección de limitaciones).
- Base para entrenamientos posteriores: el adaptador cargado sobre un Qwen3-VL-2B-Instruct cuantizado o fine-tuneado puede servir como punto de partida (con `PeftModel.from_pretrained`) si se amplía el dataset a más sitios y máquinas.
- Benchmarking de motores de inferencia: la evaluación del autor usa vLLM con guided decoding; el adaptador permite repetir el pipeline y medir latencia/throughput del motor con un modelo de 2B.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (vLLM con decodificación guiada). Test: 108 clips con fase de referencia y 35 clips con 114 cajas de referencia. Las referencias las generó un VLM general y no fueron revisadas por una persona.

| Modelo | Fase correcta | IoU medio de cajas |
|---|---|---|
| Sin entrenamiento | 0,09 | 0,00 |
| seed0 | 0,39 | 0,64 |
| seed1 | 0,42 | 0,65 |
| seed2 | 0,38 | 0,64 |
| Profesor (397B) | 0,52 | 0,67 |

El IoU del cazo es la clase más débil: 0,43 de media por seed, según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia dimensional, un modelo de 2B en bfloat16 ocupa en torno a 4-5 GB de pesos más el coste de los dos fotogramas en el espacio de estados del VLM (estimación general, no medida por el autor).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo de 2B cabe en GPUs consumer con al menos 8 GB, pero no hay mediciones publicadas.
- Cabe en consumer GPU: probable por tamaño; sin prueba documentada en la ficha.
- Opciones de despliegue: vLLM con decodificación guiada (usado en la evaluación del autor); también es posible cargarlo vía `transformers` + `peft`, como muestra el código del README.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fase / IoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-VL-2B) | 2B + LoRA | no disponible | 0,38-0,42 / 0,64-0,65 (media entre seeds) | apache-2.0 (solo adaptador) | Hugging Face |
| Base Qwen3-VL-2B-Instruct sin fine-tune | 2B | no disponible | 0,09 / 0,00 | apache-2.0 | Hugging Face |
| Profesor Qwen3.5-397B-A17B-FP8 | 397B | no disponible | 0,52 / 0,67 | apache-2.0 | Hugging Face |
| Otros modelos de detección en obra | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo hay dos vídeos de entrenamiento (un wheel loader y una excavadora); otros sitios, cámaras y máquinas están sin probar.
- La fase de trabajo es incorrecta en más de la mitad de los clips de test (0,38-0,42 de acierto frente a 0,52 del profesor).
- El cazo es la caja más débil: IoU medio de 0,43 por seed.
- Las etiquetas de referencia del test las generó un VLM general sin revisión humana; los números pueden estar sesgados por errores en la referencia.
- No usar las respuestas para controlar una máquina real: no se ha probado con robot físico.
- Licencias de los vídeos de entrada: no tienen licencia declarada; los derechos pertenecen a Physical Intelligence y Apache-2.0 solo cubre los archivos del adaptador presentes en el repositorio.
- No se ha verificado el comportamiento multilingüe, ni se han documentado sesgos específicos más allá del dominio reducido de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: <https://huggingface.co/anatolicvs/qwen3-vl-2b-construction-policy-lora>
- Modelo base Qwen3-VL-2B-Instruct: <https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct>
- Profesor Qwen3.5-397B-A17B-FP8: <https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8>
- Repositorio de código: <https://github.com/anatolicvs/intelligentmachinevision>
- Subproyecto `integrations/policy_api`: <https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/policy_api>
- Vídeo de wheel loader (Physical Intelligence): <https://website.pi-asset.com/api/actor-daytime-cropped.mp4>
- Vídeo de excavadora (Physical Intelligence): <https://website.pi-asset.com/api/actorlabs.mp4>
