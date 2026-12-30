# DevDock-AI/Qwen4-35B-A3B-Speedy-RTX50

## Resumen

Qwen4-35B-A3B-Speedy-RTX50 es una cuantizacion en 4 bits del modelo Qwen4-35B-A3B de Qwen, preparada por DevDock-AI para su ejecutarse directamente sobre tarjetas NVIDIA de la serie RTX 50 con 24 GB o mas de VRAM (en la practica, la RTX 5090, tanto de sobremesa como de portatil). El modelo es un MoE de 35.000 millones de parametros totales con unos 3.000 millones activos por token, lo que explica su velocidad de generacion elevada.

La ficha tecnica publicada por el autor declara 840 tokens/s en escritura de un chat, 2,9 s para leer 100.000 tokens y 0,05 s hasta que empieza la siguiente respuesta en una conversacion. El soporte de vision se conserva mediante un modulo `vision.safetensors` de 0,9 GB, y el pipeline declarado es `image-text-to-text`.

Su relevancia ahora radica en que permite ejecutar un MoE de 35B con vision y contexto largo en una unica GPU de consumo RTX 5090, algo que normalmente exigiria descarga parcial a RAM o GPUs de centro de datos. La contrapartida es que los pesos solo los lee Speedy, el runtime propietario de DevDock-AI, y la version 0.8.2 necesaria no estaba publicada en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con modulo de vision; 40 capas de expertos |
| Parametros totales | 35B (nomenclatura 35B-A3B) |
| Parametros activos | 3B (aprox., segun nomenclatura A3B) |
| Longitud de contexto | no disponible de forma explicita; el autor documenta lectura de 100.000 tokens |
| Tipos de cuantizacion | 4 bits en formato propietario (`model-4bit-float.speedy`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors propietarios (`.speedy/`), GGUF compartido para la tabla de grupos de palabras y `vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos: 35B de parametros totales repartidos en 40 capas de expertos (`experts-00 ... 39.safetensors`, 18,1 GB) mas capas densas y la matriz final (`dense.safetensors`, 2,4 GB). Solo unos 3B de parametros se activan por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamano.

La cuantizacion de DevDock-AI no modifica el entrenamiento: el autor indica que la relacion con el modelo base es de cuantizacion (`base_model_relation: quantized`). La innovacion principal es la integracion con el runtime Speedy, que carga los pesos en la GPU y emplea decodificacion especulativa mediante un modelo `drafter.safetensors` de 0,5 GB. El autor no publica detalles sobre datos de entrenamiento, tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde a la model card del modelo base y no esta disponible en los datos proporcionados.

## Capacidades

- Generacion de texto conversacional en espanol e ingles segun el modelo base; idiomas exactos: no disponible.
- Comprension de imagenes y texto (`image-text-to-text`) mediante el modulo de vision de 0,9 GB.
- Generacion de codigo, segun la etiqueta `coding` de la model card.
- Razonamiento y conversacion multi-turno con contexto largo documentado de hasta 100.000 tokens.
- Decodificacion especulativa integrada en el runtime Speedy para acelerar la generacion.
- Tool calling, function calling y uso de agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Analisis de repositorios completos en local: el autor documenta la lectura de 100.000 tokens en 2,9 s, lo que permite pasar al modelo un repositorio de codigo extenso en una sola peticion en lugar de trocearlo en chunks.
- Asistente de codigo en el editor: con 840 tokens/s de generacion y 0,05 s hasta iniciar la respuesta, el modelo es adecuado para autocompletado y refactorizacion interactiva en local sin dependencia de la nube.
- Revision de codigo con capturas de pantalla: la combinacion de vision y codigo permite analizar un error de interfaz junto al archivo fuente que lo provoca.
- Analisis de documentacion con imagenes: manuales, diagramas de arquitectura e informes escaneados pueden enviarse como imagenes y preguntas en texto, gracias al modulo de vision conservado.
- Prototipado de agentes y asistentes conversacionales: el contexto de 100.000 tokens y la baja latencia de primer token facilitan conversaciones con historial extenso y documentos adjuntos.
- Despliegue en estacion de trabajo con privacidad de datos: al ejecutarse integramente en la RTX 5090, el modelo procesa codigo y documentos propietarios sin enviar datos a APIs externas, requisito habitual en entornos regulados.
- Procesamiento de imagenes medicas o tecnicas con texto asociado: la arquitectura imagen-texto permite clasificar y describir capturas con contexto textual, siempre que se validen los sesgos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente publica metricas de rendimiento en inferencia sobre RTX 5090:

| Metrica | Valor | Condicion |
|---|---:|---|
| Velocidad de generacion | 840 tokens/s | escritura, un chat |
| Lectura de contexto | 2,9 s | 100.000 tokens |
| Latencia hasta primera respuesta | 0,05 s | inicio de la siguiente respuesta en un chat |
| VRAM libre requerida | 23,4 GB | en tarjeta de 24 GB o mas |
| RAM del sistema | 32 GB minimo | PC Linux |

No hay comparacion con MMLU, HumanEval, GSM8K ni otros benchmarks publicados por DevDock-AI en esta pagina.

## Requisitos de hardware

- VRAM: 24 GB o mas para cargar toda la cuantizacion en una sola GPU; el modelo pesa 20,6 GB y el autor exige 23,4 GB libres durante la ejecucion.
- GPU recomendadas: NVIDIA RTX 5090 de sobremesa o portatil. No es compatible con RTX 50 de 8, 12 o 16 GB, ni con RTX 20, 30 o 40, ni con Mac en esta version concreta.
- RAM del sistema: 32 GB o mas; sistema operativo Linux (Windows no probado).
- Opciones de despliegue: exclusivamente el runtime Speedy de DevDock-AI, version 0.8.2 o superior (no publicada en el momento de esta ficha). No existe soporte para vLLM, llama.cpp, Ollama ni TGI para estos ficheros `.speedy`.
- Alternativa para tarjetas menores: guias GGUF de unsloth (`unsloth/Qwen4-35B-A3B-GGUF`), con descarga a RAM para tarjetas de 8, 12 y 16 GB.
- Latencia y throughput documentados: 840 tokens/s, 2,9 s para 100.000 tokens y 0,05 s de latencia inicial, medidos en una RTX 5090 con memoria limitada a 24 GB.
- Requisito de instalacion: `./setup.sh --family qwen4`; los ficheros se eligen automaticamente segun el tamano de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad | Runtime |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Speedy-RTX50 (esta ficha) | 35B totales / 3B activos | 100.000 tokens documentados | 840 tokens/s en RTX 5090 | Apache 2.0 | Hugging Face, formato Speedy | Solo Speedy 0.8.2+ |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face | Cualquiera compatible con safetensors/transformers |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face | llama.cpp, Ollama y derivados |
| Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face | Solo Speedy 0.8.2+ |

La principal diferencia frente a las alternativas no es de calidad del modelo, sino de formato y runtime: esta version es la unica construida especificamente para ejecutarse integra en memoria en una RTX 5090 con decodificacion especulativa y vision, mientras que las versiones GGUF cubren tarjetas menores sacrificando la carga completa en GPU.

## Limitaciones y advertencias

- Sesgos: no disponibles en la informacion proporcionada; al tratarse de un modelo general de Qwen, cabe esperar los sesgos tipicos del modelo base.
- Riesgo de alucinacion: no se reportan evaluaciones de fiabilidad; el modelo conversa y describe imagenes, por lo que pueden aparecer afirmaciones incorrectas, especialmente en contenido visual ambiguo.
- Contexto e idioma: el contexto maximo exacto no esta declarado; los idomas soportados no estan disponibles. La capacidad de manejar 100.000 tokens esta documentada en velocidad de lectura, no en calidad de recuperacion.
- Licencia: Apache 2.0, permisiva para uso comercial, pero condicionada al runtime Speedy, cuyas condiciones de uso no se detallan en la informacion disponible.
- Dependencia de version: los ficheros exigen Speedy 0.8.2, que no estaba publicada al redactar esta ficha; versiones anteriores no pueden leerlos.
- Rendimiento no verificado en tarjeta fisica de 24 GB: el autor realizo las pruebas en una RTX 5090 con la memoria limitada por software a 24 GB, no en una tarjeta de 24 GB real.
- Requisito de memoria libre: con menos de 23,4 GB libres en la GPU los ficheros no se han probado; el autor recomienda cerrar juegos y programas que usen la GPU.
- Windows y Mac no soportados o no probados.
- Sin datos de tool calling, agentes ni modo de razonamiento explicito, que pueden ser necesarios en flujos multi-paso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: el ecosistema de la comunidad sobre esta cuantizacion es inexistente, lo que reduce el soporte y la validacion independiente.
- Posible aparicion de etiquetas think en las respuestas si el modelo base las usa; el runtime no documenta filtrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevDock-AI/Qwen4-35B-A3B-Speedy-RTX50
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Speedy: https://github.com/DevDock-AI/Speedy
- Coleccion Speedy models: https://huggingface.co/collections/DevDock-AI/speedy-models-6b33d93d2f203ecc63c45ae1
- Otras cuantizaciones Qwen4-35B-A3B de DevDock-AI: https://huggingface.co/DevDock-AI/models?search=Qwen4-35B-A3B
- Alternativa GGUF (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Version Speedy para RTX 30/40 de 8 a 20 GB: https://huggingface.co/DevDock-AI/Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB
- Pagina de comparacion de GPUs NVIDIA (fuente de las capacidades de memoria citadas): https://www.nvidia.com/en-us/geforce/graphics-cards/compare/
- Pagina de comparacion de portatiles NVIDIA: https://www.nvidia.com/en-us/geforce/laptops/compare/
