# gal-run/gal

## Resumen

GAL es un repositorio de investigación de gal-run (GAL Monorepo) que agrupa un *ensemble* de modelos orientados a la seguridad y gobernanza de agentes de IA: modelos que deciden si una acción de un agente está permitida, predicen cuándo se requiere intervención humana y aplican un conjunto determinista de principios a cada caso. El repositorio no contiene un único modelo entrenado, sino las tarjetas, *whitepapers* (16 PDF, fechados el 15 de diciembre de 2026), evidencia y planes de datos de cada rol del ensemble.

Es relevante ahora porque documenta explícitamente la retirada de componentes de producto (la red de gobernanza v1.2 y el modelo de mensajes por palabras clave de preflight, GAL Raptor 1.7.45) por no cumplir la regla de datos del proyecto, y porque distingue qué roles se abordan con pesos entrenados (marcados como *model*: governance y swift), cuáles se posponen (*model-later*: preflight, enforcement, enforcement-forecast), cuáles se delegan a APIs/LLMs existentes (*no-model*) y cuáles nunca deberían entrenarse (*model-never*).

La información disponible es una descripción del repositorio y de la arquitectura funcional del ensemble; no se publican pesos, datasets, parámetros, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio no publica checkpoints; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de red concreta para un único modelo. Describe un *ensemble* de roles funcionales dentro de GAL Runtime, cada uno con su tarjeta (`CARD.md`), *whitepaper* (`PAPER.md`) y evidencia (`EVIDENCE.md`). Los roles cubren gobernanza (qué regla aplica, solo como consejo; el *enforcer* permanece en código), preflight (¿necesitará este paso un humano?), enforcement (qué controles aplican a una acción), visión (¿debe enviarse la escena de cámara?), cosmos (cantidades de emulador), mejora de *harness*, previsión de *enforcement*, inyección/activación de control, enrutado de mejora, conciencia del agente en una llamada de herramienta, revisión de pantalla, *swift* (propuestas de código y configuración), mejora de modelos, selección de contexto y un *rig* de búsqueda de arquitecturas (*sweeper*).

Según la tarjeta, solo los roles marcados como *model* tienen pesos entrenados; el resto son propuestas con arquitectura candidata, plan de datos y motivo de aplazamiento, o se delegan a APIs/LLMs existentes. No se aportan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO), innovaciones técnicas de arquitectura ni detalles de entrenamiento. Se indica explícitamente que los pesos, checkpoints, datasets y logs de evaluación permanecen en el monorepo privado y no se publican.

## Capacidades

- Decisión de permiso de acciones de agentes (rol governance, con veredicto de consejo; la aplicación determinista de reglas queda en código).
- Predicción de cuándo se requiere intervención humana en un paso dado (preflight).
- Identificación de controles aplicables a una acción y previsión de controles (enforcement, enforcement-forecast).
- Evaluación de si una escena de cámara debe enviarse (vision, con veredicto de que no debería ser un VLM).
- Medición de magnitudes de emulador (cosmos).
- Mejora de *harness* de agentes, enrutado de decisiones de mejora y mejora de procedimientos de desarrollo de modelos (roles delegados a LLM/API).
- Detección de temporización de llamadas a herramientas y activación de control (inyección, delegado a API).
- Revisión de pantalla (delegado a LLM).
- Propuestas de código y configuración (rol swift, marcado como *model* de coding).
- Selección opcional de contexto (delegado a LLM).
- No se documentan capacidades de tool calling nativo, agentes multi-paso, multilingüismo, modo de razonamiento ni visión/audio como características de un modelo concreto.

## Casos de uso

- Gobernanza de acciones en un agente en producción: usar el modelo de governance como asesor que selecciona la regla aplicable a una acción propuesta, mientras un componente determinista en código aplica la decisión final; reduce errores de aplicación de políticas al separar consejo y ejecución.
- Aprobación humana anticipada en flujos automatizados: el rol preflight puntúa cada paso para predecir si requerirá revisión humana, permitiendo encolar solicitudes de aprobación solo cuando sea necesario.
- Auditoría de controles aplicables: enforcement y enforcement-forecast asocian a cada acción los controles exigidos por un conjunto de principios determinista, útil para generar registros de cumplimiento.
- Filtrado de datos de cámara: el rol vision decide si la escena debe enviarse, evitando transmisión innecesaria de imágenes en pipelines con restricciones de privacidad.
- Generación asistida de código y configuración: el rol swift produce propuestas de código o ficheros de configuración para el *harness* del agente, revisadas antes de integrarse.
- Construcción de *harnesses* de agentes: los roles delegados a LLM (harness-improvement, improvement-router) se usarían invocando APIs existentes para decidir cuándo y cómo mejorar el *harness*, en lugar de mantener modelos propios.
- Búsqueda de arquitecturas: el rol sweeper actúa como *rig* de búsqueda para explorar configuraciones de arquitectura antes de entrenar un rol candidato.
- Evaluación de riesgos de inyección: el rol injection, como API, analizaría la temporización de llamadas a herramientas para detectar activaciones de control anómalas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio referencia ficheros `EVIDENCE.md` con "las cifras con fuente detrás de la tarjeta", pero los valores no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni pesos).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles; no se proporcionan pesos, por lo que no es aplicable vLLM, llama.cpp, Ollama ni TGI con los artefactos publicados.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAL (gal-run/gal) | no disponible | no disponible | no disponible | Apache-2.0 | Solo documentación; pesos privados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos de la misma categoría (gobernanza de agentes y *ensemble* de roles) en el material proporcionado.

## Limitaciones y advertencias

- No se publican pesos ni datasets: el repositorio no es un modelo ejecutable, por lo que no puede desplegarse en producción con los artefactos disponibles.
- La mayoría de roles son propuestas o declaraciones de que se implementarán con APIs/LLMs existentes; sus tarjetas describen diseños candidatos, no rendimiento medido.
- La red de gobernanza v1.2 (23 de diciembre de 2026) y el modelo de mensajes por palabras clave de preflight (GAL Raptor 1.7.45) fueron retirados de los productos GAL por no cumplir su regla de datos; los PDF están fechados el 15 de diciembre de 2026, antes de esas retiradas, por lo que parte de la documentación puede estar desactualizada respecto al estado del código.
- Un governance v0 reentrenado se describe como un checkpoint separado, opcional y solo advisory; no se deben asumir garantías de decisión determinista por parte del modelo.
- El rol governance es asesor; la aplicación de controles permanece en código, así que cualquier diseño que delegue la aplicación de políticas en el modelo es incorrecto.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, aunque aplican a cualquier componente basado en LLM.
- Soporte de idiomas no declarado.
- La licencia Apache-2.0 cubre la documentación y el código publicados; los pesos y datasets, privados, no quedan cubiertos por esta licencia.
- El tamaño del repositorio es de 0.0 GB y el número de descargas y *likes* es 0, lo que indica ausencia de artefactos publicados y nula tracción verificable.

## Enlaces

- Hugging Face: https://huggingface.co/gal-run/gal
- Sitio web: https://gal.run
- Código fuente (GAL Monorepo): https://github.com/gal-run/gal
