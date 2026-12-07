# divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx

## Resumen

Huihui-gemma-4-31B-it-abliterated-4bit-mlx es una conversion a 4 bits en formato MLX del modelo huihui-ai/Huihui-gemma-4-31B-it-abliterated, que a su vez deriva de google/gemma-4-31b-it. La publica el usuario divinetribe, que no es el autor original del modelo ni de la tecnica de abliteracion, sino el responsable de la cuantizacion y empaquetado para Apple Silicon. El objetivo es ejecutar un modelo de aproximadamente 30.700 millones de parametros de forma local en Macs con chip M-series, sin nube ni clave de API.

La relevancia de esta ficha radica en dos factores. Por un lado, la abliteracion elimina la direccion de rechazo de los pesos, de modo que el modelo responde a instrucciones que un modelo instruct estandar rechazaria, manteniendo coherencia en tareas ordinarias. Por otro, la cuantizacion 4-bit afina con grupo de tamano 64 reduce el peso en disco a 17,3 GB, lo que permite cargarlo en equipos con 32 GB de RAM unificada (24 GB para contextos cortos).

El modelo conserva la arquitectura Gemma 4 y la licencia Apache 2.0 declarada en el repo, aunque el modelo base de Google tiene sus propios terminos que conviene revisar. Esta pensado para experimentation local, prototipado de agentes y escenarios donde la privacidad o la ausencia de conectividad son requisitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer decoder-only) |
| Parametros totales | 30.697.345.280 (aproximadamente 30,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (via mlx_lm.convert) |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 (declarada; el modelo base Google Gemma 4 tiene terminos propios) |
| Formato de pesos | MLX safetensors (4 shards, 17,3 GB); no GGUF, no compatible con llama.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4, un transformer decoder-only de la familia Gemma de Google, en su variante de 31B parametros. El modelo original google/gemma-4-31b-it fue entrenado por Google con datos no especificados en la informacion disponible; no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Sobre esa base, huihui-ai aplico la tecnica de abliteracion: ortogonalizar la direccion de rechazo en los pesos para que el modelo no active respuestas de negativa ante instrucciones que el modelo instruct original declinaria.

La contribucion de divinetribe es puramente de cuantizacion y empaquetado: conversion a 4 bits con cuantizacion affine de grupo 64 mediante mlx_lm.convert, empaquetado en 4 shards de safetensors MLX y publicacion con instrucciones de uso para mlx-lm, LM Studio y otros lectores de modelos MLX. No hay innovaciones de atencion, decodificacion especulativa ni cambios arquitectonicos respecto al original.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Respuesta a instrucciones que un modelo instruct estandar rechazaria, gracias a la abliteracion de la direccion de rechazo.
- Razonamiento general y tareas de conocimiento comun heredadas de Gemma 4 31B Instruct.
- Generacion de codigo y matematicas (capacidad heredada del modelo base; no verificada con benchmarks en la informacion disponible).
- Carga nativa en mlx-lm, LM Studio y cualquier runtime que lea modelos MLX.
- Ejecucion 100% on-device en Apple Silicon (M1, M2, M3, M4, M5), sin GPU dedicada ni conexion de red.
- Integracion con el proyecto Claude Code Local a traves de un servidor MLX nativo compatible con la API de Anthropic.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles en esta conversion.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Asistencia conversacional local y privada: el modelo gestiona dialogos multi-turno en un Mac con 32 GB de RAM sin enviar datos a ningun servicio externo, adecuado para entornos con requisitos de confidencialidad.
- Agente de codigo on-device: se integra en Claude Code Local como backend MLX, permitiendo ejecutar tareas de edicion y generacion de codigo en el propio portatil sin coste de API.
- Prototipado de aplicaciones que requieren respuestas sin filtros: util para investigación sobre alineamiento, estudios de robustez o generacion de contenido creativo sin restricciones de rechazo, con la responsabilidad legal que ello implica.
- Evaluacion de tecnicas de abliteracion: sirve como referencia practica para comparar el comportamiento de un modelo abliterado frente a su version instruct original en la misma tarea.
- Inferencia offline en campo: escenarios sin conectividad (laboratorio, viaje, entorno aislado) donde se necesita un modelo de 30B con calidad razonable y no hay acceso a la nube.
- Desarrollo de herramientas para Apple Silicon: banco de pruebas para medir latencia y throughput de modelos 4-bit MLX en distintos chips M-series y tamanos de contexto.
- Generacion de texto en lote con privacidad: procesamiento de documentos sensibles en local sin exponerlos a APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas comparativas frente a otros modelos. Tampoco se documentan latencia ni throughput medidos.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 17,3 GB solo para pesos; se recomiendan 32 GB de RAM unificada para uso general y 24 GB para contextos cortos.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta disenado para Apple Silicon (M1, M2, M3, M4, M5).
- Cabe en consumer hardware: si, en Macs con 32 GB de RAM unificada o superior; en 24 GB solo con contextos cortos.
- Opciones de despliegue: mlx-lm (CLI y API Python), LM Studio, y el servidor MLX de Claude Code Local. No es compatible con llama.cpp, Ollama ni vLLM en su forma actual (formato MLX, no GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-31B-it-abliterated-4bit-mlx (este) | 30,7B | no disponible | MLX safetensors 4-bit | apache-2.0 (base Google Gemma 4) | Hugging Face, MLX |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated | 30,7B (estimado) | no disponible | safetensors sin cuantizar | apache-2.0 (base Google Gemma 4) | Hugging Face |
| google/gemma-4-31b-it | 30,7B (estimado) | no disponible | safetensors | terminos Gemma de Google | Hugging Face |
| Llama 3.3 70B (abliterado MLX, misma coleccion) | 70B | no disponible | MLX safetensors | Llama license | Hugging Face, MLX |

La comparativa se limita a variantes del mismo linaje porque no se dispone de datos de rendimiento que permitan contrastar con modelos de otros autores.

## Limitaciones y advertencias

- Modelo sin censura: la abliteracion elimina la direccion de rechazo, por lo que puede generar contenido que un modelo instruct estandar declinaria. El usuario es responsable del uso y del cumplimiento legal.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo de lenguaje, puede inventar hechos, especialmente en dominios especializados.
- Idioma: la model card solo declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; conviene probarla antes de asumir ventanas largas.
- Licencia: el repo declara apache-2.0, pero el modelo base google/gemma-4-31b-it tiene terminos propios de Google que pueden imponer restricciones adicionales al uso comercial. Revisar antes de desplegar en produccion.
- Compatibilidad: formato MLX exclusivo; no se puede cargar en llama.cpp, Ollama, vLLM ni TGI. Requiere hardware Apple Silicon.
- Requisitos de memoria: 17,3 GB de pesos mas overhead de contexto; en Macs de 24 GB el contexto practico es limitado.
- Sin benchmarks: no hay evidencia publicada de calidad frente al modelo original ni frente a alternativas.
- Mantenimiento: es una conversion de un tercero (divinetribe), no del autor original del modelo; la calidad del empaquetado y las actualizaciones dependen de ese mantenedor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-31b-it
- Coleccion Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
