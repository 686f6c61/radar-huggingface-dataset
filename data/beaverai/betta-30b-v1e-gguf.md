# BeaverAI/Betta-30B-v1e-GGUF

## Resumen

Betta-30B-v1e-GGUF es la distribucion en formato GGUF del modelo Betta-30B-v1e, publicado por BeaverAI (anteriormente asociado a la cuenta TheDrummer) en Hugging Face. Se trata de un modelo conversacional de aproximadamente 27.850 millones de parametros, orientado a generacion de texto y dialogos multi-turno, distribuido en cuantizaciones GGUF para facilitar su ejecucion local en hardware de consumo y en motores de inferencia compatibles con llama.cpp.

La relevancia de esta publicacion radica en que el autor traslada la distribucion oficial de sus repositorios GGUF a esta cuenta, manteniendo el modelo accesible para despliegues locales sin necesidad de GPU de datacenter. El repositorio ocupa 113,6 GB, lo que refleja un conjunto amplio de ficheros de cuantizacion de distintos niveles de precision.

No obstante, la informacion publica disponible es muy limitada: la model card no detalla arquitectura, datos de entrenamiento, licencia, idiomas ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los datos disponibles. El numero de parametros (27,85 mil millones) es compatible con un transformer denso de la familia de modelos de ~30B, pero no se confirma el tipo de atencion, si emplea atencion lineal, decodificacion especulativa ni ninguna innovacion tecnica concreta.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset), ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o similares. La unica informacion tecnica verificable es que el modelo se distribuye exclusivamente en formato GGUF, lo que implica que los pesos originales han sido convertidos y cuantizados para su uso con llama.cpp y motores derivados.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Ejecucion local en formato GGUF: permite inferencia en CPU y GPU con llama.cpp, Ollama y motores similares.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no disponible en la informacion publicada.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un equipo con GPU de consumo mediante GGUF y gestionar dialogos multi-turno, util para prototipos de chatbot sin depender de APIs externas.
- Privacidad de datos en atencion al cliente: al ejecutarse en local, permite procesar conversaciones con informacion sensible sin enviar datos a terceros, siempre que se valide la licencia (no disponible) antes de uso comercial.
- Generacion de texto en entornos sin conexion: adecuado para estaciones de trabajo aisladas o entornos con requisitos de soberania de datos donde no se permite acceso a la nube.
- Integracion en pipelines de inferencia compatibles con endpoints: el tag `endpoints_compatible` facilita su despliegue detras de una API compatible con el esquema de Hugging Face.
- Evaluacion comparativa de cuantizaciones: el repositorio de 113,6 GB con multiples ficheros GGUF permite medir el equilibrio entre calidad y consumo de memoria en distintos niveles de cuantizacion.
- Base para fine-tuning o adaptacion: al ser un modelo de ~27,85B en formato abierto de pesos, puede servir como punto de partida para ajuste con LoRA en tareas especificas, sujeto a la licencia no especificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 27,85B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 16-18 GB de memoria, las de 5 bits en torno a 20 GB y las de 8 bits alrededor de 30 GB; estos valores son estimaciones generales y no datos del autor.
- GPU recomendadas: no disponible. Por tamano, encaja en GPUs de 24 GB (RTX 3090, RTX 4090, A10G) con cuantizaciones de 4 bits, y en A100/H100 con cuantizaciones mayores o sin cuantizar.
- Cabe en GPU de consumo: previsiblemente si, en GPUs de 24 GB con cuantizacion de 4 bits; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` apunta a soporte en endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Betta-30B-v1e-GGUF | 27,85B | no disponible | no disponible | GGUF | Ficha actual |
| Alternativas de ~27-32B en GGUF | no disponible | no disponible | no disponible | GGUF | No se identifican modelos comparables concretos en la informacion proporcionada |

No disponible: no se han identificado en la informacion proporcionada modelos alternativos concretos con los que comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentacion sobre sesgos del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo generativo conversacional, debe asumirse riesgo de alucinacion en produccion.
- Limitaciones de contexto o idioma: no disponible; se desconoce la longitud de contexto y los idiomas soportados.
- Restricciones de licencia: la licencia no esta especificada, lo que impide confirmar si se permite uso comercial. Es un bloqueo importante antes de cualquier despliegue en produccion.
- Caveat de produccion: la model card es minima y no documenta arquitectura, entrenamiento ni evaluaciones; se recomienda validar el modelo en el caso de uso concreto antes de adoptarlo.
- El autor indica que la cuenta TheDrummer ya no alojara repositorios GGUF oficiales, por lo que la disponibilidad futura depende de la cuenta BeaverAI.

## Enlaces

- Hugging Face: https://huggingface.co/BeaverAI/Betta-30B-v1e-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
