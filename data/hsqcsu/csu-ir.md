# Hsqcsu/CSU-IR

## Resumen

CSU-IR es un artefacto de investigacion publicado en Hugging Face por el usuario Hsqcsu, asociado al articulo "Interpretable infrared spectral-structural retrieval scales molecular identification to 100 million compounds". No se trata de un modelo de lenguaje generativo al uso, sino de un paquete de materiales de soporte (pesos, indices o datos auxiliares) para un sistema de recuperacion estructura-espectro infrarrojo a escala de 100 millones de compuestos.

El repositorio tiene un tamano de 66,6 GB, lo que sugiere que contiene indices vectoriales, embeddings precalculados o pesos de un encoder espectral de gran volumen, mas que un transformer de lenguaje convencional. La model card es extremadamente escueta y no documenta arquitectura, parametros, contexto ni datos de entrenamiento.

La relevancia actual radica en su aplicacion a quimica analitica e identificacion molecular asistida por IA: la recuperacion interpretable de estructuras a partir de espectros IR es un problema de alto interes en descubrimiento de farmacos, control de calidad y metabolomica. No obstante, la ausencia de documentacion tecnica en el repositorio limita seriamente su evaluacion y reutilizacion fuera del contexto del articulo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 66,6 GB; contenido no documentado) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card ni en los metadatos del repositorio. Por el titulo del articulo asociado ("Interpretable infrared spectral-structural retrieval"), cabe inferir que el sistema implementa un pipeline de recuperacion (retrieval) sobre un espacio latente compartido entre espectros infrarrojos y estructuras moleculares, con algun mecanismo de interpretabilidad, pero no hay confirmacion tecnica en la informacion disponible.

Tampoco se documentan el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineamiento como RLHF o DPO (poco probables en un sistema de retrieval quimico). Cualquier detalle sobre tokenizacion, funcion de perdida o estrategia de indexado a escala de 100 millones de compuestos debe consultarse en el articulo de referencia, no incluido en la informacion proporcionada.

## Capacidades

- Recuperacion estructura-espectro: el proposito declarado es la identificacion molecular a partir de espectros infrarrojos, segun el titulo del articulo asociado.
- Escalado a 100 millones de compuestos: el sistema esta disenado para busqueda sobre una base de datos molecular de gran escala.
- Interpretabilidad: el articulo menciona explicitamente recuperacion interpretable, aunque no se detalla el mecanismo.
- Generacion de texto: no disponible.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Identificacion de compuestos desconocidos en laboratorio: dado un espectro IR medido, recuperar las estructuras candidatas mas probables de la base de 100 millones de compuestos, acelerando la caracterizacion frente a la busqueda manual en bibliotecas espectrales.
- Control de calidad en industria quimica y farmaceutica: verificar que una muestra coincide con la estructura declarada comparando su huella IR contra el indice de referencia.
- Metabolomica y analisis de mezclas complejas: priorizar candidatos estructurales para picos IR no identificados en muestras biologicas.
- Curacion de bases de datos espectrales: detectar entradas anomalas o mal etiquetadas comparando la coherencia entre espectro y estructura asignada.
- Investigacion en quimica computacional: usar el espacio de recuperacion como componente de un pipeline mayor de elucidacion estructural combinado con RMN o espectrometria de masas.
- Docencia y formacion: explorar relaciones espectro-estructura de forma interactiva sobre un corpus masivo de compuestos.

En todos los casos, la viabilidad practica depende de que el repositorio incluya el codigo y los indices necesarios, extremo que la model card no aclara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (top-1, top-k, MRR), ni comparaciones con bibliotecas espectrales clasicas como NIST o Wiley.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de la arquitectura real, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con la informacion disponible; el indice de 66,6 GB probablemente exige almacenamiento en disco y busqueda ANN en CPU/GPU mixta.
- Opciones de despliegue: no documentadas; no hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI, que ademas estan orientados a modelos de lenguaje y no a retrieval quimico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Licencia | Documentacion |
|---|---|---|---|---|
| CSU-IR | Retrieval espectro-estructura IR | 100 millones de compuestos (segun titulo) | MIT | Minima (solo referencia al articulo) |
| Bibliotecas espectrales clasicas (NIST, Wiley) | Busqueda por similitud espectral | Cientos de miles de espectros | Comercial / restrictiva | Extensa |
| Herramientas de identificacion metabolomica (p. ej. CSI:FingerID para MS) | Prediccion/retrieval estructura desde espectrometria de masas | Millones de compuestos | Variable | Extensa |

No se dispone de datos de rendimiento de CSU-IR que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card solo remite a los archivos del repositorio y al articulo; no hay instrucciones de uso, formato de entrada ni ejemplos.
- Naturaleza del artefacto incierta: no esta claro si el repositorio contiene pesos, indices, datos o una combinacion; esto condiciona cualquier intento de reutilizacion.
- Sin benchmarks publicados: no es posible verificar la calidad de la recuperacion ni compararla con alternativas establecidas.
- Dominio restringido: la utilidad se limita a espectroscopia infrarroja y estructuras moleculares; no es un modelo de proposito general.
- Riesgo de falsos positivos en retrieval: en identificacion molecular, un candidato erroneo con espectro similar puede inducir conclusiones invalidas; se requiere validacion experimental.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene revisar si los datos subyacentes (posiblemente derivados de bases de datos de terceros) tienen restricciones adicionales no reflejadas en la licencia del repositorio.
- Idiomas y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no hay informacion sobre sesgos en la cobertura quimica del corpus (posible infrarrepresentacion de ciertas clases de compuestos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hsqcsu/CSU-IR
- Articulo de referencia: "Interpretable infrared spectral-structural retrieval scales molecular identification to 100 million compounds" (no se proporciona URL directa en la informacion disponible)
- Archivos y versiones del repositorio: seccion "Files and Versions" de la pagina de Hugging Face
