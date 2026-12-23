# jmloperaa2830/tomi-qwen3-0.6b-rkllm

## Resumen

`tomi-qwen3-0.6b-rkllm` es una redistribucion del modelo Qwen3 0.6B (version post-entrenada, no la variante Base) en formato `.rkllm` con cuantizacion W8A8, preparado para ejecutarse sobre la NPU integrada en el SoC Rockchip RK3588 mediante el runtime RKLLM. El modelo original lo desarrolla Alibaba Cloud (Qwen) y la conversion al formato propietario de Rockchip corre a cargo de HanzoHuang con RKLLM Toolkit 1.3.1; el repositorio de `jmloperaa2830` redistribuye ese mismo archivo sin modificaciones.

El objetivo es desplegar un asistente conversacional pequeno (0,6 mil millones de parametros) en hardware embebido con NPU, sin GPU dedicada. Segun la model card, lo consume el servicio `tomi_ai_llm` del dispositivo TOMi 8, que lo descarga al instalar el paquete `tomi_model_qwen3_0_6b`. Es relevante porque ejemplifica el patron de llevado de un LLM denso de Qwen3 a aceleracion NPU con cuantizacion de 8 bits en pesos y activaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3 0.6B); no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 0,6 B (segun nombre del modelo y model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens configurados en el uso descrito (`max_context_len` 4096); el archivo de conversion se etiqueta como `8k` |
| Tipos de cuantizacion | W8A8 (8 bits en pesos y activaciones) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | `.rkllm` (runtime RKLLM de Rockchip); archivo `model.rkllm` de 940 472 860 bytes (aprox. 0,9 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3 0.6B en su version post-entrenada, un transformer denso de la familia Qwen3 de Alibaba Cloud. La informacion proporcionada no detalla el numero de capas, dimensiones, regimen de atencion ni el corpus de preentrenamiento; tampoco se especifica si hubo RLHF, DPO u otro metodo de alineamiento en la fase post-entrenado.

La innovacion tecnica relevante en este repositorio no esta en el entrenamiento sino en el empaquetado: conversion a `.rkllm` con RKLLM Toolkit 1.3.1 y cuantizacion W8A8 para ejecutar la inferencia en la NPU del RK3588. El archivo se probo con el runtime RKLLM 1.3.1 (incluido en `tomi_ai_llm` >= 1.0.15) y, segun la model card, no carga con el runtime 1.2.x. La plantilla de chat recomendada es `chatml_nothink`, es decir, ChatML sin la fase de razonamiento de Qwen3, de modo que el modelo responde directamente.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Plantilla ChatML; modo sin fase de razonamiento (`chatml_nothink`) para respuestas directas.
- Generacion acotada a `max_new_tokens` 2048 y contexto de 4096 tokens en la configuracion descrita.
- Ejecucion en NPU RK3588 mediante runtime RKLLM, sin GPU.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo embebido: el modelo se integra en el servicio `tomi_ai_llm` del TOMi 8 y atiende peticiones de texto en espanol o ingles sobre la NPU del RK3588, sin depender de la nube.
- Automatizacion de voz a texto mas LLM en local: combinado con un motor ASR en el mismo SoC, puede generar respuestas breves en un asistente de voz domestico o de kiosco con presupuesto de memoria reducido.
- Clasificacion y resumen de textos cortos en el borde: con 4096 tokens de contexto y 2048 de salida, sirve para etiquetar incidencias, resumir mensajes o extraer campos de formularios en un dispositivo sin conexion.
- Prototipado de aplicaciones RK3588 sin GPU: permite validar pipelines de inferencia en NPU con un modelo de 0,6 B antes de invertir en modelos mayores o en cuantizaciones mas agresivas.
- Generacion de respuestas en asistentes de bajo consumo: al ejecutarse en NPU con W8A8, reduce el consumo frente a inferencia en CPU y evita el trafico de red de APIs externas.
- Educacion y demostraciones de despliegue en NPU: el repositorio documenta la version exacta del runtime (1.3.1) y la plantilla de chat, lo que facilita reproducir el despliegue en placas RK3588.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para la NPU del RK3588. El archivo pesa 940 472 860 bytes (aprox. 0,9 GB), por lo que requiere al menos esa cantidad de memoria accesible para cargar los pesos.
- GPU recomendadas: no aplica; el formato `.rkllm` no esta pensado para GPU convencionales.
- GPU de consumo: no aplica; el destino es la NPU integrada en el Rockchip RK3588.
- Runtime: RKLLM 1.3.1 obligatorio segun la model card; con 1.2.x el archivo no carga.
- Opciones de despliegue: runtime RKLLM sobre RK3588, integrado en el servicio `tomi_ai_llm` (>= 1.0.15) mediante el paquete `tomi_model_qwen3_0_6b`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jmloperaa2830/tomi-qwen3-0.6b-rkllm` | 0,6 B | 4096 tokens en la configuracion descrita | `.rkllm` W8A8 para NPU RK3588 | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3-0.6B` | 0,6 B | no disponible en la informacion proporcionada | Pesos originales de Qwen3 | apache-2.0 | Hugging Face |
| `HanzoHuang/Qwen3-0.6B-RKLLM` | 0,6 B | etiqueta `8k` en el archivo de conversion | `.rkllm` W8A8 para RK3588 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo muy pequeno (0,6 B parametros): la propia model card advierte de que puede equivocarse o inventar datos; hay que verificar la informacion importante.
- Riesgo de alucinacion elevado en tareas de conocimiento factual, matematicas o codigo complejo, coherente con el tamano del modelo.
- Dependencia estricta del runtime: el archivo no carga con RKLLM 1.2.x; requiere RKLLM 1.3.1.
- Contexto limitado a 4096 tokens en la configuracion descrita, aunque el archivo de conversion se etiqueta como `8k`.
- Plantilla `chatml_nothink`: el modelo no usa la fase de razonamiento de Qwen3, por lo que no se beneficia de ese modo de pensamiento.
- Idiomas declarados: espanol e ingles; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache 2.0 heredada del modelo base; el repositorio redistribuye el archivo de HanzoHuang sin cambios y "sin garantias".
- Repositorio con 0 descargas y 0 likes; no hay evidencia publica de validacion independiente del archivo redistribuido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jmloperaa2830/tomi-qwen3-0.6b-rkllm
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Conversion original a RKLLM: https://huggingface.co/HanzoHuang/Qwen3-0.6B-RKLLM
