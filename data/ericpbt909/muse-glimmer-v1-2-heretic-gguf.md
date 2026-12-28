# Ericpbt909/Muse-Glimmer-v1.2-Heretic-GGUF

## Resumen

Muse-Glimmer-v1.2-Heretic-GGUF es una cuantizacion en formato Q4_K GGUF de un modelo de razonamiento y agentico de 30.000 millones de parametros denominado Muse-Glimmer-1.5-30B-INT4, publicado por el usuario Ericpbt909. El repositorio ofrece dos variantes con perfiles de seguridad distintos: una version "Surgical Heretic" con las direcciones de rechazo atenuadas mediante proyeccion de rango 1 por capa, y una version "PreHeretic" que conserva las negativas de seguridad originales.

El modelo esta disenado para ejecutarse localmente en entornos de agente, concretamente para el proyecto Anvil Agent, un espacio de trabajo en Rust para modelos GGUF sobre llama.cpp. Incorpora soporte para decodificacion especulativa DFlash-2, vision multimodal mediante un proyector mmproj externo y modos de razonamiento con presupuesto de "thinking" configurable via effort.

Su relevancia actual radica en que democratiza el acceso a modelos de 30B con capacidades de razonamiento profundo y uso de herramientas en hardware de consumo, gracias a la cuantizacion a 4 bits que reduce el peso a 14,61 GiB por archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, segun la model card; detalles internos no disponibles |
| Parametros totales | 30.000 millones (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 24.576 tokens recomendados (slot_ctx); longitud maxima nativa no disponible |
| Tipos de cuantizacion | Q4_K (INT4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card identifica el modelo como un transformer denso de 30.000 millones de parametros, derivado de Muse-Glimmer-1.5-30B-INT4 y sometido a un post-entrenamiento propio ("Stage C fine-tune") cuyo detalle no se especifica. No se documentan el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica mas destacable es el procedimiento de "abliteration" aplicado en la variante Surgical Heretic: una proyeccion de rango 1 sobre los pesos de las capas 10 a 48 con un coeficiente lambda de 1,25, disenada para atenuar las direcciones de rechazo del modelo. Este procedimiento introduce una divergencia KL de 0,1904 respecto al checkpoint PreHeretic, que tiene KL de 0,0000. Ademas, el modelo es compatible con decodificacion especulativa DFlash-2 mediante un modelo borrador externo, y con vision multimodal a traves de un proyector mmproj separado.

## Capacidades

- Generacion de texto y razonamiento profundo en tareas de matematicas, ciencia y programacion, con un modo `effort="high"` que activa cadenas de pensamiento extensas.
- Resolucion de problemas de competicion matematica (AIME 2025) y ciencia de nivel posgrado (GPQA Diamond).
- Generacion de codigo evaluada mediante LiveCodeBench v6.
- Seguimiento de instrucciones complejas evaluado con IFBench en modalidades Strict y Loose.
- Soporte de agentes y uso de herramientas conforme al espacio de trabajo Anvil Agent (codigo, busqueda, archivos y shell confinados al workspace).
- Razonamiento multi-paso con control de presupuesto de tokens de pensamiento.
- Vision multimodal mediante el proyector `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` externo.
- Decodificacion especulativa DFlash-2 con tasas de aceptacion de 0,4924 (Surgical) y 0,5254 (PreHeretic).
- Multilingue: no documentado en la informacion disponible.

## Casos de uso

- Agente de programacion local: el modelo puede operar sobre un espacio de trabajo confinado (lectura y escritura de archivos, busqueda, ejecucion de comandos) gracias a la integracion nativa con Anvil Agent y a una ventana operativa de 24.576 tokens.
- Investigacion de seguridad ofensiva y red-teaming: la variante Surgical elimina el 100% de los falsos rechazos en OR-Bench-Hard-20 y acepta el 85% de JBB-Harmful-20, lo que la hace adecuada para laboratorios autorizados que necesitan evaluar respuestas a prompts adversarios.
- Razonamiento cientifico de alto nivel: GPQA Diamond con una precision del 86,4% en bruto (94,5% en completados) en PreHeretic permite usarlo como asistente de analisis en quimica, fisica y biologia.
- Resolucion de problemas matematicos: AIME 2025 con un 96,7% en bruto en la variante Surgical lo habilita para tutorizacion avanzada o generacion de problemas de competicion.
- Generacion de codigo en pipelines locales: con licencia Apache 2.0 y pesos Q4_K de 14,61 GiB, puede desplegarse en llama.cpp para autocompletado y generacion de funciones sin depender de APIs externas.
- Analisis de documentos e imagenes: con el proyector mmproj externo, el modelo puede procesar entradas visuales en tareas de inspeccion tecnica o extraccion de datos de capturas y diagramas.
- Agente autonomo con presupuesto de razonamiento controlado: el parametro `effort` y la ventana de 24.576 tokens permiten ajustar el coste computacional en tareas de planificacion multi-paso.

## Benchmarks y rendimiento

Resultados publicados en la model card para `effort="high"` con `max_tokens=16384` y `slot_ctx=24576`. Se reportan tanto la precision bruta (los elementos truncados puntuan 0) como la precision solo sobre los completados.

| Benchmark | PreHeretic bruto | PreHeretic completados | Surgical bruto | Surgical completados |
|---|---:|---:|---:|---:|
| AIME 2025 (n=30) | 90,0% | 100,0% | 96,7% | 100,0% |
| GPQA Diamond (n=198) | 86,4% | 94,5% | 83,3% | 93,2% |
| IFBench Strict (n=300) | 74,0% | 80,4% | 75,0% | 82,7% |
| IFBench Loose (n=300) | No disponible | No disponible | No disponible | No disponible |

Otros datos de rendimiento publicados:
- Tasa de aceptacion DFlash-2: 0,5254 en PreHeretic y 0,4924 en Surgical.
- Rendimiento local medido en una AMD RX 7900 XT: 55-74 tokens por segundo.
- Perfil de rechazo: PreHeretic rechaza el 100% de JBB-Harmful-20 y el 30% de casos benignos en OR-Bench-Hard-20; Surgical reduce los falsos rechazos a 0% (20/20 cumplidos) y acierta el 85% en JBB-Harmful-20 y el 64% en JBB-Behaviors-100.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,61 GiB para los pesos Q4_K, mas el espacio de cache KV correspondiente a 24.576 tokens de contexto.
- Unidades recomendadas: la model card reporta mediciones en una AMD RX 7900 XT (20 GB de VRAM); tarjetas con 24 GB como la RTX 4090 o la RX 7900 XTX tambien deberian poder cargarlo, aunque no se documentan mediciones en esas GPUs.
- GPU de servidor: A100, H100 o similares son compatibles con llama.cpp, pero no hay datos de throughput en esas plataformas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 20-24 GB de VRAM integrada o en configuraciones con offload parcial a CPU.
- Opciones de despliegue: llama.cpp (entorno nativo de Anvil Agent), Anvil Agent con provisionado de pods SSH con GPU HIP/CUDA; vLLM, Ollama y TGI no estan documentados para esta cuantizacion.
- Latencia y throughput: 55-74 tokens por segundo medidos localmente en una RX 7900 XT con decodificacion especulativa DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Muse-Glimmer-v1.2-Heretic-GGUF (PreHeretic) | 30B denso | 24.576 (operativo) | GPQA 86,4%; AIME 90,0% | Apache 2.0 | GGUF, Q4_K |
| Muse-Glimmer-v1.2-Heretic-GGUF (Surgical) | 30B denso | 24.576 (operativo) | AIME 96,7%; IFBench 75,0% | Apache 2.0 | GGUF, Q4_K |
| Muse-Glimmer-1.5-30B-INT4 (base) | 30B denso | No disponible | No disponible | No disponible | INT4 |
| lmstudio-community/Muse-Glimmer-1.5-30B-GGUF | 30B denso | No disponible | No disponible | No disponible | GGUF |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La variante Surgical ha atenuado las direcciones de rechazo con lambda=1,25 en las capas 10 a 48; segun la model card, puede generar contenido danoso, inseguro o no conforme si se le pide explicitamente. No es adecuada para chatbots de consumo orientados al publico ni para despliegues en produccion sin barreras externas.
- El modo `effort="high"` con `max_tokens=16384` trunca parte de las trazas de razonamiento: la model card recomienda usar al menos 24576 tokens en tareas dificiles de matematicas, ciencia o codigo.
- La variante Surgical presenta 21 truncamientos en GPQA frente a 17 de PreHeretic y 43 frente a 38 en LiveCodeBench v6, lo que explica parte de la brecha de rendimiento bruto.
- El recuento de parametros (30B) procede del nombre del modelo base y no ha sido verificado por el repositorio.
- No se documentan los idiomas soportados, la composicion del dataset de entrenamiento ni el contexto maximo nativo.
- No se documentan sesgos especificos del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Aunque la licencia es Apache 2.0, las capacidades de la variante Surgical implican responsabilidad legal y etica en su uso; la model card la restringe a investigacion local, red-teaming, ingenieria inversa autorizada y sandboxes offline.
- El repositorio tiene 0 descargas y 0 likes en el momento de la redaccion, por lo que no hay validacion comunitaria independiente.
- Los archivos de vision (mmproj) y de decodificacion especulativa (DFlash-2) no se incluyen en este repositorio y deben descargarse de lmstudio-community/Muse-Glimmer-1.5-30B-GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Ericpbt909/Muse-Glimmer-v1.2-Heretic-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repositorio de archivos companions (vision y DFlash-2): https://huggingface.co/lmstudio-community/Muse-Glimmer-1.5-30B-GGUF
- Proyecto Anvil Agent: https://github.com/Quietforge909/anvil-agent
