# ashishjsharda/test-theater-qwen3-0.6b

## Resumen

Test-Theater Detector es un ajuste fino del modelo base Qwen/Qwen3-0.6b, desarrollado por el usuario ashishjsharda, especializado en una tarea muy concreta de ingeniería de software: evaluar si un test unitario es significativo o si, por el contrario, constituye "test theater" (teatro de tests), es decir, un test que pasa en CI pero que no protegería contra una regresión de comportamiento. Dado un fragmento de código de una función y un test unitario, el modelo emite un veredicto (meaningful o hollow) acompañado de una razón de una línea que cita una línea concreta de la función.

El modelo se apoya en una innovación metodológica relevante: las etiquetas de entrenamiento no provienen de opiniones humanas ni de reglas estáticas, sino de pruebas de mutación. Se generan mutantes de un solo sitio de la función, se descartan los mutantes equivalentes mediante una suite de referencia fuerte (EvalPlus, hasta 80 entradas por función) y se etiqueta un test como significativo solo si alguna de sus aserciones falla ante un mutante que cambia el comportamiento. Esta aproximación convierte una tarea subjetiva en una tarea de clasificación binaria medible y reproducible.

Con 596.049.920 parámetros reales (según safetensors), un repositorio de 1,2 GB y licencia Apache 2.0, el modelo está pensado para ejecutarse en CPU de portátil mediante llama.cpp, lo que lo hace apto para integrarse en un hook de pre-commit o en un paso de CI. El entrenamiento y la evaluación se realizan exclusivamente en inglés, y el dataset de evaluación separa por función (no por test) e incluye cuatro patrones de teatro no vistos en entrenamiento para medir generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino supervisado del base Qwen/Qwen3-0.6b |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (soporte declarado via tag gguf); niveles concretos no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen3-0.6b, sin cambios arquitectonicos declarados. La innovacion principal reside en el pipeline de generacion de etiquetas basado en mutation testing. Para cada funcion se generan mutantes de un solo sitio (operadores relacionales, aritmeticos, booleanos, condiciones negadas, constantes alteradas). Se descartan los mutantes equivalentes: solo se conserva un mutante si una suite de referencia fuerte (las entradas extendidas de EvalPlus, hasta 80 por funcion) lo detecta; de lo contrario, un test correcto pareceria hueco. Cada test se ejecuta contra la funcion original (debe pasar) y contra cada mutante superviviente.

Un test se etiqueta como meaningful si al menos una de sus aserciones falla ante un mutante que cambia el comportamiento. Los fallos por excepcion o timeout no cuentan, porque un smoke test que solo detecta excepciones no verifica comportamiento; tampoco cuentan los mutantes que devuelven None, ya que cualquier comprobacion de valor los detecta. La razon incluida en el objetivo de entrenamiento es ground truth: para un test hueco, un mutante que sobrevivio; para uno significativo, uno que sus aserciones capturaron. El dataset de entrenamiento es ashishjsharda/test-theater-mutation-labeled. El split de evaluacion separa por funcion (funciones nunca vistas en entrenamiento) y anade cuatro patrones de teatro no vistos (truthy, early_return, input_unchanged, loose_tolerance) para medir generalizacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria de tests unitarios en meaningful o hollow, con veredicto y razon de una linea que cita una linea concreta de la funcion.
- Deteccion de patrones de test theater: tests comentados, casos vacios, aserciones tautologicas, excepciones tragadas, mocks del SUT, ausencia de aserciones, comprobaciones solo de not-None, tolerancias laxas, retornos tempranos e inputs no modificados.
- Generacion de texto conversacional y de codigo heredada del base Qwen3-0.6b (pipeline text-generation).
- Soporte declarado para text-generation-inference y endpoints_compatible.
- Capacidad multilingue limitada al ingles (language: en).
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Hook de pre-commit en un repositorio Python: el modelo, al caber en CPU mediante llama.cpp, puede invocarse sobre cada test anadido en un commit y bloquear la integracion si el veredicto es hollow, evitando que se acumulen tests que no protegen nada.
- Paso de calidad en CI: integrado como job que revisa los tests nuevos o modificados de un pull request y publica el veredicto y la razon citando la linea de la funcion, de modo que el revisor vea inmediatamente por que un test es debil.
- Revision de codigo asistida: durante la revision de un PR, el modelo aporta una razon concreta (por ejemplo, que el test seguiria pasando si se cambia `account < 0` por `account <= 0`), lo que acelera la discusion tecnica sobre la cobertura real.
- Auditoria de suites de tests heredadas: ejecutar el modelo sobre los tests existentes de un modulo para identificar candidatos a reforzar antes de una refactorizacion, priorizando los que se clasifican como hollow con alta confianza.
- Formacion de equipos junior: usar los veredictos y las razones como material didactico para explicar que hace significativo a un test, ya que la razon cita una mutacion concreta que el test no detecta.
- Gate de calidad en pipelines de generacion de codigo por agentes: cuando un agente de codificacion genera tests automaticamente, el modelo actua como filtro que descarta los tests de teatro antes de aceptarlos en el repositorio.
- Clasificacion por lotes de datasets de tests: etiquetar grandes volumenes de tests para construir metricas internas de calidad de pruebas o para entrenar modelos mayores con datos filtrados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de evaluacion (1215 ejemplos, 775 huecos):

| Modelo | n | hollow | acc | precision | recall | F1 | AUROC |
|---|---|---|---|---|---|---|---|
| finetuned_qwen3-0.6b | 1215 | 775 | 0.882 | 0.989 | 0.825 | 0.899 | 0.980 |
| majority_class | 1215 | 775 | 0.638 | 0.638 | 1.000 | 0.779 | 0.500 |
| no_assert_rule | 1215 | 775 | 0.412 | 1.000 | 0.077 | 0.144 | – |
| smell_linter | 1215 | 775 | 0.750 | 0.982 | 0.619 | 0.759 | – |
| tfidf_logreg | 1215 | 775 | 0.829 | 0.966 | 0.759 | 0.850 | 0.941 |
| zeroshot_qwen3-0.6b | 1215 | 775 | 0.362 | – | 0.000 | 0.000 | 0.651 |

Desglose por subconjunto:

| Subconjunto | n | hollow | acc | precision | recall | F1 | AUROC |
|---|---|---|---|---|---|---|---|
| assertive | 451 | 23 | 0.965 | 0.769 | 0.435 | 0.556 | 0.856 |
| seen theater families | 458 | 449 | 0.987 | 0.991 | 0.996 | 0.993 | – |
| held-out theater families | 306 | 303 | 0.605 | 1.000 | 0.601 | 0.751 | – |

Precision y recall por familia de test en el split de evaluacion (finetuned_qwen3-0.6b frente a baselines):

| Familia | n | % hollow | finetuned | majority | no_assert | smell_linter | tfidf | zeroshot |
|---|---|---|---|---|---|---|---|---|
| commented_out | 63 | 100% | 1.000 | 1.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| early_return | 77 | 97% | 0.429 | 0.974 | 0.026 | 0.026 | 0.831 | 0.026 |
| empty_cases | 51 | 100% | 1.000 | 1.000 | 0.000 | 0.000 | 0.980 | 0.000 |
| eq_multi | 77 | 0% | 0.987 | 0.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| eq_single | 154 | 4% | 0.968 | 0.039 | 0.961 | 0.961 | 0.929 | 0.961 |
| eq_table | 69 | 1% | 0.986 | 0.014 | 0.986 | 0.986 | 0.986 | 0.986 |
| eq_trivial | 74 | 18% | 0.932 | 0.176 | 0.824 | 0.824 | 0.878 | 0.824 |
| eq_var | 77 | 4% | 0.948 | 0.039 | 0.961 | 0.961 | 0.961 | 0.961 |
| input_unchanged | 77 | 100% | 1.000 | 1.000 | 0.000 | 1.000 | 0.312 | 0.000 |
| loose_tolerance | 75 | 99% | 0.213 | 0.987 | 0.013 | 0.013 | 0.560 | 0.013 |
| mock_sut | 60 | 100% | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| no_assert | 60 | 100% | 1.000 | 1.000 | 1.000 | 1.000 | 0.733 | 0.000 |
| not_none | 55 | 100% | 1.000 | 1.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| swallowed | 58 | 100% | 1.000 | 1.000 | 0.000 | 1.000 | 1.000 | 0.000 |
| tautology | 54 | 100% | 1.000 | 1.000 | 0.000 | 0.704 | 0.389 | 0.000 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,2 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas; en cuantizacion GGUF de 4 bits, el peso se reduce a unos 0,4 GB, lo que permite ejecucion en CPU.
- GPU recomendadas: no se requieren GPU dedicadas para el caso de uso previsto; cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es suficiente. Para despliegue de alto throughput, una A100 o H100 estarian sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (mencionado explicitamente en la model card para ejecucion en CPU de portatil), transformers, text-generation-inference y endpoints compatibles. Ollama y vLLM no se mencionan en la informacion disponible, aunque el formato GGUF y los pesos safetensors permiten su uso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| test-theater-qwen3-0.6b | 596 M | no disponible | Clasificacion de tests via mutation testing | apache-2.0 | Hugging Face |
| Qwen3-0.6b (base) | 596 M | no disponible | Modelo generalista zero-shot | apache-2.0 | Hugging Face |
| tfidf_logreg (baseline) | no aplica | no aplica | Regresion logistica sobre n-gramas de caracteres | no disponible | Baseline del autor |
| smell_linter (baseline) | no aplica | no aplica | Reglas estaticas de catalogos de test smells | no disponible | Baseline del autor |

Frente al base Qwen3-0.6b sin ajuste, el modelo fine-tuneado mejora la exactitud de 0,362 a 0,882 en el conjunto completo y el F1 de 0,000 a 0,899. Frente al baseline tfidf_logreg, mejora la exactitud de 0,829 a 0,882 y el F1 de 0,850 a 0,899. En las familias de teatro no vistas en entrenamiento, el modelo fine-tuneado obtiene 0,605 de exactitud frente a 0,592 del tfidf, con precision de 1,000 y recall de 0,601; el baseline majority_class alcanza 0,990 en ese subconjunto por el fuerte desbalance de clases, lo que matiza la ventaja del modelo en generalizacion.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se declara capacidad multilingue.
- El rendimiento cae de forma notable en familias de teatro no vistas en entrenamiento: exactitud de 0,605 en held-out theater families frente a 0,987 en familias vistas, con recall de 0,601.
- En tests con aserciones (subconjunto assertive) el recall es bajo (0,435) aunque la exactitud sea alta (0,965), debido al fuerte desbalance de clases (solo 23 huecos de 451).
- Familias concretas muy debiles: early_return (exactitud 0,429) y loose_tolerance (0,213), donde el modelo apenas detecta el teatro.
- El modelo clasifica tests, no los genera ni los corrige; su salida es un veredicto y una razon, no una reescritura del test.
- Las etiquetas dependen de la suite de referencia EvalPlus y de la generacion de mutantes; tests que detectan fallos no cubiertos por esa suite podrian etiquetarse incorrectamente.
- Riesgo de alucinacion en la razon citada: el modelo puede referenciar una linea o mutacion que no corresponde exactamente al codigo, por lo que la razon debe verificarse.
- No se dispone de informacion sobre sesgos del base Qwen3-0.6b heredados por el ajuste fino ni sobre evaluaciones de robustez fuera del dominio de tests Python.
- Licencia Apache 2.0 permite uso comercial, pero no se declaran garantias ni soporte por parte del autor.
- El modelo tiene 164 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashishjsharda/test-theater-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6b
- Dataset de entrenamiento: https://huggingface.co/datasets/ashishjsharda/test-theater-mutation-labeled
