# Kiyo1130/Inkling2-mini-unlock-PHOTON

## Resumen

Inkling2-mini-unlock-PHOTON es un contenedor de pesos en formato PHOTON v1 publicado por el usuario Kiyo1130 para su uso con HierGen, un runtime de inferencia propio. El repositorio no contiene un modelo entrenado desde cero, sino un empaquetado que agrupa los pesos cuantizados de un modelo base denominado "Inkling", un conjunto de pesos de jerarquía correspondientes al paso 112 del entrenamiento y la configuración de ejecución necesaria para cargarlo. El chat template va embebido en el modelo base.

La relevancia de esta publicación es limitada y muy específica: se trata de un artefacto de distribución cerrado a un ecosistema propietario (Shino Engine CLI sobre una build concreta de llama.cpp que soporte la arquitectura `inkling2_loop`). No hay información pública sobre el modelo base, el proceso de entrenamiento, los datos utilizados ni los resultados de evaluación, y el repositorio acumula cero descargas y cero likes en el momento de la consulta.

El tamaño del repositorio es de 35,3 GB y el autor advierte de que el primer uso requiere unos 17,6 GB adicionales de disco para la caché de extracción. No se declaran licencia, idiomas ni pipeline en los metadatos de Hugging Face, por lo que cualquier evaluación rigurosa del modelo queda bloqueada por falta de información verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (según la model card; no se detalla si es transformer, MoE o híbrida) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos cuantizados incluidos en el contenedor PHOTON v1 (el esquema exacto no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PHOTON v1 (contenedor propio); requiere Shino Engine CLI y una build compatible de llama.cpp |

## Arquitectura y entrenamiento

La model card únicamente indica que el contenedor incluye "los pesos cuantizados originales de Inkling" junto con "los pesos de jerarquía correspondientes al paso 112" y la configuración de runtime. El término `inkling2_loop` sugiere una arquitectura con algún tipo de mecanismo recurrente o iterativo, pero no se aporta ninguna descripción técnica: ni tipo de bloque, ni número de capas, ni dimensión oculta, ni esquema de atención.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Los "pesos de jerarquía" del paso 112 apuntan a un entrenamiento por etapas o a un esquema de destilación jerárquica, pero es una inferencia no confirmada por el autor.

## Capacidades

- Generación de texto conversacional: el modelo base incorpora un chat template embebido, lo que indica que está preparado para diálogo multi-turno.
- Inferencia mediante Shino Engine CLI: el único punto de entrada documentado es el comando `./shino-engine chat Inkling2-mini-unlock-PHOTON.photon`.
- Carga sobre llama.cpp: requiere una build compatible con la arquitectura `inkling2_loop`, lo que sugiere que el runtime subyacente es compatible con el ecosistema GGUF/llama.cpp.
- Verificación de integridad: el contenedor incluye un fichero `SHA256SUMS` para validar la descarga.
- Tool calling, function calling, agentes, visión, audio, modo thinking y capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de la arquitectura `inkling2_loop`: el caso de uso más realista es probar el runtime Shino Engine y comprobar cómo se comporta esta arquitectura en cargas de chat, dado que no hay datos públicos de rendimiento.
- Reproducción de un pipeline de inferencia cerrado: equipos que ya trabajen con HierGen o PHOTON pueden usar este contenedor para validar su cadena de herramientas (verificación SHA256, extracción de caché, carga en llama.cpp modificado).
- Experimentación con cuantización sobre el modelo base: al incluir pesos cuantizados de Inkling, permite comparar la calidad de esa cuantización frente a otras variantes si se dispone del modelo original.
- Investigación sobre formatos de empaquetado: el contenedor PHOTON v1 con payloads verificables y caché de extracción es un objeto de estudio para quienes diseñan formatos de distribución de modelos.
- Pruebas de integración en CI: el comando de chat y la verificación de checksums permiten montar tests automáticos de carga del modelo en entornos controlados.
- Docencia o demostración de runtimes alternativos: sirve para ilustrar cómo un ecosistema propietario envuelve pesos de un modelo base y qué dependencias impone (build concreta de llama.cpp, CLI propia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (35,3 GB) da una cota superior del espacio en disco de los pesos, pero no se conoce la distribución entre pesos, jerarquía y configuración, ni el esquema de cuantización.
- Espacio en disco: 35,3 GB para el contenedor más aproximadamente 17,6 GB adicionales de caché en el primer uso, según el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende de si la build de llama.cpp con soporte `inkling2_loop` permite offloading parcial a VRAM.
- Opciones de despliegue: Shino Engine CLI sobre una build compatible de llama.cpp. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos públicos comparables porque el modelo base (Inkling) no está identificado, no se declaran parámetros ni contexto, y el formato PHOTON v1 es propietario. Cualquier comparación con modelos abiertos de tamaño similar sería especulativa.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede determinar si el uso comercial está permitido; en la práctica, esto bloquea su adopción en producción.
- Modelo base no identificado: se desconoce el origen de los pesos de Inkling, lo que impide verificar su procedencia, los datos de entrenamiento y posibles sesgos.
- Dependencia de un runtime propietario: requiere Shino Engine CLI y una build específica de llama.cpp; no hay garantía de mantenimiento ni de compatibilidad futura.
- Repositorio sin tracción: cero descargas y cero likes, sin pipeline declarado, lo que reduce la probabilidad de que existan informes independientes de funcionamiento.
- Riesgo de alucinación y sesgos: no evaluable por falta de benchmarks y de documentación sobre el entrenamiento.
- Idiomas y contexto desconocidos: no se puede planificar su uso multilingüe ni en tareas que requieran ventanas largas.
- Coste de almacenamiento: 35,3 GB más 17,6 GB de caché en el primer uso, con verificación de payloads que añade tiempo de arranque.
- La model card está redactada como documentación de distribución, no como ficha técnica de modelo; no sustituye a una evaluación de capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Kiyo1130/Inkling2-mini-unlock-PHOTON
- Repositorio PHOTON Rebuilt en GitHub: https://github.com/kiyo2010/PHOTON-Rebuilt
