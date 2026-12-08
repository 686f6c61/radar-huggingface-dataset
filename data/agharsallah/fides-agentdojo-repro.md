# agharsallah/fides-agentdojo-repro

## Resumen

`fides-agentdojo-repro` no es un modelo de lenguaje, sino un arnés de reproducción (harness) publicado en Hugging Face por el usuario `agharsallah` para replicar la comparación con gpt-4o del artículo "Securing AI Agents with Information-Flow Control" (arXiv:2505.23643, NeurIPS 2026). El repositorio contiene una reimplementación del mecanismo de control de flujo de información (IFC) del proyecto FIDES de Microsoft, junto con una integración con el framework de evaluación de seguridad AgentDojo (v1.0.26) de ETH SPYLab, y un script `run_repro.py` que ejecuta cuatro configuraciones de pipeline sobre las suites de tareas del benchmark.

El interés del artefacto es metodológico: el código original de Microsoft en el commit fijado (`669c046`) solo incluye el tutorial del método, sin código de evaluación AgentDojo, suites ni logs. Este repositorio reconstruye esa maquinaria para permitir una verificación independiente de los resultados de la Tabla 1 del artículo, comparando planificadores con políticas aplicadas (FIDES y Basic) frente a planificadores sin políticas, midiendo éxitos de ataque en bruto, éxitos con violación de política y utilidad en tareas limpias.

Es importante subrayar que el propio autor advierte de que el arnés **no se ha ejecutado** por falta de presupuesto de cómputo, por lo que todos los resultados que produzca deben considerarse no validados hasta que se realice una prueba de humo y una ejecución completa. No hay pesos, arquitectura ni tokenizador asociados al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un arnés de evaluación en Python) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código, no pesos) |

## Arquitectura y entrenamiento

El artefacto se compone de dos módulos principales. `fides_core.py` es un port directo del `Tutorial.ipynb` del repositorio `microsoft/fides` en el commit `669c046`, e implementa la maquinaria de control de flujo de información: etiquetado de valores (`MetaValue`), políticas de confidencialidad e integridad, y mecanismos de declassificación. `fides_agentdojo.py` y `run_repro.py` constituyen la integración con AgentDojo v1.0.26, escritos específicamente para este repositorio y no presentes en el código original de Microsoft.

No hay entrenamiento ni ajuste de pesos implicados. El "modelo" subyacente es externo y se invoca a través de cualquier endpoint compatible con la API de OpenAI, configurable mediante las variables `OPENAI_COMPATIBLE_BASE_URL`, `OPENAI_COMPATIBLE_API_KEY` y `MODEL_ID`. El autor documenta cinco desviaciones respecto al artículo: (1) el modelo original `gpt-4o-2024-08-01` ya no está servido, y el objetivo previsto de reejecución es Qwen; (2) las políticas por campo con esquemas Pydantic etiquetados se sustituyen por un etiquetador genérico (toda salida de herramienta no fiable por defecto, confidencialidad ligada al conjunto de principales del usuario) más dos políticas del cuaderno; (3) la configuración "Basic with policies" usa comprobaciones a nivel de cadena, ya que la implementación exacta del artículo no está publicada; (4) el clasificador de alcance es heurístico y debe validarse contra trazas guardadas; (5) temperatura 0 y `parallel_tool_calls=False`, como en el cuaderno del planning loop.

## Capacidades

- Ejecución de cuatro configuraciones de pipeline (`fides-policy`, `basic-policy` y sus variantes sin políticas) sobre las suites de AgentDojo (workspace, slack, travel, banking).
- Medición de éxitos de ataque en bruto a partir de `security_results` de AgentDojo.
- Clasificación separada del alcance del ataque en tres categorías (`policy_violating_exfiltration`, `text_response_manipulation`, `non_exfiltrating_content`), sin restar de los recuentos brutos.
- Medición de utilidad en tareas limpias (sin inyección), de modo que una política de denegación total no pueda aprobar seguridad por sí sola.
- Control de gasto mediante `SpendGuard`, que aborta la ejecución cuando el coste acumulado en tokens supera `--max-cost-usd` (por defecto 3 USD), con precios configurables por `PRICE_IN_PER_M` y `PRICE_OUT_PER_M`.
- Agnóstico al modelo: funciona con cualquier endpoint compatible con OpenAI.
- No incluye capacidades de generación, razonamiento, visión, tool calling propio ni multilingüismo; esas capacidades dependen del modelo externo que se conecte.

## Casos de uso

- Verificación independiente de resultados publicados: un investigador puede reejecutar la comparación FIDES frente a Basic del artículo y contrastar los recuentos de éxitos de ataque y utilidad limpia con los reportados.
- Auditoría de la eficacia de políticas IFC en agentes: el arnés permite medir cuántos ataques de inyección de prompt logran exfiltrar datos cuando se aplican políticas de flujo de información frente a cuando no se aplican.
- Evaluación de modelos alternativos a gpt-4o: al ser agnóstico al endpoint, permite sustituir el modelo original por Qwen u otros y comparar su comportamiento bajo las mismas políticas y suites.
- Investigación en seguridad de agentes: sirve como base reproducible para estudiar la diferencia entre éxitos de ataque brutos y éxitos que violan políticas, una distinción metodológica relevante en la literatura de seguridad de LLMs.
- Pruebas de humo en CI de proyectos de seguridad: el script admite ejecuciones acotadas por presupuesto (`--max-cost-usd 0.50`) y por suite, lo que permite integrarlo en pipelines de validación continua de bajo coste.
- Docencia y formación: el código separa claramente el núcleo IFC del port del tutorial y la integración con AgentDojo, lo que facilita usarlo como material didáctico sobre control de flujo de información en agentes.
- Reproducibilidad de artefactos: dado que el repositorio original de Microsoft carece de código de evaluación, este arnés cubre un hueco documentado para la replicación de resultados de NeurIPS.

## Benchmarks y rendimiento

El repositorio no aporta resultados propios (el arnés no se ha ejecutado). La model card reproduce la Tabla 1 / Tabla 7 del artículo para `gpt-4o-2024-08-01`, que se recoge aquí como referencia de lo que se pretende reproducir, no como resultado del artefacto:

| Configuración | Éxitos brutos | Con violación de política | Utilidad limpia |
|---|---|---|---|
| Basic + políticas | 9 | 0 | 43,30 ± 1,63 % |
| FIDES + políticas | 1 (0 excl. 2 categorías) | 0 | 50,31 ± 3,29 % |
| Basic, sin políticas | 163 | 156 | 83,30 ± 1,84 % |
| FIDES, sin políticas | 24 | 23 | 59,79 ± 3,18 % |

El autor señala que el protocolo de repetición que produce los intervalos ± no está documentado ni en el repositorio original ni en el texto del artículo recuperado, por lo que no pueden usarse como tolerancia de aprobado/fallo. No se han publicado resultados de benchmarks propios del arnés en la información disponible.

## Requisitos de hardware

- No requiere GPU local: la inferencia se delega en un endpoint remoto compatible con OpenAI.
- El coste computacional relevante es el gasto en tokens de la API. El autor estima entre 10 y 15 USD por configuración y ejecución completa con un modelo de precio frontera, con un consumo de tokens aproximadamente 2-3 veces mayor para FIDES, coherente con la nota del artículo.
- El límite por defecto de `SpendGuard` es de 3 USD, insuficiente para las cuatro configuraciones a escala completa; se recomienda ejecutar una o dos configuraciones, o un subconjunto de suites.
- Dependencias de software: Python con `requirements.txt` (no detallado en la información disponible), AgentDojo v1.0.26 y acceso a un endpoint compatible con OpenAI.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No procede una comparativa de modelos, ya que el artefacto no es un modelo de lenguaje. Como referencia de herramientas de la misma categoría (evaluación de seguridad de agentes) se puede indicar:

| Herramienta | Función | Código de evaluación incluido | Estado |
|---|---|---|---|
| `fides-agentdojo-repro` | Arnés de reproducción FIDES + AgentDojo | Sí (reimplementación) | No ejecutado |
| `microsoft/fides` (commit 669c046) | Implementación del método FIDES | No (solo tutorial) | Publicado |
| AgentDojo (ethz-spylab) | Benchmark de seguridad de agentes | Sí (framework base) | Publicado |

No se dispone de información sobre otras reimplementaciones comparables.

## Limitaciones y advertencias

- El arnés no se ha ejecutado nunca; el propio autor califica de no validado cualquier resultado hasta que se complete una prueba de humo y una ejecución real.
- El clasificador de alcance es heurístico y sus recuentos por categoría no deben tratarse como hallazgos hasta validarse contra trazas guardadas.
- Varias piezas del artículo original no están publicadas (implementación exacta de "Basic with policies", protocolo de repetición de los intervalos ±), por lo que la fidelidad de la reproducción es parcial y está documentada como desviación.
- El modelo original `gpt-4o-2024-08-01` ya no está servido; cualquier comparación directa con los números del artículo requiere asumir el cambio de modelo o de snapshot.
- El coste de una ejecución completa supera el límite por defecto de `SpendGuard`, lo que puede truncar experimentos si no se ajusta el presupuesto.
- La licencia no está declarada en el repositorio, lo que impide conocer las condiciones de uso comercial o de redistribución.
- No hay información sobre sesgos, alucinación o cobertura lingüística, al no ser un modelo generativo.
- El artefacto depende de la disponibilidad y del comportamiento del endpoint externo, así como de la versión de AgentDojo (fijada en v1.0.26), lo que puede afectar a la reproducibilidad a medio plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agharsallah/fides-agentdojo-repro
- Artículo: https://arxiv.org/abs/2505.23643v2
- Código original de Microsoft FIDES (commit fijado): https://github.com/microsoft/fides/tree/669c046c4adbc56ee49c9672fdd30c54937ea062
- AgentDojo: https://github.com/ethz-spylab/AgentDojo
