# brukted/matgraph

## Resumen

matgraph es un adaptador LoRA publicado por el usuario brukted sobre el modelo base Qwen/Qwen3.5-4B, orientado a una tarea muy concreta: leer entre una y tres fotografias de una superficie y generar un grafo de material procedural escrito en el lenguaje matgraph. No es un modelo generalista, sino un fine-tuning especializado que combina el codificador de vision del modelo base con la generacion de codigo estructurado para materiales.

El adaptador tiene rango 64 y alpha 128, se aplica tanto al modelo de lenguaje como al codificador de vision e incluye un vision merger reentrenado por completo. El repositorio ocupa 0,6 GB y el archivo principal de pesos del adaptador pesa 613 MB. La licencia es Apache 2.0, heredada del modelo base Qwen3.5-4B de Alibaba Cloud.

Su relevancia es acotada pero clara para quien trabaje en pipelines de materiales procedurales: permite pasar de fotos de una superficie a un grafo reproducible en lugar de escribir el material a mano. El prompt esta fijado por el autor, el modo thinking esta desactivado y no se entrenaron otros prompts, lo que limita su uso fuera del flujo previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; adaptador en el modelo de lenguaje y en el codificador de vision, con vision merger reentrenado |
| Parametros totales | No disponible (el adaptador pesa 613 MB; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona la posibilidad de generar GGUF mediante `matgraph.to_gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), configuracion PEFT en `adapter_config.json`; exportacion a GGUF documentada |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 montado sobre Qwen3.5-4B. El adaptador afecta al modelo de lenguaje y al codificador de vision, y ademas se reentrena por completo el vision merger que conecta ambas partes. El pipeline declarado es image-text-to-text, con etiquetas de procedural-materials y lora. El prompt de inferencia es fijo (`recreate_messages` en `matgraph/model.py`) y el modo thinking esta desactivado; el autor indica que no se entrenaron otros prompts.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es el propio esquema de adaptacion: LoRA conjunto sobre lenguaje y vision mas un merger reentrenado, pensado para que el modelo traduzca imagenes de superficies a grafos de material procedurales en el lenguaje matgraph.

## Capacidades

- Generacion de grafos de material procedural en el lenguaje matgraph a partir de una a tres fotografias de una superficie.
- Comprension de imagen combinada con generacion de texto estructurado (pipeline image-text-to-text).
- Razonamiento multimodal limitado al dominio de materiales procedurales.
- Modo thinking desactivado de forma fija en el prompt de entrenamiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Otras capacidades especiales (audio, vision general fuera de superficies): no disponibles.

## Casos de uso

- Reconstruccion de materiales para motores de render: el usuario fotografia una superficie (madera, piedra, tela) y el modelo devuelve un grafo matgraph que puede importarse en el motor para regenerar el material de forma parametrica.
- Prototipado rapido de bibliotecas de materiales: a partir de un catalogo de fotos de referencia se generan grafos base que despues se ajustan a mano, reduciendo el tiempo de autoria inicial.
- Pipelines de conversion de assets: integrar el adaptador en un script que reciba fotos de un cliente y produzca grafos matgraph listos para revision, usando `matgraph.generate` que fusiona el adaptador antes de inferir.
- Generacion de variaciones controladas: al ser un grafo procedural, pequenos cambios en los parametros del grafo permiten obtener variantes de un material sin volver a fotografiar la superficie.
- Documentacion tecnica de materiales: generar una representacion legible y versionable del material que acompanie a las texturas en un repositorio.
- Despliegue en local con llama.cpp: exportando el adaptador a GGUF con `matgraph.to_gguf`, se puede ejecutar la inferencia en equipos sin GPU dedicada para lotes pequenos de superficies.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite al README principal del repositorio de GitHub para consultar resultados y debilidades conocidas, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 613 MB y debe sumarse a los requisitos del modelo base Qwen3.5-4B, que no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 4B sugiere que podria caber en GPU de consumo con cuantizacion, pero no hay datos confirmados en la informacion.
- Opciones de despliegue: PEFT para cargar el adaptador; vLLM no puede cargar la parte de vision de un LoRA, por lo que hay que fusionar el adaptador primero (lo hace `matgraph.generate`); llama.cpp mediante exportacion a GGUF con `matgraph.to_gguf`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores multimodal a grafo procedural) en la informacion disponible.

## Limitaciones y advertencias

- El prompt esta fijado por el autor y no se entrenaron otros prompts; usar una plantilla distinta puede degradar la salida.
- El modo thinking esta desactivado de forma fija.
- vLLM no carga la parte de vision de un LoRA: es obligatorio fusionar el adaptador antes de servir el modelo con ese backend.
- El modelo esta especializado en superficies y en el lenguaje matgraph; no es un asistente multimodal generalista.
- No hay informacion sobre sesgos, tasa de alucinacion ni cobertura idiomatica.
- El autor remite a su README para debilidades conocidas, que no se detallan en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia Apache 2.0 de Alibaba Cloud que debe respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/brukted/matgraph
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio principal: https://github.com/brukted/matgraph#readme
- Codigo del prompt y generacion: https://github.com/brukted/matgraph/blob/main/matgraph/model.py
- Exportacion a GGUF: https://github.com/brukted/matgraph/blob/main/matgraph/to_gguf.py
- Licencia: https://huggingface.co/brukted/matgraph/blob/main/LICENSE
