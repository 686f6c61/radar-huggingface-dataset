# Abdulahi4real/hyperagents-dgmh-repro

## Resumen

`Abdulahi4real/hyperagents-dgmh-repro` no es un modelo de lenguaje entrenado, sino un repositorio de reproduccion a escala reducida del bucle de agentes auto-mejorables DGM-Hyperagents (DGM-H) descrito en el articulo *Hyperagents* (arXiv:2603.19461). El autor, Abdulahi4real, porta el codigo de `facebookresearch/Hyperagents` (commit `59a68f6`) a un entorno sin Docker, redirigiendo todas las llamadas del bucle a un endpoint local compatible con OpenAI servido por vLLM con el modelo Qwen2.5-Instruct-AWQ, en lugar de los modelos frontera cerrados que emplea el articulo original.

El objetivo del repositorio es validar las comparaciones *intra-ejecucion* del articulo (DGM-H frente a agente estatico frente a ablacion sin metacognicion, mas transferencia entre dominios) sin depender de APIs propietarias. Por ello, los numeros absolutos no son comparables con los del paper; solo lo son las tendencias relativas dentro de una misma ejecucion. El repositorio incluye el codigo de los nodos del agente, scripts de construccion determinista y preparacion de datos, y un modo de validacion mecanica que funciona solo con CPU.

La relevancia actual es metodologica: ofrece una via reproducible y de bajo coste para estudiar bucles de auto-mejora agente con modelos abiertos, algo que hasta ahora requeria infraestructura cerrada. No obstante, la informacion publica es muy escasa: no hay pipeline declarado, ni licencia explicita en la ficha de Hugging Face, ni idiomas, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de bucle de agentes; el modelo subyacente es Qwen2.5-Instruct-AWQ servido con vLLM) |
| Parametros totales | No disponible (depende del modelo servido en el endpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AWQ (en el nombre del modelo de referencia Qwen2.5-Instruct-AWQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha; el codigo upstream citado es CC BY-NC-SA (ver `dgmh/LICENSE.note`) |
| Formato de pesos | No disponible (el repositorio contiene codigo Python, no pesos) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Implementa un bucle de agente auto-mejorable con tres variantes: `dgmh` (bucle completo con metacognicion), `static` (agente sin auto-mejora) y `no_meta` (metacognicion congelada). El bucle opera sobre dos dominios: `paper_review` (revision de articulos) y `imo_grading` (correccion de problemas de olimpiadas de matematicas). El codigo de los nodos se reconstruye de forma determinista mediante `dgmh/build_initial.py`, que clona el commit fijado del repositorio upstream y aplica ediciones documentadas: constantes de modelo desde variables de entorno, enrutamiento a `api_base` local, un hook de simulacion (mock) y un limite `DGMH_MAX_TOOL_CALLS`.

Los datos se reconstruyen tambien de forma determinista con semilla 42 mediante `dgmh/prepare_data.py`, generando los splits de `paper_review` e `imo_grading`. La inferencia se delega integramente a un endpoint compatible con OpenAI servido por vLLM (por defecto `http://127.0.0.1:8000/v1`), configurable mediante `DGMH_LLM_API_BASE`, `DGMH_LLM_MODEL` y `DGMH_EVAL_MODEL`. Existe ademas un modo `DGMH_LLM=mock` que permite validar mecanicamente el bucle sin GPU, con dos iteraciones y solo etapas preparadas.

## Capacidades

- Ejecucion del bucle de auto-mejora DGM-H sobre un agente base servido por vLLM.
- Comparacion controlada entre variantes `dgmh`, `static` y `no_meta`.
- Evaluacion de transferencia entre dominios (`paper_review` e `imo_grading`).
- Enrutamiento configurable a cualquier endpoint compatible con OpenAI.
- Validacion mecanica del bucle sin GPU mediante el modo mock.
- Reconstruccion determinista del codigo y de los datos (semilla 42).
- Limitacion configurable del numero de llamadas a herramientas (`DGMH_MAX_TOOL_CALLS`).
- No incluye capacidades de vision, audio ni pesos propios.

## Casos de uso

- Investigacion sobre auto-mejora de agentes: el repositorio permite ejecutar el bucle DGM-H con modelos abiertos y comparar las variantes en una misma ejecucion, aislando el efecto de la metacognicion.
- Reproducibilidad de articulos: la construccion determinista del codigo y los splits con semilla 42 facilita repetir experimentos y auditar diferencias frente al paper original.
- Evaluacion de modelos servidos localmente: al enrutar todo a vLLM, se puede medir como se comporta un modelo abierto concreto (por ejemplo, Qwen2.5-Instruct-AWQ) dentro de un bucle agente de varias iteraciones.
- Pruebas de integracion en CI sin GPU: el modo mock permite validar que el bucle, las herramientas y el enrutamiento funcionan antes de lanzar ejecuciones costosas.
- Estudio de transferencia entre dominios: los dominios `paper_review` e `imo_grading` permiten analizar si las mejoras aprendidas en un dominio se trasladan a otro.
- Prototipado de agentes con tool calling: el codigo sirve como base para experimentar con limites de llamadas a herramientas y hooks de simulacion en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los numeros absolutos difieren del paper y que solo son validas las comparaciones intra-ejecucion (DGM-H frente a estatico frente a ablacion, y transferencia entre dominios), pero no se proporcionan valores concretos.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo servido en el endpoint vLLM. Con Qwen2.5-Instruct-AWQ se requiere una GPU con memoria suficiente para el tamano correspondiente en cuantizacion AWQ (no especificado en la informacion).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el modo mock funciona solo con CPU para validacion mecanica del bucle.
- Opciones de despliegue: vLLM como servidor compatible con OpenAI; el bucle se ejecuta con `python -m dgmh.run_experiments`. Requiere `pip install -r dgmh/requirements.txt`, que incluye vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Modelo subyacente | Dominios | Licencia | Reproducible sin GPU |
|---|---|---|---|---|---|
| `Abdulahi4real/hyperagents-dgmh-repro` | Reproduccion de bucle agente | Qwen2.5-Instruct-AWQ via vLLM | `paper_review`, `imo_grading` | No disponible (upstream CC BY-NC-SA) | Si, en modo mock |
| `facebookresearch/Hyperagents` (upstream) | Implementacion original | Modelos frontera cerrados | No disponible | CC BY-NC-SA | No disponible |
| Alternativas de bucles agente abiertos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar con otros modelos o repositorios de la misma categoria mas alla del upstream citado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por si mismo ni puede evaluarse con benchmarks de LLM.
- Los resultados absolutos no son comparables con los del paper original, ya que se sustituyen los modelos frontera cerrados por un modelo abierto servido localmente.
- La licencia no aparece en la ficha de Hugging Face; el codigo upstream citado es CC BY-NC-SA, lo que puede restringir el uso comercial. Conviene revisar `dgmh/LICENSE.note` antes de reutilizarlo.
- Solo se cubren dos dominios (`paper_review` e `imo_grading`); no hay evidencia de generalizacion a otros.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline ni idiomas declarados, lo que sugiere ausencia de validacion externa.
- El modo mock valida unicamente la mecanica del bucle, no la calidad de las mejoras del agente.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; dependera del modelo servido en el endpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Abdulahi4real/hyperagents-dgmh-repro
- Repositorio upstream citado: https://github.com/facebookresearch/Hyperagents
- Articulo referenciado: arXiv:2603.19461 (*Hyperagents*)
