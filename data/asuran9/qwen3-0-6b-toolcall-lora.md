# Asuran9/qwen3-0.6b-toolcall-lora

## Resumen

`Asuran9/qwen3-0.6b-toolcall-lora` es un adaptador LoRA de PEFT desarrollado por Asuran9 que se aplica sobre el modelo base Qwen/Qwen3-0.6B para mejorar su capacidad de invocar herramientas (tool calling y function calling). El adaptador se entrena sobre 9.868 conversaciones del conjunto de datos ToolACE de Team-ACE y su objetivo es resolver un problema concreto: que un modelo de 0,6 mil millones de parámetros elija correctamente la herramienta adecuada cuando se le ofrecen varias opciones.

El resultado principal es un aumento de la precisión de selección de herramienta en el benchmark BFCL (categoría multiple) del 77,0 % al 87,0 % sobre 200 preguntas de test, con una significación estadística de p = 0,0005 según la prueba de McNemar. El entrenamiento se realizó en 53 minutos sobre una única GPU de portátil RTX 3060 con un pico de 4,7 GB de VRAM, lo que lo convierte en un ejemplo de ajuste fino muy accesible en recursos.

Es relevante ahora porque demuestra que un adaptador ligero de 10,1 millones de parámetros puede mejorar de forma medible el comportamiento agéntico de un modelo pequeño, y porque el autor documenta el compromiso resultante: el adaptador empeora las instrucciones sin herramientas (IFEval baja del 58,4 % al 50,1 %), por lo que propone servirlo en paralelo con el modelo base mediante vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-0.6B |
| Parametros totales | 10,1 M en el adaptador (rango 16, alpha 32, todas las proyecciones de atención y MLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-0.6B; no se especifica en la información) |
| Tipos de cuantizacion | No disponible (el adapter se distribuye en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-0.6B, un transformer causal de 0,6 mil millones de parámetros. El LoRA tiene rango 16 y alpha 32, se aplica a todas las proyecciones de atención y MLP e implementa 10,1 millones de parámetros de forma manual (implementado desde cero según el autor). Se entrenó durante una época, 504 pasos, con tasa de aprendizaje 2e-4 y pérdida calculada únicamente sobre la respuesta.

Los datos de entrenamiento consisten en 9.868 conversaciones de ToolACE más 400 reservadas para seleccionar el checkpoint. Para evitar contaminación con el test, se eliminaron 119 filas que ofrecían una función con nombre presente en BFCL y se comprobó la similitud de preguntas. El entrenamiento se ejecutó en una RTX 3060 Laptop con un pico de 4,7 GB de VRAM en 53 minutos. El adaptador está pensado para usarse con `enable_thinking=False`, ya que se entrenó y evaluó con el modo de razonamiento desactivado; el modelo base Qwen3 emplea etiquetas think en su plantilla de chat.

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen3-0.6B.
- Tool calling y function calling: emite llamadas en formato `<tool_call>` con nombre y argumentos en JSON.
- Selección de herramienta entre varias ofrecidas (mejora principal del adaptador).
- Detección de irrelevancia: capacidad de no invocar ninguna herramienta cuando no procede.
- Integración con vLLM mediante `--enable-lora` y parser de tool calls `hermes`.
- Compatibilidad con Transformers y PEFT para carga del adaptador.
- Modo de razonamiento desactivado (`enable_thinking=False`), que es el modo de entrenamiento y evaluación.
- No se documentan capacidades de visión, audio ni agentes multi-paso.

## Casos de uso

- Enrutamiento de peticiones con herramientas en un asistente: el modelo recibe una lista de funciones (por ejemplo, `get_weather` y `get_time`) y devuelve la llamada correcta con los argumentos extraídos del mensaje del usuario, aprovechando la mejora del 77,0 % al 87,0 % en selección múltiple.
- Servicio dual en producción con vLLM: desplegar el modelo base y el adaptador como dos modelos servidos (`base` y `toolcall`) y enviar al adaptador solo las peticiones que incluyen herramientas, evitando la degradación en instrucciones normales.
- Automatización de consultas a APIs internas: el adaptador traduce lenguaje natural a llamadas JSON a funciones registradas, útil en flujos donde el catálogo de herramientas es pequeño y bien definido.
- Prototipado de agentes en hardware modesto: con 4,7 GB de pico durante el entrenamiento y un adaptador de 10,1 M de parámetros, es viable experimentar en una GPU de portátil RTX 3060 antes de escalar a modelos mayores.
- Filtrado de peticiones que no requieren herramienta: la categoría de irrelevancia (88,8 % frente a 88,3 % del base) permite decidir cuándo no llamar a ninguna función y responder directamente.
- Evaluación comparativa de adaptadores LoRA: el repositorio del autor incluye código, tests y resultados completos, lo que sirve como referencia reproducible para medir el efecto de un LoRA sobre tool calling.
- Integración en pipelines de CI/CD para validar esquemas de funciones: comprobar que el modelo genera argumentos conformes al esquema JSON declarado antes de ejecutar la llamada real.

## Benchmarks y rendimiento

| Test | Items | Base | Con adaptador | Adaptador solo para peticiones con herramientas |
|---|---|---|---|---|
| BFCL multiple (elegir la herramienta correcta) | 200 | 77,0 % | 87,0 % | 87,0 % |
| BFCL simple (una sola herramienta ofrecida) | 400 | 83,0 % | 85,2 % | 85,0 % |
| BFCL irrelevance (no hacer llamada) | 240 | 88,3 % | 88,8 % | 89,2 % |
| BFCL, todos los items | 840 | 83,1 % | 86,7 % | 86,7 % |
| IFEval, estricto, por prompt | 541 | 58,4 % | 50,1 % | 59,3 % |

Las mejoras en multiple (p = 0,0005, McNemar exacto) y en el total de BFCL (p = 0,0016) son estadísticamente claras; los cambios en simple e irrelevance están dentro del ruido. El evaluador de BFCL es una versión propia del autor de las reglas oficiales y cubre tres categorías de un solo turno, por lo que las cifras sirven para comparar modelos entre sí y no son puntuaciones de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador añade 10,1 M de parámetros sobre Qwen3-0.6B, y el ejemplo de carga usa bfloat16 con `device_map="auto"`.
- Entrenamiento documentado: RTX 3060 Laptop con pico de 4,7 GB de VRAM y 53 minutos para una época y 504 pasos.
- GPU recomendadas: no se especifican; el modelo base de 0,6 B cabe en GPUs de consumo, y el entrenamiento se validó en una RTX 3060 de portátil.
- Cabe en GPU de consumo: sí, según la evidencia del entrenamiento en RTX 3060 Laptop.
- Opciones de despliegue: vLLM con `--enable-lora --lora-modules toolcall=Asuran9/qwen3-0.6b-toolcall-lora --enable-auto-tool-choice --tool-call-parser hermes --default-chat-template-kwargs '{"enable_thinking": false}'`; Transformers con PEFT (`PeftModel.from_pretrained`).
- Latencia y throughput: servir el adaptador por separado cuesta entre el 21 % y el 40 % del throughput del modelo base; fusionarlo con `model.merge_and_unload()` elimina ese coste, pero impide desactivarlo por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asuran9/qwen3-0.6b-toolcall-lora | 10,1 M de adaptador sobre Qwen3-0.6B | No disponible | LoRA para tool calling sobre ToolACE | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-0.6B (base) | 0,6 B | No disponible en la información | Modelo base sin adaptador | Apache-2.0 | Hugging Face |
| Otros adaptadores de tool calling para modelos de menos de 1 B | No disponible | No disponible | No disponible | No disponible | No disponible |

Los únicos datos comparativos disponibles en la información son los del propio modelo base frente al adaptador en las tablas de BFCL e IFEval anteriores. No se han proporcionado datos de terceros comparables.

## Limitaciones y advertencias

- El adaptador solo debe usarse en peticiones que ofrezcan herramientas: en instrucciones normales empeora el modelo base (IFEval del 58,4 % al 50,1 %).
- Se entrenó con una única semilla, por lo que se desconoce la variabilidad de la mejora entre ejecuciones.
- El evaluador de BFCL es una implementación propia del autor y cubre solo tres categorías de un turno; las cifras no son puntuaciones oficiales de leaderboard.
- No se probaron el uso de herramientas multi-turno ni varias llamadas por petición.
- Solo se evaluó en inglés.
- Aproximadamente una de cada siete preguntas de test que requerían herramienta seguía respondiéndose de forma incorrecta, por lo que conviene validar los argumentos antes de ejecutar la llamada.
- El adaptador debe usarse con `enable_thinking=False`; el modelo base emplea etiquetas think y el adaptador no se entrenó con ese modo activo.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en el momento de la consulta, lo que sugiere un uso muy limitado y escasa validación comunitaria.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3-0.6B y el dataset ToolACE también son Apache-2.0 según los créditos del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Asuran9/qwen3-0.6b-toolcall-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/Team-ACE/ToolACE
- Repositorio con código, tests y resultados: https://github.com/agirishkumar/toolcall-lora
