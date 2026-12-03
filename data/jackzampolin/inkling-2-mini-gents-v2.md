# jackzampolin/Inkling-2-Mini-Gents-v2

## Resumen

Inkling-2-Mini-Gents-v2 es un ajuste fino por aprendizaje por refuerzo (RL) del modelo base thinkingmachines/Inkling-2-Mini, publicado por jackzampolin. El modelo base es un MoE con arquitectura de bucle ("looped MoE") de 26.400 millones de parametros totales y 3.400 millones de parametros activos. Este checkpoint se ha entrenado con GRPO on-policy para tareas de ingenieria agentica de largo horizonte dentro de Gents, un runtime de agentes respaldado por DefraDB, donde esquemas, politicas de control de acceso (ACP), agentes, disparadores, flujos de trabajo, plugins WASM y paginas de interfaz viven como documentos firmados criptograficamente.

El objetivo del ajuste es resolver un problema concreto: los modelos abiertos suelen rendir bien en codigo de un solo fichero, pero fallan al coordinar decenas de piezas durante 50-100+ turnos de llamadas a herramientas sin romper invariantes. En lugar de SFT sobre ejemplos estaticos, el autor entreno el modelo dentro del runtime real de Gents + DefraDB con recompensas deterministas de aprobado/suspendido.

El checkpoint se distribuye en el formato exacto del modelo upstream: expertos NVFP4 en las capas 0-19, expertos MXFP8 en las capas 20-23, atencion, embeddings y torre de vision en BF16, y una cabeza de borrador especulativo DSpark (`mtp.safetensors`) incluida, de modo que carga directamente en vLLM sin sobrecarga de LoRA en tiempo de ejecucion. Existe tambien una build MLX de 4 bits para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE); expertos NVFP4 en capas 0-19, MXFP8 en capas 20-23; atencion, embeddings y torre de vision en BF16 |
| Parametros totales | 26.388.646.440 (26,4 B) |
| Parametros activos | 3,4 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), BF16 (atencion/embeddings/vision), 8-bit via modelopt; build MLX 4-bit (5,247 bpw) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (vLLM); incluye `mtp.safetensors` (cabeza especulativa DSpark) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un transformer MoE con mecanismo de bucle y 26,4 B de parametros totales de los que solo 3,4 B estan activos por token. La distribucion de precision es mixta y especifica por capas: los expertos de las capas 0-19 usan NVFP4, los de las capas 20-23 usan MXFP8, y la atencion, los embeddings y la torre de vision se mantienen en BF16. Incorpora una cabeza de decodificacion especulativa DSpark empaquetada como `mtp.safetensors`, lo que permite activar decodificacion especulativa en vLLM de forma nativa.

El entrenamiento se realizo con GRPO on-policy directamente dentro del runtime de Gents + DefraDB, contra graders deterministas de aprobado/suspendido, en lugar de SFT sobre ejemplos estaticos. Los rollouts de RL se recolectaron exclusivamente del split `train`; los splits `validation` y `held_out` (460 slots totales, 4 trials por caso en 21 suites) se congelaron y nunca se usaron en entrenamiento. Las evaluaciones corren en contenedores Docker aislados construidos desde el commit congelado `a5aa4a0106` de Gents, con `command_execution=off`, arrancando un nodo DefraDB embebido real y validando el estado final con aserciones deterministas (sin LLM-as-a-judge).

## Capacidades

- Generacion de texto y razonamiento de largo horizonte para ingenieria agentica.
- Entrada imagen-texto (pipeline `image-text-to-text`): incluye torre de vision en BF16.
- Tool calling / function calling orientado a herramientas de produccion de Gents y DefraDB.
- Razonamiento multi-paso y agentes: diseno de esquemas GraphQL SDL, politicas ACP de minimo privilegio con roles DID (User, Node, Agent), disparadores de automatizacion, flujos de trabajo, objetivos, packs, paginas reactivas y plugins WASM en sandbox.
- Recuperacion de errores: el modelo fue entrenado para recuperarse limpiamente cuando falla un esquema, una concesion ACP o una comprobacion de plugin, en lugar de entrar en bucles de reintento.
- Handoffs de sesion y recuperacion de contexto entre turnos.
- Decodificacion especulativa DSpark soportada en vLLM.
- Capacidades multilingues: no disponible.

## Casos de uso

- Construccion de sistemas multi-agente sobre DefraDB: el modelo disena esquemas GraphQL SDL con relaciones tipadas y politicas ACP de minimo privilegio, coordinando User, Node y Agent en decenas de turnos de tool calling sin romper invariantes.
- Autoría de automatizaciones: genera disparadores, flujos de trabajo y objetivos multi-etapa que transfieren documentos entre agentes especialistas de forma automatica.
- Desarrollo de plugins WASM: compila y cablea plugins de herramientas en sandbox y packs instalables, ademas de paginas de interfaz reactivas, dentro del runtime Gents.
- Recuperacion ante fallos en produccion: al fallar una concesion ACP o una validacion de esquema, el modelo corrige el estado en lugar de agotar tokens en reintentos, gracias al entrenamiento con graders deterministas.
- Ingenieria de datastore: ejecuta consultas y mutaciones sobre DefraDB y evoluciona esquemas en caliente dentro de flujos de trabajo existentes.
- Evaluacion y CI de agentes: al cargar en vLLM con DSpark y sin LoRA en runtime, se puede desplegar como backend de inferencia en pipelines que ejecutan las suites de `gents-eval` en contenedores aislados.
- Asistencia con vision: al aceptar entrada imagen-texto, puede procesar capturas de interfaz o diagramas como parte de tareas de configuracion.

## Benchmarks y rendimiento

La model card describe la metodologia de evaluacion (4 tiers, 21 suites, splits congelados, 460 slots) pero no incluye en la informacion proporcionada los resultados numericos por suite ni comparaciones con otros modelos. Los tiers evaluados son: Tier 1 (basicos e higiene: inferencia, agente, datastore, agentes y herramientas, contexto, ficheros de host, sesiones), Tier 2 (flujos intermedios: datastore, workflows, grafos de automatizacion, autoria de packs), Tier 3 y Tier 4 (capstones no vistos de 30-90 minutos en tres dominios nunca vistos en entrenamiento).

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 20,2 GB y la build MLX 4-bit reporta ~17 GB de memoria pico.
- GPU recomendadas: no disponible en la model card; el formato NVFP4/MXFP8 apunta a GPUs con soporte de tipos de punto flotante de baja precision (generaciones recientes de datacenter).
- GPU de consumo: la build MLX 4-bit esta verificada en Apple Silicon a 45,75 tok/s nativos; para GPU consumer no hay datos disponibles.
- Despliegue: vLLM (libreria declarada, con DSpark habilitado); build MLX para Apple Silicon.
- Latencia y throughput: 45,75 tok/s en Apple Silicon con la build MLX 4-bit; sin datos para el build NVFP4/MXFP8 en GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Gents-v2 | 26,4 B / 3,4 B | no disponible | Apache 2.0 | Ajuste RL para Gents + DefraDB |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B / 3,4 B | no disponible | no disponible | Modelo base sin el ajuste agentico |
| Inkling-2-Mini-Gents-v2-MLX-4bit | 26,4 B / 3,4 B | no disponible | Apache 2.0 | Misma familia, 5,247 bpw, 45,75 tok/s en Apple Silicon |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta especializado en el runtime Gents + DefraDB; su ventaja puede no transferirse a tareas genericas de codigo o agentes fuera de ese ecosistema.
- Los benchmarks se basan en graders deterministas sobre 21 suites de un commit congelado; no hay resultados publicados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de sesgos.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, no disponible en la informacion proporcionada.
- El checkpoint depende de la precision mixta NVFP4/MXFP8 y de la cabeza DSpark; desplegarlo fuera de vLLM con DSpark puede requerir conversion o perder la decodificacion especulativa.
- El modelo tiene 36 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente con validacion limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jackzampolin/Inkling-2-Mini-Gents-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build MLX 4-bit: https://huggingface.co/jackzampolin/Inkling-2-Mini-Gents-v2-MLX-4bit
- Repositorio Gents: https://github.com/gents-ai/gents
- Commit congelado de evaluacion: https://github.com/gents-ai/gents/tree/a5aa4a0106
- Suite de evaluacion: https://github.com/gents-ai/gents/tree/a5aa4a0106/crates/gents-eval
- Fixtures de evaluacion: https://github.com/gents-ai/gents/tree/a5aa4a0106/crates/gents/tests/fixtures/configurator_evals
- Contrato de suites (AGENTS.md): https://github.com/gents-ai/gents/blob/a5aa4a0106/crates/gents/tests/fixtures/configurator_evals/AGENTS.md
- DefraDB: https://github.com/sourcenetwork/defradb.rs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
