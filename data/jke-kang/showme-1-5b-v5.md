# jke-kang/showme-1.5b-v5

## Resumen

ShowMe-1.5B-v5 es un modelo de generacion de texto especializado en traducir preguntas ambiguas en ingles sobre hojas de calculo a formulas verificables que compilan en Excel o LibreOffice Calc. Lo desarrolla el autor jke-kang como pieza del proyecto ShowMe de Null Labs, una herramienta local de hojas de calculo que, en lugar de adivinar silenciosamente la intencion del usuario, propone una formula candidata y la contrasta con pequenas vistas de tabla contrafactuales.

Se trata de un fine-tuning con LoRA (rango 32, alpha 64) sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, con 1.543.714.304 parametros en pesos fp16 fusionados y un tamano de repositorio de 3,1 GB. El entrenamiento se hizo exclusivamente con 8.000 ejemplos sinteticos generados de forma procedural, mas 500 de validacion, sin datos de benchmarks externos como WikiTableQuestions o DataBench.

La relevancia de esta version (v5, orientada al lenguaje de formulas ShowMe v0.3) es que incorpora fechas de calendario, filtros multi-valor del tipo "es uno de", lookups de filas vecinas y una abstencion calibrada para peticiones fuera de alcance, ademas de cerrar huecos de la v0.2 como argmax/argmin de recuentos o filtros con `!=`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct (Apache-2.0) y se afina mediante LoRA de rango 32 y alpha 64 sobre la salida del asistente unicamente (assistant-only loss masking). La ejecucion de entrenamiento (`job_115`) se hizo en una RTX 4070 Ti local, con 2 epocas totales, learning rate 1.5e-4 y batch efectivo de 16, guardando checkpoints cada media epoca (`step_0200` a `step_0800`). La `val_loss` evoluciono de 0.0127 a 0.0060, 0.0048 y 0.0042; se selecciono `step_0400` (1.0 epoca, `val_loss=0.0060`) y se fusiono en pesos fp16 autonomos en `job_136`, con 3/3 coincidencias exactas en recarga greedy frente al adaptador sin fusionar.

Los datos son 8.000 ejemplos de entrenamiento y 500 de validacion, generados por `scripts/build_training_data_v5.py` (commit `ac65284`, fusionado como `a94f888`), repartidos en 30 dominios procedurales disjuntos (24 de entrenamiento, 6 de validacion retenidos) y 41 arquetipos. Cada programa emitido se verifica con `dsl.validate`, `dsl.evaluate`, `dsl.to_excel` en variante de rango fijo y columna completa, `generate.reads_table`, y deduplicacion por sondas de comportamiento. No se incluyeron filas ni texto de WikiTableQuestions, DataBench ni otros benchmarks externos en el conjunto de ajuste; la model card advierte que los datos de preentrenamiento del modelo base quedan fuera de su control. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de formulas de hoja de calculo en el lenguaje DSL de ShowMe v0.3, compilables a Excel y LibreOffice Calc.
- Desambiguacion de preguntas en ingles mediante vistas contrafactuales de tabla, en lugar de asumir una interpretacion.
- Fechas de calendario en formato `YYYY-MM-DD` desde 1900-03-01 en adelante: filtros `=`, `!=`, `>`, `>=`, `<`, `<=`, lookups cronologicos `max`/`min` por fecha (frente a `last`/`first` por orden de tabla) y calculo de dias entre dos fechas obtenidas por lookup (`bin "-"`).
- Filtros multi-valor con `"cmp": "in"` para agregados del tipo "A or B" y busquedas "which of A or B had higher X".
- Lookups de fila vecina (`next`/`prev`), emparejados con renderizado de tablas largas (>12 filas) que expone filas profundas segun la pregunta.
- Argmax/argmin grupal sobre recuentos, lookups con `!=` y `not_contains`, filtros de 2-3 condiciones y diferencias explicitas "after <year>" o de rangos.
- Abstencion calibrada (`[]`) ante peticiones fuera de alcance: fechas relativas o de hoy, rachas, totales acumulados, listas o top-N, segundo mayor, stddev/percentil/correlacion, graficos o ediciones, joins entre hojas y columnas inexistentes.
- Generacion de texto conversacional heredada del modelo base; no se documenta soporte de tool calling, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de formulas para usuarios de hojas de calculo: el modelo recibe la pregunta en ingles y una vista de la tabla, y devuelve una formula candidata que el sistema valida contra LibreOffice Calc antes de mostrarla, evitando que el usuario reciba una formula silenciosamente incorrecta.
- Automatizacion de informes recurrentes sobre pedidos, partes de horas o prestamos: los dominios de entrenamiento (`orders`, `timesheet`, `loans`) cubren filtros de fecha, agregados condicionales y recuentos, de modo que las consultas tipicas se resuelven con una sola formula compilable.
- Generacion de formulas de fechas y vencimientos: con filtros de calendario y diferencia de dias entre fechas localizadas por lookup, sirve para calcular plazos, retrasos o antiguedad sobre una tabla de registros.
- Desambiguacion interactiva en herramientas locales: al detectar ambiguedad, el modelo puede abstenerse y devolver lista vacia, lo que permite a la interfaz solicitar aclaracion en lugar de inventar un criterio de filtrado.
- Extraccion de valores de fila vecina: util en tareas como "obtener el precio de la fila inmediatamente anterior al primer pedido cancelado", donde el lookup `prev`/`next` evita escribir formulas anidadas complejas.
- Filtrado de conjuntos de valores: las consultas "que entrada de A o B tuvo X mas alto" se resuelven con el comparador `in`, practico en catalogos con categorias enumeradas.
- Evaluacion de calidad en pipelines de datos: como el modelo acompana cada formula de un programa DSL validado y evaluado, se puede integrar en un paso de CI que rechace formulas que no compilan o que no devuelven el tipo esperado.

## Benchmarks y rendimiento

La model card indica que la evaluacion retenida de v0.3 (suite Growth de transferencia natural y regresion WTQ) esta pendiente. Los datos disponibles son diagnosticos de desarrollo, no comparativas de benchmarks estandar:

| Modelo (v0.3, 8 muestras, seed 0) | Numerico A+B (/600) | Numerico abstenido / 1a erronea | Texto T (/300) | Texto abstenido / 1a erronea |
|---|---|---|---|---|
| ShowMe-1.5B-v4 (`step_0374`, job_128) | 236 / 301 / 325 | 84 / 280 | 113 / 141 / 148 | 69 / 118 |
| ShowMe-1.5B-v5 (`step_0400`, job_121/128) | 234 / 295 / 334 | 44 / 322 | 115 / 175 / 181 | 22 / 163 |

Advertencia de la propia ficha: es una medida laxa (respuesta publicada entre los candidatos) sobre el split de entrenamiento de WikiTableQuestions, tabla de diagnosticos de desarrollo y no una reclamacion de resultado retenido. En el diagnostico de abstencion fuera de alcance (`data/scope_blind_v02.json`, job_129) se evaluaron 31 elementos en alcance, 28 fuera de alcance inequivocos y 1 borderline, con formulaciones escritas por un ayudante y dominios sinteticos solapados. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: alrededor de 3,1 GB para los pesos, mas memoria de KV cache y activaciones; el repositorio ocupa 3,1 GB.
- GPU de consumo: cabe en tarjetas con 8 GB o mas de VRAM; el propio autor entrenó en una RTX 4070 Ti.
- GPU de datacenter: compatible con A100, H100 o L40S, sobrada capacidad frente a 1,5 mil millones de parametros.
- Despliegue: compatible con TGI (`text-generation-inference`) y `endpoints_compatible`, ademas de `transformers` nativo; no se documenta soporte de GGUF, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v5 | 1.543.714.304 | no disponible | diagnosticos de desarrollo WTQ-train (ver tabla) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,5 B | no disponible | no disponible | Apache-2.0 | modelo base en Hugging Face |
| ShowMe-1.5B-v4 | 1,5 B | no disponible | numeric A+B 236/301/325; text 113/141/148 | Apache-2.0 | predecesor del modelo |

## Limitaciones y advertencias

- Entrenado solo en ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Evaluacion retenida de v0.3 pendiente; todas las cifras publicadas son diagnosticos de desarrollo y la medida WTQ-train es laxa y sobre split de entrenamiento.
- En el diagnostico WTQ-train, v5 se abstiene menos que v4 y la mayoria de las antiguas abstenciones se convirtieron en primeras formulas erroneas (322 frente a 280).
- La abstencion fuera de alcance solo se midio sobre categorias vistas con formulaciones escritas por un ayudante y dominios sinteticos solapados; no es una medida de deteccion arbitraria de peticiones fuera de alcance.
- Los datos de entrenamiento son sinteticos y procedurales; el comportamiento sobre tablas reales del mundo depende tambien de los datos de preentrenamiento del modelo base, fuera del control del autor.
- No se documenta cuantizacion, longitud de contexto ni soporte de tool calling, lo que limita la integracion en pipelines que exijan esas funciones.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la cadena de dependencias (modelo base y scripts del proyecto) antes de desplegar en produccion.
- Riesgo de alucinacion de columnas o formulaciones no presentes en la tabla; el flujo de ShowMe mitiga esto mediante la compilacion verificada con LibreOffice Calc 25.8.7.3, que es responsabilidad del integrador.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Paper, blog, repositorio y demos: no disponible en la informacion proporcionada.
