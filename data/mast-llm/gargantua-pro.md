# Mast-LLM/Gargantua-Pro

## Resumen

Gargantua Pro es un modelo de lenguaje de 11.907.350.576 parametros (aproximadamente 12B) desarrollado por Mast-LLM como fine-tuning de google/gemma-4-12b-it. Forma parte del asistente openTARS y esta disenado especificamente para tareas de agente: planificar pasos, invocar herramientas, verificar resultados e iterar hasta completar el objetivo. Utiliza las mismas 19 herramientas que Gargantua 2, pero sobre una base de mayor tamano, lo que le permite sostener tareas mas largas y complejas.

El modelo se distribuye unicamente en formato GGUF (cuantizacion Q4_K_M, 7,4 GB) bajo licencia Apache-2.0, lo que facilita su despliegue local con llama.cpp u Ollama. La model card indica que funciona con una GPU de aproximadamente 8 GB de VRAM o con suficiente RAM en CPU. Esta orientado a los idiomas portugues e ingles.

Su relevancia actual radica en la combinacion de un modelo base moderno (Gemma 4 12B) con un fine-tuning centrado en tool-use y razonamiento multi-paso, empaquetado para ejecucion local en hardware de consumo. Es la primera release del proyecto y, segun el autor, aun no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12b-it); detalles no disponibles |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors referenciados en metadatos del repo |

## Arquitectura y entrenamiento

Gargantua Pro se construye sobre google/gemma-4-12b-it, un transformer de aproximadamente 12B parametros. Mast-LLM ha realizado un fine-tuning sobre datos propios de tool-use para el asistente openTARS. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no esta en la arquitectura, sino en el ajuste funcional: el modelo integra de forma nativa el renderizador y el parser `gemma4` en llama.cpp y Ollama, lo que permite el ciclo completo de planificacion, llamada a herramienta e interpretacion del resultado. El modelo esta pensado para operar con las 19 herramientas que openTARS inyecta en cada peticion, y la temperatura recomendada en el ejemplo de uso es 0,1, lo que sugiere un diseno orientado a la precision en la seleccion de herramientas mas que a la creatividad.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Tool calling / function calling mediante la API estandar de Ollama, con soporte de 19 herramientas.
- Razonamiento multi-paso y comportamiento de agente: planificar, ejecutar, comprobar y continuar.
- Integracion nativa con el renderizador y parser `gemma4` de llama.cpp y Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de codigo, matematicas o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de agente local: el modelo puede orquestar las 19 herramientas de openTARS en tareas de varios pasos, verificando el resultado de cada llamada antes de continuar, gracias a su fine-tuning especifico en tool-use.
- Automatizacion de tareas de escritorio o linea de comandos: al ejecutarse en Ollama con unos 8 GB de VRAM, puede desplegarse en estaciones de trabajo para encadenar acciones sobre el sistema mediante herramientas.
- Atencion al cliente en portugues e ingles: su soporte bilingue y su capacidad conversacional permiten gestionar dialogos multi-turno en ambos idiomas.
- Prototipado de agentes en local: desarrolladores que quieran probar flujos de tool calling sin depender de APIs en la nube pueden usar el GGUF Q4_K_M en llama.cpp.
- Integracion en pipelines de automatizacion: la compatibilidad con endpoints y la API de Ollama permiten conectarlo a servicios existentes que esperen un endpoint compatible con OpenAI.
- Investigacion sobre fine-tuning para agentes: al estar bajo Apache-2.0 y derivar de Gemma 4 12B, sirve como punto de partida reproducible para experimentos de ajuste en tool-use.
- Despliegue en hardware de consumo: con 7,4 GB en Q4_K_M, cabe en GPUs de gama media y en equipos con RAM suficiente para inferencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente en la model card que aun no ha publicado cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para el GGUF Q4_K_M (7,4 GB de pesos mas overhead de contexto).
- GPU recomendadas: no disponibles de forma explicita; por el perfil de memoria, encajan GPUs con 8 GB o mas (por ejemplo, RTX 3060 Ti/4060 Ti de 8 GB, RTX 4070/4080, A100, H100).
- Cabe en GPU de consumo: si, en modelos con al menos 8 GB de VRAM; alternativa en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp y Ollama (renderizador y parser `gemma4` integrados). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gargantua Pro | ~12B | no disponible | Apache-2.0 | GGUF Q4_K_M | Fine-tuning de Gemma 4 12B para tool-use; sin benchmarks publicados |
| google/gemma-4-12b-it | ~12B | no disponible | Apache-2.0 | no disponible en la informacion | Modelo base; capacidades generales, sin ajuste especifico de agente |
| Gargantua 2 | no disponible | no disponible | no disponible | no disponible | Version anterior del mismo proyecto; mismas 19 herramientas, base menor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real en tareas de agente no esta cuantificado.
- Idiomas limitados a portugues e ingles; el castellano no figura entre los idiomas soportados.
- Longitud de contexto no documentada, lo que dificulta planificar tareas con historiales largos.
- Unica cuantizacion publicada (Q4_K_M); no hay versiones de mayor o menor precision.
- Es la primera release del proyecto; puede presentar inestabilidad en flujos de agente complejos.
- Riesgo de alucinacion y de seleccion incorrecta de herramientas inherente a los modelos fine-tuned para tool-use, agravado por la ausencia de evaluacion publica.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 12B y de los datos de fine-tuning.
- La temperatura recomendada de 0,1 sugiere que valores mas altos pueden degradar la precision en la llamada a herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/Mast-LLM/Gargantua-Pro
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Perfil del autor: https://huggingface.co/Mast-LLM
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
