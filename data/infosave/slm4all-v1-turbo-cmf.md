# infosave/SLM4ALL-v1-Turbo-cmf

## Resumen

SLM4ALL-v1-Turbo-cmf es una version cuantizada del modelo SLM4ALL-v1, un modelo de chat en ingles de 135 millones de parametros desarrollado por SLM4ALL. La ficha corresponde a la variante distribuida por el usuario infosave en formato CMF, un formato propio del motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning. El objetivo del proyecto es ejecutar inferencia de un modelo conversacional en servidores con poca memoria, manteniendo un consumo de RAM acotado incluso con prompts largos.

La innovacion principal es la gestion de la cache K/V: en lugar de almacenar todas las filas de atencion, cada capa retiene un subconjunto fijo de filas, de modo que un prompt de 7 000 tokens consume 277 MB en total (pesos incluidos) frente a 564 MB con la cache K/V completa. Segun la model card, la velocidad en CPU pasa de 86,8 a 201 tok/s en 8 vCPU. El modelo se ofrece en dos cuantizaciones: q8_2f (8 bits, 138 MB) y q4tp (4 bits con GPTQ y embeddings en 8 bits, 87 MB). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base SLM4ALL-v1; detalles de capas y atencion no disponibles) |
| Parametros totales | 135 millones (modelo base SLM4ALL-v1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta al menos 7 000 tokens en CPU con cache K/V reducida; el ejemplo de perplexity usa 4 096 tokens. El maximo nominal no esta disponible |
| Tipos de cuantizacion | q8_2f (8 bits, archivo de 138 MB) y q4tp (4 bits con GPTQ y embeddings en 8 bits, archivo de 87 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propio de `cortiq`); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base SLM4ALL-v1 es un transformer de 135 millones de parametros orientado a chat en ingles. Esta ficha no documenta el numero de capas, dimensiones ocultas, datos de entrenamiento, numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La aportacion especifica de esta variante es el formato CMF y el mecanismo de retencion de filas en la cache K/V. Cada capa conserva un numero fijo de filas (el fragmento de la model card que describe el mecanismo esta truncado en "1 2...", por lo que el valor exacto no puede confirmarse). Con este esquema, la memoria no crece de forma lineal con la longitud del prompt: 7 000 tokens ocupan 277 MB en total en CPU, frente a 564 MB con la cache K/V completa. En GPU (Metal, CUDA o Vulkan) el mismo archivo se ejecuta con la cache K/V completa. Como contrapartida, la recuperacion de informacion en contextos largos se mantiene casi intacta: de 48 codigos y contrasenas insertados en textos de 2 000 a 5 950 tokens, el modelo encuentra 43, frente a 42 con la cache completa.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia.
- Razonamiento basico y conocimiento factual de dominio general (capitales, simbolos quimicos, conceptos tecnicos).
- Generacion de codigo: la model card muestra una funcion Python correcta para comprobar si un numero es primo.
- Clasificacion de sentimiento y resumen de textos cortos.
- Recuperacion de informacion enterrada en contextos largos (hasta al menos 5 950 tokens en los ejemplos), como codigos, contrasenas o numeros de habitacion.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) con soporte de streaming.
- Multiples conversaciones simultaneas compartiendo pesos (`CMF_SERVE_SLOTS`), con coste de memoria proporcional solo a las filas de cada chat.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional en servidores de baja memoria: el modelo puede atender chat multi-turno en maquinas con menos de 300 MB de RAM disponible para el proceso, gracias a la cache K/V de tamano fijo y a los pesos de 87-138 MB.
- Extraccion de datos en documentos largos: recuperar codigos, identificadores o numeros enterrados en textos de hasta casi 6 000 tokens, un escenario validado en la model card con 43 aciertos de 48.
- Resumen y clasificacion en pipelines de texto: resumir informes o clasificar resenas como positivas o negativas mediante la API compatible con OpenAI, con temperatura 0 para salidas deterministas.
- Generacion de codigo auxiliar: producir funciones sencillas en Python (por ejemplo, primalidad) en entornos sin GPU y sin stack de Python, usando el binario de `cortiq`.
- Despliegue en el borde o en contenedores ligeros: al ser un binario Rust sin Python ni framework ML, encaja en imagenes pequenas y en dispositivos con CPU y poca RAM.
- Servicio multiusuario de bajo coste: con `CMF_SERVE_SLOTS=4`, cuatro chats de 5 950 tokens simultaneos consumen 581 MB en total (1,66 GB con cache K/V completa), adecuado para prototipos o entornos internos.
- Filtrado y preprocesado en CPU: tareas de etiquetado o normalizacion de texto a 201 tok/s en 8 vCPU, sin depender de GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplexity en WikiText-2, q8_2f | 15,96 (4 096 tokens, cache K/V completa) |
| Perplexity en WikiText-2, q4tp | 17,29 (4 096 tokens, cache K/V completa) |
| Perplexity en WikiText-2, pesos originales | 15,85 (4 096 tokens, cache K/V completa) |
| Velocidad en CPU (8 vCPU), cache K/V reducida | 201 tok/s |
| Velocidad en CPU (8 vCPU), cache K/V completa | 86,8 tok/s |
| Memoria con prompt de 7 000 tokens, CPU, cache reducida | 277 MB (pesos incluidos) |
| Memoria con prompt de 7 000 tokens, CPU, cache completa | 564 MB |
| Recuperacion de codigos en contexto largo | 43 de 48 (cache reducida) frente a 42 de 48 (cache completa) |
| Cuatro chats simultaneos de 5 950 tokens | 581 MB (cache reducida) frente a 1,66 GB (cache completa) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 87 MB de pesos en q4tp y 138 MB en q8_2f; con cache K/V reducida, un prompt de 7 000 tokens ocupa 277 MB en total en CPU.
- GPU: no se especifican modelos concretos; el motor soporta Metal (macOS), Vulkan, DX12 y CUDA (compilacion con `--features cuda`). En GPU se usa la cache K/V completa.
- CPU: funciona en CPU con `CMF_GPU=0`; la model card reporta 201 tok/s en 8 vCPU con cache reducida. Cabe en cualquier CPU moderna, incluidos equipos de gama baja.
- Despliegue: `cortiq-cli` (instalable con `cargo install cortiq-cli`, version 0.9.42 o posterior), con modo servidor `cortiq serve` compatible con clientes OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 201 tok/s en CPU (8 vCPU) con cache reducida y 86,8 tok/s con cache completa; no hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| SLM4ALL-v1-Turbo-cmf (q8_2f) | 135 M | hasta ~7 000 tokens en CPU (maximo nominal no disponible) | Apache 2.0 | CMF / cortiq (Rust) | Cache K/V reducida; 138 MB |
| SLM4ALL-v1-Turbo-cmf (q4tp) | 135 M | idem | Apache 2.0 | CMF / cortiq (Rust) | 87 MB; perplexity 17,29 |
| SLM4ALL-v1 (original) | 135 M | no disponible | no disponible en esta ficha | no disponible | Modelo base; perplexity 15,85 en WikiText-2 |
| Alternativas de ~135 M en ingles | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Modelo de 135 M de parametros: el conocimiento factual y el razonamiento complejo son limitados; la model card solo muestra preguntas y tareas de dificultad baja.
- Riesgo de alucinacion en preguntas fuera de su dominio o en contextos muy largos; la recuperacion en contexto largo no es perfecta (43 de 48 en la prueba del autor).
- La cache K/V reducida sacrifica algo de precision frente a la cache completa (43 frente a 42 aciertos en la prueba, pero perplexity no reportada en ese modo).
- El servidor `cortiq serve` no comprueba API key por defecto y escucha en todas las interfaces salvo que se indique `--host 127.0.0.1`; hay que restringirlo en produccion.
- El formato CMF solo es utilizable con el motor `cortiq`; no es compatible con ecosistemas como llama.cpp, vLLM u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base SLM4ALL-v1 no detalla en esta ficha sus propios terminos; conviene verificar la ficha del modelo base.
- La model card esta parcialmente truncada en la descripcion del mecanismo de retencion de filas, por lo que el parametro exacto no puede confirmarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/SLM4ALL-v1-Turbo-cmf
- Modelo base: https://huggingface.co/slm4all/SLM4ALL-v1
- Organizacion SLM4ALL: https://huggingface.co/slm4all
- Repositorio del motor CMF/cortiq: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
