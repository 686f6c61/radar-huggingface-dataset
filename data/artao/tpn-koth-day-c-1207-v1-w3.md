# artao/tpn-koth-day-c-1207-v1-w3

## Resumen

tpn-koth-day-c-1207-v1-w3 es una cuantizacion GGUF en formato F16 derivada de HuggingFaceTB/SmolLM2-135M-Instruct, publicada por el usuario artao dentro de la competicion "King of the TPN" (koth-day-c-1207, version 1) de la plataforma True Performance Network. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos del modelo original de Hugging Face a un fichero GGUF de 16 bits, con el objetivo declarado de preservar fielmente el comportamiento del modelo de referencia.

El modelo conserva la arquitectura y el tamano del original: un transformer decoder-only de aproximadamente 134,5 millones de parametros, disenado para generacion de texto conversacional. Su relevancia es limitada fuera del contexto de la competicion: sirve como artefacto de evaluacion de fidelidad de cuantizacion, no como un modelo con capacidades mejoradas respecto a su base.

La publicacion incluye mediciones de fidelidad (KL medio de 0,00104 frente al modelo original en F16, con una retencion del 99,9 % de las predicciones) y un unico resultado de benchmark (Fluid Knowledge, 1,6 en 0-shot). No hay informacion sobre licencia, idiomas soportados ni datos de entrenamiento propios, ya que hereda todo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16 (GGUF); el nombre del repositorio sugiere variante w3, sin detalle adicional |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `SmolLM2-135M-Instruct-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros desarrollado por Hugging Face. No se ha realizado entrenamiento adicional: el artefacto es una conversion a GGUF en precision F16 del checkpoint original (`artao/c48-3bb3-f16` en el commit `d333141407efffab82b10b12f4ca1d56359d44c2`). Por tanto, no hay datos de entrenamiento, RLHF ni DPO propios de esta publicacion.

La innovacion tecnica declarada es la verificacion de fidelidad mediante KL divergence: la model card reporta un KL medio de 0,00104 nats frente al modelo base en F16, lo que equivale a retener el 99,9 % de las predicciones del siguiente token. Ademas, se indica un KL de 0 nats en P99 sobre el corpus privado de la competicion, con una puntuacion KL de 1,0000. El consumo de memoria GPU medido es de 710.656 KB.

## Capacidades

- Generacion de texto conversacional, heredada de SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones propias de un modelo de 135M de parametros.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano del modelo lo hace poco adecuado para tareas complejas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de fidelidad de cuantizacion: el modelo sirve como referencia para comprobar como afecta la conversion a GGUF F16 al comportamiento del modelo original, gracias a las metricas KL publicadas.
- Pruebas de pipelines de inferencia GGUF: util para validar integraciones con llama.cpp u otros runners compatibles con GGUF antes de desplegar modelos mayores.
- Prototipado de chatbots ligeros en local: con 135M de parametros puede ejecutarse en CPU o GPU de gama baja para demos conversacionales basicas.
- Educacion y experimentacion: adecuado para estudiar el efecto de la cuantizacion y las diferencias token a token respecto al modelo base.
- Generacion de texto de bajo coste en entornos con recursos muy limitados, donde un modelo mayor no cabe en memoria.
- Benchmarking comparativo dentro de la plataforma True Performance Network, como artefacto de referencia en la competicion koth-day-c-1207.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Setting | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge (`F16`) | 1,6 | – | 0-shot | 2026-12-02 |

Ademas, la seccion de fidelidad reporta:

| Check | Comparado con | Cuantizacion | KL medio | Retencion | Perplejidad | Fecha |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | F16 | 0,00104 | 99,9 % | −0,1 % | 2026-10-23 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 710.656 KB medidos (unos 694 MB) en la configuracion evaluada por TPN Workbench.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-day-c-1207-v1-w3 | 134,5 M | no disponible | no disponible | GGUF F16 | Cuantizacion de SmolLM2-135M-Instruct |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible en la informacion | no disponible en la informacion | safetensors | Modelo base original |
| SmolLM2-360M-Instruct | 360 M | no disponible en la informacion | no disponible en la informacion | safetensors | Version mayor de la misma familia, mas capacidad |
| Qwen2.5-0.5B-Instruct | 500 M | no disponible en la informacion | no disponible en la informacion | safetensors | Alternativa de mayor tamano en la misma franja |

Los datos de contexto y licencia de los modelos comparados no se han verificado en la informacion proporcionada; se indican como no disponibles para evitar inventar valores.

## Limitaciones y advertencias

- Modelo de 135M de parametros: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparacion con modelos de mayor tamano.
- Riesgo elevado de alucinacion en preguntas factuales, inherente a su escala.
- Licencia no especificada en la ficha de Hugging Face; es imprescindible verificar los terminos del modelo base (SmolLM2-135M-Instruct) antes de cualquier uso comercial.
- Idiomas soportados no declarados; el comportamiento multilingue dependera del modelo base.
- Longitud de contexto no documentada en la informacion disponible.
- El artefacto es una cuantizacion F16 de un modelo existente, no una mejora; no debe esperarse un rendimiento superior al de SmolLM2-135M-Instruct.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- El benchmark Fluid Knowledge (1,6 en 0-shot) es un unico dato y no permite conclusiones generales sobre calidad.

## Enlaces

- Hugging Face: https://huggingface.co/artao/tpn-koth-day-c-1207-v1-w3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de origen de la conversion: https://huggingface.co/artao/c48-3bb3-f16
- Plataforma de evaluacion: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench: https://huggingface.co/models?other=tpn-workbench
