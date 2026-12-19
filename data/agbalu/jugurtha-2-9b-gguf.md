# agbalu/Jugurtha-2-9B-GGUF

## Resumen

Jugurtha-2-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo Jugurtha-2-9B, un modelo de lenguaje causal de segunda generacion desarrollado por agbalu y descrito por su autor como un "modelo fundacional soberano" para el idioma cabilio (Taqbaylit, codigo `kab`, escritura latina). Con 8,95 mil millones de parametros (9.197.093.888 segun los metadatos del Hub), el modelo incorpora razonamiento nativo en cadena de pensamiento (chain-of-thought) y esta orientado a despliegue local en GPU de consumo, Apple Silicon, LM Studio y Ollama.

La relevancia del modelo radica en su enfoque: cubrir una lengua minoritaria y de bajos recursos como el cabilio con un modelo de casi 9B parametros, manteniendo capacidades multilingues en ingles y frances, y con un prompt de sistema "soberano" en taqbaylit incrustado directamente en la cabecera de metadatos de cada archivo GGUF. El repositorio ofrece cinco niveles de cuantizacion (de Q3_K_M a Q8_0) para ajustar el equilibrio entre huella de memoria, velocidad y fidelidad linguistica.

El modelo se publica bajo la licencia AƔBALU Community Model License 1.0, que permite uso personal, educativo, de investigacion y comunitario gratuito, pero exige un acuerdo comercial de pago para uso empresarial, servicios remunerados, trabajo para clientes y salidas monetizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (~8,95B segun la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M (~4,5 GB), Q4_K_M (~5,5 GB), Q5_K_M (~6,6 GB), Q6_K (~7,6 GB), Q8_0 (~9,7 GB); pesos BF16 en el repositorio principal |
| Idiomas soportados | Cabilio (`kab`, Taqbaylit, escritura latina), ingles (`en`), frances (`fr`) |
| Licencia | AƔBALU Community Model License 1.0 (`agbalu-community-model-1.0`) |
| Formato de pesos | GGUF (este repositorio); BF16 en el repositorio base `agbalu/Jugurtha-2-9B` |

## Arquitectura y entrenamiento

La model card identifica el modelo como un transformer causal (`causal-lm`) de segunda generacion con 8,95B parametros y razonamiento nativo en cadena de pensamiento. No se proporcionan detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion, composicion del dataset de entrenamiento ni numero de tokens vistos durante el preentrenamiento.

La innovacion tecnica destacable documentada es el soporte nativo de modo "thinking": el modelo puede emitir trazas internas de razonamiento en taqbaylit delimitadas por etiquetas think, activables o desactivables mediante los parametros `--think=true`/`--think=false` de Ollama o los comandos `/set think` y `/set nothink` en sesion interactiva. Ademas, cada archivo GGUF lleva incrustado en su cabecera de metadatos el prompt de sistema soberano completo en taqbaylit, de modo que LM Studio y Ollama lo aplican automaticamente al cargar el modelo. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional multi-turno en cabilio, ingles y frances.
- Razonamiento en cadena de pensamiento (chain-of-thought) en taqbaylit, con modo thinking activable y desactivable.
- Resolucion de problemas aritmeticos sencillos mediante razonamiento explicito (la model card muestra el ejemplo de 25 x 4).
- Capacidad de seguir un prompt de sistema en taqbaylit incrustado en los metadatos del GGUF.
- Compatibilidad con los formatos de chat `im_start`/`im_end` de llama.cpp.
- Integracion directa con Ollama (ejecucion desde el Hub con `hf.co/agbalu/Jugurtha-2-9B-GGUF`) y LM Studio.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes multi-paso.

## Casos de uso

- **Procesamiento de lengua cabilia en local**: traduccion, redaccion y comprension de textos en taqbaylit en equipos personales, aprovechando que el modelo cubre una lengua con escasa representacion en modelos comerciales.
- **Asistente conversacional en Ollama**: despliegue de un chatbot en taqbaylit o frances con `ollama run hf.co/agbalu/Jugurtha-2-9B-GGUF`, con modo thinking desactivable para respuestas rapidas en atencion directa.
- **Investigacion linguistica y preservacion de lenguas**: generacion de corpus y evaluaciones en cabilio (la model card remite a metricas FLORES+, SIB-200 y BPC en el repositorio principal), util para proyectos academicos de lenguas amaziges.
- **Educacion y desarrollo personal**: uso gratuito bajo la licencia comunitaria para estudiantes, docentes y desarrolladores que quieran experimentar con razonamiento en cadena de pensamiento en una lengua minoritaria.
- **Prototipado en LM Studio**: carga con un clic, descarga de la cuantizacion Q4_K_M (~5,5 GB) y ajuste de GPU Offload al maximo para pruebas de concepto en escritorio.
- **Despliegue en portatiles y dispositivos con recursos limitados**: la variante Q3_K_M (~4,5 GB) esta disenada para entornos con poca memoria, lo que permite ejecutar el modelo en portatiles modestos o dispositivos edge.
- **Tareas analiticas de alta precision linguistica**: la variante Q6_K (~7,6 GB) se recomienda para tareas analiticas complejas y matices linguisticos finos, y Q8_0 (~9,7 GB) para resultados equivalentes a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal `agbalu/Jugurtha-2-9B` para consultar las puntuaciones de FLORES+, SIB-200 y BPC, pero no incluye cifras concretas en este repositorio.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 4,5 GB (Q3_K_M), 5,5 GB (Q4_K_M), 6,6 GB (Q5_K_M), 7,6 GB (Q6_K) y 9,7 GB (Q8_0), segun los tamanos de archivo indicados en la model card; habria que anadir el margen para la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- **GPU recomendadas**: no se especifican modelos concretos. La model card indica que esta optimizado para GPU de consumo y Apple Silicon.
- **Cabe en GPU de consumo**: si, la cuantizacion Q4_K_M (~5,5 GB) es compatible con GPU de consumo con 8 GB o mas de VRAM; Q3_K_M (~4,5 GB) apunta a portatiles y dispositivos con recursos limitados.
- **Opciones de despliegue**: Ollama (ejecucion directa desde el Hub), LM Studio (busqueda y descarga integradas), llama.cpp (`llama-cli` con `-ngl 99` para descarga completa en GPU) y, por extension del formato GGUF, otros motores compatibles.
- **Latencia y throughput**: no disponibles. La model card recomienda fijar GPU Offload al maximo en LM Studio para maximizar el rendimiento de tokens.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de informacion sobre alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Jugurtha-2-9B-GGUF | ~8,95B | No disponible | kab, en, fr | AƔBALU Community Model License 1.0 (comercial con acuerdo de pago) | GGUF |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Licencia restrictiva para uso comercial**: la AƔBALU Community Model License 1.0 solo permite uso personal, educativo, de investigacion y comunitario gratuito. El uso empresarial, los servicios de pago, el trabajo para clientes y las salidas monetizadas requieren un acuerdo comercial de pago; los ejemplos de uso de la model card no conceden permiso comercial. Ademas, aplican los terminos upstream del modelo base.
- **Cobertura linguistica limitada**: solo se declaran cabilio, ingles y frances; el rendimiento fuera de esos idiomas no esta documentado.
- **Riesgo de alucinacion**: no se documentan evaluaciones de fiabilidad ni tasas de alucinacion; como modelo de ~9B parametros, es previsible que genere contenido incorrecto en dominios especializados.
- **Sesgos**: no se documenta informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- **Contexto desconocido**: la longitud de contexto no esta publicada, lo que dificulta planificar el consumo de memoria de la cache KV en produccion.
- **Dependencia del prompt de sistema incrustado**: el comportamiento del modelo asume el prompt soberano en taqbaylit que llevan los GGUF en sus metadatos; usarlo con otros motores o plantillas de chat puede alterar su comportamiento.
- **Cuantizacion y fidelidad**: las cuantizaciones bajas (Q3_K_M) pueden degradar el matiz linguistico; para tareas analiticas se recomienda Q5_K_M o superior.
- **Ecosistema de evaluacion escaso**: no hay benchmarks publicados en este repositorio y el numero de descargas (720) y likes (1) indica una adopcion todavia muy limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/agbalu/Jugurtha-2-9B-GGUF
- Repositorio principal (BF16 y evaluaciones): https://huggingface.co/agbalu/Jugurtha-2-9B
- Licencia del modelo: https://huggingface.co/agbalu/Jugurtha-2-9B-GGUF/resolve/main/LICENSE-MODEL
- Contacto para acuerdos comerciales: abderahmane.ainouche.ai@gmail.com
