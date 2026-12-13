# aaru1011/lfm2.5-1.2b-wikisql-lora

## Resumen

El modelo `aaru1011/lfm2.5-1.2b-wikisql-lora` es un conjunto de adaptadores LoRA (PEFT) que especializan el modelo base `unsloth/LFM2.5-1.2B-Instruct` de Liquid AI en la tarea de text-to-SQL sobre el conjunto de datos WikiSQL. Lo desarrolla Aarush Garg como parte de un proyecto final de la asignatura CS4120 (NLP) de la Northeastern University, en equipo con Mokkh Mitsuntisuk, Katrina Qiu y Alexander Schinkmann-Bonias. El problema que resuelve es concreto: dada una pregunta en lenguaje natural y el esquema de una tabla (columnas y tipos), generar una unica consulta SQLite que la responda.

El modelo base LFM2.5-1.2B-Instruct es un transformer de 1.200 millones de parametros de Liquid AI, y los adaptadores anaden 9.142.272 parametros entrenables sobre las proyecciones de atencion y las capas MLP. No se trata de un modelo generalista nuevo, sino de un ajuste fino ligero (unos 37 MB por adaptador) que mejora drasticamente el rendimiento del base en esta tarea: pasa de un 47-50 % de exactitud de ejecucion con prompting few-shot a un 91,5 % en test.

La relevancia actual es doble. Por un lado, demuestra que un modelo pequeno (1,2B) con un LoRA bien disenado puede igualar o superar a enfoques clasicos de seq2seq en text-to-SQL restringido. Por otro, es un ejemplo reproducible y didactico de metodologia experimental: curvas de aprendizaje con subconjuntos anidados, ablacion de capas convolucionales, evaluacion con el evaluador oficial de WikiSQL y una regla de decodificacion (beam search con validacion de ejecucion) que mejora el greedy decoding. El repositorio incluye todos los artefactos y el codigo para replicar los numeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LFM2.5-1.2B-Instruct) con adaptadores LoRA sobre atencion y MLP |
| Parametros totales | 1.200 millones (modelo base) + 9.142.272 parametros entrenables del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; el base admite las cuantizaciones habituales de su ecosistema) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como `other` con `license_name: lfm1.0`) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA del transformer decoder-only LFM2.5-1.2B-Instruct. Los adaptadores tienen rango 16, alpha 16 y sin dropout, aplicados sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `out_proj`) y las capas MLP (`w1`, `w2`, `w3`). Existe una variante adicional que tambien adapta las capas convolucionales (`in_proj` y `out_proj` de los bloques conv, 11.108.352 parametros entrenables), pero la ablacion mostro que no mejora en dev, por lo que no se usa en el modelo final. El entrenamiento se hizo con Unsloth, una epoca, batch 8, learning rate 2e-4 con schedule lineal y 3 % de warmup, AdamW de 8 bits y calculo de la perdida solo sobre la respuesta.

Los datos son el split de entrenamiento de WikiSQL (Zhong et al., 2017), con 56.355 preguntas. El prompt incluye unicamente los nombres de columna y sus tipos, sin filas de la tabla, porque en WikiSQL todos los valores de las clausulas WHERE aparecen en la pregunta. Se entrenaron subconjuntos anidados (1k, 5k, 20k y el total) con semilla 0 para trazar una curva de aprendizaje. La innovacion metodologica destacable no esta en la arquitectura sino en la decodificacion: el setup final genera 5 respuestas por pregunta con beam search, ejecuta cada una sobre la tabla, y conserva la mejor rankeada que parsea, no falla y no devuelve resultado vacio cuando todas sus condiciones son `=`. Las respuestas vacias a condiciones `>` o `<` se mantienen porque en WikiSQL suelen ser correctas. Esta regla arregla 549 preguntas y rompe 50 respecto a greedy decoding en test.

## Capacidades

- Generacion de consultas SQL (SQLite) a partir de una pregunta en lenguaje natural y un esquema de tabla con nombres y tipos de columna.
- Restriccion al subconjunto de SQL de WikiSQL: `SELECT` de una sola columna o agregacion (`MAX`, `MIN`, `COUNT`, `SUM`, `AVG`), `FROM table`, y `WHERE` con condiciones unidas por `AND` y operadores `=`, `>`, `<`. No admite `OR`, `LIKE`, `ORDER BY`, `GROUP BY` ni `LIMIT`.
- Funciona exclusivamente con el prompt de sistema especifico con el que fue entrenado; no es robusto a variaciones del formato.
- Capacidades multilingues: solo ingles (el dataset y el prompt estan en ingles).
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes; es un modelo de tarea unica.
- No dispone de modo thinking, vision ni audio.
- El modelo base LFM2.5-1.2B-Instruct conserva sus capacidades generales de generacion de texto, pero los adaptadores estan disenados para la tarea text-to-SQL y no se han evaluado en otras.

## Casos de uso

- Consultas sobre bases de datos tabulares en ingles: un usuario formula una pregunta en lenguaje natural y el modelo genera la consulta SQLite correspondiente, que se ejecuta contra la tabla para devolver el resultado. Adecuado por su 91,5 % de exactitud de ejecucion en test sobre tablas no vistas.
- Generacion de SQL en pipelines de analitica interna: para tablas con esquemas simples y consultas de filtrado/agregacion, el modelo puede producir la consulta automaticamente y reducir la necesidad de escribir SQL a mano.
- Prototipado de asistentes de datos (data assistants): integrado en un chatbot que recibe el esquema de la tabla y la pregunta, devuelve la consulta y la ejecuta, mostrando el resultado al usuario.
- Generacion de plantillas SQL para revision humana: en entornos donde la consulta final se valida antes de ejecutarse, el modelo sirve como primer borrador con alta tasa de acierto en el subconjunto de WikiSQL.
- Educacion y ensenanza de SQL: dado un esquema y una pregunta, el modelo muestra la consulta equivalente, util para material didactico o para comparar con la solucion del estudiante.
- Investigacion en text-to-SQL: como baseline reproducible y ligero (1,2B + LoRA de 37 MB) para comparar metodos de ajuste fino, decodificacion y evaluacion sobre WikiSQL, con codigo y predicciones publicadas.
- Despliegue en hardware modesto: al ser un modelo de 1,2B con adaptadores pequenos, puede ejecutarse en GPU de consumo para tareas de generacion de SQL en lote o en local.

## Benchmarks y rendimiento

Resultados con el evaluador oficial de WikiSQL. Execution accuracy: la consulta devuelve la respuesta gold. Exact match: la consulta coincide con la gold. Dev tiene 8.421 preguntas y test 15.878, sobre tablas no vistas en entrenamiento.

| Configuracion | Dev ejecucion / exact | Test ejecucion / exact |
|---|---|---|
| full + beam search + regla `skip_empty_equals` (setup final) | 91,8 / 86,4 | 91,5 / 86,2 |
| full, greedy | 88,5 / 83,3 | 88,3 / 83,2 |
| 20k, greedy | 86,7 / 81,4 | 86,2 / 81,2 |
| 5k, greedy | 83,2 / 78,2 | 82,8 / 77,8 |
| 1k, greedy | 77,5 / 71,6 | 77,0 / 71,4 |
| modelo base, 3-shot prompting (sin adaptador) | 50,8 / 43,5 | 49,6 / 42,4 |
| modelo base, 0-shot prompting (sin adaptador) | 47,0 / 40,5 | 45,8 / 39,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1,2B parametros. En bfloat16 requiere aproximadamente 2,4 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits baja a unos 1,2-1,5 GB, y en 4 bits a menos de 1 GB. Los adaptadores anaden unos 37 MB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bfloat16; una RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. Para lotes grandes o mayor throughput, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas de VRAM, e incluso en CPU con llama.cpp/Ollama para uso no interactivo.
- Opciones de despliegue: transformers + PEFT (como en el ejemplo de la model card), vLLM, TGI, llama.cpp u Ollama tras fusionar los adaptadores con `merge_and_unload()`. El flujo de la model card usa `PeftModel.from_pretrained(...).merge_and_unload()`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El setup final usa beam search con 5 respuestas por pregunta y validacion por ejecucion, lo que multiplica el coste respecto a greedy decoding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en WikiSQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm2.5-1.2b-wikisql-lora (este) | 1,2B + 9,1M LoRA | no disponible | 91,5 % ejecucion en test | lfm1.0 | Hugging Face |
| LFM2.5-1.2B-Instruct (base, sin adaptador) | 1,2B | no disponible | 45,8-49,6 % ejecucion en test (0/3-shot) | lfm1.0 | Hugging Face |
| Seq2seq desde cero (LSTM/Transformer, mismo proyecto) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | GitHub del proyecto |
| KNN template retrieval (mismo proyecto) | no aplica | no aplica | no disponible en la informacion proporcionada | no disponible | GitHub del proyecto |

## Limitaciones y advertencias

- El modelo solo funciona con el prompt de sistema exacto con el que fue entrenado; cualquier variacion del formato puede degradar el rendimiento de forma significativa.
- Esta restringido al subconjunto de SQL de WikiSQL: una sola columna, sin `OR`, `LIKE`, `ORDER BY`, `GROUP BY` ni `LIMIT`, y solo operadores `=`, `>`, `<`. No sirve para SQL general ni para esquemas complejos con joins.
- Solo soporta ingles; el dataset y el prompt estan en ese idioma.
- Riesgo de alucinacion: puede generar nombres de columna inexistentes o valores que no aparecen en la pregunta; el setup final mitiga parte de esto validando la ejecucion de la consulta.
- La licencia es `lfm1.0` (etiquetada como `other`), heredada del modelo base de Liquid AI; es necesario revisar sus terminos antes de un uso comercial. Los adaptadores en si no tienen una licencia independiente declarada.
- El modelo se entreno sobre el split de entrenamiento de WikiSQL; aunque la evaluacion en test es sobre tablas no vistas, el dominio sigue siendo el de WikiSQL y la generalizacion a otros dominios no esta demostrada.
- Es un proyecto academico (CS4120) sin mantenimiento ni soporte declarado; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- La validacion por ejecucion del setup final requiere acceso a la tabla y un motor SQLite, lo que anade complejidad al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/aaru1011/lfm2.5-1.2b-wikisql-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Modelo base (variante Unsloth): https://huggingface.co/unsloth/LFM2.5-1.2B-Instruct
- Repositorio del proyecto: https://github.com/aarushgarg1110/cs4120-text2sql
- Dataset WikiSQL (Salesforce): https://github.com/salesforce/WikiSQL
- Paper WikiSQL (Zhong et al., 2017): https://arxiv.org/abs/1709.00103
