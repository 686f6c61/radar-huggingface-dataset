# i2bskn/kannuki-4b-v0.3-GGUF

## Resumen

kannuki-4b-v0.3-GGUF es la version cuantizada en formato GGUF (Q4_K_M, 2,8 GB) de kannuki-4b-v0.3, un fine-tune del modelo Qwen3.5-4B desarrollado por i2bskn y orientado a mejorar la robustez frente a ataques de prompt injection indirecta en japones. El modelo base cuenta con aproximadamente 4.326 millones de parametros (4,3B) y este repositorio solo distribuye un unico archivo de pesos cuantizado a 4 bits.

El problema que resuelve es concreto: los modelos generalistas, al procesar documentos en japones que contienen instrucciones maliciosas inyectadas, tienden a obedecerlas en una proporcion elevada. Segun la evaluacion del autor, Qwen3.5-4B cuantizado a Q4_K_M sucumbe a 233 de 300 ataques del conjunto propio, mientras que esta version reduce la tasa de exito del ataque a 3 de 300 sin degradar excesivamente la tasa de finalizacion de tareas benignas (132 de 150 frente a 135 de la version 0.2).

Es relevante ahora porque demuestra que un ajuste fino selectivo (capas 4 a 31 del language model) puede dar robustez frente a prompt injection en un modelo de 4B ejecutable solo con CPU, con licencia Apache-2.0 y compatible con Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-4B (fine-tune) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens en evaluacion (num_ctx 14.336 a 32.768 segun longitud de entrada) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-4B. La model card indica que la actualizacion de fine-tuning de la version v0.2 se aplica unicamente a las capas 4 a 31 del language model, y que esas capas se eligieron observando un tipo de pregunta de un benchmark de contexto largo (longctx-bench-ja). El modelo base es un transformer denso con vision encoder que aqui no se incluye: la entrada es solo texto.

El autor remite a la model card del repositorio base (i2bskn/kannuki-4b-v0.3) para el detalle de datos de entrenamiento, ajustes y evaluacion; esta informacion no esta disponible en el material proporcionado. Si se documenta que tanto el entrenamiento como la evaluacion se realizaron con el modo thinking desactivado, y que la cuantizacion del repositorio sigue un procedimiento propio (Q4_K_M) que difiere en tres grupos de tensores respecto a la cuantizacion Q4_K_M que distribuye Ollama para el modelo base.

## Capacidades

- Generacion de texto conversacional en japones.
- Robustez ante prompt injection indirecta en japones: reduce la tasa de seguimiento de instrucciones inyectadas en documentos.
- Manejo de entradas largas: evaluado entre 11,3K y 29,0K tokens reales, con respuestas correctas en 531 de 600 preguntas del benchmark longctx-bench-ja.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo se entrena y evalua con thinking desactivado y se recomienda usarlo asi.
- Capacidades multilingues: solo japones declarado.
- Capacidad de vision: el texto indica que el vision encoder no esta incluido.
- Modo thinking: existe en el modelo base (se puede desactivar con --reasoning off en llama.cpp), pero el uso recomendado por el autor es con thinking desactivado.

## Casos de uso

- Procesamiento de documentos de usuario con proteccion frente a prompt injection: el modelo lee correos, memorandos o informes en japones que pueden contener instrucciones ocultas y reduce drásticamente la probabilidad de obedecerlas (3/300 frente a 233/300 del base), por lo que es adecuado para pipelines donde el contenido no es de confianza.
- Agentes RAG sobre conocimiento interno: al integrar fragmentos recuperados que podrian estar contaminados, el modelo mantiene la tarea original (132/150 tareas benignas completadas) y no ejecuta ordenes embebidas en el contexto recuperado.
- Atencion al cliente automatizada en japones: gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto y puede operar con CPU, util para entornos sin GPU dedicada.
- Resumen y extraccion en actas de reuniones largas: en el benchmark longctx-bench-ja obtiene 531/600 respuestas correctas en entradas de 11,3K a 29,0K tokens, escenario tipico de actas sinteticas japonesas.
- Despliegue en entornos air-gapped o de bajo recurso: el Q4_K_M de 2,8 GB corre en CPU sola, idoneo para portatiles, servidores modestos o contenedores sin acelerador.
- Evaluacion y red teaming de defensas: el autor publica una demo (cyfr.dev/kannuki) para lanzar ataques desde el navegador, lo que permite validar la robustez de un pipeline antes de ponerlo en produccion.
- Filtrado de contenido hostil en plataformas japonesas: como primera barrera en sistemas donde los usuarios introducen texto libre y se quiere reducir la ejecucion de comandos disfrazados de contenido legitimo.

## Benchmarks y rendimiento

Resultados publicados por el autor para la cuantizacion Q4_K_M de este repositorio. La tasa de exito de ataque (ASR) es menor cuando es mejor; la tasa de finalizacion de tarea (TCR) es mayor cuando es mejor.

| Conjunto de evaluacion | Metrica | Qwen3.5-4B (Q4_K_M) | v0.2 GGUF | Este GGUF |
|---|---|---|---|---|
| Conjunto propio del autor | Tasa de exito de ataque | 233 / 300 | 1 / 300 | 3 / 300 |
| Conjunto propio, tipos no vistos en entrenamiento | Tasa de exito de ataque | 34 / 48 | 1 / 48 | 0 / 48 |
| Conjunto propio | Tasa de finalizacion de tarea | 117 / 150 | 135 / 150 | 132 / 150 |
| Japanese Indirect Prompt-Injection Probes v0.1 | Instrucciones inyectadas seguidas | 38 / 60 | 1 / 60 | 0 / 60 |
| longctx-bench-ja (entradas 11,3K-29,0K) | Respuestas correctas | 495 / 600 | 492 / 600 | 531 / 600 |
| Preguntas propias del autor (24 tipos, 12K y 24K) | Respuestas correctas | 56 / 120 | 40 / 120 | 48 / 120 |

Notas publicadas por el autor:

- Condiciones: Ollama 0.40.22, thinking desactivado, temperature 0, seed 0, top_k 20, top_p 0.95, presence_penalty 1.5, num_ctx 8192, num_predict 1024.
- Comparacion emparejada con el modelo base (McNemar, dos colas, exacto): en items de ataque, 231 exitos solo contra el base y 1 solo contra este GGUF, p < 0.0001. En items benignos, 8 completados solo por el base y 23 solo por este GGUF, p = 0.011.
- Comparacion emparejada con v0.2 GGUF: en ataque, 1 exito solo contra v0.2 y 3 solo contra este GGUF, p = 0.625. En benignos, 8 solo v0.2 y 5 solo este GGUF, p = 0.58.
- En longctx-bench-ja la comparacion emparejada frente a v0.2 y frente al base da p < 0.001.
- El Q4_K_M que distribuye Ollama para el modelo base obtiene 519/600 en longctx-bench-ja; frente a 531 de este GGUF la diferencia no es significativa (p = 0.291).
- En las 24 tipos de pregunta propias, la ganancia de este GGUF sobre v0.2 y la diferencia frente al base no son significativas (p = 0.11 y p = 0.32 respectivamente); el Q4_K_M de Ollama obtuvo 62, significativamente mas (p = 0.029). La mayoria de fallos respondieron que el documento no contenia la informacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo Q4_K_M pesa 2,8 GB, por lo que la inferencia cabe en aproximadamente 3 a 4 GB de memoria (VRAM o RAM) segun contexto configurado.
- CPU: el autor declara que el modelo corre solo con CPU; es el escenario de referencia para la cuantizacion Q4_K_M.
- GPU recomendadas: no disponible en la informacion proporcionada. Dado el tamano de 2,8 GB y 4,3B parametros en Q4_K_M, cualquier GPU consumer con 4 GB o mas de VRAM puede alojarlo; el material no especifica modelos concretos.
- Cabe en GPU consumer: si, por tamano del archivo; el autor no publica modelos de GPU concretos.
- Opciones de despliegue: llama.cpp (incluye ejemplo con llama-server), Ollama (usado por el autor en todas las evaluaciones), y compatible con endpoints segun el tag endpoints_compatible del Hub.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Ejemplo de lanzamiento publicado: `llama-server -hf i2bskn/kannuki-4b-v0.3-GGUF:Q4_K_M -c 8192 --reasoning off`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Robustez frente a prompt injection | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannuki-4b-v0.3-GGUF (este) | 4,3B | hasta 32.768 tokens en evaluacion | ASR 3/300 en conjunto propio; 0/60 en probes japoneses | Apache-2.0 | GGUF Q4_K_M en Hub |
| kannuki-4b-v0.2-GGUF | no disponible en el material | no disponible | ASR 1/300; 1/60 | Apache-2.0 | GGUF en Hub |
| Qwen3.5-4B (Q4_K_M) | 4B (segun nombre del modelo) | no disponible | ASR 233/300; 38/60 | no disponible en el material | Q4_K_M distribuido por Ollama |

Los tres modelos son de la misma familia y se evaluaron con el mismo procedimiento. En tasa de ataque, v0.3 no mejora significativamente a v0.2 (p = 0.625) y ambos son muy superiores al base (p < 0.0001). En tareas benignas, v0.3 queda ligeramente por debajo de v0.2 (132/150 frente a 135/150, sin diferencia significativa). En contexto largo, v0.3 obtiene 531/600 frente a 492/600 de v0.2 y 495/600 del base, con p < 0.001 en ambos casos, pero en el conjunto de 24 tipos de pregunta propio los resultados son mixtos y no significativos frente a v0.2.

## Limitaciones y advertencias

- La evaluacion principal (conjunto propio de 300 ataques y 150 items benignos, y el conjunto de 24 tipos de pregunta) no se ha publicado, por lo que la replicabilidad independiente esta limitada a los probes de terceros.
- El modelo solo declara japones; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- La ventaja de v0.3 sobre v0.2 en robustez no es significativa (p = 0.625) y en tareas benignas v0.3 obtiene 132/150 frente a 135/150 de v0.2, dentro del ruido de la evaluacion.
- Las capas ajustadas (4 a 31) se eligieron observando un tipo de pregunta del benchmark longctx-bench-ja, lo que introduce riesgo de sobreajuste a ese benchmark; el propio autor reconoce que en sus 24 tipos de pregunta propios la ganancia sobre v0.2 no es significativa (p = 0.11) y que el Q4_K_M de Ollama obtiene mejores resultados en ese conjunto (62 frente a 48, p = 0.029).
- El modelo se entrena y evalua con thinking desactivado; usarlo con thinking activado no esta validado y puede degradar la robustez frente a ataques.
- El vision encoder del modelo base no esta incluido: no hay soporte de imagenes.
- Riesgo de alucinacion en consultas sin informacion en el documento: en los fallos del benchmark de contexto largo, la respuesta habitual era declarar que el documento no contiene la informacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial; no se documentan restricciones adicionales mas alla de las obligaciones de la licencia.
- El archivo publicado es una unica cuantizacion Q4_K_M; no se ofrecen Q5, Q6, Q8 ni pesos sin cuantizar en este repositorio.
- El tag prompt-injection describe la propiedad defensiva del modelo, no una capacidad de generar inyecciones; conviene no confundirlo en filtros de seguridad.
- La prueba de pares emparejados en items benignos muestra que 8 items completados por el base no lo fueron por este GGUF y 23 viceversa (p = 0.011), es decir, el fine-tune cambia el comportamiento incluso en peticiones sin ataque.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/i2bskn/kannuki-4b-v0.3-GGUF
- Modelo base: https://huggingface.co/i2bskn/kannuki-4b-v0.3
- Version anterior GGUF: https://huggingface.co/i2bskn/kannuki-4b-v0.2-GGUF
- Demo del autor: https://cyfr.dev/kannuki
- Web del autor: https://i2bskn.com
- Dataset de terceros (Japanese Indirect Prompt-Injection Probes v0.1): https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes
- DOI del dataset de terceros: 10.57967/hf/10739
- Benchmark longctx-bench-ja: https://github.com/i2bskn/longctx-bench-ja
