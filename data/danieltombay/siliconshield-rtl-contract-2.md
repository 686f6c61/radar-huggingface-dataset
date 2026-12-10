# danieltombay/siliconshield-rtl-contract-2

## Resumen

SiliconShield-RTL Contract-2 es un modelo de clasificación de texto especializado en la verificación de seguridad de código RTL (Register Transfer Level), es decir, descripciones de hardware en Verilog y SystemVerilog. Lo desarrolla el autor danieltombay como parte del ecosistema SiliconShield, y se construye por ajuste fino supervisado sobre el modelo base convaiinnovations/laya. Su función es juzgar si una región de RTL autocontenida satisface un requisito de seguridad explícito bajo unas asunciones de ejecución declaradas, devolviendo un veredicto de tres vías: `satisfies_requirement`, `violates_requirement` o `insufficient_context`.

El modelo es un especialista temporal acotado a tres tipos de mecanismos: control de ocupación de FIFO, comportamiento de contadores y arbitraje. No pretende cubrir toda la superficie de seguridad de un diseño de hardware, sino operar como uno de los componentes de un enrutador que reparte la evaluación entre varios especialistas según su ámbito cualificado. Con 436 millones de parámetros y un tamaño de repositorio de 1,7 GB, está pensado para inferencia local, de modo que las entradas de diseño nunca salen del hardware del usuario.

Su relevancia radica en la verificacion de seguridad de hardware asistida por modelos: permite triar regiones RTL contra requisitos concretos antes de recurrir a simulación o verificación formal. Es importante señalar que el propio autor lo describe como un checkpoint de investigación seleccionado manualmente que no superó el umbral de promoción congelado, por lo que debe tratarse como evidencia de desarrollo y no como un aprobador automático de parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores residuales existentes y cabeza de decisión; encoder congelado durante el ajuste (librería laya) |
| Parametros totales | 436.031.238 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuración de inferencia usa max_len=1536 y head_max_len=256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | convaiinnovations/laya |
| Tamaño del repositorio | 1,7 GB |
| Etiquetas de salida | satisfies_requirement, violates_requirement, insufficient_context |

## Arquitectura y entrenamiento

El modelo parte de un export del padre temporal-pilot y continúa el entrenamiento sobre la tarea de seguridad de SiliconShield manteniendo el encoder congelado y reutilizando los adaptadores residuales y la cabeza de decisión ya existentes. La librería laya expone una interfaz de agente con `predict_batch` que recibe el texto de estado (RTL más requisito y asunciones en el formato de fila del benchmark) junto con un contrato de preguntas en JSON, y devuelve probabilidades por etiqueta redondeadas a cuatro decimales.

El entrenamiento se realizó con 2.700 filas verificadas por solver de FIFO, contadores y arbitraje en tripletas completas. Se ejecutaron dos brazos en una sola GPU y el brazo de tripletas produjo este checkpoint. Los hiperparámetros fueron: tasa de aprendizaje 1e-7 con calentamiento de 5 actualizaciones y decaimiento hold-decay a 0,2, tamaño de lote 48, semilla 7502 y horizonte de 300 actualizaciones con evaluación cada 10. La función de pérdida combina entropía cruzada por fila con una pérdida de tripleta sobre el peor miembro. El propietario seleccionó este checkpoint por su recuperación en las clases `satisfies` y de contexto, no por superar las puertas de promoción.

## Capacidades

- Clasificación de regiones RTL acotadas contra un requisito de seguridad explícito, con veredicto de tres vías y las tres puntuaciones asociadas.
- Juicio de contexto faltante: en el dominio propio alcanza 78/78 en detección de contexto insuficiente.
- Evaluación de control de ocupación de FIFO (97/108 en el área de benchmark correspondiente).
- Evaluación de comportamiento de contadores bajo requisitos explícitos (92/108).
- Soporte limitado de arbitraje y handshakes de concesión (14/18).
- Inferencia local que mantiene los diseños en el hardware del usuario.
- Integración en el flujo SiliconShield junto con Contract-1 y el enrutador, que reparte la evaluación por ámbitos cualificados.
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Triaje de seguridad en bloques FIFO: el modelo evalúa regiones RTL de control de ocupación contra requisitos de backpressure y saturación, con 97/108 en el benchmark, lo que permite priorizar qué bloques requieren simulación o verificación formal.
- Revisión de contadores en pipelines de integración: dado un contador y un requisito de commit/hold, el modelo señala posibles inconsistencias (92/108) antes de la síntesis, reduciendo el coste de detectar fallos en etapas tardías.
- Prefiltro en flujos de verificación formal: al devolver `insufficient_context` con alta fiabilidad en dominio (78/78), el modelo identifica qué regiones necesitan más información de implementación antes de lanzar pruebas formales costosas.
- Análisis local de propiedad intelectual sensible: al ejecutarse en hardware del usuario, permite evaluar RTL propietario contra políticas internas sin enviar el diseño a servicios externos.
- Componente de un enrutador multi-especialista: el modelo se consulta únicamente en los ámbitos de FIFO, contadores y arbitraje, y el resto se deriva a Contract-1 (guards locales, escrituras de registro, control de acceso) o se marca como evidencia escasa.
- Generación de informes de triaje en CI de hardware: integrado mediante la librería laya, produce probabilidades por etiqueta que pueden alimentar paneles de revisión, siempre con confirmación posterior por simulación.
- Detección de requisitos ambiguos: la clase `insufficient_context` permite marcar requisitos mal especificados antes de invertir esfuerzo en verificación.

## Benchmarks y rendimiento

Resultados sobre el benchmark público SiliconShield RTL (5.589 filas, 11 áreas), con el prompt fijado y comparación con Contract-1:

| Area | Contract-2 | Contract-1 |
|---|---|---|
| fifo | 97/108 | 36/108 |
| counter | 92/108 | 41/108 |
| arbitration | 14/18 | 14/18 |
| interrupt-wake | 145/234 | 158/234 |
| input-filter | 94/162 | 91/162 |
| ot-access-control | 77/108 | 108/108 |
| local-safety-cwe | 933/2610 | 2601/2610 |
| transfer-pairs | 275/621 | 606/621 |
| write-paths | 244/432 | 179/432 |
| guard-semantics | 268/432 | 171/432 |
| requirement-clarity | 271/756 | 346/756 |
| **Total** | **2.510/5.589** | no disponible en el total |

En dominio (fifo, counter, arbitration): 203/234, con 78/78 en juicio de contexto faltante, 51/78 tripletas completas correctas y 8 de 20 mecanismos perfectos. La recall de violación en dominio es 61/78, con 17 falsos seguros. El detalle por área y mecanismo (clases, falsos seguros, falsas violaciones, abstenciones, tripletas, NLL y ajustes de inferencia) está en `benchmark-results.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 436 millones de parámetros en safetensors y un repositorio de 1,7 GB, la inferencia en fp32 requeriría del orden de 1,7 GB de pesos más overhead, y en fp16 aproximadamente la mitad, aunque estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una sola GPU sin especificar modelo.
- Cabe en GPU de consumo: probable por tamaño, pero no confirmado en la información disponible.
- Opciones de despliegue: la vía documentada es la librería laya mediante `laya.agent.load` y `predict_batch`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la configuración de referencia usa batch_size=16, max_len=1536 y head_max_len=256.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliconShield-RTL Contract-2 | 436 M | no disponible | FIFO, contadores, arbitraje | apache-2.0 | Hugging Face |
| SiliconShield-RTL Contract-1 | no disponible | no disponible | Guards locales, escrituras de registro, control de acceso | no disponible | Hugging Face |
| convaiinnovations/laya (base) | no disponible | no disponible | Modelo base de la familia laya | no disponible | Hugging Face |

No se dispone de otros modelos comparables de clasificación de seguridad RTL en la información proporcionada.

## Limitaciones y advertencias

- Especialista estrecho: seguridad local, comportamiento de transferencia, bugs de control de acceso, rutas de escritura y razonamiento de políticas en lenguaje natural están en o cerca del azar; deben derivarse a Contract-1.
- Pierde aproximadamente una de cada cinco violaciones en dominio (17 falsos seguros en el conjunto enfocado). Las familias commit-hold, arbiter-tree, empty-data-blanking y stored-word-hold son poco fiables.
- Checkpoint de investigación seleccionado por el propietario: no superó el umbral de promoción congelado (puertas de recall de violación, falsos seguros y NLL); el selector del entrenador retuvo el padre.
- Alcance de fragmento pequeño: juzga regiones RTL acotadas contra un requisito cada vez; no hay razonamiento de IP completa, nivel SoC, FSM, dominios de reloj, protocolos de bus, criptografía ni interfaces de firmware.
- Fuera de alcance: descubrimiento amplio, clasificación CWE, localización, puntuaciones de riesgo calibradas y aprobación automática de parches.
- Un veredicto no es una prueba: los hallazgos deben confirmarse por simulación o verificación formal antes de actuar.
- Las puntuaciones objetivo exactamente cero deben interpretarse como fallos con confianza.
- Sesgos conocidos y riesgos de alucinación específicos: no disponibles en la información proporcionada.
- Licencia apache-2.0, que permite uso comercial, pero el estado de investigación del checkpoint desaconseja su uso en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danieltombay/siliconshield-rtl-contract-2
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Contract-1: https://huggingface.co/debjyotikm/siliconshield-rtl-contract-1
- Benchmark SiliconShield RTL: https://huggingface.co/datasets/debjyotikm/siliconshield-rtl-benchmark
- Resultados detallados: `benchmark-results.json` en el repositorio del modelo
