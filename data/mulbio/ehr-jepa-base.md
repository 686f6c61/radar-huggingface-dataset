# mulbio/ehr-jepa-base

## Resumen

`mulbio/ehr-jepa-base` es un checkpoint preentrenado EHRJEPA publicado por mulbio, orientado a extraccion de caracteristicas sobre registros de salud estructurados (EHR) longitudinales. Forma parte de MulBio, un proyecto de modelo del mundo biomedico multimodal de codigo abierto que mapea imagen medica 2D/3D, secuenciacion genomica completa, EHR estructurado y notas clinicas sobre una variedad de paciente en tiempo continuo compartida.

El checkpoint corresponde a la etapa 1 (`ehr`) del pipeline MulBio y se ha entrenado con las cohortes MIMIC-IV y eICU-CRD. Tiene un tamano muy reducido (357.954 parametros en 107 tensores en float32), con una arquitectura JEPA de tipo codificador de contexto con `depth` 2, `embed_dim` 64 y `vocab_size` 512. Su relevancia actual radica en que propone un enfoque de aprendizaje auto-supervisado (joint embedding predictive architecture) aplicado a datos clinicos tabulares y temporales, un nicho donde los modelos fundacionales especificos siguen siendo escasos.

Su uso previsto, segun el propio autor, es exclusivamente investigacion y evaluacion metodologica: no esta autorizado para diagnostico clinico. El repositorio solo contiene pesos en safetensors y metadatos de configuracion saneados, sin datos de participantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EHRJEPA (JEPA, familia de modelos predictivos de embedding conjunto) |
| Parametros totales | 357.954 (107 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32; no se publican cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32) |

Otros datos de configuracion declarados por el autor:

| Parametro | Valor |
|---|---|
| Etapa del pipeline | Stage 1 (`ehr`) |
| `depth` | 2 |
| `embed_dim` | 64 |
| `vocab_size` | 512 |
| Dtypes de tensores | float32 (100 %), int64 (0 %) |
| Cohortes de entrenamiento | MIMIC-IV, eICU-CRD |
| Version de MulBio | 0.1.8 (commit `55028ae`) |
| Libreria | `mulbio` |
| Tarea del pipeline | feature-extraction |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es `EHRJEPA`: un modelo de la familia de joint embedding predictive architecture (JEPA) aplicado a registros de salud electronicos. Los hiperparametros publicados son reducidos: profundidad 2, dimension de embedding 64 y vocabulario de 512 entradas, lo que concuerda con los 357.954 parametros totales. El modelo se presenta como la etapa 1 del pipeline MulBio, denominada `ehr`, dentro de un sistema que aspira a integrar modalidades de imagen medica, genomica y texto clinico en un espacio de paciente compartido.

El entrenamiento se ha realizado sobre las cohortes MIMIC-IV y eICU-CRD, dos bases de datos clinicas de acceso controlado ampliamente usadas en investigacion. No se detalla en la informacion disponible el numero de tokens o pacientes procesados, la composicion exacta del dataset, si se emplearon tecnicas de RLHF o DPO, ni detalles del objetivo de entrenamiento (por ejemplo, que rama predictiva se usa frente a la rama objetivo). Tampoco se documenta si hay decodificacion especulativa, atencion lineal u otras innovaciones de inferencia.

Conviene destacar que la model card aporta una declaracion de gobernanza de datos: el repositorio contiene unicamente pesos neuronales y metadatos de arquitectura saneados, sin registros de participantes (ni clinicos, ni de imagen, ni genomicos), y la serializacion es exclusivamente en safetensors, sin pickle.

## Capacidades

- Extraccion de caracteristicas (`feature-extraction`) sobre datos de EHR estructurados, segun declara la tarea del pipeline.
- Representacion de datos clinicos longitudinales en la etapa `ehr` del pipeline MulBio.
- Integracion prevista en un espacio compartido de paciente junto a imagen medica y genomica, aunque solo se distribuye el checkpoint de la rama EHR.
- Vocabulario de 512 elementos, coherente con un esquema de tokens de codigos clinicos o eventos estructurados; no se detalla el esquema exacto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial (modo de razonamiento, vision, audio): no disponible para este checkpoint concreto.

## Casos de uso

- Investigacion metodologica en modelos fundacionales clinicos: el modelo sirve para reproducir y comparar variantes de JEPA sobre EHR tabulares, empleando MIMIC-IV y eICU-CRD como referencia publica habitual en la literatura.
- Extraccion de embeddings de paciente para analisis exploratorio: dado su tamano (357.954 parametros) y su dimension de embedding de 64, es viable ejecutarlo en CPU para obtener representaciones compactas de series longitudinales en entornos de investigacion con recursos limitados.
- Benchmarking de arquitecturas auto-supervisadas: con solo 2 capas y un vocabulario de 512 tokens, funciona como linea base ligera frente a transformers o SSM de mayor tamano en tareas de prediccion de eventos clinicos.
- Prototipado de pipelines de estratificacion de pacientes: los embeddings pueden alimentar clasificadores posteriores (por ejemplo, agrupamiento de trayectorias o prediccion de reingreso) en un entorno de validacion interno antes de escalar a modelos mayores.
- Docencia y formacion en IA aplicada a salud: la ligereza del checkpoint y la serializacion sin pickle permiten usarlo en talleres sobre JEPA, aprendizaje auto-supervisado y gobernanza de datos clinicos.
- Evaluacion de cumplimiento y governanza de datos: el formato safetensors y la ausencia de datos de participantes permiten auditarlo en procesos de revision interna de repositorios de modelos clinicos.
- Integracion como etapa 1 en el pipeline MulBio: usuarios que desplieguen el framework completo pueden cargar este checkpoint mediante `load_pretrained("mulbio-ehr-jepa-base")` como componente del modelo del mundo multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float32 (357.954 parametros, 107 tensores); el repositorio de pesos ocupa 0,0 GB redondeados en el Hub.
- GPU recomendadas: innecesaria; el modelo se ejecuta en CPU. Cualquier GPU consumer (por ejemplo, GTX, RTX, Apple Silicon M-series) resulta sobrada.
- Compatibilidad con GPU consumer: si, cabe en cualquier GPU consumer y tambien en CPU y en dispositivos embebidos, dada su escala.
- Opciones de despliegue: el ejemplo oficial usa `mulbio.hub.load_pretrained(..., device="cpu")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Por la naturaleza del modelo (EHRJEPA de 357.954 parametros, etapa 1 de MulBio, licencia Apache 2.0), las alternativas habituales en el ambito de representacion de EHR serian otros modelos fundacionales clinicos, pero no se aportan datos de parametros, contexto ni rendimiento para una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mulbio/ehr-jepa-base | 357.954 | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso previsto restringido: la model card indica explicitamente que el modelo es solo para investigacion y evaluacion metodologica, y no esta autorizado para diagnostico clinico.
- Tamano muy reducido: 2 capas, `embed_dim` 64 y 357.954 parametros; la capacidad representacional es limitada en comparacion con modelos clinicos de miles de millones de parametros.
- Longitud de contexto no documentada: no se conoce la ventana temporal maxima soportada sobre EHR longitudinales.
- Vocabulario de 512 elementos: puede no cubrir esquemas de codificacion clinica amplios (ICD, SNOMED, LOINC, etc.) sin un mapeo externo que no se describe.
- Sesgos desconocidos: no se documentan sesgos de las cohortes de entrenamiento (MIMIC-IV, eICU-CRD), que provienen de centros concretos y no representan necesariamente otras poblaciones.
- Riesgo de alucinacion: no aplica de forma directa al tratarse de un modelo de extraccion de caracteristicas, pero no se documenta la fidelidad de las representaciones generadas.
- Licencia Apache 2.0: permite uso comercial con atribucion, aunque la limitacion de uso clinico proviene de la declaracion del autor y no de la licencia.
- Madurez: publicacion con 0 descargas y 0 likes y creada el 2027-01-01, lo que apunta a un lanzamiento reciente; conviene validar su reproducibilidad antes de incorporarlo a pipelines.
- Sin datos de idioma: no se especifica tratamiento de notas clinicas en castellano u otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulbio/ehr-jepa-base
- Repositorio MulBio: https://github.com/mleming/mulbio
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
