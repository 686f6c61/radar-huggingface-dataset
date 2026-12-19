# MikeM10/Huihui-Inkling-2-Mini-abliterated-GGUF

## Resumen

Huihui-Inkling-2-Mini-abliterated-GGUF es una version sin censura del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario MikeM10 a partir del trabajo de huihui-ai. Se trata de un derivado obtenido mediante tecnicas de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) que reduce la tendencia del modelo a negarse a responder, manteniendo la arquitectura Mixture-of-Experts (MoE) del modelo original.

El modelo base es un MoE multimodal con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada. Los metadatos del Hub indican 26.070.385.152 parametros totales (aproximadamente 26,07 mil millones) y una ventana de contexto que, segun el ejemplo de llama.cpp de la model card, alcanza los 262.144 tokens. El repositorio distribuye pesos en formato GGUF en varias subcarpetas (unsloth, GSQ-RCO y ggml-org), con un tamano total de 290,9 GB.

La relevancia de esta ficha radica en que documenta una variante experimental y sin filtros de seguridad de un modelo MoE multimodal, util para investigacion sobre alineamiento, jailbreaks y comportamiento de modelos abliterated, pero con advertencias muy serias para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal (image-text-to-text); detalles de capas y configuracion no disponibles |
| Parametros totales | 26.070.385.152 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun ejemplo de llama-cli con `-c 262144`) |
| Tipos de cuantizacion | GGUF en varias precisiones (BF16 en ggml-org; cuantizaciones de unsloth y GSQ-RCO; pesos abliterated convertidos a Q8_0 en GSQ-RCO) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un transformer de tipo Mixture-of-Experts con capacidad multimodal (procesa imagenes y texto). Los metadatos del Hub confirman la etiqueta `moe` y un total de unos 26,07 mil millones de parametros, aunque no se dispone del numero de parametros activos por token ni de la configuracion de expertos y capas.

La variante abliterated se genera aplicando abliteration sobre el modelo original: se identifican y eliminan las direcciones de activacion asociadas al rechazo. La model card precisa que solo se ablacionaron las capas 8 a 12 (indexadas desde 0) y que no se ablaciono la parte de expertos. Las cuantizaciones de las carpetas `unsloth` y `ggml-org` provienen de los repositorios oficiales de cuantizacion del modelo base; las de `GSQ-RCO` se obtienen ablacionando directamente el GGUF original y convirtiendo los pesos afectados a Q8_0, lo que hace que esas variantes sean ligeramente mas grandes que los pesos originales. No se dispone de datos sobre el dataset de entrenamiento, numero de tokens, ni sobre si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` de la model card.
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`), lo que permite describir, analizar o razonar sobre imagenes junto con texto.
- Razonamiento y generacion de codigo: no hay documentacion especifica en la informacion disponible; la model card no detalla capacidades de codigo ni de matematicas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Comportamiento sin censura: el objetivo declarado de la abliteration es reducir los rechazos del modelo, lo que cambia el perfil de respuestas frente a negativas de seguridad.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, comparando respuestas con el Inkling-2-Mini original en conjuntos de prompts de evaluacion de seguridad.
- Analisis de robustez de filtros: permite probar sistemas de moderacion y clasificadores de contenido frente a un modelo que genera respuestas que el modelo base rechazaria, midiendo tasas de deteccion.
- Evaluacion de jailbreaks y red teaming controlado: en entornos aislados de laboratorio, se puede usar como sujeto de pruebas para desarrollar defensas y politicas de contenido.
- Procesamiento de imagenes y texto en entornos de investigacion: gracias al pipeline image-text-to-text, puede emplearse para tareas de descripcion o analisis de imagenes en experimentos academicos donde se requiere un modelo sin filtros restrictivos.
- Conversaciones multi-turno de contexto largo: con una ventana de hasta 262.144 tokens, es adecuado para experimentos de memoria conversacional prolongada y analisis de documentos extensos acompanados de imagenes.
- Despliegue local con llama.cpp: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo con llama-cli o llama-server para pruebas de inferencia offline, sin depender de APIs externas.
- Estudio de cuantizacion en modelos MoE: las distintas carpetas (unsloth, GSQ-RCO, ggml-org) permiten comparar el impacto de diferentes esquemas de cuantizacion y de la abliteration sobre pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa a partir de los 26,07 mil millones de parametros totales, una cuantizacion de 4 bits rondaria los 13-15 GB de pesos, y una de 8 bits los 26-28 GB, sin contar la cache KV para contexto largo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo en BF16 (unos 52 GB de pesos) requeriria GPUs de datacenter como A100 80 GB o H100; las cuantizaciones de 4-8 bits podrian caber en GPUs consumer de 24 GB como la RTX 4090, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente en cuantizaciones bajas (4-5 bits) en GPUs de 24 GB, pero no confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp (la model card incluye un ejemplo con `llama-cli` y `-c 262144`), y por el formato GGUF tambien cabria esperar compatibilidad con Ollama y otros motores basados en ggml; vLLM y TGI no estan mencionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Inkling-2-Mini-abliterated-GGUF (este) | 26,07 B (MoE) | 262.144 tokens | Si (image-text-to-text) | Apache-2.0 | Variante abliterated, solo GGUF |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B (MoE) | no disponible | Si | Apache-2.0 | Modelo original con filtros de seguridad intactos |
| unsloth/Inkling-2-Mini-GGUF | 26,07 B (MoE) | no disponible | Si | Apache-2.0 | Cuantizaciones GGUF del modelo base, sin abliteration |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,07 B (MoE) | no disponible | Si | Apache-2.0 | Cuantizaciones GSQ-RCO del modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la abliteration puede alterar el comportamiento del modelo de formas no documentadas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como cualquier LLM, puede generar contenido incorrecto.
- Limitaciones de contexto o idioma: los idiomas soportados no estan declarados; el contexto maximo documentado es de 262.144 tokens, pero su rendimiento efectivo a esa longitud no esta verificado.
- Restricciones de licencia: la licencia declarada es Apache-2.0, que permite uso comercial, pero la model card recomienda explicitamente limitar el uso a investigacion, pruebas o entornos controlados y evitar su uso directo en produccion o aplicaciones comerciales de cara al publico.
- La model card advierte de riesgo de salidas sensibles o controvertidas, contenido inapropiado para publico general o menores, y ausencia de garantias de seguridad por defecto; el autor declina responsabilidad por las consecuencias de su uso.
- La abliteration es descrita por el propio autor como una implementacion "cruda" y de prueba de concepto, y solo se aplico a las capas 8-12 sin tocar la parte de expertos, por lo que el efecto sobre el modelo completo puede ser parcial e irregular.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria.
- El tamano del repositorio (290,9 GB) implica un coste de almacenamiento y descarga considerable, y las variantes GSQ-RCO son ligeramente mas grandes que los pesos originales por la conversion a Q8_0.
- No hay informacion sobre parametros activos, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MikeM10/Huihui-Inkling-2-Mini-abliterated-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Documentacion de unsloth para Inkling-2-Mini: https://unsloth.ai/docs/models/inkling-2-mini
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Cuantizaciones ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Herramienta de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Donaciones huihui-ai: https://ko-fi.com/huihuiai
