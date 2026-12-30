# ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-GGUF

## Resumen
Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-GGUF es la version cuantizada en formato GGUF (Q6_K) del modelo multimodal de 11,96B de parametros huihui-ai/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated, derivado a su vez de yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1. La cuantizacion la ha publicado ggufvault, un repositorio dedicado a convertir modelos a llama.cpp para su ejecucion local en Ollama, LM Studio, Jan, Open WebUI y la propia CLI de llama.cpp.

El modelo original sigue la arquitectura Gemma4UnifiedForConditionalGeneration (gemma4_unified) de la familia Gemma 4 y esta especializado en generacion de codigo y razonamiento, segun los tags del repositorio (coding, reasoning, thinking, code). Ademas incorpora soporte de vision mediante el formato mmproj, adecuado para tareas de image-text-to-text. El sufijo abliterated indica que la variante de huihui-ai ha eliminado la capa de rechazo de seguridad del modelo original, segun el tag uncensored.

Su relevancia practica reside en que ofrece un modelo multimodal de aproximadamente 12B en un formato listo para consumir por llama.cpp con peso de 10,2 GB en el repo, lo que permite su despliegue en hardware local con cuantizacion K-quant sin necesidad de pipelinas propietarias. No se han publicado datos de contexto maximo, idiomas soportados ni evaluaciones de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified), transformador multimodal con codificador visual |
| Parametros totales | 11.907.350.576 (aproximadamente 11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (esta publicacion); Q8_0, Q6_K, Q5_K_M y Q4_K_M (metodo static K-quant empleado por ggufvault); variantes iQuant IQ4_NL, IQ4_XS e IQ3_M en el repo i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento
La arquitectura declarada es Gemma4UnifiedForConditionalGeneration, bajo el identificador interno gemma4_unified, perteneciente a la familia Gemma 4. Segun los tags, el modelo es multimodal: admite entradas de imagen codificadas mediante un proyector mmproj y tiene pipeline image-text-to-text. El modelo incluye etiquetas think en el chat template copiado de yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1, lo que indica soporte de modo pensamiento en avisos y turnos del template.

La cuantizacion fue generada con llama.cpp en formato static K-Quant. La calibracion usa el corpus bartowski_v6 (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion exacta del dataset original ni si se aplico RLHF o DPO. El chat template es Gemma 4 Turn Format (17.466 caracteres, compatible con --jinja) y los defaults de muestreo del generation_config.json son temperature=1.0, top_p=0.95 y top_k=64.

## Capacidades
- Generacion de texto y razonamiento en modo pensamiento, indicado por los tags reasoning, thinking y code.
- Generacion de codigo y asistencia de programacion, segun los tags coding y code.
- Procesamiento multimodal image-to-text mediante el proyector mmproj y la tarea image-text-to-text.
- Compatibilidad con function/tool calling dentro del corpus de calibracion y del chat template con formato de parametros.
- Conversaciones multi-turno con plantilla de chat Gemma 4 Turn Format (system, user, model).
- Edicion abliterated, es decir, sin capa de rechazo de seguridad del modelo base, segun el tag uncensored.
- Compatible con endpoints y runtimes indicados: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Asistente de programacion local: el modelo puede completar y revisar codigo sin salir de la maquina, usando su especializacion en codigo y el formato de chat con tool calling, con 10,2 GB de repo y una sola cuantizacion Q6_K lista para llama.cpp.
- Revision de capturas y diagramas en pipelines de desarrollo: al ser multimodal con soporte mmproj, puede describir imagenes y extraer informacion de capturas de errores o diagramas tecnicos en un flujo image-text-to-text.
- Generacion guiada por herramientas: el template incluye format_parameters y el corpus de calibracion esta orientado a tool calling, lo que permite integrarlo en flujos donde el modelo emite llamadas a funciones a partir de la descripcion de los parametros.
- Prototipado de agentes locales con razonamiento: el modo pensamiento y las etiquetas think habilitan cadenas de razonamiento multi-paso para tareas de matematica y resolucion de problemas antes de responder.
- Despliegue en Ollama o LM Studio para uso personal: el repo esta marcado como compatible con Ollama y LM Studio, lo que permite arrancar el modelo con un comando y mantener el contexto en local.
- Evaluacion de comportamiento de modelos abliterated: para investigadores interesados en medir diferencias entre un modelo con rechazo y su variante abliterated, esta cuantizacion ofrece una version ejecutable en llama.cpp sin dependencias de GPU de centro de datos.
- Integracion con Open WebUI y Jan como interfaz conversacional sobre un backend llama.cpp, gracias a la disponibilidad de GGUF y chat template con --jinja.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no se indica de forma explicita; el repo ocupa 10,2 GB en total, lo que sugiere que la variante Q6_K ocupa alrededor de 9-10 GB de pesos y requiere algo mas de VRAM para el contexto y el proyector visual.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmado en la informacion; por tamano, cabria esperar ejecucion en GPU con 12 GB o mas con cuantizacion Q4, pero no se declara explicitamente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun el README y los tags.
- Latencia y throughput estimados: no disponible.
- Existe un repositorio iQuant adicional (ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-i1-GGUF) con IQ4_NL, IQ4_XS e IQ3_M para escenarios con menos VRAM.

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de modelos comparables con datos verificables de parametros, contexto, rendimiento y licencia. Por tanto, la comparativa detallada no esta disponible.

## Limitaciones y advertencias
- Naturaleza abliterated: el modelo base ha sido modificado para eliminar capas de rechazo; puede generar contenido inapropiado o no filtrado, lo que exige moderacion adicional en producción.
- Riesgo de alucinacion: no se proporcionan evaluaciones de fidelidad; un modelo de 12B suele alucinar en tareas de razonamiento largo y codigo complejo.
- Contexto maximo no declarado: no se conoce la longitud de contexto, por lo que no debe asumirse ventana larga en producción sin verificar el config del modelo base.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; conviene asumir que el rendimiento es mejor en ingles por el dataset del modelo base.
- Licencia apache-2.0 declarada por el publicador de la cuantizacion, pero conviene verificar que el modelo base original y el linaje yuxinlu1 no impongan condiciones adicionales antes de uso comercial.
- La cuantizacion Q6_K introduce perdida frente a los pesos originales; para benchmarks de referencia debe usarse el modelo base original en precision completa.
- El repositorio tiene 856 descargas y 0 likes en el momento de la ficha, y fue creado el 2026-12-27: disponibilidad e soporte de la comunidad muy limitados.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-GGUF
- Repositorio iQuant alternativo: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated
- Linaje original: https://huggingface.co/yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
