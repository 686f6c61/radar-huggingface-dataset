# lxyuan/SVG-Motion-Qwen3.5-0.8B-LoRA

## Resumen

SVG-Motion-Qwen3.5-0.8B-LoRA es un adaptador LoRA desarrollado por lxyuan que se monta sobre el modelo base Qwen/Qwen3.5-0.8B para anadir animacion nativa a dibujos SVG existentes. El modelo recibe como entrada el codigo fuente de un SVG junto con una instruccion de movimiento en lenguaje natural, y devuelve el SVG completo con elementos `animate` o `animateTransform` insertados, preservando la estructura original del dibujo. Es, por tanto, un modelo de texto-a-codigo especializado, sin procesamiento de pixeles ni video.

El problema que resuelve es concreto: la generacion automatica de animaciones SVG declarativas a partir de instrucciones textuales, una tarea en la que el modelo base sin adaptar falla de forma sistematica. Segun la model card, en 100 tareas sinteticas de test controladas, el adaptador supero las comprobaciones completas de animacion en 100/100 casos, frente a 0/100 del modelo base sin tocar, con la misma entrada y configuracion de decodificacion.

La relevancia del adaptador es acotada pero clara: demuestra que un modelo de 0,8B parametros con un LoRA de unos 10,8 millones de parametros entrenables puede aprender una gramatica de animacion restringida (traslacion, rotacion, escalado, opacidad, movimientos simultaneos y pico mantenido) con un coste de entrenamiento minimo (512 segundos en una Tesla T4). No obstante, el propio autor advierte que los resultados no establecen calidad general de animacion ni robustez ante parafrasis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 con componente de vision en la arquitectura base; se adaptan capas de atencion de lenguaje, MLP y proyecciones de atencion lineal |
| Parametros totales | No disponible (adaptador de 10.822.656 parametros entrenables; el total depende del modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens configurados como maximo de secuencia en entrenamiento; no se trunca ninguna secuencia |
| Tipos de cuantizacion | No disponible (pesos en float32; inferencia con autocast fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre el modelo base Qwen/Qwen3.5-0.8B (revision congelada `2fc06364715b967f1860aea9cf38778875588b17`). Se adaptan las capas de atencion de lenguaje, las MLP y las proyecciones de atencion lineal del modelo base. El entrenamiento utiliza entropia cruzada causal de siguiente token unicamente sobre los tokens objetivo del asistente, con etiquetas -100 para el prompt y el padding. El pensamiento (thinking) esta desactivado tanto en el modelo base como en el adaptado durante la inferencia.

Los datos proceden de un dataset procedural propio, `lxyuan/svg-motion-lab` (revision `a5866291699f723306d59db53bbd7ca3bcd331e9`), con 1.000 filas de entrenamiento, 100 de validacion y 100 de test, bajo licencia Apache-2.0. Las familias de dibujo y las combinaciones de movimiento son disjuntas entre splits, y se eliminan duplicados exactos de entrada e instruccion. El generador no contiene salidas de modelos de pago ni arte de terceros. Cada entrada combina `input_svg` e `instruction` en la plantilla de chat nativa, y el objetivo del asistente es `target_svg`.

La configuracion principal de entrenamiento fue: 100 pasos de optimizador (0,40 epoca), batch 1 con acumulacion 4, learning rate 1e-4, 5 pasos de warmup, decaimiento coseno, AdamW, checkpointing de activaciones y semilla 20261120. Se ejecuto en una Tesla T4 durante 512,1 segundos, con un pico de memoria GPU de 5,00 GiB. Los pesos se mantienen en float32 porque un primer intento en fp16 en T4 produjo gradientes no finitos. El checkpoint `checkpoint-100` se selecciono por la menor perdida de tokens en los primeros 20 ejemplos fijos de validacion, sin usar el test para seleccionar. Las versiones de paquetes probadas son torch 2.14.1+cu130, transformers 5.23.0, peft 0.22.0, datasets 5.2.0, accelerate 1.16.0 y playwright 1.58.0.

## Capacidades

- Generacion de codigo SVG animado a partir de un SVG de entrada y una instruccion de movimiento en lenguaje natural.
- Insercion de animaciones nativas mediante `animate` o `animateTransform`.
- Soporte de traslacion, rotacion, escalado y opacidad, incluidos movimientos simultaneos y un pico mantenido.
- Preservacion estricta de los elementos, IDs y atributos originales del dibujo.
- Salida en un unico bloque de codigo SVG completo, sin texto adicional.
- Capacidad de texto-a-codigo; no procesa pixeles ni genera video.
- El componente de vision de la arquitectura base no se entrena ni se evalua en este experimento.
- No soporta tool calling ni function calling de forma nativa en este adaptador.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de animaciones SVG para prototipos de interfaz: dado un icono o ilustracion SVG y una instruccion como "rota 90 grados y luego vuelve", el adaptador devuelve el SVG animado listo para insertar en una web, gracias a que preserva la estructura original.
- Automatizacion de microinteracciones en documentacion o blogs: se puede partir de un SVG estatico y generar variantes animadas con movimientos de opacidad o escala para destacar elementos, reduciendo el trabajo manual de edicion.
- Pruebas de concepto en pipelines de generacion de contenido: el adaptador puede integrarse en un flujo que recibe SVGs de un generador y anade animacion de forma programatica, siempre que la salida se valide con el validador del repositorio y se renderice en sandbox.
- Educacion y demostraciones tecnicas: sirve para ilustrar como un LoRA pequeno puede ensenar una gramatica de animacion restringida a un modelo de 0,8B, con un coste de entrenamiento de minutos en una GPU consumer.
- Generacion de animaciones para dashboards o visualizaciones: instrucciones de traslacion o rotacion sobre elementos SVG de graficos pueden automatizarse para crear transiciones, aunque limitado a la gramatica soportada.
- Investigacion en adaptacion eficiente: el adaptador y su dataset reproducible permiten estudiar el efecto de LoRAs de bajo rango en tareas de texto-a-codigo estructurado, con evidencia completa de predicciones y eventos de TensorBoard en `evidence/`.

## Benchmarks y rendimiento

| Modelo | Tareas completas superadas |
|---|---:|
| Modelo base sin tocar | 0/100 |
| Adaptador LoRA | 100/100 |

La evaluacion exige SVG valido y seguro, estructura del dibujo original sin cambios y movimiento renderizado en navegador dentro de tolerancia en las fracciones de ciclo 0, 0,13, 0,39, 0,50, 0,61, 0,80, 0,99 y 1,25. Los coeficientes de matriz usan tolerancia 0,015, la traslacion 0,5 unidades SVG y la opacidad efectiva 0,02. La decodificacion es greedy, con limite de 1.024 tokens de salida y lotes de cuatro en ambos brazos, sin bucle de reparacion ni exclusion sesgada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el entrenamiento registro un pico de 5,00 GiB en una Tesla T4 con el modelo base en float32 y checkpointing de activaciones. La inferencia en fp16 con autocast reduce el consumo respecto al entrenamiento.
- GPU recomendadas: el autor probo una Tesla T4; cualquier GPU con CUDA y al menos 8 GB de VRAM es un punto de partida razonable, aunque no se documentan medidas de inferencia.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas, dado el tamano del modelo base (0,8B) y del adaptador (10,8M parametros), aunque no hay cifras publicadas de inferencia.
- Opciones de despliegue: el codigo de uso probado emplea transformers 5.23.0, peft 0.22.0 y `PeftModel.from_pretrained`, con `Qwen3_5ForConditionalGeneration` y `attn_implementation="sdpa"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (512,1 segundos) y el pico de memoria (5,00 GiB), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SVG-Motion-Qwen3.5-0.8B-LoRA | 10,8M entrenables sobre base 0,8B | 2.048 tokens | LoRA texto-a-SVG animado | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo generalista multimodal | No disponible | Hugging Face |
| Alternativas de animacion SVG | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores o modelos especializados en animacion SVG con los que comparar directamente. La comparacion mas relevante es contra el propio modelo base, que obtiene 0/100 frente a 100/100 del adaptador en la tarea evaluada.

## Limitaciones y advertencias

- Los resultados se obtuvieron en tareas sinteticas estrechas con fraseo fijo y reglas de movimiento repetitivas; no establecen calidad general de animacion, soporte de SVG arbitrario ni robustez ante parafrasis.
- El adaptador no demuestra superioridad sobre modelos mas grandes; solo frente al modelo base en esta tarea concreta.
- La gramatica soportada es limitada: traslacion, rotacion, escalado, opacidad, movimientos simultaneos y pico mantenido.
- El codigo generado es no confiable: debe validarse con el validador del repositorio y renderizarse en sandbox antes de integrarlo en una aplicacion.
- El modelo solo soporta ingles.
- No se evaluan entradas de imagen, aunque la arquitectura base incluya un componente de vision.
- La perdida de tokens es una metrica separada del exito en la tarea; no debe confundirse con calidad de animacion.
- Requiere la revision exacta del modelo base y versiones concretas de transformers y peft para el uso probado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion del codigo generado en produccion.
- Riesgo de alucinacion en la estructura SVG: el modelo podria alterar elementos, IDs o atributos si no se valida la salida, aunque el entrenamiento penaliza esa desviacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lxyuan/SVG-Motion-Qwen3.5-0.8B-LoRA
- Demo (four-scene replay): https://huggingface.co/spaces/lxyuan/svg-motion-lab
- Codigo de entrenamiento: https://github.com/LxYuan0420/nlp/blob/main/experiments/svg-motion-lab/train.py
- Dataset: https://huggingface.co/datasets/lxyuan/svg-motion-lab
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
