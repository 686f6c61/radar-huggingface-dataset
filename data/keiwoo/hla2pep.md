# keiwoo/HLA2Pep

## Resumen

HLA2Pep es un modelo encoder-decoder especializado en la generacion de peptidos a partir de secuencias pseudo-proteicas de moleculas HLA (antigenos leucocitarios humanos). Lo desarrolla el usuario keiwoo y se distribuye bajo licencia Apache 2.0. El modelo parte de RoBERTpep como base y se ha afinado para la tarea de text-generation aplicada a un dominio biologico muy concreto: dado un fragmento de secuencia HLA, producir peptidos candidatos de union.

El modelo resuelve un problema de bioinformatica: la prediccion de peptidos presentados por el complejo mayor de histocompatibilidad (MHC), un paso clave en el diseno de vacunas y en inmunoterapia. En lugar de un clasificador de union, HLA2Pep genera secuencias de peptidos directamente, lo que permite muestrear multiples candidatos por cada HLA de entrada (hasta seis secuencias HLA separadas por el caracter pipe en una sola llamada).

Con 434,9 millones de parametros y un repositorio de 1,7 GB en formato safetensors, es un modelo de tamano medio pensado para ejecucion en GPU unica. Su relevancia actual radica en que ofrece una via generativa (frente a los enfoques discriminativos habituales) para el muestreo de peptidos, aunque su adopcion es todavia muy limitada (98 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder-decoder (basado en keiwoo/RoBERTpep) |
| Parametros totales | 434.929.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca la entrada a 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo usa float16/bfloat16) |
| Idiomas soportados | no disponible (dominio biologico, no lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

HLA2Pep es un modelo encoder-decoder construido sobre el modelo base keiwoo/RoBERTpep, que a su vez se apoya en la familia RoBERTa. El encoder procesa secuencias pseudo-proteicas HLA (representadas con un alfabeto de aminoacidos con prefijo Y, segun el ejemplo de la model card) y el decoder genera peptidos de hasta 16 tokens nuevos (max_new_tokens=16 en el ejemplo), con secuencias de salida tipicas de 9 aminoacidos.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco describe innovaciones de decodificacion mas alla del muestreo estocastico configurado (do_sample, top_k=50, top_p=0.9, temperature=0.95, num_return_sequences=1024). Un detalle tecnico relevante es la dependencia de una version concreta de transformers (4.57.6, instalada desde un wheel del repositorio GitHub del autor) y del paquete esm==3.4.0, porque el soporte nativo de ESMC en transformers llego a partir de la v5.16.0, posterior al entrenamiento. Esto sugiere que el pipeline integra modelos de lenguaje de proteinas (ESM) en el flujo de trabajo, aunque la model card no lo explicita.

## Capacidades

- Generacion de peptidos: dado un fragmento de secuencia HLA, produce peptidos candidatos (tipicamente nonameros) mediante muestreo.
- Entrada multiple: acepta hasta seis secuencias HLA separadas por el caracter pipe en una sola llamada.
- Muestreo masivo: configurado para generar hasta 1024 secuencias por llamada con num_return_sequences.
- Procesamiento de secuencias pseudo-proteicas con alfabeto especifico (prefijo Y).
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No es un modelo multimodal: no procesa vision ni audio.
- Capacidades multilingues: no aplica; el dominio es secuencial biologico, no lenguaje natural.

## Casos de uso

- Prediccion de peptidos presentados por MHC: muestrear peptidos candidatos para un HLA concreto y priorizar los que se validaran experimentalmente en ensayos de union.
- Diseno de vacunas basadas en epitopos: generar conjuntos de peptidos para antigenos diana y filtrar por afinidad estimada antes de la sintesis.
- Inmunoterapia personalizada: dado el perfil HLA de un paciente, generar candidatos de neoantigenos a partir de sus mutaciones y priorizar los mas prometedores.
- Analisis de repertorio: ampliar el espacio de peptidos candidatos para comparar con peptidos eluidos por espectrometria de masas.
- Investigacion en autoinmunidad: generar peptidos candidatos para alelos HLA asociados a enfermedades autoinmunes y estudiar posibles mimetismos moleculares.
- Docencia y prototipado bioinformatico: servir como ejemplo reproducible de un pipeline generativo encoder-decoder en dominio biologico, con entorno fijado (esm 3.4.0 y transformers 4.57.6).
- Filtrado previo en pipelines de descubrimiento: reducir el espacio de busqueda antes de simulaciones de docking o de modelos predictivos mas costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 434,9 millones de parametros, la inferencia en float16 requiere aproximadamente 1 GB para los pesos; en bfloat16, similar. El ejemplo de la model card usa dtype=torch.float16 y cuda:0.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; el ejemplo esta pensado para una GPU unica (device cuda:0).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamano del modelo.
- Opciones de despliegue: transformers (version 4.57.6 especifica del autor) con EncoderDecoderModel y AutoTokenizer; el paquete esm 3.4.0 es dependencia declarada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo genera hasta 1024 secuencias por llamada, lo que sugiere que el throughput por lote es el factor practico relevante, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia estructural, se puede contrastar con su modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keiwoo/HLA2Pep | 434,9 M | no disponible | generacion de peptidos desde HLA | apache-2.0 | Hugging Face |
| keiwoo/RoBERTpep (base) | no disponible | no disponible | modelo base de dominio peptidico | no disponible | Hugging Face |

No se identifican en la informacion disponible alternativas comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un alfabeto pseudo-proteico concreto, puede no generalizar a formatos de entrada distintos de los del ejemplo.
- Riesgo de alucinacion: alto en el sentido biologico; los peptidos generados son candidatos sin validacion experimental y no deben interpretarse como predicciones confirmadas de union.
- Limitaciones de contexto e idioma: la entrada se trunca a 256 tokens en el ejemplo; no hay informacion sobre el maximo real soportado ni sobre el comportamiento con secuencias mas largas.
- Dependencias fragiles: requiere transformers 4.57.6 instalado desde un wheel especifico y esm 3.4.0; versiones mas recientes pueden romper la compatibilidad (el soporte nativo de ESMC llega en v5.16.0).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base keiwoo/RoBERTpep y de los datos de entrenamiento, no detallados.
- Adopcion limitada: 98 descargas y 0 likes; no hay evidencia de validacion independiente ni de uso en produccion.
- Para produccion: fijar el entorno exacto (Python 3.12.x, esm 3.4.0, transformers 4.57.6) y validar experimentalmente cualquier peptido generado antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keiwoo/HLA2Pep
- Modelo base: https://huggingface.co/keiwoo/RoBERTpep
- Repositorio GitHub del autor: https://github.com/keiwoo/HLA2Pep
- Releases (wheel de transformers 4.57.6): https://github.com/keiwoo/HLA2Pep/releases
