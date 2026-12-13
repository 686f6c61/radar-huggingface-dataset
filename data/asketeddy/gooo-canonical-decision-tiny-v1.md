# asketeddy/gooo-canonical-decision-tiny-v1

## Resumen

Gooo Canonical Decision Tiny v1 es un modelo de clasificación tabular de dominio muy específico, desarrollado por el autor independiente asketeddy dentro del ecosistema del lenguaje Gooo (un lenguaje de metaprogramación orientado a la construcción de programas en Go). No es un modelo de lenguaje generativo: su función es leer una elección declarada en el código fuente, junto con ejemplos de salida y requisitos booleanos intermedios, y sugerir qué ruta de código finita conviene comprobar primero. Gooo se encarga después de ensamblar y ejecutar los candidatos, registrar los requisitos no satisfechos y continuar por las elecciones restantes sin necesidad de otra predicción.

El modelo es deliberadamente minúsculo: cada variante (pares mean/extreme y las variantes relativas V2, V3, V4 y prose-neutral) consta de 19.034 parámetros en FP32, equivalentes a 76.136 bytes de arrays de pesos. La arquitectura, el entrenamiento y la inferencia local están implementados íntegramente en Go, lo que lo aleja de los stacks habituales de PyTorch o safetensors. Los pesos se distribuyen como ficheros JSON dentro del repositorio, no como checkpoints convencionales.

La relevancia del modelo es fundamentalmente investigadora: forma parte de una línea de trabajo sobre modelos de decisión "source-relative" que preservan el origen de las elecciones y las observaciones de ejecución. La model card documenta explícitamente que se trata de pesos de investigación y que el modelo por defecto del compilador sigue siendo el orden determinista. No hay benchmarks publicados ni resultados en el model-index.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de decisión tabular, implementado en Go; no se especifica la topología interna) |
| Parámetros totales | 19.034 (FP32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en FP32; 76.136 bytes de arrays de pesos) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | JSON (`model-mean.json`, `model-extreme.json`, `model-relative.json`, `model.json` según variante) |

## Arquitectura y entrenamiento

La model card no describe la topología interna del modelo más allá de indicar que es un "decision model" para clasificación tabular y que la arquitectura, el entrenamiento y la inferencia están implementados en Go. Los pares mean/extreme se ajustaron desde pesos inicializados con semilla sobre ejemplos sintéticos de Gooo escritos por el autor. El estudio original modela funciones con dos "interruptores" por función (orden de operandos en comparaciones y disposición de ramas), lo que da cuatro cuerpos posibles por función.

La línea de investigación ha ido evolucionando por versiones del SDK y del compilador: V2 (SDK 0.2.42), V3 (SDK 0.2.44), prose-neutral (SDK 0.2.45) y V4 branch-owned (SDK 0.2.46). El estudio V4 preregistrado comparó V3 prose-neutral y V4 con semillas, ajustes y 768 documentos de entrenamiento idénticos, evaluando sobre cuatro familias de pares de operadores retenidas (384 filas hermanas de 24 contratos de objetivo, con regímenes de literales positivos, negativos y por encima de 2^53). Cada candidato debía cumplir 8 requisitos de salida y 3 booleanos. El resultado documentado es que la propiedad de rama por sí sola no mejoró la decisión. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación tabular de decisiones: dado un conjunto de elecciones declaradas en el código fuente, ejemplos de salida y requisitos booleanos, propone qué ruta de código comprobar primero.
- Ranking de candidatos de construcción de programas dentro del espacio permitido por las declaraciones de Gooo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad del modelo; el bucle de ejecución lo gestiona el compilador Gooo.
- Capacidades multilingües: limitadas a inglés y coreano, y en el contexto de expresiones del lenguaje Gooo.
- Capacidades especiales: funciona como componente opcional de ranking dentro de un compilador; si se omite, el orden determinista sigue disponible. No dispone de modo thinking, visión ni audio.

## Casos de uso

- Ranking de rutas en compilación Gooo: el modelo sugiere el orden de comprobación de las rutas de código candidatas generadas por el compilador, reduciendo el número de candidatos que deben ejecutarse antes de encontrar uno válido.
- Investigación sobre modelos de decisión source-relative: sirve como artefacto reproducible para estudiar si un modelo pequeño aprende relaciones entre tipos, actividades y orígenes, o si simplemente memoriza texto de identificadores.
- Baseline en estudios de ranking de programas: junto con rankers lineales y basados en reglas, permite comparar la aportación de modelos más complejos (por ejemplo, modelos de grafo) antes de asumir su coste.
- Validación de contratos de salida: el modelo clasifica candidatos que deben cumplir 8 requisitos de salida y 3 booleanos, útil para experimentos sobre verificación de contratos en generación de código.
- Evaluación de expresiones bilingües inglés-coreano: los pares de expresión en ambos idiomas permiten estudiar si el modelo generaliza entre formulaciones equivalentes.
- Reproducción de estudios preregistrados: los artefactos congelados (V2, V3, V4, prose-neutral) permiten replicar los resultados de regresión publicados sin reentrenar.
- Integración en pipelines de CI de un compilador experimental: como componente opcional de ranking, puede activarse o desactivarse por configuración sin alterar el comportamiento determinista por defecto.

## Benchmarks y rendimiento

El model-index del autor declara una entrada para "Gooo Canonical Decision Tiny v1" con la lista de resultados vacía. La model card menciona resultados de regresión V3/V4 en tablas, pero el contenido disponible se corta antes de mostrar las cifras completas.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (76.136 bytes por variante en FP32); el coste real depende del runtime Go y de las estructuras auxiliares.
- GPU recomendadas: no aplica; el modelo está pensado para inferencia local en CPU dentro del proceso del compilador Go.
- ¿Cabe en GPU consumer? Sí, con margen amplísimo, aunque no es el escenario previsto.
- Opciones de despliegue: runtime propio `gooo-decision-runtime` (versiones experimentales del SDK); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card propone medir tiempo de ranking, bytes de tensores y memoria de proceso completo en estudios futuros, lo que implica que esas métricas aún no se han publicado.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de clasificación tabular específicos para ranking de rutas de compilación en el ecosistema Gooo, y la información proporcionada no incluye alternativas con las que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- Pesos de investigación: la propia model card indica que el modelo por defecto del compilador no cambia y que estos artefactos son variantes experimentales.
- Ámbito extremadamente estrecho: solo cubre elecciones declaradas en el lenguaje Gooo (orden de operandos y disposición de ramas en el estudio original), no es un modelo de propósito general.
- Riesgo de memorización: la model card advierte que la evaluación debe distinguir el aprendizaje de relaciones del simple memorizado de texto de identificadores.
- Acoplamiento a versiones: cada artefacto exige una ruta de compilador y SDK concretos (0.6.32, 0.6.33, 0.6.34, SDK 0.2.40 a 0.2.51); usar un artefacto con la versión equivocada puede producir resultados inválidos.
- Idiomas limitados a inglés y coreano; no hay evidencia de generalización a otros idiomas.
- Sin benchmarks publicados: no es posible estimar su calidad frente a alternativas con datos objetivos.
- Licencia MIT: permite uso comercial y modificación, pero al ser un artefacto de investigación sin garantías, su uso en producción requeriría validación propia.
- El resultado del estudio V4 indica que una de las hipótesis de diseño (propiedad de rama) no aportó mejora, lo que sugiere que la línea de investigación aún no ha convergido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asketeddy/gooo-canonical-decision-tiny-v1
- Repositorio del compilador (fuente aceptada): https://github.com/kimjooyoon/meta-ontology-go/tree/969eb8c07fa3984d5287d049e2ffec1b2ce6a077
- Release del compilador 0.6.32-dev: https://github.com/kimjooyoon/meta-ontology-go/releases/tag/v0.6.32-dev
- Guía del modelo de contrato source-relative: https://github.com/kimjooyoon/meta-ontology-go/blob/83928fa4538245abe33b08549da47f8cbdc50ed2/docs/source-relative-contract-model.md
- Guía V2: https://github.com/kimjooyoon/meta-ontology-go/blob/44118d5fa5130912493862d389c28dec67f8e034/docs/source-relative-v2-contract-model.md
- Guía V3: https://github.com/kimjooyoon/meta-ontology-go/blob/b266c0e2cf6878385b59788945861a03e33f766b/docs/source-relative-v3-contract-model.md
- Código del modelo de contrato en el compilador aceptado: https://github.com/kimjooyoon/meta-ontology-go/blob/969eb8c07fa3984d5287d049e2ffec1b2ce6a077/internal/bodycodegen/body_paths_choice_contract_model.go
- Release del runtime de decisión SDK 0.2.46: https://github.com/kimjooyoon/gooo-decision-runtime/releases/tag/v0.2.46-experimental
- Estudio V4 preregistrado (árbol del repositorio): https://huggingface.co/asketeddy/gooo-canonical-decision-tiny-v1/tree/c520e47d5e68ac44cd0ad0326b3aba711a226fbf/research/branch-owned-learning-20261012
