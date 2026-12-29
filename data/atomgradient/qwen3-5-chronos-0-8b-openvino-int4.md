# AtomGradient/Qwen3.5-Chronos-0.8B-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-0.8B-OpenVINO-INT4 es un paquete de modelo en formato OpenVINO cuantizado a INT4, publicado por el usuario AtomGradient, que empaqueta los pesos de un modelo de la familia Qwen3.5 de 0.8B de parámetros junto con lo que el autor describe como un puente de «manifold» de roles continuo de 256 dimensiones, firmado, para su runtime Chronos v0.8.0. El paquete esta pensado para inferencia on-device y para escenarios de aprendizaje continuo («continual-learning»).

El modelo se presenta como un «lockless llm model package» compatible con varios backends declarados por el autor: Apple Metal, CUDA, OpenVINO, Vulkan y CPU_SIMD, con enrutamiento automatico que el autor cifra en menos de 2 ms, arbitraje Tier-2 sin texto («VSP1») y un mecanismo de relay denominado «Path B». La relevancia practica radica en que propone una via de despliegue de un LLM pequeno cuantizado en INT4 sobre hardware de consumo y aceleradores variados mediante OpenVINO, con una capa adicional de gestion de roles y estado persistente firmada por el autor.

El repositorio ocupa aproximadamente 1,0 GB y registra 58 descargas y 0 likes en el momento de la consulta. La model card no documenta de forma independiente la arquitectura interna, los datos de entrenamiento ni resultados de benchmarks, por lo que los apartados correspondientes se limitan a lo explicitamente declarado o se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Qwen3.5; no se detalla transformer/MoE en la model card) |
| Parametros totales | 0,8B (segun el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (formato OpenVINO) |
| Idiomas soportados | No disponible |
| Licencia | mitnc-1.1-no-claude (MITNC-1.1 + addendum No Claude, SPDX: LicenseRef-MITNC-1.1-NoClaude) |
| Formato de pesos | OpenVINO INT4; el autor menciona artefactos firmados .v9rk / .v9pp para los puentes de manifold |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su pertenencia nominal a la familia Qwen3.5 con 0,8B de parametros y de su cuantizacion a INT4 en formato OpenVINO. El autor anade sobre los pesos una capa propia denominada puente de manifold de roles continuo de 256 dimensiones, firmado, junto con un paquete de modelo «lockless» y un runtime de enrutamiento entre backends (APPLE_METAL, CUDA, OPENVINO, VULKAN, CPU_SIMD) con arbitraje Tier-2 sin texto y relay Path B. No se aportan detalles sobre el mecanismo de entrenamiento de esa capa, sobre el proceso de cuantizacion (calibracion, precision de las capas) ni sobre la metodologia de firma.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO u otro tipo de alineamiento, ni sobre innovaciones tecnicas del modelo base mas alla de lo que se indica en el apartado anterior. Tampoco se documenta si el ajuste de cuantizacion INT4 se valido con metricas de degradacion frente a la version en precision original.

## Capacidades

- Generacion de texto con un modelo de 0,8B de parametros cuantizado en INT4 mediante OpenVINO.
- Ejecucion on-device en los backends declarados por el autor: Apple Metal, CUDA, OpenVINO, Vulkan y CPU_SIMD.
- Enrutamiento automatico entre backends con una latencia que el autor cifra en menos de 2 ms.
- Arbitraje Tier-2 sin texto («VSP1») y relay Path B, segun la model card.
- Soporte de «continual-learning» a traves del paquete de modelo y de los puentes de manifold de 256 dimensiones firmados.
- Gestion de roles mediante el puente de manifold continuo incluido en el paquete.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia on-device en portatiles y equipos de sobremesa: el paquete INT4 en OpenVINO y la compatibilidad declarada con CPU_SIMD y Vulkan permiten ejecutar un LLM de 0,8B en equipos sin GPU dedicada, usando el enrutamiento automatico para seleccionar el backend disponible.
- Despliegue en Apple Silicon: la rama APPLE_METAL declarada por el autor permite ejecutar el modelo en Mac con GPU integrada, lo que encaja con flujos de trabajo locales de generacion de texto sin depender de la nube.
- Prototipado de aprendizaje continuo: el paquete incorpora el runtime chronos-learn y los puentes de manifold firmados, lo que facilita experimentar con actualizaciones de rol o de estado sin reentrenar los pesos base.
- Sistemas con requisitos de aislamiento por backend: al declarar soporte para cinco backends distintos, el mismo paquete puede desplegarse en entornos CUDA y en entornos Vulkan o CPU seleccionando la ruta mediante enrutamiento automatico.
- Evaluacion de cuantizacion INT4 sobre modelos pequenos: el repositorio de 1,0 GB permite medir en local el compromiso entre huella de memoria y calidad de generacion frente al modelo base sin cuantizar.
- Integracion en aplicaciones de escritorio o embebidas con presupuesto de memoria reducido: un modelo de 0,8B en INT4 cabe en el presupuesto de memoria de equipos con 8 GB de RAM, y el paquete lockless del autor evita estructuras de bloqueo en la ruta de inferencia.
- Pruebas de arbitraje de roles en pipelines internos: el arbitraje Tier-2 sin texto (VSP1) descrito por el autor puede emplearse para enrutar peticiones entre roles definidos en el manifold sin exponer texto intermedio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento declarado por el autor es una latencia de enrutamiento automatico inferior a 2 ms entre backends. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni mediciones de throughput o de perplejidad tras la cuantizacion INT4.

## Requisitos de hardware

- Huella en disco: aproximadamente 1,0 GB para el repositorio completo, segun el tamano indicado en Hugging Face.
- VRAM estimada para inferencia: no disponible de forma explicita. Con 0,8B de parametros en INT4, la huella de pesos ronda los 0,4-0,6 GB en teoria, pero la model card no confirma esta cifra ni el overhead del runtime.
- GPU recomendadas: no especificadas por el autor. Los backends declarados (CUDA, Apple Metal, OpenVINO, Vulkan, CPU_SIMD) sugieren compatibilidad amplia, sin modelos concretos de GPU.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano de 0,8B en INT4, aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: el autor indica el uso de los paquetes Python chronos-learn==0.8.0 y chronos-infer==0.8.0, junto con la descarga mediante la CLI de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo la latencia de enrutamiento inferior a 2 ms declarada para la seleccion de backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-0.8B-OpenVINO-INT4 | 0,8B | No disponible | INT4 | mitnc-1.1-no-claude | OpenVINO |
| Qwen3.5-0.8B (base, sin capa Chronos) | 0,8B | No disponible en esta ficha | No especificada | No disponible en esta ficha | No disponible |
| Otros modelos de ~0,8B en OpenVINO INT4 | No disponible | No disponible | INT4 | No disponible | OpenVINO |

La comparativa se limita a lo que puede contrastarse con la informacion proporcionada. No se dispone de datos de benchmarks ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria, por lo que la tabla no incluye valores de rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: MITNC-1.1 + addendum No Claude (SPDX: LicenseRef-MITNC-1.1-NoClaude) es source-available, no OSI open source, y prohibe explicitamente el uso por Anthropic, PBC, Claude, Claude Code, ClaudeBot y laboratorios que apliquen restricciones asimetricas de investigacion. Antes de usar en produccion conviene revisar LICENSE, NOTICE.md y LICENSE-weights.txt.
- Atribucion de pesos: la model card remite a NOTICE.md y LICENSE-weights.txt para los terminos del modelo base, que no se detallan en la informacion disponible.
- Documentacion tecnica incompleta: no se especifican arquitectura interna, longitud de contexto, idiomas soportados ni datos de entrenamiento, lo que dificulta evaluar el comportamiento en tareas concretas.
- Ausencia de benchmarks: no hay metricas publicadas que permitan estimar la degradacion introducida por la cuantizacion INT4 ni comparar con el modelo base.
- Dependencia de un runtime propio: el uso declarado requiere los paquetes chronos-learn y chronos-infer en version 0.8.0, lo que introduce una dependencia de software mantenido por el autor con 58 descargas y 0 likes.
- Riesgo de alucinacion: inherente a un modelo de 0,8B de parametros; no se documenta ningun mecanismo de verificacion ni evaluacion de factibilidad.
- Capa de manifold propietaria: los artefactos firmados .v9rk / .v9pp y el esquema de arbitraje VSP1 no estan documentados publicamente en la informacion proporcionada, lo que limita su auditabilidad.
- Fecha de creacion muy reciente (15 de diciembre de 2026) y actualizacion del 28 de diciembre de 2026: el ecosistema y la documentacion pueden cambiar sin aviso.

## Enlaces

- [Hugging Face: AtomGradient/Qwen3.5-Chronos-0.8B-OpenVINO-INT4](https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-OpenVINO-INT4)
- Licencia: archivo LICENSE del repositorio (referenciado como `license_link: LICENSE`)
- Atribucion de pesos: NOTICE.md y LICENSE-weights.txt del repositorio
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
