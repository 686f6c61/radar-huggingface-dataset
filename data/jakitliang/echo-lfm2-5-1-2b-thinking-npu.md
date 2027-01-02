# jakitliang/Echo-LFM2.5-1.2B-Thinking-NPU

## Resumen

Echo-LFM2.5-1.2B-Thinking-NPU es una exportacion no oficial a OpenVINO del modelo LiquidAI/LFM2.5-1.2B-Thinking de Liquid AI, realizada por el desarrollador jakitliang para su runtime Echo. El paquete convierte los pesos y el grafo originales a representacion intermedia (IR) de OpenVINO en modo stateful, cuantizada a INT4 simetrico con tamano de grupo 128 y respaldo INT8, e incluye tambien el tokenizador y el detokenizador exportados a OpenVINO IR. El objetivo es ejecutar un modelo de 1.200 millones de parametros con capacidad de razonamiento directamente sobre la NPU integrada de Intel (probado en Intel NPU 3720), sin depender de GPU dedicada.

El modelo base es un checkpoint de la familia LFM2.5 de Liquid AI especializado en razonamiento: siempre genera una fase de pensamiento antes de responder y no dispone de interruptor para desactivarla, a diferencia del checkpoint Instruct. La relevancia de esta ficha radica en que permite inferencia local en portatiles y equipos de escritorio con NPU Intel, con una ventana configurada de 32K tokens en las pruebas realizadas por el autor. La licencia aplicable es la LFM Open License v1.0, con limitaciones de uso comercial, y la licencia del software Echo no se extiende a estos archivos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2.5 de Liquid AI; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.200 millones (segun el nombre del checkpoint: 1.2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (contexto configurado en las pruebas del autor; maximo nativo no disponible) |
| Tipos de cuantizacion | INT4 simetrico con group size 128 y respaldo INT8 (formato OpenVINO) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiqueta `other`; incluye limitacion de uso comercial) |
| Formato de pesos | OpenVINO IR stateful (grafo y pesos), tokenizador y detokenizador en OpenVINO IR |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM2.5-1.2B-Thinking ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de exportacion: los pesos y el grafo originales se convirtieron a OpenVINO IR en modo stateful, se cuantizaron a INT4 simetrico con group size 128 y respaldo INT8, y se exportaron tambien el tokenizador y el detokenizador a OpenVINO IR. La plantilla de chat original se conserva sin cambios.

Como innovacion practica destaca la ejecucion sobre NPU Intel mediante OpenVINO GenAI: el autor verifico con pruebas de humo (smoke tests) peticiones cortas, streaming de tool calls y resultados de herramientas sobre una Intel NPU 3720 con OpenVINO GenAI 2026.5.1 y 32K de contexto configurado. El modelo razona siempre antes de responder, sin opcion de desactivar el modo thinking en Echo.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento obligatorio (siempre piensa antes de responder; emplea etiquetas think en su plantilla).
- Generacion de codigo y resolucion de tareas de razonamiento, heredadas del checkpoint LFM2.5-1.2B-Thinking (sin benchmarks publicados en la informacion disponible).
- Soporte de tool calling con streaming, segun las pruebas de humo realizadas por el autor.
- Manejo de resultados de herramientas (tool results) en flujos conversacionales.
- Contexto configurable de hasta 32K tokens en la configuracion probada.
- Ejecucion en NPU Intel mediante OpenVINO, orientada a inferencia local de bajo consumo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes locales en portatiles con NPU Intel: el modelo se ejecuta via `elm serve lfm2.5:1.2b-thinking` sobre la NPU 3720, lo que permite un asistente conversacional sin GPU dedicada y con consumo reducido, adecuado para equipos de desarrollo portatiles.
- Agentes de herramientas en local: el soporte probado de streaming de tool calls y de resultados de herramientas permite integrar el modelo en flujos de agentes que invocan APIs o funciones del sistema sin salir del equipo.
- Automatizacion de tareas de razonamiento en el borde: con 32K de contexto configurado, puede procesar documentos moderadamente largos (informes, logs, correos encadenados) y razonar sobre ellos en entornos sin conectividad o con requisitos de privacidad.
- Prototipado de pipelines de IA en CPU/NPU: al estar en OpenVINO IR, encaja en despliegues OpenVINO existentes y sirve para validar aplicaciones antes de migrar a modelos mayores o a GPU.
- Generacion de codigo asistida en IDE local: el modelo puede completar y explicar fragmentos de codigo en un editor integrado que consuma el endpoint local de Echo, con la ventaja de no enviar codigo a servicios externos.
- Educacion e investigacion sobre inferencia cuantizada: util como banco de pruebas para estudiar el efecto de la cuantizacion INT4 (group size 128) con respaldo INT8 sobre un modelo de razonamiento de 1.2B en hardware NPU.
- Chat de soporte interno con contexto largo: conversaciones multi-turno de hasta 32K tokens para consultas tecnicas internas, desplegado en escritorios corporativos con NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 0.7 GB en disco con cuantizacion INT4 (group size 128) y respaldo INT8; la memoria de ejecucion depende del runtime OpenVINO y del contexto configurado (32K en las pruebas del autor), pero no se proporcionan cifras exactas.
- GPU recomendadas: no aplica; el export esta orientado a NPU Intel. No hay datos de ejecucion en A100, H100 ni RTX 4090 en la informacion disponible.
- Compatibilidad consumer: validado en Intel NPU 3720 (NPU integrada de Intel) con OpenVINO GenAI 2026.5.1; no se documentan pruebas en otras NPU ni en GPUs de consumo.
- Opciones de despliegue: runtime Echo (`elm serve lfm2.5:1.2b-thinking` tras colocar el export en `models/lfm2.5-1.2b-thinking-npu`), con una build de Echo que lo soporte; el formato es OpenVINO IR, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin reconversion.
- Latencia y throughput: no disponibles; el autor solo reporta pruebas de humo funcionales (peticiones cortas, streaming de tool calls y tool results) sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Echo-LFM2.5-1.2B-Thinking-NPU | 1.2B | 32K configurado | OpenVINO IR INT4 | LFM Open License v1.0 | Export no oficial para NPU Intel; razonamiento siempre activo |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | 1.2B | no disponible | pesos originales (no especificado) | LFM Open License v1.0 | Checkpoint oficial de Liquid AI; requiere runtime estandar, no especifico de NPU |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | no disponible | pesos originales (no especificado) | LFM Open License v1.0 | Variante sin razonamiento obligatorio; mencionada en la model card |
| Otros modelos de ~1.2B en OpenVINO INT4 | no disponible | no disponible | OpenVINO IR | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Export no oficial: no esta publicado por Liquid AI; la calidad y fidelidad del modelo cuantizado dependen del proceso de conversion de jakitliang y no hay evaluaciones publicadas que las respalden.
- Razonamiento siempre activo: el modelo genera tokens de pensamiento en cada peticion, lo que aumenta la latencia y el consumo de tokens; Echo no ofrece interruptor para desactivarlo.
- Licencia restrictiva: la LFM Open License v1.0 incluye una limitacion de uso comercial que debe revisarse antes de cualquier despliegue productivo; la licencia del software Echo no cubre estos archivos.
- Cuantizacion INT4: puede degradar la precision en tareas de razonamiento y codigo respecto al checkpoint original en mayor precision; no hay benchmarks que cuantifiquen la perdida.
- Idiomas no documentados: se desconoce la cobertura linguistica real, especialmente en castellano.
- Compatibilidad limitada: solo funciona con el runtime Echo y OpenVINO; no es utilizable directamente en ecosistemas como llama.cpp, vLLM u Ollama.
- Validacion superficial: las pruebas del autor son smoke tests (peticiones cortas, streaming de tool calls, tool results) en una unica plataforma (Intel NPU 3720, OpenVINO GenAI 2026.5.1); no hay datos de latencia, throughput ni estabilidad en sesiones largas.
- Riesgo de alucinacion: inherente a modelos de 1.2B en tareas abiertas; no se han publicado evaluaciones de fiabilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema minimo y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakitliang/Echo-LFM2.5-1.2B-Thinking-NPU
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Revision concreta del base referenciada: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27d2861d1eacc9d29ccb68840344a0
- Runtime Echo: https://github.com/jakitliang/echo
- Licencia: LICENSE dentro del repositorio del modelo
