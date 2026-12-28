# Asuran9/qwen3-0.6b-toolcall-lora

## Resumen

Asuran9/qwen3-0.6b-toolcall-lora es un adaptador LoRA publicado por el usuario Asuran9 que especializa el modelo base Qwen3-0.6B en la seleccion y generacion de llamadas a herramientas (tool calling y function calling). El adaptador se entrena sobre conversaciones del dataset Team-ACE/ToolACE y esta pensado para escenarios en los que se ofrecen funciones al modelo y este debe decidir cual invocar y con que argumentos.

El resultado principal es un aumento de la precision en la categoria BFCL multiple (elegir la herramienta correcta entre varias) del 77,0 % al 87,0 % sobre 200 preguntas de test, con una mejora global en BFCL de 83,1 % a 86,7 % sobre 840 items. El coste es una caida en instrucciones genericas sin herramientas: IFEval estricto baja de 58,4 % a 50,1 %, por lo que el autor recomienda usarlo solo en peticiones que incluyan definiciones de herramientas.

Es relevante por su eficiencia: el adaptador tiene 10,1 M de parametros, se entreno en 53 minutos en una GPU de portatil RTX 3060 con un pico de 4,7 GB, y se puede servir junto al modelo base en vLLM con enrutado por peticion. Existe ademas una version retrenada (qwen3-0.6b-toolcall-lora-anchored) que reduce la perdida en IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-0.6B (transformer decoder-only); rango 16, alpha 32, proyecciones de atencion y MLP |
| Parametros totales | 10,1 M en el adaptador (parametros del modelo base no disponibles en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-0.6B, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base usa su propio formato |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atencion y MLP del modelo Qwen3-0.6B, implementado desde cero por el autor y con 10,1 M de parametros entrenables. Se entrena sobre 9.868 conversaciones del dataset ToolACE, reservando 400 para seleccionar el checkpoint. El entrenamiento dura una epoca y 504 pasos con una tasa de aprendizaje de 2e-4 y la perdida calculada solo sobre la respuesta. Se entrenó y evaluó con el modo think desactivado (etiquetas think deshabilitadas mediante `enable_thinking=False`).

Para evitar fugas en la evaluacion se eliminaron 119 filas que ofrecian funciones con el mismo nombre que aparecen en BFCL, ademas de comprobar preguntas similares. El adaptador corresponde a la semilla 0 de tres entrenamientos; el autor reporta variabilidad entre semillas (87,0 %, 87,8 % y 89,7 % en BFCL multiple). No se documenta RLHF ni DPO; el ajuste es supervisado sobre trazas de conversacion con llamadas a herramientas.

## Capacidades

- Generacion de llamadas a herramientas en formato JSON con etiquetas tool_call, tal como se muestra en el ejemplo de la model card.
- Seleccion de la herramienta correcta entre varias opciones (BFCL multiple): 87,0 % frente a 77,0 % del base.
- Generacion de argumentos para funciones a partir del esquema JSON declarado en la peticion.
- Decision de no invocar ninguna herramienta cuando la peticion es irrelevante (BFCL irrelevance): 88,8 % frente a 88,3 % del base.
- Inferencia en modo no-thinking (`enable_thinking=False`), que es la configuracion de entrenamiento y evaluacion.
- Compatibilidad con vLLM mediante `--enable-lora`, `--enable-auto-tool-choice` y `--tool-call-parser hermes`.
- Capacidades del modelo base Qwen3-0.6B (generacion de texto en ingles) no detalladas en la informacion proporcionada.

## Casos de uso

- Orquestacion de agentes con catalogos de herramientas: en peticiones que declaren varias funciones, el adaptador elige la adecuada con 87,0 % de acierto en BFCL multiple, lo que lo hace util como capa de decision de tool calling en asistentes con integraciones externas.
- Integracion en vLLM con enrutado por peticion: tal como describe la model card, se sirve el modelo `base` para peticiones sin herramientas y el modelo `toolcall` (con el adaptador) para las que las incluyen, manteniendo el rendimiento general sin penalizar IFEval.
- Extraccion de argumentos en llamadas a APIs internas: a partir de un esquema JSON de parametros, el modelo produce la llamada con los campos requeridos, util en backends de bajo coste con GPU de 6 GB.
- Prototipado rapido en portatil: con un pico de 4,7 GB y 53 minutos de entrenamiento en una RTX 3060 Laptop, permite iterar adaptadores de tool calling en local antes de escalar a un modelo mayor.
- Filtro de relevancia en pipelines de funciones: la categoria BFCL irrelevance (88,8 % acierto) permite decidir cuando no debe hacerse ninguna llamada antes de ejecutar acciones externas.
- Evaluacion comparativa de tecnicas de fine-tuning: al incluir semillas, tests y resultados de tres entrenamientos, sirve como linea base (comparada con la version anchored) para estudiar el olvido catastrofico en adaptadores LoRA.

## Benchmarks y rendimiento

| Test | Items | Base | Con este adaptador | Adaptador solo para peticiones con herramientas |
|---|---|---|---|---|
| BFCL multiple (elegir la herramienta correcta) | 200 | 77,0 % | 87,0 % | 87,0 % |
| BFCL simple (una herramienta ofrecida) | 400 | 83,0 % | 85,2 % | 85,0 % |
| BFCL irrelevance (no hacer llamada) | 240 | 88,3 % | 88,8 % | 89,2 % |
| BFCL, todos los items | 840 | 83,1 % | 86,7 % | 86,7 % |
| IFEval, estricto, por prompt | 541 | 58,4 % | 50,1 % | 59,3 % |

Las mejoras en BFCL multiple (p = 0,0005, McNemar exacto) y en el total de BFCL (p = 0,0016) son estadisticamente significativas; las diferencias en simple e irrelevance estan dentro del ruido. El evaluador de BFCL es una implementacion propia de las reglas oficiales que cubre tres categorias de un solo turno; los numeros comparan modelos entre si y no son puntuaciones de leaderboard. Sobre tres semillas, cada una evaluada tres veces, el adaptador promedia 88,2 % en multiple frente a 76,0 % del base (+12,2 puntos, IC del 95 % de +6,9 a +17,7) y 50,1 % en IFEval frente a 58,2 % (−8,1, IC de −11,0 a −5,2).

## Requisitos de hardware

- Adaptador: 10,1 M de parametros, aproximadamente 20 MB en bfloat16; el pico de memoria de entrenamiento reportado es de 4,7 GB, luego la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: el autor entreno en una RTX 3060 Laptop; cualquier GPU con 6 GB o mas (RTX 3060, 4060, 4090, A100, H100) puede servir el adaptador junto al Qwen3-0.6B base en bfloat16.
- Cabe en GPU de consumo sin problemas, al tratarse de un modelo de 0,6 B con un adaptador de 10,1 M.
- Despliegue: Transformers + PEFT (ejemplo de `PeftModel.from_pretrained` en la model card) o vLLM con `--enable-lora` y `--lora-modules toolcall=...`; no se documentan opciones para llama.cpp ni Ollama con este adaptador.
- Latencia y throughput: la model card indica que servir el adaptador por separado cuesta entre el 21 % y el 40 % del throughput del modelo base; fusionarlo con `model.merge_and_unload()` elimina ese coste pero impide desactivarlo por peticion. No se dan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asuran9/qwen3-0.6b-toolcall-lora | Base 0,6 B + adaptador LoRA de 10,1 M | No disponible | BFCL multiple 87,0 % (test propio) | Apache-2.0 | Hugging Face (30 descargas) |
| Asuran9/qwen3-0.6b-toolcall-lora-anchored | Base 0,6 B + adaptador LoRA retrenado | No disponible | Mismo BFCL y 1,2 puntos por debajo del base en IFEval sobre tres semillas | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6 B | No disponible | BFCL multiple 77,0 %, BFCL total 83,1 % | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros modelos de 0,5-1 B con tool calling en la informacion proporcionada.

## Limitaciones y advertencias

- Solo debe usarse en peticiones que ofrezcan herramientas: en instrucciones genericas empeora al base (IFEval de 58,4 % a 50,1 %).
- Entrenado y evaluado solo en ingles; el soporte multilingue no esta verificado.
- No se probaron el uso de herramientas multi-turno ni varias llamadas en una misma peticion.
- El evaluador de BFCL es casero (tres categorias de un solo turno) y sus puntuaciones no son comparables con el leaderboard oficial.
- Los pesos publicados son la semilla 0 de tres; hay variabilidad apreciable entre semillas en ambas metricas.
- Aproximadamente una de cada siete preguntas de test que requerian herramienta se respondio de forma incorrecta; conviene validar los argumentos antes de ejecutar acciones.
- El adaptador debe usarse con el modo think desactivado (`enable_thinking=False`); no se ha probado con thinking activado.
- El peso de la ventana de contexto no esta documentado; se hereda del Qwen3-0.6B base.
- Licencia Apache-2.0 en el adaptador y en el modelo base, por lo que el uso comercial no presenta restricciones adicionales segun la informacion disponible.
- Al servir el adaptador separado en vLLM se pierde entre el 21 % y el 40 % del throughput del base; fusionarlo elimina ese coste pero no permite desactivarlo por peticion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asuran9/qwen3-0.6b-toolcall-lora
- Version retrenada (anchored): https://huggingface.co/Asuran9/qwen3-0.6b-toolcall-lora-anchored
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/Team-ACE/ToolACE
- Codigo, tests y resultados: https://github.com/agirishkumar/toolcall-lora
- Imagenes referenciadas en la model card: accuracy.png (precision antes y despues), serving.png (throughput y latencia)
