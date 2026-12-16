# morganlinton/metric-twins-sql-glimmer-30b

## Resumen

`metric-twins-sql-glimmer-30b` es un adaptador LoRA de rango 64 entrenado sobre el modelo base `meta-models/Muse-Glimmer-30B` (30.000 millones de parametros) para generar consultas SQL a partir de un esquema SQLite y una pregunta en lenguaje natural. Lo desarrolla el usuario de Hugging Face `morganlinton` (con entrenamiento atribuido a Halo) como participacion en la competicion White Circle Halo, en la pista de post-entrenamiento de Meta.

El adaptador resuelve un problema acotado: traducir preguntas ambiguas sobre analitica de agentes de programacion (por ejemplo, contar issues que pasaron al primer intento frente a contar issues que acabaron pasando) en consultas SQL correctas sobre un esquema dado. El llamante proporciona el esquema y ejecuta la consulta por separado; el adaptador solo escribe SQL.

Es relevante como ejemplo de post-entrenamiento ligero con PEFT: con un unico epoch sobre 192 conversaciones de una pregunta y semilla 41, el adaptador eleva el acierto en pares de desarrollo de 4/16 (base) a 14/16, y en 24 pares retenidos de 4/24 a 14/24. El repositorio ocupa 0,8 GB, coherente con un adaptador LoRA sobre safetensors y no con los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 64 sobre transformer `meta-models/Muse-Glimmer-30B` |
| Parametros totales | No disponible (adaptador de 0,8 GB; el modelo base tiene 30.000 millones) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible para el adaptador; se evaluo con peticiones de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); requiere los pesos base |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre el modelo base `meta-models/Muse-Glimmer-30B`, fijado en la revision `1297fd7dfeac4598948a5d15886968435c81c2b7`. La inferencia se realiza con PEFT y la plantilla de chat fijada por el repositorio de la competicion (`competition/metric_twins/muse/predict.py`), con decodificacion greedy.

El entrenamiento consistio en un epoch sobre 192 conversaciones de una sola pregunta, con semilla 41. El autor eligio entrenamiento ordinario (no emparejado) por consistencia entre reformulaciones de desarrollo y uso la primera semilla programada; emparejar preguntas en una misma conversacion dio resultados mixtos segun la semilla. No se mencionan datos de RLHF, DPO ni composicion detallada del dataset; los registros son sinteticos.

## Capacidades

- Generacion de consultas SQL a partir de un esquema SQLite y una pregunta en lenguaje natural.
- Distincion entre definiciones de metrica proximas (por ejemplo, exito al primer intento frente a exito eventual), mediante filtros distintos.
- Salida de SQL ejecutable por el llamante; el adaptador no ejecuta consultas.
- Decodificacion greedy determinista: las semillas 41, 42 y 43 produjeron predicciones identicas.
- Capacidad de respuesta libre en canal de razonamiento, evaluada con peticiones de hasta 8.192 tokens.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analitica de agentes de programacion: dado un esquema de base de datos con tablas de issues, intentos y ejecuciones, el adaptador genera la consulta que cuenta issues resueltos al primer intento, filtrando por numero de intentos igual a uno.
- Cuadros de mando de metricas de calidad: el llamante pasa el esquema y la definicion de metrica, y el adaptador produce el SQL que alimenta un panel de seguimiento de tasa de exito.
- Generacion de SQL en pipelines de evaluacion: integrado en un script que aplica la plantilla de chat fijada y decodificacion greedy, permite obtener consultas reproducibles para comparar variantes de definicion de metrica.
- Prototipado de consultas sobre datos sinteticos: util para validar definiciones de metrica antes de llevarlas a datos reales, dado que los registros de entrenamiento son sinteticos.
- Asistencia a analistas con esquemas conocidos: el adaptador traduce preguntas en lenguaje natural a SQL cuando el esquema se proporciona en el prompt, reduciendo la escritura manual de filtros.
- Verificacion de definiciones ambiguas: en preguntas donde dos metricas parecen equivalentes, el adaptador ayuda a explicitar el filtro correcto (por ejemplo, omitir intentos fallidos frente a contarlos).
- Entrenamiento y experimentacion con PEFT: sirve como referencia de un LoRA de rango 64 entrenado con 192 conversaciones y semilla fija, reproducible con el repositorio de la competicion.

## Benchmarks y rendimiento

| Evaluacion | Base Glimmer 30B | Adaptador | Notas |
|---|---|---|---|
| Pares de desarrollo originales (16) | 4/16 | 14/16 | Ambas respuestas deben coincidir en los cuatro registros |
| Pares retenidos (24) | 4/24 | 14/24 | Comparacion directa de SQL congelada |
| Respuestas ejecutables incorrectas (48) | 24/48 | 12/48 | Reduccion de errores ejecutables |
| Reentrenamiento con la misma semilla | No disponible | 11/16 pares de desarrollo | Reproducibilidad parcial |
| Preguntas de enrutamiento con ejemplos (10 pares) | 9/10 | 5/10 | El adaptador empeora |
| Peticiones modificadas hasta 8.192 tokens (32) | 29/32 | 13/32 | El adaptador empeora |
| ARC-Easy (32 preguntas) | 32/32 | 32/32 | No establece paridad de razonamiento general |

El autor advierte que estas son mediciones repetidas sobre un unico cuestionario y que la comprobacion con ARC-Easy es demasiado pequena para concluir paridad de razonamiento general. En tres semillas de entrenamiento emparejadas, el entrenamiento emparejado gano dos veces y empató una.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. El adaptador ocupa 0,8 GB, pero requiere cargar el modelo base de 30.000 millones de parametros; en precision completa (bf16) son unos 60 GB de pesos, y en cuantizacion de 4 bits alrededor de 15-18 GB, cifras estimadas y no confirmadas en la informacion.
- GPU recomendadas: no disponible. Para el modelo base de 30B en bf16 se necesitarian GPU de clase A100 80 GB, H100 o varias GPU; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB, estimacion no verificada.
- Opciones de despliegue: PEFT con la plantilla de chat fijada y decodificacion greedy, segun el repositorio de la competicion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para generacion de SQL sobre modelos de 30B).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `morganlinton/metric-twins-sql-glimmer-30b` | Adaptador LoRA rango 64 sobre base de 30B | No disponible (evaluado hasta 8.192 tokens) | 14/24 pares retenidos | Apache 2.0 | Hugging Face, 37 descargas |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los registros de entrenamiento y evaluacion son sinteticos; el ejercicio no puede clasificar herramientas de programacion reales.
- Una consulta valida puede contar silenciosamente el identificador equivocado u omitir intentos fallidos.
- El adaptador empeora respecto al base en tareas fuera de su dominio: 5/10 frente a 9/10 en preguntas de enrutamiento con ejemplos, y 13/32 frente a 29/32 en peticiones modificadas de hasta 8.192 tokens.
- Las mediciones provienen de un unico cuestionario y de un conjunto pequeno de pares; no establecen paridad de razonamiento general.
- El adaptador solo funciona en ingles y requiere los pesos base en una revision concreta.
- Riesgo de alucinacion en SQL: el llamante debe inspeccionar la definicion de la metrica y ejecutar el SQL generado solo en un entorno aislado de solo lectura con limites de recursos.
- Licencia Apache 2.0 para el adaptador; las condiciones del modelo base deben verificarse por separado.
- No se han documentado sesgos especificos ni restricciones adicionales de uso comercial en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/morganlinton/metric-twins-sql-glimmer-30b
- Modelo base: `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`)
- Repositorio de la competicion (referenciado en la model card): `competition/metric_twins/muse/predict.py`
