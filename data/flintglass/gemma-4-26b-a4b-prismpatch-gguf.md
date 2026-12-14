# flintglass/Gemma-4-26B-A4B-PrismPatch-GGUF

## Resumen

Gemma-4-26B-A4B-PrismPatch-GGUF es la distribucion en formato GGUF del modelo flintglass/Gemma-4-26B-A4B-PrismPatch, un ajuste fino del modelo google/gemma-4-26b-a4b-it orientado especificamente a la aplicacion quirurgica de parches de codigo mediante el formato SEARCH/REPLACE. Lo desarrolla Flintglass Labs y esta pensado para su uso en herramientas de agentes de codificacion como Aider, Cline, LM Studio, llama.cpp y Ollama.

El modelo resuelve un problema muy concreto: los agentes de codificacion necesitan generar ediciones minimas y precisas sobre ficheros existentes, no reescribir bloques enteros. PrismPatch esta entrenado sobre el corpus propietario PrismPatch-Hard-Corpus para maximizar la tasa de aplicacion exacta del parche y reducir el numero de lineas modificadas y de tokens generados por edicion.

Esta publicacion concreta contiene unicamente las cuantizaciones GGUF (Q4_K_M y Q5_K_M) del modelo base ajustado, con licencia Apache-2.0 y soporte exclusivo del idioma ingles. Los pesos completos declarados en los metadatos del Hub suman 25.233.142.046 parametros, lo que corresponde a un modelo de la familia Gemma 4 con 26B de parametros totales y 4B activos (sufijo A4B, arquitectura de mezcla de expertos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de google/gemma-4-26b-a4b-it |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | 4B (indicado por el sufijo A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB), Q5_K_M (17,82 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Gemma 4, con 26B de parametros totales y 4B activos por token, segun se deduce del identificador A4B. Sobre esa base, Flintglass aplico un ajuste fino supervisado (el autor menciona una evaluacion sobre el modelo fusionado BF16 / LoRA, lo que indica entrenamiento mediante LoRA) utilizando el dataset flintglass/PrismPatch-Hard-Corpus, un corpus orientado a tareas de parcheo de codigo con el formato SEARCH/REPLACE.

La innovacion principal no es arquitectonica sino de especializacion: el modelo esta optimizado para emitir ediciones quirurgicas de codigo, con una media de 2,98 lineas modificadas por parche y 89,0 tokens de salida, frente a 3,79 lineas y 159,9 tokens del modelo base sin ajustar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de parches de codigo en formato SEARCH/REPLACE con alta tasa de aplicacion exacta (97,80% en la evaluacion del autor).
- Edicion quirurgica de ficheros existentes con minimo cambio de lineas (2,98 de media).
- Integracion como agente de codificacion en herramientas como Aider, Cline, LM Studio y Ollama.
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Inferencia local mediante llama.cpp gracias al formato GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o thinking mode: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Agente de codificacion en Aider: el modelo puede recibir un fichero y una instruccion y devolver un bloque SEARCH/REPLACE que Aider aplica directamente, gracias a su tasa de aplicacion exacta del 97,80% y a la reduccion de tokens por edicion.
- Refactorizacion automatizada en CI/CD: integrado en pipelines que aplican parches sobre el codigo fuente, el modelo minimiza las lineas tocadas (2,98 de media), lo que reduce el riesgo de conflictos y facilita la revision.
- Asistente de edicion en IDE mediante Cline o LM Studio: al ejecutarse en local con cuantizacion Q4_K_M (15,64 GB), permite edicion asistida sin enviar codigo a servicios externos.
- Correccion de bugs puntuales: el formato SEARCH/REPLACE permite localizar un fragmento concreto y sustituirlo, adecuado para tareas de una o dos lineas donde otros modelos reescriben bloques mayores.
- Despliegue en estaciones de trabajo con llama.cpp u Ollama: la cuantizacion Q5_K_M (17,82 GB) ofrece un equilibrio entre calidad y requisitos de memoria para uso individual.
- Generacion de parches en lote sobre repositorios: la reduccion del 44,3% en tokens de salida frente al modelo base disminuye el coste y la latencia en procesamiento masivo de parches.
- Automatizacion de migraciones de codigo: el modelo puede aplicar cambios repetitivos y acotados sobre multiples ficheros manteniendo el contexto del formato de parche.

## Benchmarks y rendimiento

Evaluacion sobre PrismPatch-Hard (n = 500 parches, evaluacion en BF16 del modelo fusionado):

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Lineas cambiadas (media) | Tokens (media) |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismPatch (BF16) | 89,60% (+2,60 pts) | 89,60% | 97,80% | 2,98 | 89,0 (-44,3%) |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 87,00% | 88,20% | 94,60% | 3,79 | 159,9 |

Nota del autor: las metricas se midieron sobre el modelo fusionado en BF16 / LoRA; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), por lo que el rendimiento de las versiones Q4_K_M y Q5_K_M puede diferir del mostrado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para Q4_K_M (15,64 GB de pesos) y 18 GB para Q5_K_M (17,82 GB), mas overhead de contexto KV.
- GPU recomendadas: A100 40 GB, H100, RTX 4090 (24 GB) o RTX 3090 (24 GB) para las cuantizaciones disponibles con contexto amplio.
- GPU de consumo: ambas cuantizaciones caben en GPUs de 24 GB; Q4_K_M puede ejecutarse en GPUs de 16-20 GB con contexto reducido. En GPUs de 12 GB seria necesario descargar capas a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, Aider y Cline como clientes.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en parcheo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismPatch-GGUF | 26B totales / 4B activos | no disponible | 89,60% Surgical Pass@1, 97,80% Exact Apply | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it | 26B totales / 4B activos | no disponible | 87,00% Surgical Pass@1, 94,60% Exact Apply | no disponible en la informacion | Modelo base original |
| Alternativas de codificacion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada por el autor es contra el modelo base sin ajustar, sobre el que PrismPatch mejora 2,60 puntos en Surgical Pass@1 y 3,20 puntos en Exact Apply Rate, con un 44,3% menos de tokens generados.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Especializado en parcheo SEARCH/REPLACE: su uso como modelo generalista de generacion de texto o razonamiento abierto puede degradarse respecto al modelo base.
- Las metricas publicadas corresponden al modelo BF16 fusionado; las cuantizaciones GGUF solo se probaron con smoke tests, por lo que la calidad real en Q4_K_M y Q5_K_M no esta cuantificada.
- Riesgo de alucinacion en la generacion de bloques SEARCH: si el fragmento de busqueda no coincide exactamente con el fichero, el parche falla aunque el contenido sea correcto.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Gemma conviene verificar las condiciones de la licencia original de Google para el modelo base.
- No hay informacion sobre sesgos, contexto maximo soportado ni composicion del dataset de entrenamiento.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPatch-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPatch
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Modelo original de Google: google/gemma-4-26b-a4b-it (referenciado en la model card)
