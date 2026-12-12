# larql/gemma-3-4b-it

## Resumen

larql/gemma-3-4b-it es un contenedor VINDEX3 del modelo google/gemma-3-4b-it, empaquetado por el autor larql para su uso con el runtime LARQL. No se trata de un fine-tuning ni de una modificacion de pesos: la model card indica explicitamente que contiene los pesos BF16 originales sin modificar, junto con la estructura del modelo representada como un grafo ejecutable e inspeccionable. El objetivo es permitir la ejecucion, inspeccion y servido del modelo dentro del ecosistema LARQL mediante una CLI propia.

El modelo base, Gemma 3 4B instruct, es un transformer decoder-only de Google con aproximadamente 4 mil millones de parametros, disenado para generacion de texto, razonamiento y uso conversacional. Esta variante hereda esas capacidades y anade la capa de tooling de LARQL: comandos `pull`, `run`, `chat`, `serve` (con API compatible con OpenAI) y LQL, ademas de la operacion `vindex3 observe` para inspeccion del grafo.

La relevancia de esta ficha es acotada: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, la libreria es especifica (larql) y la vision queda deshabilitada en esta build pese a que los pesos de vision se transportan en el contenedor. Es un artefacto de infraestructura para usuarios del runtime LARQL, no una distribucion generalista del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-4b-it); empaquetado como grafo VINDEX3 |
| Parametros totales | Aproximadamente 4 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (pesos originales sin modificar); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Contenedor VINDEX3 con pesos BF16; no se indica safetensors ni GGUF |
| Tamano del repositorio | 8,6 GB |
| Libreria / runtime | larql |
| Modelo base (commit) | google/gemma-3-4b-it@093f9f388b31de276ce2de164bdc2081324b9767 |
| Fecha de creacion | 2026-11-06 |
| Ultima actualizacion | 2026-11-15 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3. Esta distribucion no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO), por lo que esos datos deben consultarse en la model card del modelo base de Google. Tampoco se documentan innovaciones de decodificacion o atencion en la informacion disponible.

La contribucion tecnica de este repositorio es el empaquetado: los pesos BF16 se transportan sin modificacion y se acompanan de la estructura del modelo como grafo ejecutable e inspeccionable dentro del formato VINDEX3. La model card incluye un fichero PROVENANCE.md con verificaciones y digests, lo que permite auditar que el contenido corresponde al commit indicado del modelo base. El runtime LARQL expone operaciones de generacion, chat, servido con API compatible con OpenAI y consultas LQL.

## Capacidades

- Generacion de texto y uso conversacional, heredados del modelo instruct base.
- Servido mediante API compatible con OpenAI a traves de `larql serve --port 8080`.
- Ejecucion por linea de comandos con `larql run` y modo chat con `larql chat`.
- Consultas e inspeccion del grafo del modelo mediante LQL y `vindex3 observe`.
- Inspeccionabilidad estructural: el grafo del modelo es ejecutable y examinable, lo que facilita analisis interno.
- Vision: los pesos de vision se incluyen en el contenedor, pero esta build de LARQL no admite entrada de imagen ni audio para este modelo.
- Tool calling, function calling, modo thinking, agentes multi-paso y capacidades multilingues: no documentados en la informacion proporcionada.

## Casos de uso

- Servido local de un asistente conversacional: `larql serve gemma-3-4b-it --port 8080` levanta un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar el codigo de integracion.
- Inspeccion y auditoria del grafo del modelo: `vindex3 observe` y LQL permiten examinar la estructura interna, util para investigacion sobre interpretabilidad y para verificar el empaquetado frente al original.
- Prototipado rapido en linea de comandos: `larql run` ofrece una via directa para probar prompts y comparar salidas sin montar un stack de inferencia completo.
- Verificacion de procedencia en pipelines internos: los digests de PROVENANCE.md permiten comprobar que el contenedor corresponde al commit concreto del modelo base antes de desplegarlo.
- Entornos con requisitos de trazabilidad: al conservar los pesos BF16 sin modificar y documentar el commit de origen, el artefacto encaja en flujos donde se exige reproducibilidad del modelo distribuido.
- Base para experimentacion con el runtime LARQL: sirve como caso de referencia para evaluar el rendimiento y las limitaciones de LARQL frente a otros runtimes antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de aproximadamente 4B parametros en BF16 requiere del orden de 8 GB solo para pesos, a lo que hay que sumar cache KV y overhead del runtime; esta cifra es una estimacion generica y no un dato del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el runtime LARQL no documenta en esta ficha los backends soportados.
- Opciones de despliegue: LARQL (`larql run`, `larql chat`, `larql serve` con API compatible con OpenAI). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/gemma-3-4b-it | ~4B | No disponible | Contenedor VINDEX3 (BF16) | Gemma Terms of Use | Pesos originales empaquetados para LARQL; vision deshabilitada |
| google/gemma-3-4b-it | ~4B | No disponible en esta ficha | Safetensors (distribucion original) | Gemma Terms of Use | Modelo base oficial; soporta vision en su runtime original |
| Otras distribuciones del mismo base (GGUF, etc.) | ~4B | No disponible | GGUF y otros | Gemma Terms of Use | Requieren runtimes alternativos; no verificadas en esta ficha |

La comparativa se limita al mismo modelo base porque no se dispone de datos de rendimiento de esta distribucion que permitan contrastarla con modelos de otros autores.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tuning: cualquier limitacion del modelo base (sesgos, alucinacion, cobertura idiomatica) se hereda integramente.
- La vision esta deshabilitada en esta build de LARQL aunque los pesos se incluyan en el contenedor; no debe asumirse entrada multimodal.
- El uso esta sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es responsabilidad del usuario verificar el cumplimiento antes de un despliegue comercial.
- Dependencia del runtime LARQL: el contenedor no es directamente consumible por vLLM, llama.cpp, Ollama o TGI segun la informacion disponible, lo que limita la portabilidad.
- Adopcion practicamente nula en el momento de la consulta (0 descargas, 0 likes), sin comunidad que valide el artefacto.
- No se documentan cuantizaciones alternativas; el unico formato indicado es BF16, lo que encarece el despliegue en hardware limitado.
- No hay datos publicados de benchmarks, latencia ni throughput para esta distribucion concreta.
- No se especifican los idiomas soportados en esta ficha; debe consultarse la documentacion del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/gemma-3-4b-it
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Formato VINDEX3: https://vindex3.org
- Runtime LARQL: https://github.com/chrishayuk/larql
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
