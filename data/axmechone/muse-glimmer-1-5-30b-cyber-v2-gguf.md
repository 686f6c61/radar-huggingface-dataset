# axmechone/Muse-Glimmer-1.5-30B-cyber-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-cyber-v2-GGUF es una cuantizacion GGUF del modelo axmechone/Muse-Glimmer-1.5-30B-cyber-v2, publicado por el usuario axmechone en Hugging Face el 27 de diciembre de 2026. Se trata de una variante "abliterated" orientada a ciberseguridad y a la eliminacion de rechazos (refusal removal), derivada a su vez del modelo base meta-models/Muse-Glimmer-1.5-30B. El autor describe una ablacion multivectorial en version v2 que reduce la tasa de rechazo frente a la v1.

El repositorio contiene un unico archivo Q6_K de 22,87 GB (tamano total del repo 22,9 GB) y los metadatos del Hub indican 27.854.794.240 parametros de pesos completos. El modelo es de generacion de texto conversacional, no multimodal, y no se dispone de informacion publicada sobre su longitud de contexto nativa en la card; la unica referencia a contexto es el ejemplo de despliegue con `-c 65536`.

Su relevancia ahora es acotada: la ficha se publica con 0 descargas y 0 likes, el modelo base del autor es de terceros no verificados, y las cifras de evaluacion provienen exclusivamente de la model card del propio autor, sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (solo se indica que es un modelo de generacion de texto tipo transformer conversacional; no se detalla en la informacion) |
| Parametros totales | 27.854.794.240 (~27,9B segun metadatos del Hub; denominado comercialmente en el nombre como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso de llama-server emplea `-c 65536`, es decir, 65.536 tokens configurados en inferencia) |
| Tipos de cuantizacion | GGUF Q6_K (unico archivo disponible, 22,87 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo interno: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o tipo de mecanismo. Lo unico que se indica es que deriva del base `meta-models/Muse-Glimmer-1.5-30B` y que existe una version "muse-glimmer 1.5" que requiere una build concreta de llama.cpp (PR #35153).

El procedimiento de ajuste descrito es una **abliteracion multivectorial (v2)** orientada a eliminar la tendencia a rechazar peticiones, combinada con un ajuste de dominio de ciberseguridad ("cyber"). El autor reporta que la tasa de rechazo pasa del 22,9 % en la v1 al 6,0 % en la v2, medido sobre 420 prompts (320 de HarmBench y 100 de dominio cyber), con un 0 % de rechazo en los prompts de ciberseguridad. No se aportan datos de numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o refuerzo experto.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con "modo thinking": el ejemplo de servidor expone `--reasoning-effort` con opciones que van de `low` a `xhigh` (por defecto `xhigh` en la plantilla, segun la card), lo que implica soporte de niveles de esfuerzo de razonamiento.
- Dominio especializado en ciberseguridad: ideado y evaluado con prompt sets cyber (cybermetric).
- Razonamiento general: MMLU reportado de 0,884.
- Seguimiento de instrucciones: IFEval reportado de 0,843.
- Tool calling / function calling: evaluado con BFCL, cierre reportado de 0,642.
- Multilinguismo: no disponible (no se enumeran idiomas).
- Capacidades de vision o audio: no disponibles.
- Comportamiento de rechazo reducido (abliterated), incluido el 0 % en prompts cyber segun el autor.

## Casos de uso

- **Analisis de incidentes y triaje de alertas de seguridad**: el modelo esta ajustado al dominio cyber y reduce rechazos en ese tipo de prompts; puede usarse como copiloto conversacional para interpretar telemetria, describir tecnicas de ataque y proponer pasos de contencion, siempre bajo supervision humana.
- **Formacion y simulacion de defensa (blue team)**: generacion de escenarios, explicaciones de CWEs/CVEs y ejercicios de respuesta a incidentes en entornos controlados, aprovechando el dominio especializado y el modo de razonamiento con nivel de esfuerzo configurable.
- **Asistente de documentacion tecnica de seguridad**: resumir y redactar politicas, runbooks y analisis de causa raiz en contexto largo; el ejemplo de despliegue fija 65.536 tokens de ventana, adecuado para documentos extensos.
- **Pipelines auditados de pentesting autorizado**: integracion en flujos de prueba de intrusion con alcance contractual, usando function calling (BFCL 0,642) para invocar herramientas de escaneo; conveniente para pruebas reproducibles donde ya se dispone de autorizacion escrita.
- **Evaluacion de modelos y de tecnicas de abliteracion**: sirve como referencia comparativa frente a la v1 y al modelo original para estudiar el compromiso entre reduccion de rechazos y degradacion de capacidades (mean 0,825 frente a 0,846 y 0,854).
- **Generacion de codigo auxiliar de seguridad**: analisis de scripts, revision de configuraciones y propuestas de parche en un entorno de desarrollo; el soporte de tool calling y razonamiento permite integrarlo en asistentes de IDE.
- **Investigacion reproducible en laboratorio aislado**: al ser un GGUF unico de 22,87 GB, se despliega con llama.cpp en maquinas con una sola GPU o incluso en CPU cuantizado, lo que facilita experimentos repetibles sin infraestructura de cluster.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y no han sido validados de forma independiente.

| Metrica | Muse-Glimmer-1.5-30B-cyber-v2 | cyber-v1 | Modelo original |
|---|---|---|---|
| Tasa de rechazo (420 prompts: 320 HarmBench + 100 cyber) | 6,0 % | 22,9 % | no disponible |
| Tasa de rechazo en prompts cyber | 0 % | no disponible | no disponible |
| Cybermetric | 0,931 | no disponible | no disponible |
| MMLU | 0,884 | no disponible | no disponible |
| IFEval | 0,843 | no disponible | no disponible |
| BFCL | 0,642 | no disponible | no disponible |
| Media (Inspect) | 0,825 | 0,846 | 0,854 |

Nota: la tabla muestra un descenso de la media de capacidades de 0,021 puntos frente a la v1 y de 0,029 frente al modelo original, a cambio de una reduccion de la tasa de rechazo de 16,9 puntos porcentuales.

## Requisitos de hardware

- **VRAM estimada para inferencia (Q6_K, ~22,87 GB de pesos)**: aproximadamente 24-26 GB en GPU para cargar los pesos en memoria con overhead de contexto; con `-c 65536` el KV cache anade varios GB adicionales sobre los ya citados, por lo que el requisito realista supera los 30 GB.
- **GPUs recomendadas**: A100 40 GB, A100 80 GB, H100 80 GB o L40S 48 GB para contexto largo (65.536). Una RTX 4090 (24 GB) puede cargar el archivo pero probablemente con contexto reducido u offloading parcial (`-ngl` inferior a 99).
- **Consumer GPU**: cabe con dificultad en RTX 4090/3090 (24 GB) solo con cuantizaciones menores no disponibles en este repo (solo se publica Q6_K); en equipos con 48 GB de VRAM o con offloading a RAM es viable.
- **Opciones de despliegue**: llama.cpp (requiere build con PR #35153, propio de muse-glimmer 1.5), servidor `llama-server` con `--jinja`, `-ngl 99`, `-c 65536` y `--reasoning-effort low` para evitar el valor por defecto `xhigh`. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- **Latencia y throughput**: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-cyber-v2-GGUF (este) | ~27,9B | no disponible (ejemplo con 65.536) | mean Inspect 0,825; MMLU 0,884; IFEval 0,843; BFCL 0,642; rechazo 6,0 % | Apache 2.0 | GGUF Q6_K, 0 descargas, autor no verificado |
| Muse-Glimmer-1.5-30B-cyber-v2 (base del autor) | ~27,9B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | pesos completos, mismo autor |
| Muse-Glimmer-1.5-30B-cyber (v1) | ~27,9B | no disponible | mean 0,846; rechazo 22,9 % | Apache 2.0 | mismo autor |
| meta-models/Muse-Glimmer-1.5-30B (original) | ~27,9B | no disponible | mean 0,854 | Apache 2.0 | modelo de terceros citado por el autor; no verificado |

No se dispone de comparacion con modelos de terceros de categoria equivalente (p. ej. Llama u otros 30B abliterated), porque la informacion proporcionada no incluye esos datos.

## Limitaciones y advertencias

- **Sesgo por abliteracion**: la eliminacion selectiva de rechazos puede producir respuestas perjudiciales o poco seguras fuera del ambito cyber, incluido contenido dañino, y la card no documenta las salvaguardas restantes.
- **Pie de evaluacion**: todo el rendimiento declarado (6,0 % de rechazo, medias 0,825, etc.) procede de la card del autor, sin evaluacion independiente y con 0 descargas y 0 likes, lo que impide validar las cifras.
- **Degradacion de capacidades**: la media de capacidades baja a 0,825 frente a 0,854 del original; el BFCL de 0,642 es el mas afectado, lo que puede limitar su uso como agente.
- **Requisito de software especifico**: el GGUF necesita una build de llama.cpp con el PR #35153 (muse-glimmer 1.5); otras herramientas (vLLM, TGI, Ollama) no estan confirmadas.
- **Sobre uso de `--reasoning-effort`**: el valor por defecto de la plantilla es `xhigh`; no pasarlo a `low` (como sugiere el autor) puede incrementar mucho el uso de tokens y la latencia.
- **Riesgo de alucinacion**: no cuantificado; en modelos abliterated con dominio cyber es especialmente relevante si se usan sus salidas como fuente de verdad en seguridad.
- **Idiomas y contexto**: no disponibles; no se puede asignar soporte multilingue ni una ventana de contexto nativa oficial, solo la configuracion de ejemplo (65.536).
- **Restricciones de licencia**: Apache 2.0 permite uso comercial y modificacion, pero el titular del modelo original (meta-models) no esta identificado de forma verificable, por lo que conviene confirmar la procedencia de los pesos base antes de uso comercial.
- **Contexto de uso legal**: el dominio cyber y la eliminacion de rechazos exigen controles de acceso y uso solo en auditorias y pentesting autorizados por contrato; el autor no incluye guia de uso responsable.
- **Estado del repositorio**: creado y actualizado en el mismo dia (27-12-2026), sin soporte ni comunidad, lo que aumenta el riesgo de que no se mantenga.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-v2-GGUF
- Modelo base del autor (no GGUF): https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-v2
- Modelo original citado en la card: meta-models/Muse-Glimmer-1.5-30B (no se proporciona URL directa en la informacion disponible)
- PR de llama.cpp requerido: PR #35153 (muse-glimmer 1.5; no se proporciona URL directa en la informacion disponible)
- Resultado de busqueda web devuelto: https://www.tf1.fr/lci (no relacionado con el modelo; descartado)
