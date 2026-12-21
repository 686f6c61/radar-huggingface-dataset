# Nathan226/Boussole-SQL-1.5B-GGUF

## Resumen

Boussole-SQL-1.5B-GGUF es la version cuantizada en formato GGUF de Boussole SQL, un modelo especializado en text-to-SQL derivado de Qwen/Qwen2.5-1.5B-Instruct mediante ajuste supervisado (SFT). Lo publica Nathan226 (Kabore Wendenda Nathanael) bajo licencia Apache-2.0 y esta pensado para convertir preguntas en lenguaje natural en consultas SQL validas, en el contexto de un asistente de ventas del proyecto boussole-assistant-ventes.

El modelo parte del checkpoint de Qwen2.5-1.5B-Instruct (1.543.714.304 parametros) y se distribuye en cuatro cuantizaciones: F16, Q8_0, Q5_K_M y Q4_K_M, con un repositorio de 6.9 GB. Su relevancia radica en que ofrece una alternativa ligera (1.5B) y desplegable en local via Ollama para tareas de generacion de SQL, con una tasa de validez de formato del 100% en las tres cuantizaciones evaluadas.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni la composicion del dataset de entrenamiento mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; detalles de capas no disponibles) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste SFT del checkpoint Qwen/Qwen2.5-1.5B-Instruct (commit 989aa7980e4cf806f80c7fef2b1adb7bc71aa306), por lo que hereda la arquitectura transformer decoder-only de Qwen2.5. Sobre esa base se han entrenado adaptadores especificos para text-to-SQL, que posteriormente se han fusionado con el checkpoint base y exportado a GGUF en cuatro precisiones.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los adaptadores requieren el checkpoint base fijado y el formato de prompt original, y que los pesos fusionados se exportaron a F16, Q8_0, Q5_K_M y Q4_K_M. Se menciona ademas una evaluacion separada en NF4 sobre un conjunto reservado (held-out), aunque sin resultados comparables reportados para F16.

## Capacidades

- Generacion de consultas SQL a partir de preguntas en lenguaje natural (text-to-SQL).
- Conversacion multi-turno (etiqueta `conversational` en el Hub).
- Formato de salida valido en el 100% de los casos evaluados en las cuantizaciones Q8_0, Q5_K_M y Q4_K_M.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Despliegue local mediante Ollama con Modelfile incluido.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de ventas interno: el modelo se integra en el proyecto boussole-assistant-ventes para traducir preguntas de negocio ("que productos se vendieron mas en marzo") a SQL ejecutable sobre la base de datos de ventas, aprovechando su ajuste especifico en text-to-SQL.
- Generacion de SQL en local con Ollama: al distribuirse como GGUF con Modelfile, permite crear el modelo con `ollama create boussole-sql -f Modelfile.q4_k_m` y ejecutar consultas sin salida a la nube, util en entornos con requisitos de privacidad.
- Prototipado de interfaces de consulta en lenguaje natural: para demos o herramientas internas donde el usuario final no conoce SQL y necesita obtener resultados sobre tablas relacionales.
- Automatizacion de informes: generar consultas SQL a partir de plantillas de preguntas recurrentes para alimentar dashboards o procesos batch.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cuatro precisiones (F16, Q8_0, Q5_K_M, Q4_K_M) que permiten medir el compromiso entre tamano y precision SQL en el propio entorno.
- Educacion y formacion: como ejemplo practico de ajuste SFT de un modelo pequeno (1.5B) para una tarea vertical concreta, con evidencia de entrenamiento y despliegue publicada en el portfolio del autor.

## Benchmarks y rendimiento

Resultados de validacion (122 items) a traves de Ollama, segun la model card:

| Cuantizacion | Precision SQL | Validez de formato |
|---|---|---|
| Q8_0 | 69,67% | 100% |
| Q5_K_M | 63,11% | 100% |
| Q4_K_M | 73,77% | 100% |
| F16 | no disponible | no disponible |

Nota del autor: son cifras de validacion, no de un test independiente, y no prueban superioridad significativa. Existe una evaluacion separada en NF4 sobre un conjunto reservado, pero no se reportan resultados comparables para F16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M, 1,2 GB para Q5_K_M, 1,8 GB para Q8_0 y 3,2 GB para F16 (estimacion a partir de los 1.543.714.304 parametros; no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para las cuantizaciones Q4_K_M, Q5_K_M y Q8_0; F16 requiere alrededor de 4 GB. No se requieren A100/H100.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: Ollama (soportado explicitamente con Modelfile), llama.cpp y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boussole-SQL-1.5B-GGUF | 1,54B | no disponible | Text-to-SQL (SFT sobre Qwen2.5-1.5B) | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible en esta ficha | Instrucciones generales | Apache-2.0 | Hugging Face |
| Modelos text-to-SQL de mayor tamano | no disponible | no disponible | Text-to-SQL | variable | no disponible |

La comparativa se limita al modelo base, ya que en la informacion disponible no se identifican alternativas text-to-SQL directamente comparables en tamano y licencia.

## Limitaciones y advertencias

- Las cifras de precision SQL (63-74%) provienen de una particion de validacion de 122 items, no de un test independiente; el propio autor advierte que no demuestran superioridad significativa.
- El rendimiento no es monotono con la cuantizacion: Q4_K_M (73,77%) supera a Q8_0 (69,67%) en la validacion, lo que sugiere alta varianza por el tamano reducido del conjunto.
- No hay resultados publicados para F16, por lo que no se puede comparar la perdida por cuantizacion frente al modelo sin cuantizar.
- Los adaptadores requieren el checkpoint base fijado y el formato de prompt original; usar otro prompt puede degradar la calidad.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico; al ser un modelo de 1.5B, cabe esperar errores en esquemas complejos y consultas con muchas tablas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del proyecto original y del checkpoint base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Nathan226/Boussole-SQL-1.5B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Proyecto original: https://github.com/kabNath/boussole-assistant-ventes
- Evidencia de entrenamiento y despliegue (portfolio): https://github.com/kabNath/boussole-assistant-ventes/tree/master/results/portfolio
