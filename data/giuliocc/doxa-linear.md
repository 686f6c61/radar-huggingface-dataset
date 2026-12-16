# Giuliocc/doxa-linear

## Resumen

DOXA Linear es un clasificador de texto lineal de código abierto desarrollado por Giulio Catanzariti (proyecto TACITUS) para el análisis de discurso político en inglés. El modelo se publica como un artefacto ligero (el repositorio ocupa 0,0 GB) con seis cabezales de clasificación orientados a criterios concretos: enmarcado evaluativo, atribución colectiva de culpa, estereotipia identitaria, derogación o exclusión identitaria, conspiración grupal y exceso de confianza probatoria.

Su relevancia radica en que se distribuye como pieza de una arquitectura de evaluación más amplia (el stack TACITUS/DOXA), con un enfoque explícito de IA responsable: el propio autor lo etiqueta como "diagnostic-only" y lo restringe a pruebas de humo de pipelines sintéticos y a la inspección documentada de fallos. No es un modelo de propósito general: no genera texto, no razona y no está pensado para cribado de producción.

La información disponible no indica arquitectura de red neuronal profunda, número de parámetros, longitud de contexto ni cuantizaciones: el formato de carga son metadatos JSON y arrays de float32 en little-endian, sin pipeline de Transformers ni widget de inferencia alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (formato propio de metadatos JSON y arrays float32 little-endian); arquitectura de red no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo declara pasajes "over-limit" como inválidos, sin especificar el límite) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON de metadatos (`model_manifest.json`) y arrays float32 little-endian; verificación mediante `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo se describe como un clasificador lineal con seis cabezales entrenados: `evaluative_framing`, `collective_blame`, `identity_stereotyping`, `identity_derogation_exclusion`, `group_conspiracy` y `evidential_overclaim`. La omisión material y el doble estándar comparativo no tienen cabezal en esta versión y se tratan como tareas de investigación con paquetes de referencia y casos emparejados. Los pasajes desconocidos producen abstención; los pasajes vacíos o por encima del límite se consideran inválidos.

El entrenamiento se realizó sobre la partición congelada DOXA Pilot, compuesta por 156 juicios sintéticos provisionales generados por IA, de los cuales 144 contribuyeron a los cabezales entrenados. No hubo revisión humana independiente. La evaluación emplea familias de escenarios completas reservadas (held-out) más un desafío conductual sintético separado. El entrenamiento usó la semilla 1729 y como máximo un hilo de la librería numérica. Se publican hashes SHA-256 del contenido de entrenamiento y del contenido del modelo para reproducibilidad. No se documentan RLHF, DPO ni datos de entrenamiento reales.

## Capacidades

- Clasificación de texto en inglés según seis criterios de discurso político: enmarcado evaluativo, atribución colectiva de culpa, estereotipia identitaria, derogación o exclusión identitaria, conspiración grupal y exceso de confianza probatoria.
- Abstención ante pasajes desconocidos y rechazo de entradas vacías o fuera de límite.
- Inspección de patrones y contraste de hipótesis de investigación, con anotaciones de referencia separadas de las predicciones en vivo.
- No soporta generación de texto, razonamiento multi-paso, tool calling, function calling, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Pruebas de humo de pipelines sintéticos: el modelo sirve para verificar que un pipeline de evaluación DOXA/TACITUS carga artefactos, ejecuta inferencia y devuelve criterios estructurados con el formato esperado antes de desplegar herramientas de investigación específicas por criterio.
- Inspección documentada de fallos: al conocer los errores observados (por ejemplo, pares conductuales direccionales fallados), el equipo puede usar el modelo para reproducir y estudiar modos de fallo concretos en lugar de como cribado.
- Investigación exploratoria de hipótesis sobre discurso político en inglés: el modelo permite generar patrones preliminares sobre corpus sintéticos o de investigación, siempre manteniendo contexto, cita, réplica y crítica política ordinaria visibles durante la revisión.
- Validación de reproducibilidad de artefactos: los hashes SHA-256 y `SHA256SUMS` permiten comprobar que un entorno de evaluación carga exactamente la revisión fijada (`791b2bd1203e33b56029f106c8a5fa9dd3d71351`), útil en auditorías de pipelines.
- Comparación de herramientas por criterio: el modelo actúa como línea base diagnóstica frente a `Giuliocc/doxa-wording-encoder` (redacción) y `Giuliocc/doxa-evidence-verifier` (evidencia relativa a la fuente) dentro del mismo stack.
- Docencia y formación en IA responsable: sirve para ilustrar cómo un clasificador con macro-F1 aparente alto puede fallar en cambios contextuales (réplica explícita, atribución añadida), un caso práctico de por qué la calibración y la cobertura importan.

## Benchmarks y rendimiento

| Medida de test | Resultado |
|---|---:|
| Filas en criterios soportados | 36 / 42 |
| Macro-F1 medio por criterio | 0,757 |
| Macro-F1 de la línea base más frecuente | 0,167 |
| Cobertura de test soportada | 1,000 |
| Pares conductuales elegibles correctos en ambos lados | 4 / 10 |
| Pares conductuales direccionales correctos en ambos lados | 0 / 6 |
| Cobertura sobre todos los pares conductuales elegibles | 8 / 10 |

El autor advierte que cada criterio entrenado tiene exactamente 2 filas `present`, 2 `absent` y 2 `insufficient_context` en test, de modo que un solo cambio de predicción puede mover la macro-F1 de un criterio en 0,1 o más. Las tres puntuaciones de clase están próximas a un tercio cada una (mediana de la diferencia entre la puntuación más alta y la más baja: 0,008 sobre las predicciones publicadas) y no están calibradas. En la partición de desafío sintético de 20 filas, la misma macro-F1 media por criterio se recalcula a 0,268. El 0,757 debe tratarse como prueba de humo del pipeline, no como estimación de precisión. El desafío direccional obtuvo 0 de 6 pares correctos en ambos lados y el modelo devolvió predicciones para 4 de los 6 pares, fallando en cambios de réplica explícita y de atribución añadida.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y los pesos son arrays float32 de un clasificador lineal, por lo que la huella es mínima.
- GPU recomendadas: no disponible; por el tamaño del artefacto, la inferencia es viable en CPU.
- GPU de consumo: no aplica como requisito; cualquier GPU consumer podría ejecutarlo, pero no hay datos publicados de rendimiento.
- Opciones de despliegue: el formato propio requiere el cargador `PortableModel` del DOXA Methods SDK (`from doxa.models import PortableModel`); no hay pipeline de Transformers, ni widget de inferencia alojado, ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DOXA Linear | Clasificador lineal de discurso político (6 cabezales) | no disponible | Apache 2.0 | Hugging Face, formato propio |
| `Giuliocc/doxa-wording-encoder` | Herramienta de investigación específica por criterio (redacción) | no disponible | no disponible | Hugging Face |
| `Giuliocc/doxa-evidence-verifier` | Herramienta de investigación de evidencia relativa a la fuente | no disponible | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada; la comparación se limita al rol funcional dentro del stack TACITUS/DOXA.

## Limitaciones y advertencias

- Uso diagnóstico exclusivamente: el autor lo etiqueta como "diagnostic-only" y lo desaconseja para cribado de producto, sustituyendo a herramientas específicas por criterio.
- Prohibido para decisiones automatizadas de disciplina, moderación o seguridad organizativa.
- Prohibido para perfilado de autores, puntuaciones de ideología o certificación de neutralidad política.
- Prohibido para hallazgos legales, evaluación de gravedad o extracción de spans de evidencia.
- No apto para comunicaciones empresariales reales sin revisión humana independiente, dado que el piloto es sintético.
- El modelo no puede verificar hechos aportados por el usuario ni evaluar gravedad.
- Riesgo de alucinación y de sobreinterpretación: las puntuaciones de clase no están calibradas y se sitúan cerca de un tercio cada una.
- El rendimiento en el desafío direccional es nulo (0 de 6 pares correctos en ambos lados), con fallos en réplica explícita y atribución añadida.
- La muestra sintética es pequeña (156 juicios, 144 usados en entrenamiento, cero revisión humana independiente) y no establece precisión ni equidad en comunicaciones reales.
- Sesgos conocidos: no documentados explícitamente; la ausencia de revisión humana y el origen sintético de los datos impiden descartar sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las restricciones de uso del autor (diagnostic-only) son advertencias operativas, no cláusulas de licencia.
- Limitación de idioma: solo inglés.
- Limitación de contexto: el límite no está publicado; las entradas fuera de límite se marcan como inválidas.
- No existe pipeline de Transformers ni widget de inferencia; la integración exige el SDK propietario del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/doxa-linear
- Dataset DOXA Pilot: https://huggingface.co/datasets/Giuliocc/doxa-pilot
- Guía de instalación del DOXA Methods SDK (revisión fijada): https://huggingface.co/datasets/Giuliocc/doxa-methods/blob/1f5647ad19a48c2600e1eb1f5f442c510fc7d745/expansion_v2/sdk/README.md
- Ejemplos de petición: https://huggingface.co/datasets/Giuliocc/doxa-methods/blob/1f5647ad19a48c2600e1eb1f5f442c510fc7d745/expansion_v2/examples/INDEX.json
- Repositorio fuente DOXA by TACITUS: https://github.com/sargonxg/DOXA-by-TACITUS
- Herramienta relacionada (redacción): https://huggingface.co/Giuliocc/doxa-wording-encoder
- Herramienta relacionada (verificación de evidencia): https://huggingface.co/Giuliocc/doxa-evidence-verifier
