# goldnode/gemma-4-E2B-it-gnde-GGUF

## Resumen

`goldnode/gemma-4-E2B-it-gnde-GGUF` es una coleccion de cuantizaciones GGUF del modelo `google/gemma-4-E2B-it`, publicada por el usuario goldnode. No es un fine-tune: los pesos se derivan directamente del modelo original en precision completa, con el objetivo de reducir el tamano del archivo manteniendo la mayor fidelidad posible al modelo de referencia. El repositorio ofrece dos variantes, `Q3_K_M` (2,84 GB) y `Q4_K_M` (3,35 GB), pensadas para tarjetas graficas de 3 y 4 GB respectivamente, y tambien para ejecucion en CPU.

La propuesta diferencial es el metodo de cuantizacion "gnde", que selecciona los formatos por medicion especifica para cada modelo y tamano en lugar de aplicar reglas fijas. Segun la model card, esto produce archivos mas pequenos que la cuantizacion estandar del mismo nombre y con menor divergencia KL respecto al modelo original: el `Q3_K_M` gnde (2,84 GB) queda mas cerca del original que el `Q4_K_M` estandar (3,43 GB).

El modelo base pertenece a la familia Gemma 4 de Google, en su variante E2B instruct, con aproximadamente 4.647 millones de parametros segun los metadatos del Hub. La licencia declarada es Apache 2.0. El repositorio acumula 738 descargas y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona mediciones a 8k de contexto) |
| Tipos de cuantizacion | Q3_K_M (2,84 GB), Q4_K_M (3,35 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/gemma-4-E2B-it`: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o mecanismo de atencion. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas del modelo original.

Lo que si documenta la model card es el proceso de cuantizacion. Los archivos se generan desde los pesos originales en precision completa mediante un metodo denominado "gnde", que elige los formatos de cuantizacion por medicion para cada modelo y tamano, en lugar de aplicar las reglas fijas estandar. La matriz de importancia (`gemma-4-E2B-it-gnde.imatrix.gguf`) se construyo a partir de los primeros 600 KB de WikiText-103 (Merity et al., CC BY-SA 4.0), lo que indica un flujo de cuantizacion con imatrix (importancia por columna). La evaluacion de fidelidad se realizo contra el modelo en precision completa sobre 120 conversaciones propias del modelo, con ventanas de 512 tokens.

## Capacidades

- Generacion de texto conversacional en modo instruct (etiqueta `conversational` en el Hub).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Ejecucion en CPU: segun la model card, el archivo de 2,84 GB genera 14 tokens por segundo en llama.cpp y 16 en tensrun sobre un Intel i7-10700K de 8 nucleos, con lectura de prompts a unos 450 tokens por segundo.
- Ejecucion en GPU de gama baja: disenado para tarjetas de 3 y 4 GB con contexto de 8k.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistentes conversacionales en equipos sin GPU: el modelo cabe en CPU y genera a 14-16 tokens por segundo en un procesador de 8 nucleos, lo que permite desplegar un chatbot local en portatiles o servidores sin acelerador.
- Inferencia en tarjetas graficas de gama entrada (3-4 GB): el archivo `Q3_K_M` ocupa 2,0 GB de VRAM en contexto de 8k y el `Q4_K_M` 2,2 GB, dejando aproximadamente 1 GB libre para el escritorio en tarjetas de 4 GB.
- Prototipado rapido con Ollama o llama.cpp: la model card proporciona comandos directos (`ollama run hf.co/goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M` y `llama-server -hf ...`), lo que facilita integrar el modelo en flujos de desarrollo sin infraestructura dedicada.
- Aplicaciones de escritorio con LM Studio: cualquier programa compatible con GGUF puede cargar los archivos, adecuado para herramientas locales de generacion de texto en entornos de usuario final.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica metricas de divergencia KL y coincidencia de siguiente token frente a cuantizaciones estandar, util para investigadores que estudian el impacto de la cuantizacion en la fidelidad del modelo.
- Despliegue en entornos con restricciones de memoria: al ser un modelo de unos 4,6 mil millones de parametros cuantizado por debajo de 3,5 GB, encaja en contenedores o dispositivos con presupuesto de memoria reducido donde modelos mayores no caben.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de la cuantizacion frente al modelo en precision completa:

| Archivo | Tamano | Divergencia KL media | Mismo siguiente token | Cuantizacion estandar | Tamano estandar | KL estandar | Mismo token estandar |
|---|---|---|---|---|---|---|---|
| gnde Q3_K_M | 2,84 GB | 0,0187 | 96,1% | Q3_K_M | 3,20 GB | 0,347 | 83,2% |
| gnde Q4_K_M | 3,35 GB | 0,0088 | 97,5% | Q4_K_M | 3,43 GB | 0,084 | 91,8% |

Medido contra el modelo en precision completa sobre 120 conversaciones, con ventanas de 512 tokens.

## Requisitos de hardware

- VRAM estimada: 2,0 GB para `Q3_K_M` y 2,2 GB para `Q4_K_M` en contexto de 8k (medido en llama.cpp y tensrun).
- GPU recomendadas: tarjetas de 3 GB (`Q3_K_M`) o 4 GB (`Q4_K_M`). La model card incluye una tabla de recomendaciones por tamano de GPU de la familia completa Gemma 4 gnde.
- CPU: funciona sin GPU; 14 tokens por segundo en llama.cpp y 16 en tensrun con un Intel i7-10700K de 8 nucleos y 8 hilos, con lectura de prompts a unos 450 tokens por segundo.
- Opciones de despliegue: llama.cpp (`llama-server -hf goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M`), LM Studio, tensrun (`tensrun chat -m goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M --download`) y cualquier programa compatible con GGUF.
- Seleccion por defecto: los programas eligen el archivo `Q4_K_M` cuando no se especifica etiqueta; para el menor hay que pedir `:Q3_K_M`.
- Latencia y throughput: solo se documentan las cifras de CPU indicadas arriba; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano del archivo | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-it-gnde Q3_K_M | 4,65B | 2,84 GB | 8k (medido) | Apache 2.0 | 96,1% mismo token que el original |
| gemma-4-E2B-it-gnde Q4_K_M | 4,65B | 3,35 GB | 8k (medido) | Apache 2.0 | 97,5% mismo token que el original |
| gemma-4-E2B-it Q3_K_M estandar | 4,65B | 3,20 GB | 8k (medido) | Apache 2.0 | 83,2% mismo token que el original |
| gemma-4-E2B-it Q4_K_M estandar | 4,65B | 3,43 GB | 8k (medido) | Apache 2.0 | 91,8% mismo token que el original |

La model card menciona tambien otros modelos de la misma familia gnde para GPU de mayor tamano (E4B, 12B y 26B-A4B), pero no se proporcionan datos comparativos con modelos de otros autores.

## Limitaciones y advertencias

- La informacion sobre capacidades del modelo base (idiomas, razonamiento, tool calling, seguridad) no esta disponible en los datos proporcionados; hay que consultar la model card de `google/gemma-4-E2B-it`.
- La model card advierte de que el comportamiento del modelo, incluidos los guardrails de seguridad originales, es el del modelo base; para otro comportamiento habria que usar fine-tunes de terceros.
- Al tratarse de una cuantizacion, existe perdida de fidelidad respecto al modelo en precision completa: 96,1% de coincidencia de siguiente token en `Q3_K_M` y 97,5% en `Q4_K_M`, con divergencia KL de 0,0187 y 0,0088 respectivamente.
- El metodo gnde solo publica los tamanos que se benefician de la medicion, y los modelos llegan al repositorio algun tiempo despues de su lanzamiento.
- La matriz de importancia se construyo con WikiText-103 (CC BY-SA 4.0); conviene revisar las implicaciones de licencia si se redistribuye el archivo imatrix.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el enlace de licencia de la model card apunta a los terminos de Gemma 4 de Google; conviene verificar ambos documentos antes de un despliegue comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta tensrun: https://github.com/goldnode/tensrun
- Repositorio E4B gnde: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Repositorio 12B gnde: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Repositorio 26B-A4B gnde: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
