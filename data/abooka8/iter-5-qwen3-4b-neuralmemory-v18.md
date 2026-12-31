# abooka8/ITER-5-Qwen3-4B-NeuralMemory-v18

## Resumen

ITER-5-Qwen3-4B-NeuralMemory-v18 (NM18) es un modelo de investigacion publicado por el usuario abooka8 sobre la base de Qwen/Qwen3-4B, orientado a memoria de trabajo exacta y razonamiento neuro-simbolico. No es un modelo afinado de proposito general: el autor mantiene congelados los pesos del base (4.022.468.096 parametros) y anyade cabezales y motores de inferencia propios que suman 4.028.132.193 parametros totales.

El modelo resuelve un problema concreto: la aritmetica exacta y el seguimiento de estado en conversaciones o prompts estructurados, donde un LLM convencional pierde precision o alucina. Concretamente, incorpora aritmetica racional exacta con hasta 64 digitos en numerador y denominador, un cabezal semantico bilingue de 8 clases para consultas relativas (media, ratio, porcentaje, crecimiento, mitad, tercio, parte), inferencia de reglas multi-paso con respuestas de cuatro valores y trazas de prueba, y direccionamiento explicito de cadenas clave/nodo.

Es relevante ahora como pieza de investigacion sobre memoria de trabajo neuro-simbolica con evaluaciones reproducibles y auditadas, no como alternativa generalista a modelos de mayor escala. La licencia es Apache 2.0 y el repositorio no contiene los pesos del base, que deben descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B congelado) mas cabezales y motores simbolicos propios |
| Parametros totales | 4.028.132.193 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria custom; el repo pesa 0.0 GB y el base se descarga aparte) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, cuyos 4.022.468.096 parametros permanecen congelados. Sobre esas representaciones se anaden componentes externos que no modifican el base: un cabezal lineal de 8 clases ("relative18") de 40.968 parametros entrenado por regresion ridge sobre 134 plantillas bilingues con variantes de mayusculas (265 entradas totales); un motor de racionales exactos ("rational18") que extiende el motor de enteros de NM17 con fracciones reducidas para `+`, `-`, `*`, `/`, `//`, `%`, `min`, `max` y `**` con exponentes enteros de 0 a 63, con limite de 64 digitos; y un motor de encadenamiento hacia delante ("reason18") acotado a 65 pasos, 512 literales derivados y 100.000 pasos de emparejamiento, con terminacion limpia en ciclos.

La inferencia se realiza con codigo Python incluido en el repo (`memory8`, `meaning18`, `rational18`, `reason18`, `kv8`, `interpret17`), no mediante la API estandar de Transformers. El loader verifica hashes de memoria y compatibilidad del tokenizador. El forward pass del modelo base solo afecta al primer token; en caso de abstenerse, `generate_text` recurre a la generacion ordinaria de Qwen. Se probo con Linux, Python 3.12, PyTorch 2.14.1, Transformers 5.27.1 y una Tesla V100 de 32 GB. Todos los pesos de NM17 se reutilizan sin cambios.

## Capacidades

- Aritmetica racional exacta con renderizado de decimales terminantes hasta 64 digitos fraccionarios; se abstiene ante decimales periodicos.
- Consultas relativas bilingues (EN/RU) clasificadas en 8 categorias: reject, mean, ratio, percent_of, growth, half, third y share.
- Inferencia de reglas multi-paso con encadenamiento hacia delante y respuestas de cuatro valores (yes/no/unknown/both, o sus equivalentes en ruso) acompanadas de indices de hechos y reglas como traza de prueba.
- Direccionamiento explicito de cadenas clave/nodo mediante cabeceras en el prompt (`Key path:`, `Node path:` y variantes en ruso), con deteccion de ambiguedad y devolucion de alternativas.
- Control de rechazo uniforme ante consultas fuera de dominio (filtro de interpretacion ampliado con `зачем`).
- Capacidades heredadas de Qwen3-4B para generacion de texto libre como ruta de respaldo.
- Soporte de tool calling, agentes y vision: no disponible.

## Casos de uso

- Calculo financiero exacto en tareas contables: el motor de racionales evita errores de redondeo en operaciones de tipo interes, prorrateos o repartos, con abstención explicita ante resultados no representables en decimal terminante.
- Procesamiento de prompts estructurados de memoria de trabajo: prompts en formato registro (`mint = 125; mint = mint / 4 + 3/4; print(mint)`) permiten seguir el estado de variables a lo largo de una sesion y responder preguntas sobre el valor final.
- Motores de reglas de negocio ligeros: los bloques `Facts:`/`Rules:`/`Query:` con atomos de predicado o proposiciones en lenguaje natural controlado permiten derivar conclusiones auditables con traza de prueba, util en validacion de politicas.
- Deteccion de contradicciones documentales: la respuesta de cuatro valores (`both`, `противоречие`) identifica bases de hechos inconsistentes, util en revision de especificaciones o expedientes.
- Sistemas bilingues EN/RU de extraccion de relaciones cuantitativas: el cabezal semantico clasifica consultas del tipo "que porcentaje de A es B" con inversion correcta de numerador y denominador.
- Investigacion reproducible en memoria de trabajo neuro-simbolica: el `evaluation.json` con hashes de entrada, auditorias oracle y comprobaciones de solidez de pruebas permite replicar resultados y comparar variantes.
- Validacion de pipelines de agentes: el direccionamiento explicito de cadenas y la devolucion de alternativas ante ambiguedad sirven para auditar como se resuelven referencias en prompts largos.

## Benchmarks y rendimiento

Evaluacion emparejada publicada por el autor (ambos modelos vieron los mismos prompts, los fallos de memoria cuentan como fallos y se excluyo la generacion de respaldo):

| Prueba emparejada NM18 | NM17 | NM18 primera pasada | NM18 final |
|---|---:|---:|---:|
| Fracciones exactas (`fraction`) | 28/2.400 | 2.400/2.400 | 2.400/2.400 |
| Historial de registro fraccionario (`history`) | 0/400 | 400/400 | 400/400 |
| Controles de fracciones (abstener) | 1.600/1.600 | 1.600/1.600 | 1.600/1.600 |
| Reglas de grafo (`relations`, 4 valores) | 0/400 | 400/400 | 400/400 |
| Cadenas de proposiciones (`implications`) | 0/400 | 400/400 | 400/400 |
| Controles de logica (abstener) | 400/400 | 400/400 | 400/400 |
| Semantica EN (`en`) | 0/175 | 150/175 | 175/175 |
| Semantica RU (`ru`) | 0/175 | 150/175 | 175/175 |
| Controles semanticos (abstener) | 225/250 | 250/250 | 250/250 |

Los 50 fallos de la primera pasada (25 EN, 25 RU) se debieron al filtro heredado que bloqueaba "Take a third" y "Назови треть"; se corrigio `meaning18.guard` sin reentrenar `relative18`. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks generales; el propio autor advierte que estas pruebas miden memoria de trabajo sintetica y no demuestran mejoras en benchmarks generales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo completo tiene 4.028.132.193 parametros; en precision de 32 bits rondaria los 16 GB solo de pesos, y en 16 bits unos 8 GB, sin contar activaciones ni cache.
- Hardware probado: Tesla V100 de 32 GB, Linux, Python 3.12, PyTorch 2.14.1, Transformers 5.27.1.
- GPU recomendadas: no disponible; por tamano, la V100 32 GB es el entorno de referencia, y una A100 u H100 queda holgada.
- Cabida en GPU de consumo: no confirmada por el autor; en teoria una GPU de 16 GB o mas podria alojar los pesos a 16 bits, pero no hay dato verificado.
- Opciones de despliegue: codigo Python propio (`demo.py`, modulo `memory8`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de demo usa `max_new_tokens=136` por defecto para acomodar fracciones reducidas, y el forward pass solo afecta al primer token.
- Nota operativa: el base se descarga aparte; para uso offline hay que fijar `NM14_BASE_DIR` a la instantanea de Qwen3-4B indicada en `config_manifest.json`. Se recomienda una cache distinta por version del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NM18 (este) | 4.028.132.193 | no disponible | Base Qwen3-4B congelada mas motores simbolicos | apache-2.0 | Hugging Face, 0 descargas |
| NM17 | no disponible | no disponible | Misma base, aritmetica entera, sin racionales ni cabezal relativo | apache-2.0 (segun enlace) | Hugging Face |
| Qwen/Qwen3-4B | 4B (aprox.) | no disponible | LLM denso generalista | no disponible | Hugging Face |

NM18 frente a NM17 mejora de 28/2.400 a 2.400/2.400 en fracciones, de 0/400 a 400/400 en reglas de grafo y de 0/175 a 175/175 en semantica bilingue. Frente a Qwen3-4B puro, NM18 anyade calculo exacto y pruebas logicas, pero las pruebas son sinteticas. No hay modelos comparables adicionales documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Las pruebas miden memoria de trabajo sintetica; no existe evidencia de mejoras en benchmarks generales.
- El soporte linguistico es solo en y ru; no hay evaluacion para castellano.
- El repo pesa 0.0 GB: los pesos del base no estan incluidos y deben descargarse aparte con la instantanea fijada.
- Requiere ejecutar codigo Python propio; la libreria es `custom`, no compatible directamente con el flujo estandar de Transformers.
- En caso de abstención cae al Qwen3-4B de base, por lo que en produccion deben monitorizarse las rutas de respaldo.
- Los decimales periodicos se rechazan explicitamente en lugar de redondearse; puede sorprender en calculos esperados en formato decimal.
- Existen restricciones de recursos: encadenamiento limitado a 65 pasos, 512 literales y 100.000 pasos de emparejamiento; exponentes enteros solo de 0 a 63; numerador y denominador limitados a 64 digitos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la aplicabilidad sobre los componentes derivados y la propia base Qwen3-4B.
- 0 descargas y 0 likes en el momento de la consulta: no hay comunidad ni validacion externa.
- La afirmacion del autor de que el motor "analiza el texto sin ejecutarlo" es una propiedad de su diseno, pero el codigo de inferencia corre en el entorno del usuario y debe auditarse antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v18
- Version anterior NM17: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v17
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
