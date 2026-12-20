# flintglass/Gemma-4-E4B-PrismPytest-GGUF

## Resumen

Gemma-4-E4B-PrismPytest-GGUF es un ajuste fino (fine-tune) del modelo google/gemma-4-e4b-it, desarrollado por el usuario flintglass, especializado en la generación de tests unitarios de Python con pytest. Se distribuye como un archivo GGUF autónomo en cuantización Q4_K_M (4,94 GB) listo para ejecutarse con llama.cpp u Ollama, lo que permite desplegarlo en hardware de consumo sin infraestructura adicional.

El modelo aborda un problema concreto: los modelos de propósito general generan tests de pytest que a menudo no pasan contra la implementación de referencia ni detectan mutaciones (bugs ocultos). Este ajuste se entrena y evalúa con ejecución real de pytest y verificación por mutación, y según la model card mejora la tasa de aprobación completa (All-Pass@1) del 12,00% al 28,40% frente al modelo base, reduciendo además la longitud media de salida un 46,3%.

Con 7.463.013.674 parámetros en los metadatos del Hub (descrito como 4,5B dense efectivo), licencia Apache-2.0 y soporte únicamente de inglés, es relevante para equipos que quieran automatizar la generación de tests en pipelines de CI/CD con un modelo pequeño ejecutable localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-e4b-it) |
| Parametros totales | 7.463.013.674 (metadatos Hub); descrito como 4,5B dense efectivo |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo en la información proporcionada; se trata de un fine-tune del modelo base google/gemma-4-e4b-it, del que no se detallan capas, atención ni mecanismos específicos. El modelo se distribuye como un GGUF autónomo fusionado (standalone merged) en cuantización Q4_K_M.

El entrenamiento se realizó estrictamente sobre el dataset flintglass/PrismPytest-Hard-Corpus, con procedencia Apache-2.0. La evaluación se hizo con ejecución real de pytest: cada test_solution.py generado se ejecuta cuatro veces (una contra la solución correcta y tres contra mutantes con bugs ocultos) a temperatura 0,0, en modo 1-shot y sin feedback. El conjunto hard_test cubre dominios no vistos y la selección de checkpoint se hizo solo con validación. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de tests unitarios de Python con pytest.
- Generación de código Python orientado a testing.
- Verificación por mutación: los tests generados se evalúan contra mutantes con bugs ocultos.
- Ejecución verificada: el modelo está optimizado para producir tests que pasan en ejecución real con pytest.
- Conversacional (tag conversational en el Hub).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de inglés únicamente.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación automática de tests en CI/CD: el modelo produce archivos test_solution.py que se ejecutan con pytest en el pipeline; su tasa de tests válidos (97,60% según la model card) reduce los fallos por sintaxis o imports incorrectos.
- Refuerzo de cobertura en repositorios Python: integrado en un pre-commit o job nocturno, genera tests para módulos sin cobertura y los valida contra la implementación real antes de abrir un pull request.
- Detección de regresiones mediante mutation testing: al estar entrenado para matar mutantes, los tests generados sirven como primera línea de defensa en pipelines que ejecutan herramientas como mutmut o cosmic-ray.
- Asistencia a desarrolladores en local: al caber en un GGUF Q4_K_M de 4,94 GB, puede ejecutarse con Ollama en un portátil para generar tests mientras se programa, sin enviar código a servicios externos.
- Evaluación comparativa de modelos de testing: su benchmark público con ejecución real permite usarlo como referencia para medir otros modelos en la misma tarea.
- Prototipado de suites de test para librerías pequeñas: para módulos con funciones puras y bien delimitadas, el modelo genera una suite inicial que el equipo revisa y amplía.
- Docencia y formación en testing: útil para mostrar patrones de tests pytest verificados por ejecución en entornos controlados.

## Benchmarks y rendimiento

Datos de la model card (benchmark hard_test, n = 500 módulos, 2.000 ejecuciones reales de pytest, temperatura 0,0, 1-shot):

| Modelo | All-Pass@1 (Ref + 3/3 mutantes) | Pasa referencia | Tasa de mutantes eliminados | pytest válido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismPytest (este modelo) | 28,40% | 39,80% | 35,60% | 97,60% | 734,9 |
| Base google/gemma-4-e4b-it | 12,00% | 16,60% | 14,80% | 47,40% | 1369,5 |
| Gemma-4-31B-IT (zero-shot) | 67,20% | 72,60% | 70,80% | 97,40% | 1335,3 |
| Qwen3.8-27B (zero-shot) | 43,80% | 47,60% | 46,33% | 92,40% | 2711,6 |
| Qwen3.6-35B-A3B (zero-shot) | 29,80% | 32,20% | 31,33% | 82,40% | 3121,3 |
| GPT-OSS-120B (zero-shot) | 27,00% | 32,40% | 30,60% | 94,60% | 1129,8 |
| DeepSeek-V3.2 (zero-shot) | 19,80% | 21,40% | 20,87% | 97,20% | 2177,8 |

Mejora frente al modelo base: +16,40 puntos en All-Pass@1, +23,20 puntos en tasa de paso de referencia, +20,80 puntos en eliminación de mutantes y -46,3% en tokens de salida.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para el archivo Q4_K_M (4,94 GB) más overhead de contexto; con 8 GB de VRAM hay margen suficiente para contextos moderados.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; RTX 3060/4060 en adelante funcionan; A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: Ollama (ollama run hf.co/flintglass/Gemma-4-E4B-PrismPytest-GGUF:Q4_K_M), llama.cpp, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismPytest-GGUF | 7,46B (4,5B dense efectivo) | no disponible | 28,40% | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | mismo base | no disponible | 12,00% | Apache-2.0 (según base) | Hugging Face |
| Gemma-4-31B-IT | 31B (aprox.) | no disponible | 67,20% | no disponible | no disponible |
| Qwen3.8-27B | 27B (aprox.) | no disponible | 43,80% | no disponible | no disponible |

La comparativa se limita al benchmark de la model card; no hay datos de contexto ni de otras tareas para los modelos alternativos en la información disponible.

## Limitaciones y advertencias

- Entrenado y evaluado solo en inglés; no hay soporte multilingüe documentado.
- Especializado exclusivamente en generación de tests pytest para Python; su rendimiento en otras tareas de código o texto no está documentado.
- La model card advierte de que hard_test, aunque cubre dominios no vistos y mutantes ocultos, es un conjunto sintético; recomienda validar en repositorios multiarchivo y pipelines de CI propios.
- Riesgo de alucinación en APIs de pytest o en imports de módulos no presentes en el repositorio del usuario; la tasa de pytest válido del 97,60% es sobre el benchmark, no garantiza validez en cualquier código.
- Aunque la licencia declarada es Apache-2.0, conviene verificar las condiciones del modelo base google/gemma-4-e4b-it antes de uso comercial.
- El modelo tiene 0 likes y 633 descargas en el Hub; es un proyecto de autor individual sin validación comunitaria amplia.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPytest-GGUF
- Modelo original (no GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismPytest
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
- Modelo base: google/gemma-4-e4b-it (referenciado en la model card; sin URL directa en la información proporcionada)
