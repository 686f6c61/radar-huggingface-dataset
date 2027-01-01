# ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-2B-abliterated-GGUF es la distribucion en formato GGUF, cuantizada por ggufvault, del modelo Huihui-Qwen3.5-2B-abliterated, una version "abliterated" (sin las direcciones de rechazo del modelo original) de Qwen/Qwen3.5-2B. El paquete incluye ficheros de cuantizacion estatica K-Quant generados con llama.cpp (Q6_K, Q5_K_M y Q4_K_M) y un proyector multimodal (mmproj) para vision, listo para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo es multimodal de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration, alrededor de 2.000 millones de parametros (1.942.653.248 segun los metadatos del Hub; la model card del cuantizador indica 2,27B) y plantilla de chat ChatML preparada para razonamiento y tool calling. La cuantizacion lo hace viable en GPU de consumo y en CPU, con un repositorio de 5,1 GB que agrupa todas las variantes.

Su relevancia practica radica en que combina multimodalidad, function calling y ejecucion local sin censura en un tamano pequeno, lo que facilita prototipos de vision-lenguaje, agentes locales y despliegues en entornos con recursos limitados. La licencia Apache 2.0 permite uso comercial, aunque conviene revisar las advertencias sobre el proceso de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 1.942.653.248 (metadatos Hub); 2,27B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (tambien Q8_0 en el proceso de conversion); variantes IQ4_NL, IQ4_XS, IQ3_M en el repositorio i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) con proyector mmproj para vision |

## Arquitectura y entrenamiento

El modelo corresponde a la familia Qwen3.5, con arquitectura Qwen3_5ForConditionalGeneration orientada a generacion multimodal (entrada de imagen y texto) y una plantilla ChatML con soporte de razonamiento previo ("Thinking-Ready") y tool calling. El proceso de abliteration de huihui-ai modifica los pesos del modelo base para eliminar las direcciones de activacion asociadas a rechazo, lo que produce una variante "uncensored".

Esta repositorio no contiene entrenamiento propio: es una conversion a GGUF mediante llama.cpp con cuantizacion K-Quant estatica. La calibracion del proceso de cuantizacion utiliza el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, elegido para estratificar chat multi-turno, tool calling, razonamiento matematico y codigo. No se dispone de datos sobre volumen de tokens de entrenamiento, mezcla del dataset ni tecnicas de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes y generacion de texto a partir de ellas (pipeline image-text-to-text, con proyector mmproj y tokens especiales de vision).
- Soporte de tool calling / function calling mediante bloques `<tool_call>` y definiciones de herramientas en el prompt del sistema.
- Plantilla preparada para razonamiento tipo modo thinking (etiquetas think), heredada del modelo base.
- Capacidades de codigo y matematicas derivadas de Qwen3.5 y reforzadas en la calibracion (GSM8K y Python code instructions).
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Cobertura multilingue no documentada de forma explicita en esta ficha (no disponible).

## Casos de uso

- Asistente local de vision-lenguaje: el modelo puede recibir una imagen y describir su contenido o responder preguntas sobre ella, gracias al proyector mmproj y al formato de tokens de vision, en portatiles o estaciones con GPU de consumo.
- Atencion al cliente con tool calling: integrado en un servidor Ollama, gestiona conversaciones multi-turno y emite llamadas a funciones para consultas de stock, estado de pedidos o agendamiento, gracias al soporte de `<tool_call>` en la plantilla.
- Agente local para automatizacion de tareas: encadenar varias llamadas a herramientas (busqueda, lectura de ficheros, escritura) en pipelines de un solo usuario con requisitos de privacidad, al ejecutarse sin salida a la nube.
- Prototipado de asistentes sin censura: escenarios de investigacion sobre robustez, red teaming o generacion de contenido sensible en los que las politicas de rechazo del modelo base son un obstaculo, con la advertencia de licencia y etica correspondiente.
- Procesamiento de codigo en entornos aislados: su entrenamiento de calibracion incluye instrucciones de Python, adecuado para sugerir fragmentos o explicar codigo en editores con extensiones que hablan con llama.cpp.
- OCR y extraccion de datos de imagenes: en documentos pequenos, facturas o capturas, el modelo puede extraer texto estructurado y convertirlo a JSON mediante tool calling.
- Educacion y tutoria matematica: razonamiento con el modo thinking y datos GSM8K en la calibracion, util para resolver problemas paso a paso en un cuaderno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,5 GB para Q4_K_M, 1,9 GB para Q5_K_M y 2,5 GB para Q6_K (calculos aproximados a partir de los parametros y bits por peso, sin contar el proyector mmproj ni el contexto KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060, RTX 4090 o superiores; tambien A10, L4 o A100/H100 si se ejecuta en servidor, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 4 GB o mas de VRAM; tambien en CPU con AVX2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja compatible con `--jinja`.
- Latencia y throughput: no disponibles; en GPU de consumo, un modelo de ~2B cuantizado a Q4_K_M suele producir decenas de tokens por segundo, pero no hay cifras publicadas para esta conversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-2B-abliterated-GGUF | ~1,94-2,27B | no disponible | imagen + texto | Apache 2.0 | disponible en HF |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | imagen + texto | Apache 2.0 | disponible en HF |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated (sin cuantizar) | ~2B | no disponible | imagen + texto | Apache 2.0 | disponible en HF |
| ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF | ~2B | no disponible | imagen + texto | Apache 2.0 | disponible en HF |

Las cuatro variantes comparten arquitectura y tamano; las diferencias son el formato de cuantizacion (K-Quant estatica frente a i-quants con iMatrix), el grado de censura (abilitar frente a no abliterar) y el formato de pesos (GGUF frente a safetensors). No se han encontrado datos de rendimiento comparativos en la informacion disponible.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo del modelo: puede producir contenido sensible, inapropiado o inseguro sin filtros efectivos. Requiere moderacion externa en produccion.
- Riesgo de alucinacion: como cualquier modelo de ~2B, tiende a inventar datos y a perder precision en contextos largos.
- Multimodalidad con modelo pequeno: la calidad de las descripciones de imagen y OCR sera inferior a la de modelos de mayor tamano o especializados.
- Contexto: la longitud maxima no esta documentada en la model card; conviene validarla antes de disenar flujos que dependan de ventanas grandes.
- Idiomas: no se documenta la cobertura linguistica; el rendimiento fuera de ingles y chino no esta verificado.
- Cuantizacion: las variantes Q4_K_M y Q5_K_M introducen perdida de precision frente a los pesos originales en safetensors; la cuantizacion Q6_K es la mas fiel de las ofrecidas.
- Licencia: Apache 2.0 permite uso comercial, pero el uso de una variante abliterated para generar contenido danino puede vulnerar politicas de las plataformas de despliegue y no exime de responsabilidad legal.
- La model card no incluye avisos de seguridad especificos de la variante abliterated; no hay garantia de mantenimiento ni de soporte por parte del autor de la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante i-quants: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
