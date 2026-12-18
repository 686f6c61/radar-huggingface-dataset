# Atish020/qwen2.5-vl-3b-rx-lora

## Resumen

Atish020/qwen2.5-vl-3b-rx-lora es un adaptador LoRA (r = 16) sobre el modelo base Qwen/Qwen2.5-VL-3B-Instruct, desarrollado por el usuario Atish020. Su proposito concreto es transcribir nombres de medicamentos manuscritos a partir de recortes de imagenes de recetas medicas, una tarea de OCR especializada en escritura manual dentro del dominio sanitario. El adaptador entrena unicamente el modelo de lenguaje, manteniendo congelado el vision tower del modelo base.

El adaptador se publica como punto de partida para un plan de aprendizaje por refuerzo (GRPO), no como el lector final del proyecto: segun el propio autor, un TrOCR-large ajustado resulto mas preciso y menos peligroso para la tarea. El repositorio ocupa 0,1 GB y contiene pesos en formato safetensors compatibles con la libreria PEFT. No se declara licencia ni lista de idiomas soportados.

Su relevancia es acotada pero ilustrativa: muestra el patron de adaptar un VLM de 3B parametros a una tarea OCR de dominio muy estrecho con un dataset privado de 3.726 recortes etiquetados, y documenta de forma transparente las metricas de validacion, incluida la tasa de errores peligrosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r = 16) sobre Qwen2.5-VL-3B-Instruct; solo se entrena el modelo de lenguaje, vision tower congelado |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 3B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Libreria | peft |
| Tamano del repo | 0,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo de lenguaje de Qwen2.5-VL-3B-Instruct, un VLM de 3.000 millones de parametros. Durante el entrenamiento el vision tower permanece congelado, de modo que el adaptador aprende a mapear las representaciones visuales ya extraidas por el modelo base hacia transcripciones de nombres de medicamentos manuscritos.

Los datos de entrenamiento consisten en 3.726 recortes etiquetados procedentes de un dataset privado de evaluacion que no se distribuye. La perdida se calcula unicamente sobre los tokens de respuesta. El entrenamiento se realizo durante 2 epocas con pesos base en fp16 y adaptadores en fp32 sobre una unica GPU T4. El checkpoint se selecciono por CER de validacion, lo que segun el autor hace que las cifras de validacion sean optimistas. No se documenta el uso de RLHF ni DPO; el adaptador se concibe como punto de partida para un plan posterior de GRPO.

## Capacidades

- Transcripcion OCR de nombres de medicamentos manuscritos a partir de recortes de recetas medicas.
- Procesamiento de imagen y texto (image-text-to-text) heredado del modelo base Qwen2.5-VL-3B-Instruct.
- Generacion de texto conversacional en el contexto de la tarea de transcripcion.
- Capacidad de razonamiento y comprension visual generica del modelo base, aunque el adaptador solo esta ajustado para la tarea de transcripcion.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingues especificas.

## Casos de uso

- Transcripcion asistida de recetas manuscritas: el adaptador recibe un recorte de la linea del medicamento y devuelve el nombre transcrito, util como primer paso en un pipeline de digitalizacion de recetas con revision humana obligatoria.
- Punto de partida para investigacion en RL: el autor lo publica como checkpoint inicial para un plan de GRPO orientado a reducir errores peligrosos en la transcripcion.
- Generacion de datos sinteticos o aumentados: el adaptador puede servir para etiquetar preliminarmente recortes no etiquetados antes de una revision manual, dado su bajo coste de inferencia al ser un adaptador sobre un modelo de 3B.
- Prototipado de sistemas de soporte a farmacia: integrado en una interfaz que muestra la transcripcion junto a la imagen original para que el farmaceutico confirme el nombre, aprovechando la ventana de contexto del modelo base.
- Evaluacion comparativa de enfoques OCR: permite comparar un VLM ajustado con LoRA frente a modelos especializados como TrOCR en la misma tarea, con las metricas de accuracy y tasa de errores peligrosos ya documentadas.
- Investigacion en seguridad de modelos medicos: las cifras de tasa de errores peligrosos (0,085 en nombres vistos y 0,253 en nombres no vistos) lo convierten en un caso de estudio sobre como los adaptadores pequenos memorizan nombres del conjunto de entrenamiento.

## Benchmarks y rendimiento

Resultados de validacion publicados por el autor con decodificacion greedy:

| Split | Accuracy | Tasa de errores peligrosos |
|---|---|---|
| Nombres vistos en entrenamiento | 0,819 | 0,085 |
| Nombres no vistos (held-out) | 0,256 | 0,253 |

En nombres no vistos, la mayoria de los errores peligrosos corresponden exactamente a un nombre del conjunto de entrenamiento. El autor advierte que el checkpoint se selecciono por CER de validacion, por lo que estas cifras son optimistas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen2.5-VL-3B-Instruct en fp16 requiere aproximadamente 6-8 GB de VRAM, y el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: el entrenamiento se realizo en una unica T4; para inferencia son suficientes GPUs consumer de gama media-alta con al menos 8 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores, siempre que se use el modelo base en fp16 o cuantizado.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen2.5-VL, puede cargarse con la libreria peft y transformers; el autor proporciona un wrapper QwenVL en su repositorio de GitHub. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atish020/qwen2.5-vl-3b-rx-lora | LoRA sobre 3B | No disponible | Accuracy 0,819 (vistos) / 0,256 (no vistos) | No disponible | Hugging Face (0 descargas, 0 likes) |
| TrOCR-large ajustado (referencia del autor) | No disponible | No disponible | Mas preciso y menos peligroso que el LoRA, segun el autor | No disponible | No distribuido en este repo |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3B | No disponible | No ajustado para OCR de recetas manuscritas | No disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos adicionales con otros adaptadores OCR de la misma categoria.

## Limitaciones y advertencias

- No es un dispositivo medico: cada salida requiere revision humana obligatoria.
- Riesgo alto de alucinacion en nombres no vistos: la tasa de errores peligrosos en held-out es del 25,3 %, y la mayoria de esos errores son nombres del conjunto de entrenamiento, lo que indica memorizacion.
- El checkpoint se selecciono por CER de validacion, por lo que las metricas de validacion son optimistas.
- El dataset de entrenamiento es privado y no se distribuye, lo que impide reproducir el entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador.
- Idiomas soportados no disponibles; la tarea documentada es la transcripcion de nombres de medicamentos, presumiblemente en el idioma del dataset privado, que no se especifica.
- El propio autor indica que este adaptador no es el lector final del proyecto y que un TrOCR-large ajustado resulto superior.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Atish020/qwen2.5-vl-3b-rx-lora
- Repositorio de codigo, prompt, evaluacion y plan de RL: https://github.com/Atish019/medicine-handwriting-recognition
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
