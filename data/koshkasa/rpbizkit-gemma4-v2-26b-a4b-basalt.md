# Koshkasa/RPBizkit-Gemma4-v2-26B-A4B-basalt

## Resumen

RPBizkit-Gemma4-v2-26B-A4B-basalt es un paquete de inferencia en formato `.basalt` que empaqueta los pesos fusionados de RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B junto con el modelo drafter asistente de Google (gemma-4-26B-A4B-it-assistant) para decodificacion especulativa. Lo publica el usuario Koshkasa y su unica aportacion declarada es el empaquetado de pesos para el runtime Basalt; la fusion, los finetunes y las ablaciones proceden de terceros.

El modelo subyacente es un Gemma 4 de 26.000 millones de parametros totales con 4.000 millones activos (arquitectura MoE, segun la nomenclatura A4B), afinado para generacion de texto y marcado con la etiqueta `not-for-all-audiences`, lo que indica que se trata de una variante sin censura orientada a roleplay y narrativa. El paquete ocupa 18,4 GB e incorpora el drafter para acelerar la generacion mediante decodificacion especulativa.

Su relevancia es practica: permite ejecutar un MoE de 26B con 4B activos en una GPU de consumo de 16 GB (probado en RTX 5060 Ti 16 GB) con velocidades de generacion de 80 a 118 tokens por segundo y un prefill de 2500 a 4500 tokens por segundo. No es un modelo cargable en llama.cpp ni en sus derivados: requiere el runtime Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura A4B del modelo base |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | 4B (4.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato `.basalt` empaquetado; tamano de repo 18,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible explicitamente; derivada como apache-2.0 por los modelos fusionados segun el autor |
| Formato de pesos | `.basalt` (runtime Basalt); incompatible con llama.cpp y derivados |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de 26B con 4B parametros activos, es decir, un transformer con capas de mezcla de expertos dispersas que activan aproximadamente una septima parte de los parametros por token. Sobre esa base, RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B aplica una fusion (merge) realizada con ht-mergekit, y el paquete aqui descrito anade el drafter asistente de Google para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card indica que el modelo deriva de fusiones previas (Naphula/Goetia-26B-A4B-v1.7, SubMaroon/Kitchoon-V3.1-26B-A4B, llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic y google/gemma-4-26B-A4B-it) y que incorpora ablaciones para eliminar rechazos. La innovacion tecnica destacable del paquete es precisamente la decodificacion especulativa con el drafter de Google, que alcanza tasas de aceptacion de entre el 60 % y el 94 % segun el prompt.

## Capacidades

- Generacion de texto en modo conversacional y narrativo, orientada a roleplay y ficcion.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4, aunque no documentados en la model card.
- Decodificacion especulativa integrada mediante el drafter gemma-4-26B-A4B-it-assistant.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Variante sin censura (abliterated) con la etiqueta `not-for-all-audiences`.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado para conversacion de personajes y ficcion, con una variante sin censura que permite contenido adulto; el autor recomienda los presets de SillyTavern de nohurry para modelos Gemma 4.
- Generacion de historias largas en local: con 4B parametros activos y decodificacion especulativa, puede generar entre 80 y 118 tokens por segundo en una RTX 5060 Ti 16 GB, lo que lo hace viable para sesiones narrativas extensas sin depender de la nube.
- Prototipado de asistentes conversacionales en hardware de consumo: al caber en 16 GB de VRAM (10,7 GiB en CUDA0 y 5,3 GiB en RAM en las pruebas del autor), sirve para desarrollar y evaluar chatbots localmente antes de pasar a produccion.
- Procesamiento por lotes de prompts largos: el prefill de 2500 a 4500 tokens por segundo permite procesar documentos o contextos extensos con latencia de arranque reducida.
- Investigacion sobre fusiones de modelos y ablaciones: el paquete permite reproducir y evaluar el efecto de las fusiones ht-mergekit y de las ablaciones sobre el comportamiento del modelo.
- Evaluacion de decodificacion especulativa: al incluir el drafter de Google, es un banco de pruebas para medir tasas de aceptacion y ganancias de throughput en distintos tipos de prompt.
- Generacion creativa asistida en entornos sin conexion: al ejecutarse en local con el runtime Basalt, es adecuado para flujos de escritura creativa con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados por el autor son de inferencia en una RTX 5060 Ti de 16 GB: 80-118 tokens por segundo en generacion, 2500-4500 tokens por segundo en prefill, tasa de aceptacion del drafter del 60-94 % segun el prompt y un reparto de memoria de 10,7 GiB en CUDA0 y 5,3 GiB en RAM.

## Requisitos de hardware

- VRAM estimada: alrededor de 10,7 GiB en GPU mas 5,3 GiB en RAM del sistema, segun las pruebas del autor con el paquete completo de 18,4 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor); cualquier GPU con 12-16 GB de VRAM deberia ser suficiente para el paquete empaquetado.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 5060 Ti; en tarjetas de 12 GB probablemente requiera descargar parte de los pesos a RAM.
- Opciones de despliegue: exclusivamente el runtime Basalt (https://github.com/jesdga95/basalt). No es compatible con llama.cpp ni con sus derivados, lo que excluye Ollama, LM Studio y similares.
- Latencia y throughput: 80-118 tokens por segundo en generacion y 2500-4500 tokens por segundo en prefill en RTX 5060 Ti 16 GB, con el drafter sin ajustar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RPBizkit-Gemma4-v2-26B-A4B-basalt | 26B totales / 4B activos | no disponible | no disponible (derivada apache-2.0) | `.basalt` | Hugging Face, runtime Basalt |
| RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B | 26B totales / 4B activos | no disponible | no disponible | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | apache-2.0 (segun el autor) | no disponible | Hugging Face |
| llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic | 26B totales / 4B activos | no disponible | apache-2.0 (segun el autor) | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Incompatibilidad total con llama.cpp y derivados: solo funciona con el runtime Basalt, lo que reduce las opciones de despliegue y la portabilidad.
- Licencia no explicitada: el autor deriva apache-2.0 de los modelos fusionados, pero ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final incluye un acuerdo legal que restringe el uso a fines no comerciales y con restriccion de edad, sin fichero de licencia explicito. Antes de un uso comercial conviene verificar la cadena de licencias.
- Contenido no apto para todos los publicos: la etiqueta `not-for-all-audiences` y las ablaciones indican que el modelo puede generar contenido adulto o sensible sin filtros.
- Riesgo de alucinacion: no hay datos publicados sobre benchmarks de fidelidad; como modelo de roleplay sin censura, la tendencia a inventar detalles narrativos es esperable.
- Drafter sin ajustar: el autor senala que el drafter de Google no esta ajustado al modelo fusionado, lo que reduce ligeramente la velocidad de generacion.
- Idiomas y contexto no documentados: no se especifican la longitud de contexto ni los idiomas soportados, lo que dificulta planificar su uso en produccion.
- Contribucion minima del publicador: el autor declara que solo empaqueta pesos; no hay garantia de soporte ni mantenimiento.
- Memoria repartida: en GPUs de 16 GB parte de los pesos queda en RAM (5,3 GiB en las pruebas), lo que puede degradar el rendimiento si el ancho de banda del sistema es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Koshkasa/RPBizkit-Gemma4-v2-26B-A4B-basalt
- Modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- Drafter asistente de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Runtime Basalt: https://github.com/jesdga95/basalt
- Presets de SillyTavern recomendados por el autor: https://huggingface.co/nohurry/sillytavern
- Modelos fusionados citados: https://huggingface.co/Naphula/Goetia-26B-A4B-v1.7, https://huggingface.co/SubMaroon/Kitchoon-V3.1-26B-A4B, https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic, https://huggingface.co/google/gemma-4-26B-A4B-it, https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final
