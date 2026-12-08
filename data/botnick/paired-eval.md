# botnick/paired-eval

## Resumen

Paired Eval es un conjunto de herramientas de evaluación publicado por el usuario botnick en Hugging Face, no un modelo de lenguaje generativo. Su función es comparar dos modelos de chat-completions (A y B) expuestos mediante API, utilizando las mismas preguntas, semillas y opciones de muestreo, y medir de forma separada la velocidad de streaming. El paquete incluye un runner en Python 3.10+ que solo requiere la biblioteca estándar, un fixture HTTP local de demostración y utilidades opcionales para descargar suites públicas como ThaiExam, OpenThaiEval, MMLU-Redux 2.0, MATH-500-TH, IFEval e IFEval-TH.

El componente estadístico central es la prueba exacta de McNemar bilateral sobre pares emparejados A/B. Cada ítem y semilla forma un par emparejado y se reportan las cuatro celdas de concordancia/discordancia, tanto por ítem como por semilla. La herramienta está orientada a la evaluación rigurosa de modelos en tailandés e inglés, y se publicó en el contexto del desarrollo de Srida, un modelo tailandés basado en Qwen.

Es relevante porque aborda un problema práctico habitual: comparar dos endpoints de modelos con control de semillas, opciones de muestreo y medición de latencia, sin depender de frameworks pesados. La licencia Apache-2.0 facilita su reutilización en pipelines de evaluación internos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de evaluación, no modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende de los endpoints evaluados) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (código Python; sin pesos publicados) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un conjunto de scripts de evaluación. El runner `paired.py` implementa dos modos: `eval` (comparación de calidad con pares emparejados y prueba de McNemar) y `speed` (medición de velocidad de streaming con TTFT, tok/s de pared y tok/s de decodificación aproximada). El modo de calidad acepta un scorer Python personalizado que exporta `score(item, answer) -> bool`, con un scorer por defecto de coincidencia exacta insensible a mayúsculas contra un campo `gold`.

El diseño estadístico usa pruebas exactas de McNemar bilaterales: el p-valor es el doble de la cola binomial más pequeña entre pares discordantes, con tope en 1. El modo de velocidad exige endpoints con streaming, hace un calentamiento no medido por lado, alterna el orden AB/BA por ronda y recomienda rondas pares. No hay datos de entrenamiento, dataset ni proceso de RLHF porque no existe un modelo subyacente.

## Capacidades

- Comparación emparejada de dos modelos de chat-completions con las mismas preguntas, semillas y opciones de muestreo.
- Cálculo de la prueba exacta de McNemar bilateral con recuento de las cuatro celdas de concordancia/discordancia por ítem y por semilla.
- Soporte de scorers personalizados en Python (`score(item, answer) -> bool`) y scorer por defecto de coincidencia exacta contra `gold`.
- Medición de velocidad de streaming: TTFT (tiempo hasta el primer chunk no vacío), tok/s de pared y tok/s de decodificación aproximada.
- Descarga opcional de suites públicas: ThaiExam, OpenThaiEval, MMLU-Redux 2.0, MATH-500-TH, IFEval e IFEval-TH.
- Scorers específicos para opción múltiple (`suites/choice.py`), matemáticas (`suites/math_answer.py` con `math-verify`) e instrucciones estrictas (`suites/instruction.py` con registro de `lm-eval`).
- Capacidades multilingües orientadas a tailandés e inglés.
- No incluye tool calling, agentes, visión ni audio: no es un modelo generativo.

## Casos de uso

- Comparación A/B de dos versiones de un modelo en producción: se lanzan las mismas preguntas y semillas contra ambos endpoints y se obtiene un p-valor de McNemar para decidir si la diferencia en aciertos es significativa.
- Evaluación de un modelo tailandés frente a su versión base: usando ThaiExam u OpenThaiEval con `suites/choice.py`, se mide si la adaptación al tailandés mejora de forma estadísticamente defendible.
- Medición de latencia entre dos proveedores: el modo `speed` con streaming alternado AB/BA permite comparar TTFT y tok/s de decodificación con control de calentamiento y orden.
- Validación de cambios de prompt o de sampler: con `--options '{"temperature":0,"top_p":1}'` se fijan opciones comunes a ambos endpoints y se aísla el efecto del prompt.
- Integración en CI/CD de evaluación: el runner solo necesita la biblioteca estándar y escribe informes JSON en `runs/`, lo que permite versionar resultados por experimento.
- Evaluación de matemáticas en tailandés: con MATH-500-TH y `suites/math_answer.py` más `math-verify` se comprueba la corrección de respuestas numéricas.
- Verificación de seguimiento de instrucciones: con IFEval e IFEval-TH y `suites/instruction.py` se valida el cumplimiento estricto de restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una salida de demostración del fixture local (`sum: B-only 3/3, exact two-sided p=0.25` y `speed: 24 sequential observations; fixture timings only`), que es una comprobación de transporte y no una medición de rendimiento de modelo.

## Requisitos de hardware

- VRAM: no aplica; la herramienta no ejecuta modelos, solo llama a endpoints HTTP.
- CPU: cualquier máquina con Python 3.10+; el runner y la demo usan solo la biblioteca estándar.
- Dependencias opcionales: `requests`, `pandas` y `pyarrow` solo para descargar y procesar las suites públicas; `math-verify` para el scorer de matemáticas.
- GPU: no requerida por la herramienta; el hardware relevante es el de los endpoints evaluados.
- Despliegue: ejecución directa con `python3 paired.py`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: dependen exclusivamente de los endpoints comparados; la herramienta mide TTFT y tok/s, no impone valores.

## Comparativa con modelos similares

| Herramienta | Enfoque | Prueba estadística | Streaming/TTFT | Licencia | Dependencias |
|---|---|---|---|---|---|
| Paired Eval | Comparación A/B emparejada de endpoints | McNemar exacto bilateral | Sí, con alternancia AB/BA | Apache-2.0 | Solo stdlib (opcionales requests/pandas) |
| lm-evaluation-harness | Evaluación de modelos con tareas estándar | No nativa | No | Apache-2.0 | Pesadas (torch, datasets) |
| EleutherAI eval / HELM | Suites de benchmarks | Agregación, no McNemar | No | Apache-2.0 / MIT | Pesadas |
| Promptfoo | Evaluación de prompts y comparación de modelos | No McNemar exacto | Parcial | MIT | Node.js |

No se dispone de datos de rendimiento comparativo entre estas herramientas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no tiene pesos ni arquitectura neuronal; no debe tratarse como un LLM.
- La determinismo de las semillas depende del backend evaluado; la propia model card advierte que la reproducibilidad no está garantizada.
- El modo de velocidad exige streaming; los endpoints que no lo soporten no pueden medirse con `speed`.
- Sin recuentos de tokens devueltos por el servidor, las tasas de tokens quedan a null aunque los tiempos sigan siendo válidos.
- Los p-valores por ítem son exploratorios cuando se prueban muchos ítems; hay que fijar un ajuste antes de hacer afirmaciones sobre toda la suite.
- Repetir un prompt con varias semillas no crea preguntas independientes.
- Las suites públicas descargadas tienen sus propios términos de uso, distintos de la licencia Apache-2.0 de la herramienta.
- Los informes incluyen respuestas en bruto y opciones de muestreo; deben revisarse antes de compartirlos.
- La semántica de los checkers tailandeses debe verificarse antes de reportar puntuaciones oficiales en tailandés.
- La demo sintética es una comprobación de transporte, no un benchmark de velocidad de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/botnick/paired-eval
- Modelo Srida v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Sitio de Srida: https://srida.ai
