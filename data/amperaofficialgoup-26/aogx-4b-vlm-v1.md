# Amperaofficialgoup-26/AOGx-4B-Vlm-v1

## Resumen

AOGx-4B-Vlm-v1 es un adaptador LoRA publicado por el usuario Amperaofficialgoup-26 sobre el modelo base unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit, una version cuantizada en 4 bits del Qwen3-VL-4B-Instruct de Alibaba. El repositorio contiene unicamente los pesos del adaptador (0,2 GB en safetensors), no un modelo completo, y esta etiquetado como `peft` con `library_name: peft`, lo que implica que debe cargarse junto al modelo base para poder utilizarse.

El modelo se presenta como resultado de un ajuste fino supervisado (SFT) mediante TRL y Unsloth, orientado a generacion de texto conversacional. Al estar construido sobre Qwen3-VL-4B-Instruct, hereda la naturaleza multimodal (vision-lenguaje) del modelo base, aunque la model card no documenta explicitamente las capacidades resultantes tras el ajuste.

La relevancia de esta ficha es limitada: se trata de un adaptador de investigacion sin descargas ni likes, con una model card sin completar (todos los campos marcados como "More Information Needed") y sin licencia declarada. Sirve como ejemplo de ajuste fino ligero de un VLM de 4B en un entorno de recursos reducidos, pero no hay evidencia publicada de su calidad ni de su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3-VL-4B-Instruct (base cuantizada en 4 bits con bitsandbytes) |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado con SFT sobre el modelo base `unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit`. El modelo base es un transformer multimodal de 4.000 millones de parametros de la familia Qwen3-VL, en su variante Instruct, cuantizado a 4 bits mediante bitsandbytes y optimizado con Unsloth para reducir memoria durante el entrenamiento. El pipeline declarado es `text-generation` y la libreria `peft`, con version de PEFT 0.22.0.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, hiperparametros (rango LoRA, alpha, learning rate, epocas) ni si se aplico RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional. La unica referencia bibliografica presente en los tags es el articulo arXiv:1910.09700 (Lacoste et al., calculadora de impacto de carbono), que aparece por la plantilla de la model card y no describe el modelo.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`, `conversational`).
- Capacidades de vision-lenguaje heredadas del modelo base Qwen3-VL-4B-Instruct, aunque no se documenta si el ajuste las preserva.
- Soporte de tool calling y function calling: no disponible (depende del modelo base, no verificado tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales sobre GPU de consumo: el adaptador se carga sobre el modelo base cuantizado en 4 bits, lo que permite ejecutar un VLM de 4B en tarjetas con 8-12 GB de VRAM para pruebas de concepto.
- Experimentacion academica con LoRA y SFT: sirve como referencia reproducible de un flujo Unsloth + TRL + PEFT para ajustar modelos multimodales pequenos con recursos limitados.
- Evaluacion de tecnicas de cuantizacion combinadas con adaptadores: permite estudiar como se comporta un adaptador entrenado sobre una base bnb-4bit al inferirse en distintos entornos.
- Clasificacion o etiquetado de imagenes con texto asociado: si el ajuste preserva la vision del base, podria usarse para tareas de descripcion de imagenes o extraccion de informacion visual, aunque no hay validacion publicada.
- Generacion de respuestas en dominios especificos: al ser un SFT, podria haberse especializado en un dominio concreto, pero la ausencia de documentacion impide confirmar cual.
- Base para nuevos ajustes incrementales: el adaptador puede combinarse con otros LoRA o continuar entrenandose, aprovechando la infraestructura PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits requiere aproximadamente 3-4 GB de pesos; con el adaptador y overhead de activaciones y cache KV, se estima un rango de 6-10 GB segun longitud de contexto y lote.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4; para entrenamiento del adaptador, A100 o H100 con Unsloth.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), siempre que se use la base cuantizada.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI no soportan adaptadores LoRA de forma directa sin fusionarlos; llama.cpp y Ollama no aplican porque el artefacto es un adaptador PEFT sobre una base bnb-4bit.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AOGx-4B-Vlm-v1 | Adaptador sobre 4B | No disponible | No disponible | safetensors (PEFT) | Hugging Face, 0 descargas |
| Qwen3-VL-4B-Instruct | 4B | No disponible en esta ficha | No disponible | safetensors | Hugging Face (modelo base oficial) |
| unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit | 4B (4 bits) | No disponible en esta ficha | No disponible | safetensors (bnb-4bit) | Hugging Face (base cuantizada) |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- Model card practicamente vacia: todos los campos relevantes (licencia, idiomas, datos de entrenamiento, evaluacion) estan sin completar.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribucion; hay que consultar la licencia del modelo base Qwen3-VL-4B-Instruct.
- Sin evaluacion publicada: no hay evidencia de calidad, sesgos ni alucinacion.
- Dependencia obligatoria del modelo base: el adaptador no funciona de forma autonoma y requiere cargar `unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit`.
- Riesgo de alucinacion: inherente a los modelos de 4B, agravado por la ausencia de validacion.
- Idiomas soportados desconocidos: no se puede asumir un buen rendimiento en castellano.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo.
- Repositorio con 0 descargas y 0 likes: sin senales de adopcion ni mantenimiento.
- El ajuste SFT sobre una base cuantizada en 4 bits puede degradar capacidades del modelo original, especialmente en vision.

## Enlaces

- Hugging Face: https://huggingface.co/Amperaofficialgoup-26/AOGx-4B-Vlm-v1
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit
- Referencia citada en los tags (calculadora de impacto de carbono): https://arxiv.org/abs/1910.09700
