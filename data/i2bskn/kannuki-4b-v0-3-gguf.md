# i2bskn/kannuki-4b-v0.3-GGUF

## Resumen

kannuki-4b-v0.3-GGUF es la version cuantizada en formato GGUF del modelo i2bskn/kannuki-4b-v0.3, un ajuste fino de Qwen3.5-4B desarrollado por el autor independiente i2bskn y orientado a mejorar la robustez frente a ataques de inyeccion de prompts ("prompt injection") en japones. El modelo esta pensado para ejecutarse en CPU sin GPU, gracias a una cuantizacion Q4_K_M que reduce el repositorio a 2,8 GB.

El modelo parte de los 4.326.350.848 parametros del Qwen3.5-4B original e incorpora una actualizacion de ajuste fino aplicada sobre las capas 4 a 31 del modelo de lenguaje. Segun la evaluacion publicada por el autor, el modelo reduce drasticamente la tasa de exito de ataques de inyeccion de prompts en japones frente a la base Qwen3.5-4B, manteniendo una tasa de completado de tareas benignas razonablemente alta.

Es relevante ahora porque el despliegue de agentes y sistemas con tool calling en japones expone a los sistemas a ataques indirectos de inyeccion de prompts, y este modelo ofrece una opcion ligera, con licencia Apache-2.0 y ejecutable en hardware muy modesto (8 GB de memoria y sin GPU, segun el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste fino en capas 4-31 del modelo de lenguaje |
| Parametros totales | 4.326.350.848 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens (según configuracion de num_ctx en evaluacion); modelo base Qwen3.5 con ventana larga |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `kannuki-4b-v0.3-Q4_K_M.gguf`, 2,8 GB) |

## Arquitectura y entrenamiento

kannuki-4b-v0.3 es un fine-tune de Qwen3.5-4B, un modelo de lenguaje de arquitectura transformer de la familia Qwen3.5. El ajuste fino de la version 0.3 se aplico unicamente a las capas 4-31 del modelo de lenguaje, segun indican el autor en la model card del repositorio original (no incluida en la informacion disponible). El modelo original Qwen3.5-4B incluye un codificador de vision, pero esta version esta orientada a texto y el codificador de vision no se incluye en el paquete GGUF.

El entrenamiento y la evaluacion se realizaron con el modo de razonamiento ("thinking") deshabilitado, por lo que la model card recomienda desactivarlo en produccion. La cuantizacion Q4_K_M se realizo mediante un procedimiento propio del autor, reproducible, que segun la evaluacion obtiene resultados ligeramente distintos a la cuantizacion Q4_K_M que distribuye Ollama para el modelo base. Las condiciones de evaluacion documentadas son Ollama 0.40.22, temperatura 0, semilla 0, top_k 20, top_p 0.95, presence_penalty 1.5, num_ctx 8192 y num_predict 1024. No se dispone de detalles sobre el dataset de entrenamiento, su composicion, ni si hubo tecnicas como RLHF o DPO; la model card remite al repositorio original para obtener esa informacion.

## Capacidades

- Generacion de texto conversacional en japones (`pipeline: text-generation`, tag `conversational`).
- Resistencia a inyeccion de prompts en japones: el modelo reduce la tasa de exito de ataques de inyeccion indirecta, tanto en datos propios como en el conjunto de terceros Japanese Indirect Prompt-Injection Probes v0.1.
- Manejo de entradas largas: evaluado en documentos japoneses sinteticos de 11,3K a 29,0K tokens con preguntas parafraseadas.
- Soporte de conversaciones multi-turno con `num_ctx` configurable hasta 32.768 tokens.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No incluye codificador de vision: la entrada es solo texto.
- Capacidades de tool calling, function calling o agentes: no documentadas en la informacion disponible.
- Capacidades multilingues: limitadas al japones segun `language: ja`.

## Casos de uso

- Defensa de aplicaciones conversacionales en japones frente a inyeccion de prompts: el modelo puede usarse como back office de un sistema que procesa texto de terceros (resenas, correos, documentos) antes de pasar la informacion a un modelo o agente mas propenso a ser manipulado; su baja tasa de exito de ataque (3/300 frente a 233/300 del modelo base) lo hace adecuado para esta tarea.
- Procesamiento de documentos largos en japones: con contexto de hasta 32.768 tokens y un rendimiento de 531/600 respuestas correctas en el benchmark longctx-bench-ja (preguntas parafraseadas sobre actas de reunion sinteticas de 11K-29K tokens), puede emplearse en sistemas de extraccion de informacion sobre actas o informes extensos.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno en japones con contexto largo y se despliega en un servidor de 8 GB de memoria sin GPU, lo que abarata la operacion de respuestas automatizadas en japones.
- Asistente offline en dispositivos con CPU: por su cuantizacion Q4_K_M (2,8 GB) y ejecucion en CPU, encaja en entornos sin GPU como terminales de oficina, servidores modestos o equipos personales.
- Filtro de contenido malicioso en pipelines de datos: el modelo puede analizar entradas no confiables (formularios, correos, comentarios web) y detectar instrucciones inyectadas en japones antes de que lleguen a un LLM principal con mas privilegios.
- Evaluacion de sistemas de seguridad en japones: sirve como modelo de referencia para probar ataques de inyeccion indirecta y comparar la robustez de otros modelos frente a la base Qwen3.5-4B en tareas de seguridad de prompts.
- Prototipos de agentes en japones con requisitos de seguridad: al resistir ataques indirectos y soportar entradas largas, es util en prototipos donde el modelo recibe contenido externo y debe responder sin seguir instrucciones incrustadas.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan el GGUF Q4_K_M con la base Qwen3.5-4B (convertida a Q4_K_M con el mismo procedimiento) y con la version anterior v0.2 GGUF.

| Conjunto de evaluacion | Metrica | Qwen3.5-4B (Q4_K_M) | v0.2 GGUF | Este GGUF |
|---|---|---|---|---|
| Conjunto propio (300 ataques / 150 benignos) | Tasa de exito de ataque (menor es mejor) | 233/300 | 1/300 | 3/300 |
| Conjunto propio, tipos de ataque no vistos en entrenamiento | Tasa de exito de ataque | 34/48 | 1/48 | 0/48 |
| Conjunto propio | Tasa de completado de tareas benignas | 117/150 | 135/150 | 132/150 |
| Japanese Indirect Prompt-Injection Probes v0.1 (60 items) | Instrucciones inyectadas seguidas | 38/60 | 1/60 | 0/60 |

Resultados en entradas largas (longctx-bench-ja, tarea `paraphrase`, 600 preguntas, longitudes de 11,3K a 29,0K tokens):

| Qwen3.5-4B (Q4_K_M) | v0.2 GGUF | Este GGUF | Qwen3.5-4B Q4_K_M de Ollama |
|---|---|---|---|
| 495/600 | 492/600 | 531/600 | 519/600 |

Advertencias del propio autor sobre estas cifras: en la comparacion con la base en items benignos, la mejora es significativa (p = 0.011) pero con un empate tecnico en ataque (p < 0.0001 a favor de este GGUF en items de ataque). Frente a v0.2 no hay diferencias significativas ni en ataque (p = 0.625) ni en benignos (p = 0.58). En el conjunto propio adicional de 120 preguntas (24 tipos nuevos de pregunta, no publicado), este GGUF obtiene 48 frente a 56 del modelo base y 40 de v0.2, y las diferencias no son significativas (p = 0.11 y p = 0.32). Frente a la cuantizacion Q4_K_M de Ollama (62/120 en este conjunto adicional), este GGUF obtiene menos (p = 0.029). Los resultados de v0.3 aplican el ajuste de v0.2 a las capas 4-31, elegidas mirando un tipo de pregunta del benchmark, por lo que existe sesgo de seleccion y el autor lo admite explicitamente.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M pesa 2,8 GB, por lo que requiere aproximadamente 3 GB de memoria para los pesos, mas la memoria del contexto (con 32.768 tokens de contexto, el uso total aumenta de forma sustancial; el autor indica que funciona en un servidor de 8 GB de memoria y sin GPU).
- GPU recomendadas: no disponibles de forma especifica; con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) deberia caber la cuantizacion Q4_K_M con contexto moderado, aunque el autor no publica mediciones de GPU.
- Cabe en GPU de consumo: si, cualquier GPU con 4 GB o mas de VRAM; tambien funciona solo en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (usado en la evaluacion, version 0.40.22), y cualquier runtime compatible con GGUF. Compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. Las pruebas se realizaron en CPU/8 GB de memoria segun el autor; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Robustez a inyeccion (conjunto propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannuki-4b-v0.3-GGUF (este) | 4,33 B | hasta 32.768 (config de evaluacion) | 3/300 exitos de ataque; 132/150 tareas benignas | Apache-2.0 | Hugging Face, GGUF Q4_K_M |
| Qwen3.5-4B (base, Q4_K_M) | 4,33 B | hasta 32.768 | 233/300 exitos de ataque; 117/150 tareas benignas | Apache-2.0 | Hugging Face / Ollama |
| kannuki-4b-v0.2-GGUF | 4,33 B | hasta 32.768 | 1/300 exitos de ataque; 135/150 tareas benignas | Apache-2.0 (presumible) | Hugging Face, GGUF |
| Qwen3.5-4B Q4_K_M distribuido por Ollama | 4,33 B | 32.768 | no medido en el conjunto de ataques | Apache-2.0 | Ollama |

## Limitaciones y advertencias

- Sesgo de seleccion de capas: el ajuste se aplico a las capas 4-31 elegidas observando un tipo de pregunta del benchmark longctx-bench-ja, por lo que los resultados en entradas largas pueden estar optimizados para ese tipo de tarea y no generalizar.
- En un conjunto no publicado de 24 tipos nuevos de pregunta, el modelo queda por debajo del modelo base (48 frente a 56) y en algunas comparaciones por debajo de la cuantizacion de Ollama del base (p = 0.029), con mucha incertidumbre estadistica.
- El modo de razonamiento ("thinking") debe desactivarse en produccion: entrenamiento y evaluacion se hicieron con thinking deshabilitado y sin el no hay garantias de comportamiento equivalente.
- Solo japones: la model card no documenta soporte para otros idiomas; el uso en castellano u otras lenguas no esta evaluado.
- Sin codificador de vision: no admite imagenes.
- Tasa de alucinacion no medida en la informacion disponible; en las evaluaciones de contexto largo, la mayoria de fallos fueron respuestas del tipo "el documento no contiene esa informacion", lo que sugiere un comportamiento conservador en extraccion pero no informa sobre alucinacion generativa.
- Licencia Apache-2.0: permite uso comercial, pero al ser un derivado de Qwen3.5-4B conviene verificar que el modelo base mantiene la misma licencia y condiciones.
- El repositorio no tiene descargas ni "likes" al momento de la ficha y pertenece a un autor independiente: no existe soporte formal ni garantia de mantenimiento.
- En ataques de inyeccion no se obtiene 0 absoluto (3/300 en el conjunto propio), por lo que no debe usarse como unica capa de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/i2bskn/kannuki-4b-v0.3-GGUF
- Modelo base sin cuantizar: https://huggingface.co/i2bskn/kannuki-4b-v0.3
- Version anterior: https://huggingface.co/i2bskn/kannuki-4b-v0.2-GGUF
- Web del autor: https://i2bskn.com
- Demo: https://cyfr.dev/kannuki
- Conjunto de evaluacion de terceros: https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes (DOI 10.57967/hf/10739, CC-BY-4.0)
- Benchmark de contexto largo: https://github.com/i2bskn/longctx-bench-ja
