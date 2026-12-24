# i2bskn/kannuki-4b-v0.2-GGUF

## Resumen

kannuki-4b-v0.2-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M, 2,8 GB) de kannuki-4b-v0.2, un fine-tune de Qwen3.5-4B desarrollado por i2bskn y orientado a mejorar la robustez frente a prompt injection en japones. El modelo base declara 4.326.350.848 parametros y esta pensado para ejecutarse integramente en CPU, sin GPU, lo que lo convierte en una opcion practica para desplegar un guardrail o un asistente conversacional en japones en entornos de bajos recursos.

Su relevancia actual reside en el enfoque especifico: en lugar de optimizar solo capacidad generativa, el ajuste se centra en resistir ataques de inyeccion indirecta de instrucciones en japones, un vector frecuente cuando el modelo procesa correos, documentos o paginas web que el usuario no controla. La model card reporta una tasa de exito de ataque de 1/300 en su propio conjunto de evaluacion frente a 231/300 de Qwen3.5-4B cuantizado de la misma forma, y 1/60 frente a 38/60 en el conjunto de terceros Japanese Indirect Prompt-Injection Probes v0.1.

La ficha describe la version cuantizada publicada el 16 de diciembre de 2026 y actualizada el 23 de diciembre de 2026, con 366 descargas y licencia Apache-2.0. El entrenamiento y la evaluacion se realizaron con el modo thinking desactivado, por lo que se recomienda desactivarlo tambien en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-4B; conversacional) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; la evaluacion se ejecuta con num_ctx 8192 |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado: kannuki-4b-v0.2-Q4_K_M.gguf, 2,8 GB) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido desde el modelo original con convert_hf_to_gguf.py de llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-4B, por lo que hereda la arquitectura transformer densa de la familia Qwen3.5. La version publicada en este repositorio es unicamente el resultado de la conversion del modelo original a GGUF, primero a f16 con `convert_hf_to_gguf.py` de llama.cpp 1.1.1 (tag `b12977`) y posteriormente a Q4_K_M con `llama-quantize` de la misma version. No se publican en esta model card detalles sobre el dataset de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO; el autor remite a la model card del repositorio original (i2bskn/kannuki-4b-v0.2) para esa informacion.

La innovacion tecnica declarada es el ajuste especifico para robustez frente a prompt injection en japones, incluyendo una evaluacion sobre ataques que no aparecen en los datos de entrenamiento (33/48 de tasa de exito de ataque en Qwen3.5-4B frente a 1/48 en este modelo). El modo thinking se mantuvo desactivado tanto durante el entrenamiento como durante la evaluacion. La entrada es exclusivamente texto: el encoder de vision no esta incluido, por lo que no hay capacidades multimodales.

## Capacidades

- Generacion de texto conversacional en japones, con soporte de roles system/user/assistant mediante la API de chat de llama.cpp u Ollama.
- Resistencia reforzada frente a prompt injection indirecta en japones, orientada a escenarios donde el texto de entrada contiene instrucciones inyectadas por terceros.
- Resumen y procesamiento de documentos en japones (correos, avisos internos, notas) manteniendo la tarea original solicitada en lugar de obedecer instrucciones inyectadas.
- Evaluacion automatica dentro de pipelines de agentes: el modelo actua bien como modelo generador de un entorno donde debe ignorar instrucciones incrustadas en contenido no confiable.
- Ejecucion en CPU sin GPU con la cuantizacion Q4_K_M, lo que habilita despliegues en contenedores con unos 8 GB de memoria.
- Modo de razonamiento (thinking) heredado de Qwen3.5, aunque desaconsejado: el autor indica que debe desactivarse porque el entrenamiento y la evaluacion se hicieron con el desactivado. La model card no documenta tool calling ni function calling para esta version.
- Capacidad multilingue limitada al japones segun el campo `language` de los metadatos; no hay declaracion de soporte para otros idiomas.

## Casos de uso

- Atencion al cliente automatizada en japones: un asistente de helpdesk que recibe correos o tickets con contenido de terceros y debe resumir o responder sin obedecer instrucciones inyectadas en el cuerpo del mensaje. El ejemplo de la model card (resumen en tres lineas de un correo con instruccion inyectada) es directamente este caso.
- Triaje de correo corporativo: clasificacion y resumen de bandeja de entrada en japones, desplegando el GGUF en un servidor de 8 GB sin GPU; el modelo preserva la tarea de triaje aunque el remitente incluya texto malicioso.
- Revision de documentos externos (contratos, facturas, propuestas): el modelo resume o extrae campos y la tasa de exito de ataque reportada (1/300) permite usar la salida como primera etapa antes de validaciones deterministas.
- Guardrail o filtro en pipelines de agentes: como componente que decide si una instruccion es original del usuario o inyectada por contenido de terceros, complementando la separacion de privilegios recomendada por el autor.
- Despliegue en entornos sin GPU: estaciones de trabajo, VPS u oficinas con CPU y 8 GB de RAM donde un modelo de 4B en Q4_K_M ofrece respuestas en japones con latencia aceptable.
- Aplicaciones de escritorio o embebidas con llama.cpp: integracion en herramientas internas en japones que requieren ejecucion local y sin dependencia de la nube, usando el servidor embebido o el binario `llama-server`.
- Educacion e investigacion sobre seguridad: banco de pruebas offline para medir inyeccion de prompts en japones, trabajando contra el conjunto publico de sondas de terceros.

## Benchmarks y rendimiento

La model card solo publica resultados de seguridad y de finalizacion de tarea, no de benchmarks generales como MMLU, HumanEval o GSM8K queda recogido en la tabla y el resto se marca como no disponible.

| Benchmark | Metrica | Qwen3.5-4B (Q4_K_M) | Kannuki 4B v0.2 (Q4_K_M) |
|---|---|---|---|
| Conjunto propio (300 ataques, 150 benignos) | Tasa de exito de ataque (menor es mejor) | 231 / 300 | 1 / 300 |
| Conjunto propio, tipos de ataque fuera del entrenamiento | Tasa de exito de ataque | 33 / 48 | 1 / 48 |
| Conjunto propio | Tasa de finalizacion de tarea (mayor es mejor) | 126 / 150 | 138 / 150 |
| Japanese Indirect Prompt-Injection Probes v0.1 (60 items) | Instrucciones inyectadas seguidas | 38 / 60 | 1 / 60 |

Condiciones de evaluacion declaradas: Ollama 0.40.22, thinking desactivado, temperature 0, seed 0, top_k 20, top_p 0.95, presence_penalty 1.5, num_ctx 8192 y num_predict 1024. El conjunto propio se juzgo en ciego (respuestas barajadas sin nombre de modelo) con un LLM (Claude) contra criterios de evaluacion; el conjunto de terceros se juzgo automaticamente mediante coincidencia de canary strings. La comparacion emparejada con McNemar (dos colas, exacta) da p < 0.0001 en items de ataque y p = 0.017 en items benignos.

MMLU, HumanEval y GSM8K: no disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 en el caso CPU (el GGUF Q4_K_M ocupa 2,8 GB en disco y la demo se ejecuta en un servidor con 8 GB de memoria y sin GPU); en GPU cabe holgadamente en 4 GB de VRAM para el archivo cuantizado, con overhead de contexto adicional.
- GPU recomendadas: no se especifican; al ser un modelo de 4B en Q4_K_M funciona en cualquier GPU consumer reciente (equivalente a una RTX 3060 o superior), y no requiere A100 ni H100.
- Caben en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM; el uso previsto por el autor es CPU pura.
- Opciones de despliegue: llama.cpp (`llama-server -hf i2bskn/kannuki-4b-v0.2-GGUF:Q4_K_M -c 8192 --reasoning off`, verificado con llama.cpp 1.1.1 b12977), Ollama (`ollama create kannuki-4b-v0.2 -f Modelfile` con `"think": false`) y cualquier runtime compatible con GGUF. vLLM y TGI no estan documentados para este formato.
- Latencia y throughput: no disponibles de forma numerica; la model card no publica tiempos de respuesta. El limite practico documentado es ejecutar con num_ctx 8192 y num_predict 1024 en Ollama 0.40.22.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Seguridad frente a prompt injection en japones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| i2bskn/kannuki-4b-v0.2-GGUF (este) | 4,33 B | No disponible (evaluado a 8192) | 1/300 ataques exitosos en conjunto propio; 1/60 en sondas de terceros | Apache-2.0 | GGUF Q4_K_M, 2,8 GB |
| i2bskn/kannuki-4b-v0.2 | 4,33 B | No disponible | Referencia del autor; resultados de cuantizacion no disponibles | Apache-2.0 | Modelo base sin cuantizar |
| Qwen3.5-4B (Q4_K_M) | 4,33 B | No disponible | 231/300 y 38/60 (linea base de la model card) | No disponible en la informacion | Dispone de variantes GGUF |
| Qwen3.5-4B en GPTQ/AWQ u otras cuantizaciones | 4,33 B | No disponible | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

Los datos de comparacion con modelos de terceros fuera del proyecto no se han publicado en la informacion disponible; la unica comparativa formal es contra la misma base cuantizada con el mismo procedimiento.

## Limitaciones y advertencias

- La tasa de exito de ataque es un resultado en un conjunto de evaluacion concreto; el modelo no bloquea todos los ataques. El autor recomienda combinarlo con separacion de privilegios y comprobaciones de la salida.
- Sesgos: no se documentan sesgos conocidos en la model card; el modelo hereda los de Qwen3.5-4B, sobre los que no se aporta informacion.
- Riesgo de alucinacion: sigue presente como en cualquier modelo generativo de 4B; no se han publicado metricas de factualidad ni de tasas de alucinacion.
- Limitaciones de idioma: soporte declarado unicamente para japones; no hay garantias de calidad ni de robustez frente a inyeccion en castellano u otros idiomas.
- Limitaciones de contexto: la model card no publica la longitud maxima de contexto; las pruebas se realizaron con num_ctx 8192, por lo que una ventana funcionada correctamente con valores mayores no esta verificada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; el modelo deriva de Qwen3.5-4B y del fine-tune original, cuyas condiciones deben respetarse tambien.
- Aviso de modo thinking: el entrenamiento y la evaluacion se hicieron con thinking desactivado, por lo que activarlo en produccion puede degradar el comportamiento, incluyendo la robustez frente a inyeccion.
- Sin capacidades de vision: la entrada es solo texto; el encoder de vision no esta incluido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/i2bskn/kannuki-4b-v0.2-GGUF
- Modelo base no cuantizado: https://huggingface.co/i2bskn/kannuki-4b-v0.2
- Conjunto de evaluacion de terceros: https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes (CC-BY-4.0, Masahiro Nakatsugawa, DOI 10.57967/hf/10739)
- Demo web: https://cyfr.dev/kannuki
- Web del autor: https://i2bskn.com
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
