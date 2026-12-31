# mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF es la distribucion en formato GGUF de las cuantizaciones estaticas del modelo hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16, una variante "abliterated" y sin filtros de seguridad del Qwen4 MoE de 35B parametros totales con aproximadamente 3B activos (segun la nomenclatura A3B). El encargado de las cuantizaciones es mradermacher, autor conocido en el ecosistema GGUF, que publica el 24 de diciembre de 2026 una bateria completa de ficheros desde Q2_K hasta Q8_0, junto con los ficheros mmproj para su uso multimodal en llama.cpp.

El modelo base incorpora capacidades multimodales segun las etiquetas del repo (multimodal) y esta disenado para despliegue en entornos locales y en servidores con vLLM, manteniendo la arquitectura MoE del Qwen4, que activa solo una fraccion pequena del total de parametros por token. Esto permite inferencia con latencia de un modelo de ~3B activos a pesar de contar con 35B totales.

Su relevancia actual radica en que ofrece una alternativa a la censura del modelo original para desarrolladores e investigadores que necesitan respuestas sin rechazos para evaluacion de seguridad, red teaming o generacion de contenido sensible, en un paquete practico (GGUF) que funciona en consumer GPU con cuantizaciones Q4_K_M de unos 36,7 GB. La licencia declarada es Apache-2.0, la misma que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal |
| Parametros totales | 56.376.690.560 (metadatos Hub, pesos completos) — nomenclatura comercial 35B |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 (tambien disponibles quants imatrix en el repo i1-GGUF) |
| Idiomas soportados | Ingles (segun campo language de la model card; resto no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (los pesos BF16 originales estan en hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen4 MoE, un transformer con mezcla de expertos en el que solo una fraccion reducida de parametros se activa por token (la nomenclatura A3B indica del orden de 3B activos sobre 35B totales en la denominacion comercial, aunque los metadatos del Hub reflejan 56,4B parametros en los tensores de pesos). El modelo es multimodal segun las etiquetas del repositorio, lo que justifica la publicacion de ficheros proyectores multimodales (mmproj) en cuantizacion Q8_0 y f16 para permitir entrada de imagenes en llama.cpp.

El modelo ha pasado por una proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) que reduce el comportamiento de rechazo del modelo original, segun se indica en la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF/DPO o tecnicas de decodificacion especulativa en la informacion proporcionada. La cuantizacion procede de la version BF16 publicada por hletrd, cuantizada por mradermacher en modo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generacion de texto conversacional en ingles, con comportamiento sin censura (abliterated).
- Capacidades multimodales (entrada de imagenes) mediante los ficheros mmproj-Q8_0 y mmproj-f16.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles confirmado; otros idiomas no disponibles.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.
- Compatibilidad con vLLM y endpoints compatibles (segun tags: vllm, endpoints_compatible).
- Uso en transformers (libreria declarada) y en llama.cpp gracias al formato GGUF.

## Casos de uso

- Red teaming y evaluacion de seguridad de IA: el modelo, al tener reducido el comportamiento de rechazo, sirve para generar prompts adversarios y analizar respuestas del sistema sin que el filtro del propio LLM bloquee las pruebas.
- Generacion de contenido editorial sensible: guiones, dialogos o ficcion con violencia o temas adultos en un entorno de investigacion o produccion controlada, evitando las tasas de rechazo del modelo original.
- Investigacion academica sobre alineacion y seguridad: permite estudiar el efecto del abliteration comparando respuestas antes y despues de la eliminacion de direcciones de rechazo, en un contexto de laboratorio.
- Despliegue local con llama.cpp en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) permiten ejecutar el modelo en una maquina con GPU de 48 GB sin necesidad de servidor dedicado.
- Analisis multimodal de documentos e imagenes: gracias a los ficheros mmproj, el modelo puede procesar capturas de pantalla o fotografias junto con texto en pipelines de anotacion o extraccion de datos dentro de un entorno aislado.
- Generacion de codigo y texto sin bloqueos en sandboxes de desarrollo: la cuantizacion Q8_0 (60,4 GB) ofrece la mayor fidelidad para evaluar el modelo en pipelines de CI/CD o agentes de programacion en local, aunque la falta de especificacion sobre tool calling obliga a verificar esa capacidad.
- Base para fine-tuning sobre tareas especificas sin restricciones de contenido: al venir de la version BF16 y con licencia Apache-2.0, es una base util para experimentar con ajustes sobre dominios donde el modelo censurado introduce sesgos en las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun la tabla de cuantizaciones publicada): Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Anadir aproximadamente 0,7-1,0 GB si se usa soporte multimodal (mmproj).
- GPU recomendadas: Q4_K_M (~36,7 GB) cabe en A6000 (48 GB), L40S (48 GB) y A100 80GB; Q8_0 (~60,4 GB) cabe en A100 80GB y H100 80GB.
- Consumer GPU: las cuantizaciones Q2_K a Q4_K_S solo caben en GPU con 32 GB o mas (RTX 5090, si se dispone de 32 GB). En GPUs de 24 GB (RTX 4090, 3090) es necesario offload parcial a CPU via llama.cpp con Q2_K/Q3 o dividir el modelo en RAM del sistema.
- Opciones de despliegue: llama.cpp (GGUF), vLLM (con soporte GGUF o usando los pesos BF16 del modelo base hletrd), transformers, y cualquier framework compatible con GGUF.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3B activos por token, es razonable esperar throughput alto frente a un modelo denso de 35B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3 (este) | 56,4B en metadatos / ~3B activos (nomenclatura A3B) | no disponible | Apache-2.0 | Si | Variante abliterated y multimodal |
| Modelo base hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 | 56,4B / ~3B activos | no disponible | Apache-2.0 | No (BF16) | Mismo modelo sin cuantizar |
| Modelo Qwen4-35B-A3B original (no cuantizado, con filtros) | ~35B / ~3B | no disponible | no disponible | no disponible | Version no abliterated; no forma parte de la informacion proporcionada |
| Alternativas densas de 32B-70B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- El modelo es "uncensored" (abliterated): puede producir contenido ofensivo, incorrecto o inseguro. No incluye filtro de seguridad; hay que anadir capas propias si se usa en produccion.
- La model card exige aceptar una puerta de acceso (gated) con declaracion de ser mayor de 18 anos y de responsabilidad sobre el uso. Sin embargo, el repo de cuantizaciones indica que el acceso se concede al instante.
- No se dispone de informacion sobre sesgos especificos del modelo, pero el proceso de abliteration puede degradar capacidades de razonamiento, instrucciones de seguridad y factualidad en comparacion con el modelo original.
- Riesgo elevado de alucinacion: no hay benchmarks publicados que validen el rendimiento tras la abliteration.
- Solo ingles como idioma confirmado; no hay informacion sobre el comportamiento en castellano u otros idiomas.
- La longitud de contexto y el soporte de tool calling no estan documentados en la informacion disponible, por lo que deben verificarse antes de usarlo en agentes o pipelines largos.
- La licencia Apache-2.0 del modelo no exime del cumplimiento legal en cuanto a contenido generado; el autor advierte explicitamente contra el contenido sexual con menores.
- El tamano del repositorio (413 GB) y el gran numero de cuantizaciones exigen planificar espacio de disco en descargas.
- Posible discrepancia entre la nomenclatura comercial (35B) y los parametros reportados por el Hub (56,4B); conviene verificar arquitectura y configuracion antes de fijar requisitos de memoria.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF
- Modelo base (BF16): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF
- Visor de ficheros y descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones (grafico de ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora del autor: https://www.nethype.de/
