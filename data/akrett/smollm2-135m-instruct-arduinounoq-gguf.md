# akrett/SmolLM2-135M-Instruct-ArduinoUnoQ-GGUF

## Resumen

SmolLM2-135M-Instruct-ArduinoUnoQ-GGUF es una cuantizacion del modelo SmolLM2-135M-Instruct de Hugging Face, publicada por el usuario akrett y orientada especificamente al microordenador Arduino Uno Q, una placa basada en arquitectura ARM64 con GPU Adreno 702. El modelo original, desarrollado por HuggingFaceTB, es un transformer decoder-only de 134.515.008 parametros entrenado para instrucciones y conversacion, pensado para ejecutarse en dispositivos con recursos muy limitados.

El problema que resuelve esta variante concreta es la portabilidad: el autor ha generado un fichero GGUF cuantizado en Q4_0 con alineacion `--pure` para los kernels de la GPU Adreno, de modo que el modelo pueda ejecutarse en el hardware grafico del Uno Q mediante un binario `llama-cli` modificado. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el objetivo de despliegue en edge AI.

La relevancia actual es acotada: se trata de un artefacto experimental con cero descargas y cero likes en el momento de la consulta, publicado el 8 de diciembre de 2026, y cuya utilidad depende de un repositorio externo de GitHub mantenido por un tercero. No aporta mejoras de capacidad respecto al modelo base, sino unicamente un formato de pesos adaptado a un hardware especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct); artefacto adaptado a ARM64 / Adreno 702 GPU |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens segun el ejemplo de uso del autor (`-c 2048`); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 con alineacion `--pure` para kernels Adreno |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El artefacto deriva del modelo base SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros. La model card de esta variante no describe la arquitectura interna del modelo original ni los detalles de su entrenamiento: no se indica el numero de tokens de preentrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Esa informacion corresponderia a la model card de HuggingFaceTB/SmolLM2-135M-Instruct, que no forma parte de la informacion proporcionada.

La innovacion tecnica de esta publicacion concreta no esta en el entrenamiento, sino en el proceso de cuantizacion y empaquetado. El autor declara haber generado el GGUF Q4_0 con alineacion `--pure` para que los kernels de la GPU Adreno 702 del Arduino Uno Q puedan consumir los pesos de forma eficiente. El autor menciona haber realizado el proceso en un NVIDIA DGX Spark, aunque no detalla la metodologia de calibracion ni las metricas de perdida de calidad respecto al modelo original.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del modelo base SmolLM2-135M-Instruct.
- Ejecucion en el ejemplo de uso mediante `llama-cli` con `-ngl 99`, lo que indica descarga completa de capas a la GPU.
- Soporte de conversaciones multi-turno en la medida en que lo permita el modelo base; la model card no documenta plantilla de chat ni formato de prompt.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible; no se declaran.

## Casos de uso

- Prototipado de asistentes conversacionales en el propio Arduino Uno Q: el modelo cabe en el presupuesto de memoria de la placa tras la cuantizacion Q4_0 y permite respuestas de texto sin conexion a red, util para demos de edge AI.
- Pruebas de integracion de LLM en proyectos de robotica educativa: al ejecutarse sobre la GPU Adreno 702, sirve para validar pipelines de inferencia local en placas ARM64 de bajo consumo antes de escalar a modelos mayores.
- Validacion de toolchains de cuantizacion: el fichero Q4_0 con alineacion `--pure` es un caso de prueba concreto para verificar que los kernels Adreno de `llama.cpp` funcionan correctamente en hardware embebido.
- Generacion de texto offline en entornos sin conectividad: tareas de etiquetado simple, resumenes cortos o respuestas plantilla que no requieran alta calidad linguistica.
- Benchmarking de latencia en edge: medir throughput de un modelo de 135 millones de parametros en una GPU Adreno frente a ejecucion en CPU ARM, para decidir la estrategia de despliegue de modelos mayores.
- Docencia y experimentacion: permite a estudiantes ejecutar un LLM real en hardware de bajo coste y observar de primera mano el efecto de la cuantizacion y del offloading a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye metricas de calidad, latencia ni throughput, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 134,5 millones de parametros en Q4_0 el fichero resultante ronda las decenas de MB, coherente con el tamano de repositorio de 0,1 GB.
- GPU recomendadas: el autor indica como destino el Arduino Uno Q con GPU Adreno 702; el ejemplo de uso emplea `-ngl 99`, es decir, offloading completo a GPU.
- Compatibilidad con GPU de consumo: no se documenta soporte para RTX 4090, A100, H100 ni otras GPU de escritorio; el artefacto esta pensado para Adreno.
- Opciones de despliegue: `llama-cli` del repositorio Arduino-UnoQ-Optimized-Llama-CLI; no se mencionan vLLM, TGI, Ollama ni llama.cpp estandar. Los tags incluyen `endpoints_compatible`, pero no se detalla su significado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-ArduinoUnoQ-GGUF (este) | 134.515.008 | 2048 en el ejemplo de uso | GGUF Q4_0 adaptado a Adreno | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-135M-Instruct (base) | 134.515.008 | no disponible en la informacion | safetensors (presumiblemente) | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | no disponible en la informacion | no disponible en la informacion | no disponible | Apache 2.0 (presumible) | Hugging Face |
| Qwen2.5-0.5B-Instruct | no disponible en la informacion | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |

Los datos de los modelos alternativos no forman parte de la informacion proporcionada y no se han verificado; se listan unicamente como candidatos de la misma categoria de tamano.

## Limitaciones y advertencias

- Artefacto experimental con cero descargas y cero likes: no hay evidencia de uso en produccion ni de validacion por parte de la comunidad.
- Dependencia de un binario externo: la inferencia requiere el `llama-cli` modificado del repositorio de GitHub de un tercero, lo que introduce un riesgo de cadena de suministro y de mantenimiento.
- Calidad limitada por el tamano: con 135 millones de parametros, la capacidad de razonamiento, matematicas y codigo es muy inferior a la de modelos de varios miles de millones; el riesgo de alucinacion en tareas abiertas es alto.
- Perdida por cuantizacion: el autor no publica metricas de degradacion respecto al modelo base tras aplicar Q4_0.
- Idiomas no declarados: no hay garantia de comportamiento correcto en castellano ni en ningun otro idioma distinto del que use el modelo base.
- Contexto corto en el ejemplo: la invocacion documentada fija `-c 2048`, insuficiente para tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar por separado la licencia del binario externo y del modelo base.
- Fecha de publicacion futura respecto a la mayoria de referencias: el repositorio esta fechado en diciembre de 2026, sin historial de actualizaciones posterior.

## Enlaces

- Hugging Face: https://huggingface.co/akrett/SmolLM2-135M-Instruct-ArduinoUnoQ-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio del binario de inferencia: https://github.com/assix/Arduino-UnoQ-Optimized-Llama-CLI
