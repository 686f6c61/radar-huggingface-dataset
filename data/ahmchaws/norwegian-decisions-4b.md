# ahmchaws/norwegian-decisions-4b

## Resumen

Norwegian Decisions 4B es un modelo derivado de Borealis Open 4B (Biblioteca Nacional de Noruega), publicado por el usuario ahmchaws y orientado a la toma de decisiones cero-shot sobre texto e imagenes en noruego (bokmal y nynorsk) e ingles. En lugar de generar texto libre, el modelo recibe una pregunta con opciones enumeradas y devuelve la opcion elegida, una confianza calibrada entre 0 y 1 y una ruta de decision (`auto` o `review`) que indica si el caso puede automatizarse o debe revisarlo una persona.

Se distribuye cuantizado en Q4_K_M (3,3 GB) con 3.880.263.168 parametros, y su rasgo diferencial es que funciona en CPU: aproximadamente 0,3 s por pregunta en 8 nucleos y alrededor de 0,03 s en una RTX 5070 Ti, con un requisito de unos 8 GB de RAM y sin GPU. Admite entradas de hasta 20.000 caracteres, imagenes (una o varias capturas), preguntas de tipo eleccion (2 a 26 opciones), si/no y puntuacion.

Es relevante porque cubre un nicho concreto —clasificacion y enrutamiento de casos con abstención calibrada— donde un modelo generativo de 4B no bastaria sin un marco de decision, y lo hace con inferencia local y privada sobre llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Borealis Open 4B (familia Gemma 3); pesos sin cambios, solo cuantizados |
| Parametros totales | 3.880.263.168 (segun metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en tokens; limite de entrada de 20.000 caracteres (el exceso se marca con `route_reason: truncated`) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 3,3 GB) |
| Idiomas soportados | Bokmal (nb), Nynorsk (nn), noruego (no), ingles (en) |
| Licencia | Gemma Terms of Use (uso comercial permitido) |
| Formato de pesos | GGUF para llama.cpp; paquete de inferencia en wheel de Python (`norwegian_decisions` 2.4.1) |

Otras especificaciones: tipos de pregunta `choice` (2–26 opciones), `bool` y `score`; salida con `answer`, `confidence`, `route`, `route_reason`, `prediction_set`, `probabilities` y `expected_score` (este ultimo solo en preguntas de puntuacion).

## Arquitectura y entrenamiento

El modelo no introduce pesos nuevos: reutiliza el modelo base de la Biblioteca Nacional de Noruega (NbAiLab/borealis-open-4b), una arquitectura multimodal de 4B de la familia Gemma 3 con codificador de imagen, y lo distribuye cuantizado en Q4_K_M. Sobre esa base se construye una capa de decision propia del library `norwegian-decisions`.

El mecanismo es el siguiente: cada opcion se asigna a una letra y se lee la probabilidad del modelo para esa letra, repitiendo el proceso en dos ordenaciones distintas de las opciones para eliminar la dependencia del orden. Las probabilidades se calibran especificamente para este archivo, de modo que una confianza de 0,9 corresponde aproximadamente a acertar nueve de cada diez veces. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ya que los pesos del base no se modifican.

## Capacidades

- Clasificacion y enrutamiento cero-shot de texto e imagenes con opciones definidas por el usuario (entre 2 y 26 opciones).
- Preguntas booleanas (si/no) y preguntas de puntuacion ordinal con promedio ponderado (`expected_score`).
- Confianza calibrada entre 0 y 1 y conjunto de predicciones (`prediction_set`) con las opciones que no se pueden descartar.
- Abstención y enrutamiento: salida `route` igual a `auto` o `review` segun un umbral configurable (0,91 por defecto) y motivo de revision (`low_confidence`, `truncated`).
- Entrada multimodal: texto, imagen o ambos; soporta varias imagenes (hasta aproximadamente 25) y procesamiento por lotes (`decide_batch`).
- Multilingue en bokmal, nynorsk, noruego e ingles.
- Compatible con endpoints tipo OpenAI (`/v1/decisions`) con preguntas `predicate`, `choice` y `score`.
- Inferencia local en CPU con llama.cpp; opcion de conectar a un servidor llama.cpp o vLLM propio (`server="http://..."`).
- No se documentan capacidades de generacion libre de texto, codigo, matematicas ni tool calling; cargar el GGUF directamente en una aplicacion de chat ofrece chat Borealis sin decisiones ni confianza.

## Casos de uso

- Enrutamiento de atencion al cliente: clasificar mensajes como tarjeta, fraude o prestamo hipotecario con pregunta `choice` y ruta automatica si la confianza supera el umbral (el ejemplo de la model card obtiene 0,976 y `auto`).
- Triaje de incidencias en back office: convertir correos historicos en preguntas si/no del tipo "¿Es urgente?" o "¿Requiere legal?" y enviar solo los casos con `review` a un agente humano.
- Clasificacion de documentos e imagenes escaneadas: facturas, formularios o capturas de pantalla combinadas con texto de contexto para asignar categorias sin OCR dedicado.
- Revision de cambios de interfaz en QA: pasar capturas "antes" y "despues" junto con una descripcion y decidir si el cambio es aceptable o requiere revision.
- Moderacion y priorizacion de formularios publicos en administraciones noruegas: miles de casos por dia en 8 nucleos de CPU a ~0,3 s por pregunta.
- Cumplimiento y privacidad: ejecutar la clasificacion en equipos locales sin GPU para datos sensibles que no pueden salir de la organizacion.
- Procesamiento por lotes en servidores sin acelerador: `decide_batch` con modelos Q4_K_M en flotas de CPU o maquinas de 8 GB de RAM.
- Filtrado de correo y tickets con contexto largo: entradas de hasta 20.000 caracteres, con marca `truncated` cuando se excede el limite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos disponibles son de velocidad y recursos: aproximadamente 0,3 s por pregunta en un CPU de 8 nucleos, unos 0,03 s en una RTX 5070 Ti con textos cortos, y alrededor de 6 s por captura grande en 8 nucleos de CPU (menos de 1 s con GPU). La comparacion 4B frente a 12B indica ~0,3 s y ~4 GB frente a ~1 s y ~10 GB respectivamente.

## Requisitos de hardware

- VRAM o memoria: unos 4 GB de memoria total por pregunta, recomendandose un equipo de 8 GB de RAM para el 4B; con GPU cabe en tarjetas consumer de 6–8 GB o superiores.
- CPU: la inferencia funciona en CPU sin GPU; el 4B esta pensado para maquinas sin acelerador y muchas instancias de bajo coste.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona una RTX 5070 Ti como ejemplo (~0,03 s por pregunta). Con 3560 millones de parametros en Q4_K_M (3,3 GB) es tecnicamente viable en GPUs tipo RTX 3060, 4070 o superiores, aunque estos modelos no aparecen citados.
- Opciones de despliegue: llama.cpp (descargado automaticamente en la primera ejecucion), servidor local via `norwegian-decisions serve`, endpoints compatibles con la API Decisions de OpenAI en `http://127.0.0.1:8090/v1/decisions`, y conexion a servidores llama.cpp o vLLM propios con `server="http://..."`. Se puede desactivar la GPU (`device="cpu"`) y el codificador de imagen (`images=False`).
- Latencia: ~0,3 s por pregunta en CPU de 8 nucleos; ~0,03 s en RTX 5070 Ti con textos cortos; ~6 s por captura grande en CPU y <1 s con GPU. El throughput no se indica de forma explicita; con batch y GPU cabe esperar muchas preguntas por segundo, pero no esta documentado.

## Comparativa con modelos similares

| Modelo | Tamano | Entrada | Ejecucion local | Uso comercial | Decision calibrada |
|---|---|---|---|---|---|
| ahmchaws/norwegian-decisions-4b | 3,88B, Q4_K_M 3,3 GB | Texto e imagen | Si, ~0,3 s/pregunta en CPU de 8 nucleos, ~4 GB | Si (Gemma Terms of Use) | Si, con `auto`/`review`, `confidence` y `prediction_set` |
| ahmchaws/norwegian-decisions-12b | 12B, Q4_K_M | Texto e imagen | Si, ~1 s/pregunta en CPU, ~10 GB | Si, mismo marco | Si, mismo marco; mas calidad, menos derivaciones a `review` |
| NbAiLab/borealis-open-4b | 4B (base sin cuantizar) | Texto e imagen | Si | No disponible en la informacion | No; es chat generativo, sin calibracion ni ruta |

La model card incluye una tabla de modelos similares que queda cortada en la informacion disponible, por lo que no se pueden comparar mas alternativas. El 4B es mas barato de ejecutar pero "menos a menudo seguro", por lo que enruta mas casos a `review` que la variante de 12B.

## Limitaciones y advertencias

- Al estar cuantizado en Q4_K_M, la calidad puede ser inferior a la del base en pesos completos; la confianza esta calibrada solo para este archivo concreto.
- El 4B alcanza con menor frecuencia el umbral de confianza que el 12B, lo que incrementa la proporcion de casos derivados a `review`; un umbral de 0,91 es alto y automatiza menos casos (bajarlo aumenta cobertura y errores).
- Entradas superiores a 20.000 caracteres se truncan y se marca `route_reason: truncated`, lo que puede provocar decisiones erroneas si la informacion clave queda fuera.
- Cargar el `.gguf` directamente en una aplicacion de chat devuelve chat Borealis sin decisiones ni confianza: el comportamiento de decision solo existe a traves de la libreria o del endpoint.
- Cobertura linguistica limitada a bokmal, nynorsk, noruego e ingles; los sesgos concretos del modelo no se documentan en la informacion disponible.
- Riesgo de alucinacion ignorado por la ruta de abstención: los casos de baja confianza se derivan a revision, pero nada impide que un caso `auto` con confianza alta acierte mal si el texto es ambiguo.
- Licencia Gemma Terms of Use: el uso comercial esta permitido, pero conviene revisar sus clausulas de uso prohibido y de atribucion; el archivo LICENSE-GEMMA.md forma parte del repo.
- No hay informacion sobre el rendimiento en benchmark ni sobre el comportamiento en dominios fuera de los cubiertos por el ejemplo; son necesarias pruebas propias antes de produccion.
- El proceso de calibracion y los codigos de la libreria `norwegian-decisions` no estan documentados en detalle; conviene auditar la version 2.4.1 antes de desplegarla en entornos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- Modelo base: https://huggingface.co/NbAiLab/borealis-open-4b
- Version 12B: https://huggingface.co/ahmchaws/norwegian-decisions-12b
- Demo en navegador (Space): https://huggingface.co/spaces/ahmchaws/norwegian-decisions-4b
- Coleccion de modelos y demos: https://huggingface.co/collections/ahmchaws/norwegian-decisions-6b34e093fd20acd42689b426
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paquete de instalacion (wheel): https://huggingface.co/ahmchaws/norwegian-decisions-4b/resolve/main/norwegian_decisions-2.4.1-py3-none-any.whl
- Licencia Gemma: archivo LICENSE-GEMMA.md dentro del repositorio
