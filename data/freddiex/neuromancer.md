# Freddiex/neuromancer

## Resumen

Neuromancer es un repositorio de investigación publicado por el usuario Freddiex en Hugging Face que, según su propia model card, no contiene ningún modelo, ejecutable ni integración funcional. Se trata de un documento de planificación que describe la visión de un sistema local compuesto por dos piezas: un modelo de lenguaje independiente (denominado "worker") encargado de la deliberación, y un controlador de agentes llamado Wintermute que actuaría como "sistema nervioso" del agente, gestionando estado de tarea, eventos y coordinación de acciones.

El problema que aborda es la "continuidad de agencia a través de inferencia discontinua": un modelo de lenguaje puede proponer una prueba o acción y terminar su respuesta mucho antes de que esa acción finalice, por lo que hace falta un componente que recuerde por qué se lanzó, detecte el resultado y decida si el modelo debe reactivarse. La propuesta es separar deliberación (modelo) y control (Wintermute) con interfaces explícitas, mensajes tipados y la posibilidad de explorar un "puente aprendido" entre representaciones internas de ambos sistemas, inspirado en el trabajo de Hao et al. sobre razonamiento en espacio latente continuo (arXiv:2412.06769).

Es relevante ahora como documento de diseño para quienes investigan arquitecturas de agentes locales con componentes intercambiables y control neural de cuándo actuar, pedir ayuda o esperar. No obstante, conviene subrayar que no hay pesos, benchmarks ni artefactos desplegables: es exclusivamente una hoja de ruta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de planificación, sin modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (etiqueta `en` en los metadatos) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamaño del repo: 0.0 GB) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: el repositorio no publica pesos ni código de entrenamiento. La model card describe una arquitectura de sistema, no de red neuronal. El diseño propuesto separa dos componentes con estado mutable propio: un worker (modelo de lenguaje) que delibera y un controlador (Wintermute) que toma decisiones de agente, mientras un runtime compartido entrega eventos, protege recursos y ejecuta efectos físicos. La comunicación inicial sería mediante mensajes explícitos, peticiones de herramientas tipadas y resultados, con la posibilidad de intercambiar valores estructurados directamente para identificadores, presupuestos y argumentos de herramientas en lugar de tokens.

Como línea de investigación, se plantea un "puente aprendido" unidireccional desde la memoria de Wintermute hacia las entradas del worker, usando un modelo con estados ocultos accesibles y congelando ambos extremos durante la prueba. Se compara contra texto con presupuesto equivalente, vectores irrelevantes y puente desactivado. También se contempla la dirección inversa para señales consultivas como incertidumbre o relevancia de recuperación, validando toda propuesta de herramienta a través de la interfaz explícita. El orden de experimentación propuesto es: entrenamiento solo del puente, adaptadores del worker y entrenamiento conjunto limitado, reevaluando en cada paso el comportamiento autónomo y los contratos del controlador. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- El repositorio no incluye un modelo funcional, por lo que no hay capacidades de inferencia verificables.
- La visión descrita contempla un worker capaz de razonar sobre problemas difíciles mientras el controlador atiende otra sesión.
- Soporte previsto de peticiones de herramientas tipadas y resultados como parte de la interfaz explícita de comunicación.
- Coordinación de agentes con estado de tarea persistente, manejo de eventos, cancelación, timeouts y backpressure en un canal asíncrono acotado.
- Gestión de ciclo de vida del worker: mantenerlo cargado, dormirlo o descargarlo tras inactividad, midiendo CPU en reposo, memoria, latencia de reactivación e inferencia desperdiciada.
- Exploración de interacción CLI neural: Wintermute podría atender estado, interrupción y aclaraciones breves localmente mientras la generación continúa.
- Capacidades multilingües: no disponibles; los metadatos solo declaran inglés.

## Casos de uso

- Coordinación de tareas de reparación de código con cancelación: el controlador reconocería una cancelación del usuario de forma inmediata, registraría un resultado de test que llegue después y evitaría que un parche tardío modifique archivos. Es el escenario de referencia descrito en la model card.
- Ejecución de tests asíncronos con reactivación selectiva: el worker propondría un test y terminaría su turno; el controlador detectaría la finalización del proceso y decidiría si merece la pena despertar al modelo, evitando generación continua.
- Servicio de múltiples sesiones con un único worker: mientras el worker razona sobre un problema, el controlador atendería otra sesión, eventos de temporizador y finalizaciones de proceso, serializando escrituras conflictivas.
- Evaluación comparativa de políticas de control: reejecutar los mismos eventos con reglas fijas y con una política de Wintermute v3 para medir escalados omitidos, reactivaciones innecesarias, tiempo de respuesta y energía en reposo.
- Integración local con componentes intercambiables: empaquetar worker, controlador e interfaz en un único ejecutable local donde cada versión se identifica por release y se sustituye de una en una para atribuir mejoras a razonamiento, control o comunicación.
- Investigación sobre puentes neuronales entre sistemas: probar si un mapeo aprendido entre representaciones de Wintermute y del worker aporta ventajas medibles frente a mensajes de texto con presupuesto equivalente en tareas como selección de memoria relevante.
- Interacción CLI con interrupciones: el controlador gestionaría estado, cancelación y aclaraciones cortas en local mientras el worker sigue generando, manteniendo entrada física, renderizado y permisos en el host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos publicados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la model card menciona un futuro ejecutable local con librerías del sistema, requisitos de CPU, archivos de modelo, herramientas opcionales y comportamiento offline por plataforma, pero sin especificar nada.
- Latencia y throughput: no disponible. La hoja de ruta propone medir latencia de reactivación, CPU en reposo, memoria e inferencia desperdiciada al comparar mantener el modelo cargado, dormido o descargado.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo comparable; los únicos elementos relacionados son los proyectos del mismo autor mencionados en la model card: el hub de investigación `Freddiex/wintermute` y las versiones `Freddiex/wintermute-v1`, `Freddiex/wintermute-v2` y `Freddiex/wintermute-v3`, que actúan como controladores en la arquitectura propuesta y no como alternativas equivalentes.

## Limitaciones y advertencias

- El repositorio es exclusivamente de planificación: no incluye modelo, ejecutable ni integración, y su tamaño es de 0.0 GB.
- No hay licencia declarada, lo que impide determinar condiciones de uso comercial o redistribución.
- No existen datos de entrenamiento, arquitectura, parámetros ni benchmarks que permitan evaluar el rendimiento.
- Los metadatos solo declaran inglés; no hay soporte multilingüe documentado.
- La propuesta de puente aprendido entre representaciones es una hipótesis sin validar; la propia model card indica que solo se consideraría entrenamiento conjunto si el puente muestra beneficios medibles en flujos de trabajo retenidos.
- Riesgo de alucinación y sesgos: no evaluables al no haber modelo.
- La hoja de ruta exige mantener explícitas la autorización y los efectos ejecutables en todo momento, y conservar un mecanismo de respaldo sin puente; son requisitos de diseño, no garantías implementadas.
- Cualquier efecto ya en curso tras una cancelación debe registrarse por separado, según el criterio de prueba descrito.

## Enlaces

- Repositorio Neuromancer en Hugging Face: https://huggingface.co/Freddiex/neuromancer
- Hub de investigación Wintermute: https://huggingface.co/Freddiex/wintermute
- Wintermute v1: https://huggingface.co/Freddiex/wintermute-v1
- Wintermute v2: https://huggingface.co/Freddiex/wintermute-v2
- Wintermute v3: https://huggingface.co/Freddiex/wintermute-v3
- Paper citado (Hao et al., Training Large Language Models to Reason in a Continuous Latent Space): https://arxiv.org/abs/2412.06769
