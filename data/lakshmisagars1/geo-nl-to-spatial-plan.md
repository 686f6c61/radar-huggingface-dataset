# LakshmiSagarS1/geo-nl-to-spatial-plan

## Resumen

geo-nl-to-spatial-plan es un adaptador LoRA experimental publicado por LakshmiSagarS1 que convierte una tarjeta de esquema y una pregunta geoespacial en lenguaje natural en un plan de consulta estructurado (DSL). El adaptador no genera SQL directamente: un programa separado valida y compila ese plan a SQL. Se apoya en el modelo base Qwen/Qwen2.5-1.5B-Instruct, de 1.500 millones de parámetros, y se distribuye mediante PEFT con pesos safetensors (73.911.112 bytes en el fichero del adaptador).

El interes immediato es su enfoque de evaluacion: en el benchmark v3, con seis esquemas retenidos fuera del entrenamiento, acerto todas las decisiones de plan requeridas en 356 de 360 preguntas, y 262 de 264 en elementos cuya estructura de plan no aparecia en el entrenamiento. El autor advierte que el base model sin ajustar obtuvo 0 de 360 por fallos de validacion de formato, no por falta de capacidad de razonamiento geoespacial.

Es un proyecto de investigacion con un solo mundo sintetico y una sola semilla, sin licencia definida para el adaptador y sin soporte declarado mas alla del ingles. Resulta adecuado para prototipar pipelines de consulta geoespacial con validacion y compilacion posteriores, no como sistema geoespacial de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones en el modelo base; adaptador LoRA de 73.911.112 bytes en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se publica en safetensors y el base en float auto |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible; sin licencia separada para los pesos del adaptador, sujeto a los terminos del modelo base Qwen2.5-1.5B-Instruct |
| Formato de pesos | Safetensors (PEFT LoRA, subcarpeta `adapter/`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct mediante PEFT y LoRA, con ajuste supervisado sobre 5.019 filas sinteticas, 2 epocas y semilla 13. La tarea es especifica: dada una tarjeta de esquema y una pregunta en lenguaje natural, el modelo produce un plan de consulta estructurado que despues se valida y se compila a SQL por un programa externo. No se entrena al adaptador para emitir SQL.

La evaluacion v3 empleo seis esquemas retenidos fuera del entrenamiento y un mundo sintetico con una unica semilla. El harness de validacion uso SQLite con funciones de usuario de Shapely, no una instancia real de PostGIS. El repositorio incluye el codigo de entrenamiento, generacion de planes, evaluacion y comprobacion de contaminacion, ademas de los JSON de entrenamiento (`train_v3_items.json`) y benchmark retenido (`hard_v3_items.json`). No se reportan detalles sobre datos de RLHF o DPO ni sobre innovaciones tecnicas adicionales.

## Capacidades

- Traduccion de lenguaje natural geoespacial a un plan de consulta DSL estructurado, condicionado por una tarjeta de esquema.
- Generacion de texto y structured output en formato de plan, no de SQL.
- Planificacion especifica de esquema: se evaluo la generalizacion a seis esquemas no vistos en entrenamiento.
- Razonamiento experimental sobre formas de plan no presentes en el conjunto de entrenamiento (262 de 264 aciertos en el benchmark v3).
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no disponible: el modelo declara unicamente ingles.

## Casos de uso

- Prototipado de interfaces de consulta geoespacial: el adaptador recibe el esquema de una tabla de geometrias y una pregunta en ingles, devuelve un plan que un compilador convierte en SQL para SQLite con Shapely, util para validar el diseno del DSL antes de invertir en una capa semantica completa.
- Generacion asistida de consultas en herramientas internas de analisis GIS: un desarrollador introduce una tarjeta de esquema y una pregunta, y el plan resultante se revisa y compila, reduciendo la escritura manual de SQL espacial para usuarios no expertos.
- Investigacion en esquemas-aware query planning: el repositorio incluye evaluador y metricas por esquema, por forma de plan y por decision, lo que permite reproducir el benchmark v3 y comparar variantes de adaptadores.
- Filtrado previo de preguntas geoespaciales en un pipeline mayor: validar que una pregunta puede expresarse en el DSL y rechazar las ambiguas antes de invocar un modelo mayor o una base de datos real.
- Evaluacion de contaminacion de datos: el codigo incluye comprobaciones de contaminacion y datos retenidos, aplicable a estudios sobre generalizacion a esquemas nuevos.
- Base para adaptadores especializados por dominio geoespacial: al ser LoRA sobre un modelo de 1.5B, permite reentrenar con nuevos esquemas sinteticos y mantener costes de inferencia en GPU de consumo.

## Benchmarks y rendimiento

Resultados del benchmark v3 reportados por el autor:

| Metrica | Adaptador v3 | Base Qwen2.5-1.5B-Instruct sin ajustar |
|---|---|---|
| Decisiones de plan requeridas (6 esquemas retenidos) | 356 de 360 | 0 de 360 (fallo de validacion de formato) |
| Elementos con estructura de plan no vista en entrenamiento | 262 de 264 | No disponible |

El autor aclara que el 0 del modelo base corresponde a un fallo de formato en el harness, no a una ausencia de capacidad de razonamiento geoespacial. No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al estar sobre un modelo base de 1.5B parametros, la carga en float16 ronda los 3-4 GB y en cuantizacion de 4 bits el entorno de 1-2 GB (estimacion orientativa, no reportada por el autor).
- GPU recomendadas: no disponibles en la informacion; el modelo puede ejecutarse en GPU de consumo con memoria suficiente para el base model y el adaptador.
- Cabida en GPU de consumo: plausible en tarjetas de 8 GB o superiores con cuantizacion, aunque no se publican medidas.
- Opciones de despliegue: carga mediante `transformers` y `peft` (ejemplo en la model card con `PeftModel.from_pretrained`). No se reportan integraciones con vLLM, llama.cpp, Ollama o TGI; el adaptador safetensors requeriria conversion o fusion con el base para motores que no soporten PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geo-nl-to-spatial-plan (LoRA sobre Qwen2.5-1.5B-Instruct) | 1.500 M base + adaptador LoRA | No disponible | NL geoespacial a plan DSL con esquema | No disponible (sujeto al base) | Hugging Face y GitHub del autor |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | No disponible en la informacion | Modelo instructivo generalista | Terminos propios de Qwen | Hugging Face |
| Otros adaptadores NL-to-SQL / NL-to-DSL | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables especificos de planificacion geoespacial en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador experimental, no un sistema geoespacial de produccion; el propio autor lo indica explicitamente.
- Entrenado en un unico mundo sintetico con una sola semilla (13) y 5.019 filas; la generalizacion a datos reales no esta demostrada.
- La evaluacion se hizo con SQLite y funciones de usuario de Shapely, no con una instancia real de PostGIS; el comportamiento en PostGIS puede diferir.
- No genera SQL: requiere un programa externo que valide y compile el plan; los errores de formato del plan no se pueden compensar en el adaptador.
- Solo declara ingles; no hay soporte multilingue verificado.
- Riesgo de alucinacion en planes sobre esquemas fuera de la distribucion de entrenamiento no caracterizado mas alla del benchmark v3.
- Sin licencia asignada a los pesos del adaptador; el uso comercial depende de los terminos del modelo base Qwen2.5-1.5B-Instruct, que deben verificarse.
- Cero descargas y cero likes en el momento de la consulta; sin senales de mantenimiento o comunidad.
- Longitud de contexto no disponible en la informacion.

## Enlaces

- Hugging Face: https://huggingface.co/LakshmiSagarS1/geo-nl-to-spatial-plan
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio GitHub con proyecto y resultados completos: https://github.com/LakshmiSagar570/geo-nl-to-spatial-plan
