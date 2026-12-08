# aag1091/netconfig-yang-inkling-2-mini-v143

## Resumen

netconfig-yang-inkling-2-mini-v143 es un adaptador LoRA de rango 32 para el modelo base thinkingmachines/Inkling-2-Mini, publicado por el desarrollador aag1091 dentro del proyecto NetConfig SLM. El adaptador está especializado en razonamiento sobre el esquema YANG nativo de Cisco IOS XE (release 26.2.1, conjunto de módulos Catalyst 9300 / cat9k): interpretación de tipos de leaf, validación de instancias de configuración contra esquema, reconstrucción de estado de interfaz, expresión de ediciones tipadas y verificación de restricciones de rango o perfil.

Se trata de una release marcada explícitamente como experimental por el autor, que no la recomienda como opción por defecto frente al adaptador v71 (netconfig-yang-inkling-2-mini). El adaptador se entrenó sobre el corpus yang-learn en su instantánea v143 con 141.884 registros y 27,7 millones de tokens, con coste total de 0 dólares en la capa gratuita de Tinker. El repositorio contiene únicamente los pesos del adaptador (1,5 GB, safetensors), que deben cargarse sobre el modelo base.

La relevancia de esta ficha radica en su valor como caso de estudio de evaluación honesta: el autor publica resultados mixtos donde el adaptador mejora en composición multi-edición y en el benchmark interno bench214, pero regresiona en los conjuntos NetConfEval step-1 y en la calibración de orden de conflictos. Es un ejemplo de transparencia en el desarrollo abierto de modelos especializados en automatización de redes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32) sobre transformer thinkingmachines/Inkling-2-Mini |
| Parámetros totales | no disponible (adaptador: 1.484.522.693 bytes, 434 tensores, 217 pares LoRA A/B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 4096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |
| Módulos objetivo | todos los módulos lineales (según adapter_config.json) |
| Modelo base | thinkingmachines/Inkling-2-Mini (Apache 2.0) |
| Librería | peft |
| Tarea | text-generation |
| Dominio | YANG nativo Cisco IOS XE 26.2.1, Catalyst 9300 / cat9k |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 32 aplicado sobre todos los módulos lineales del modelo base Inkling-2-Mini. Se entrenó durante una época sobre 141.884 registros del corpus yang-learn v143 (instantánea de diciembre de 2026, forma corregida con commits 2ab2187a congelado y a16b0705 corregido, sha256 de datos 5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b). La configuración de entrenamiento fue: batch 32, 4.433 pasos, 27.708.334 tokens entrenados, learning rate 5,4e-4 con schedule lineal, longitud máxima 4096, sobre la capa gratuita de Tinker. La pérdida de entrenamiento (NLL media) descendió de 3,1221 a 0,0297.

El corpus mantiene su mezcla natural sin rebalanceo ni proporciones diseñadas, e incluye familias de tareas de significado de path, validez de instancia, reconstrucción de estado, ediciones tipadas, juicios sobre esquema revisado, vistas emparejadas, el tramo de composición multi-edición y datos de habilidad de orden de conflictos y reconciliación de requisitos, con profundidad completa de interfaz en los mapas GigE, TenGig, FortyGig, FiftyGig y TwoHundredGig. Cada hecho se extrajo con pyang y cada veredicto de instancia se produjo con yangson contra una biblioteca RFC 7895 acotada para IOS XE 26.2.1. Se eliminaron siete registros cuyos prompts colisionaban con dev, holdout o benchmarks antes del entrenamiento, dejando cero solapamiento de prompts verificado. El checksum del adaptador es sha256 6d99321d6f531afd5611ff52e4139ee8b4a8b5285ecf29da17852514839a5052.

## Capacidades

- Razonamiento sobre el esquema YANG nativo de Cisco IOS XE 26.2.1: interpretación del tipo de un leaf y su significado.
- Validación de instancias de configuración contra el esquema, con explicación del veredicto (válida o inválida y por qué).
- Reconstrucción de estado completo de interfaz a partir de la configuración.
- Expresión de ediciones tipadas sobre la configuración.
- Verificación de que un valor satisface las restricciones de rango o perfil de un leaf.
- Composición multi-edición: aplicación de cambios de configuración encadenados con resultado de estado semántico.
- Reconciliación de requisitos y orden de conflictos entre reglas de configuración.
- Generación de texto en inglés (único idioma soportado).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Validación automática de configuraciones IOS XE en pipelines de despliegue: el adaptador puede recibir una instancia de configuración y devolver un veredicto de validez con justificación, integrándose en un paso de pre-commit o CI/CD que bloquee cambios inválidos antes de aplicarlos al dispositivo.
- Asistencia a ingenieros de red en la interpretación de esquemas YANG: dado un path y un leaf, el modelo explica el tipo y las restricciones aplicables, útil en herramientas de documentación o portales internos de referencia.
- Reconstrucción de estado de interfaz para auditoría: a partir de una configuración dada, el modelo genera el estado esperado de la interfaz, lo que permite comparar con el estado real y detectar deriva de configuración.
- Generación de ediciones tipadas en asistentes de configuración: el modelo propone ediciones con tipo correcto sobre el árbol de configuración, adecuado para herramientas de edición guiada o plantillas inteligentes.
- Composición de cambios multi-edición en automatización de cambios: con 120/120 en el holdout de composición, el adaptador es adecuado para escenarios donde se aplican varios cambios encadenados y se necesita predecir el estado resultante antes de ejecutarlos.
- Verificación de cumplimiento de perfiles y rangos: el modelo comprueba si un valor concreto satisface las restricciones de un leaf, útil en validadores de políticas de configuración o en revisiones de cumplimiento.
- Reconciliación de requisitos en revisión de cambios: aunque con precisión completa limitada (19,2%), puede usarse como primera pasada para clasificar el resultado de una reconciliación y derivar a revisión humana los casos dudosos.

## Benchmarks y rendimiento

| Benchmark | Este adaptador (v143) | v71 (por defecto) | v98 (candidato) |
|---|---|---|---|
| Bench214 (held-out congelado) | 204/214 = 95,3% | 203/214 | 203/214 |
| Bench v1 (217 completo) | 206/217 = 94,9% | 206/217 | no disponible |
| Composición holdout (120, exact-match estricto) | 120/120 | 0/120 | 120/120 |
| Composición holdout (120, semántico) | 120/120 | 40/120 | 120/120 |
| Composición dev (56, exact-match estricto) | 56/56 | 0/56 | 56/56 |
| Composición dev (56, semántico) | 56/56 | 18/56 | 56/56 |
| Reconciliación de requisitos dev (52), exactitud de clase | 94,2% | 73,1% | 82,7% |
| Reconciliación de requisitos dev (52), corrección completa | 19,2% | 15,4% | 38,5% |
| Orden de conflictos dev (52), exactitud de veredicto | 50,0% | 59,6% | 84,6% |
| Orden de conflictos dev (52), full-exact | 11,5% | 19,2% | 57,7% |
| NetConfEval step-1 traducción de especificación (1.665), precisión media | 0,912 | 0,982 | 0,963 |
| NetConfEval step-1 exact-match | 76,0% | 94,2% | no disponible |

Detalles adicionales: en orden de conflictos, el adaptador no produce falsos negativos (0) pero marca como conflicto 26 de los 28 casos sin conflicto, frente a 21 del v71 y 7 del v98. En NetConfEval emitió 487 entradas espurias. En reconciliación de requisitos, la clase delta queda en 0/32 completamente correcta y la clase clarify baja a 2/12 frente a 12/12 del v98.

## Requisitos de hardware

- El adaptador pesa 1,5 GB en safetensors y debe cargarse sobre el modelo base Inkling-2-Mini; la VRAM total depende del tamaño y cuantización del base, no disponible en la información proporcionada.
- GPU recomendadas: no disponible (depende del modelo base).
- No se dispone de datos sobre si cabe en GPU de consumo; depende del base y su cuantización.
- Opciones de despliegue: carga mediante la librería peft sobre el modelo base; no se documentan opciones específicas de vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.
- Entrenamiento realizado en la capa gratuita de Tinker con coste total de 0 dólares.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netconfig-yang-inkling-2-mini-v143 | LoRA sobre Inkling-2-Mini | adaptador 1,5 GB; base no disponible | 4096 | Apache 2.0 | Hugging Face |
| netconfig-yang-inkling-2-mini (v71) | LoRA sobre Inkling-2-Mini | adaptador no disponible | 4096 | Apache 2.0 | Hugging Face (por defecto del proyecto) |
| netconfig-yang-inkling-2-mini v98 (candidato) | LoRA sobre Inkling-2-Mini | adaptador no disponible | 4096 | Apache 2.0 | no disponible como repo público en la información |

La comparativa se limita a los tres adaptadores del mismo proyecto, ya que no se dispone de información sobre otros modelos especializados en YANG IOS XE con los que contrastar. El v143 es el mejor en bench214 (204/214) y empata en bench v1 (206/217) y composición (120/120), pero es el peor en orden de conflictos (50,0% de exactitud) y regresiona en NetConfEval step-1 (0,912 frente a 0,982 del v71).

## Limitaciones y advertencias

- Release experimental: el propio autor no la recomienda como opción por defecto; el adaptador v71 sigue siendo el modelo de referencia del proyecto.
- Regresión en NetConfEval step-1: precisión media 0,912 frente a 0,982 del v71, con exact-match del 76,0% y 487 entradas espurias, lo que indica problemas de completitud de especificación.
- Regresión en calibración de orden de conflictos: 50,0% de exactitud y 11,5% full-exact, con 26 de 28 casos sin conflicto marcados erróneamente como conflicto.
- Reconciliación de requisitos: la clase delta queda en 0/32 completamente correcta y clarify baja a 2/12, por el muro de dialecto en la forma string-path-with-key que afecta a los tres checkpoints.
- Cobertura de idioma limitada al inglés.
- Contexto máximo de 4096 tokens, insuficiente para configuraciones o esquemas extensos que superen esa longitud.
- Especialización estrecha: solo cubre YANG nativo de Cisco IOS XE 26.2.1 en el conjunto de módulos cat9k; no es un modelo de propósito general.
- Riesgo de alucinación en la emisión de entradas de especificación, evidenciado por las 487 entradas espurias en NetConfEval.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y las regresiones documentadas desaconsejan su uso en producción sin validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini-v143
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador por defecto (v71): https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
- Repositorio del proyecto: https://github.com/aag1091-alt/netconfig-slm
- Blog del proyecto: https://slm.aag1091.com
