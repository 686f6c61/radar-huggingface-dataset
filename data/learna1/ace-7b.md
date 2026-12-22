# learna1/ace-7b

## Resumen

Ace 7B es un ajuste fino por LoRA de Qwen2.5-7B-Instruct (Alibaba Cloud) en su version MLX de 4 bits, desarrollado por learna1 para su uso en la plataforma NexsusLLM. No se trata de un modelo entrenado desde cero: hereda la practica totalidad de sus capacidades del modelo base y anade un entrenamiento ligero orientado a resumen de documentos y conversacion en turco. Su proposito es ofrecer un asistente en turco que se ejecute integramente en local sobre Apple Silicon mediante la libreria mlx-lm.

El modelo se distribuye en formato MLX cuantizado a 4 bits, con un tamano de repositorio de 4,3 GB, lo que permite su ejecucion en Macs con memoria unificada moderada sin depender de servicios en la nube. Declara soporte para turco e ingles y una ventana de contexto de 32.768 tokens en el modelo, reducida a 8.192 tokens en el despliegue de NexsusLLM.

Su relevancia actual es limitada pero concreta: cubre un nicho poco atendido, el de modelos de chat y resumen en turco listos para ejecucion local en hardware Apple, con licencia Apache-2.0 que permite uso comercial. No obstante, el autor no ha publicado evaluaciones independientes, por lo que su calidad debe validarse en el caso de uso concreto antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2, clase 7B (transformer decoder-only) |
| Parametros totales | 7B (clase, segun el modelo base Qwen2.5-7B-Instruct; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (8.192 tokens en NexsusLLM) |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 4 bits, aproximadamente 4,3 GB |

## Arquitectura y entrenamiento

Ace 7B parte de Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2 con 7.000 millones de parametros, y aplica sobre su version MLX de 4 bits un ajuste fino LoRA de pequena escala con ejemplos de resumen en turco. El autor indica explicitamente que el modelo no se entreno desde cero y que la mayor parte de sus habilidades provienen del modelo base. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste.

La innovacion tecnica relevante no esta en la arquitectura sino en el formato de despliegue: la cuantizacion a 4 bits en MLX reduce el peso a unos 4,3 GB y permite inferencia local en Apple Silicon con memoria unificada. El pipeline de uso se apoya en mlx-lm, que ofrece generacion por linea de comandos, API de Python y un servidor local compatible con la API de OpenAI. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en turco e ingles, orientada a chat multi-turno mediante plantilla de chat.
- Resumen de documentos, capacidad sobre la que se realizo el ajuste LoRA.
- Razonamiento general y conocimiento factual heredados de Qwen2.5-7B-Instruct.
- Generacion de codigo y resolucion de problemas matematicos basicos, tambien heredados del base.
- Soporte de tool calling y function calling segun las capacidades del modelo base Qwen2.5-7B-Instruct.
- Ejecucion local completa en Apple Silicon mediante mlx-lm, sin conexion a servicios externos.
- Servidor local compatible con la API de OpenAI mediante `mlx_lm.server`.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Resumen de documentos en turco: el modelo se ajusto especificamente con ejemplos de resumen, por lo que puede condensar articulos, informes o correos en turco con prompts del tipo "resume este texto". Es adecuado por su entrenamiento especifico y su ventana de 32.768 tokens.
- Asistente de chat local en Mac: mediante mlx-lm o el servidor compatible con OpenAI, se puede integrar en aplicaciones de escritorio que requieran privacidad total, ya que la inferencia ocurre en el dispositivo sin enviar datos a la nube.
- Atencion al cliente en turco: conversaciones multi-turno con contexto de hasta 8.192 tokens en el despliegue de NexsusLLM, suficiente para gestionar historiales de soporte de varias interacciones.
- Procesamiento de texto en pipelines internos: el servidor local con API compatible con OpenAI permite sustituir llamadas a APIs externas en tareas de generacion y resumen por un endpoint propio en la red local.
- Prototipado rapido de aplicaciones en turco: desarrolladores que necesiten validar un flujo de chat o resumen en turco pueden desplegarlo en minutos con `mlx_lm.generate` o la API de Python.
- Traduccion y reformulacion ingles-turco: el soporte bilingue permite tareas basicas de traduccion y reescritura entre ambos idiomas, aunque sin garantias de calidad equivalentes a modelos especializados.
- Educacion y demostraciones offline: al ejecutarse sin conexion, es util en entornos con restricciones de red o para talleres donde se quiera mostrar inferencia local en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha realizado ninguna prueba de comparacion independiente.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,3 GB de pesos en 4 bits; se recomienda al menos 8 GB de memoria unificada para cargar el modelo y gestionar el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (Mac con chip M1 o posterior y 8 GB o mas). No es un formato pensado para GPU NVIDIA; para esas plataformas habria que usar el modelo base Qwen2.5-7B-Instruct en otro formato.
- Cabe en hardware de consumo: si, en Macs con Apple Silicon y 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (linea de comandos, API de Python y `mlx_lm.server` con API compatible con OpenAI). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ace 7B | 7B (clase) | 32.768 tokens | MLX 4 bits | Apache-2.0 | Ajuste LoRA de Qwen2.5-7B-Instruct para turco; sin benchmarks |
| Qwen2.5-7B-Instruct | 7B | 32.768 tokens (hasta 128K en variantes) | safetensors, GGUF, MLX | Apache-2.0 | Modelo base; capacidades generales sin especializacion en turco |
| Qwen2.5-7B-Instruct-4bit (MLX) | 7B | 32.768 tokens | MLX 4 bits | Apache-2.0 | Version cuantizada del base; Ace 7B deriva de esta |
| Modelos turcos especificos (p. ej. familia Trendyol) | variable | no disponible | safetensors, GGUF | variable | Alternativas orientadas a turco; datos no verificados en esta ficha |

La comparativa directa mas relevante es con su propio modelo base: Ace 7B anade un ajuste ligero para resumen en turco, pero no supera al base en capacidades generales y carece de evaluaciones que cuantifiquen la mejora.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte de que el modelo puede dar informacion incorrecta o desactualizada y recomienda verificar las respuestas en temas importantes.
- No apto para decisiones medicas, legales o financieras, segun la propia model card.
- Ausencia de benchmarks independientes: no hay datos que respalden el rendimiento en tareas concretas.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- Contexto reducido a 8.192 tokens en el despliegue de NexsusLLM, frente a los 32.768 del modelo.
- Dependencia del formato MLX: el despliegue esta orientado a Apple Silicon; en otras plataformas conviene usar el modelo base en formato compatible.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-7B-Instruct.
- El ajuste LoRA es de pequena escala y solo con ejemplos de resumen en turco; no hay evidencia de mejoras en otras tareas.
- Recuento de parametros sin verificar y repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learna1/ace-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Version MLX 4 bits del base: https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Plataforma NexsusLLM: https://nexsusllm.com
