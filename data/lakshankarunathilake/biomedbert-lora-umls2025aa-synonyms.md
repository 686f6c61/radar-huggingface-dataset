# lakshankarunathilake/biomedbert-lora-umls2025aa-synonyms

## Resumen

`biomedbert-lora-umls2025aa-synonyms` es un adaptador LoRA sobre `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext` (antiguo PubMedBERT) que convierte nombres de conceptos biomédicos en vectores densos, de forma que distintas denominaciones del mismo concepto quedan proximas en el espacio de representacion. Lo publica el usuario de Hugging Face `lakshankarunathilake` y sirve como encoder de recuperacion de HELIX, una herramienta abierta de anotacion y enlazado de entidades biomedicas (entity linking).

El entrenamiento sigue el procedimiento de SapBERT (Liu et al., NAACL 2021): pares de sinonimos del Metatesauro UMLS 2025AA en ingles, en minusculas, con nombres comerciales de farmacos anadidos como sinonimos. Se trata de un adaptador pequeno (rango 16 sobre las matrices query y value) que se carga sobre el modelo base con la libreria `adapters`, sin necesidad de redistribuir pesos nuevos del backbone. Su interes actual es que permite construir un enlazador de conceptos biomedicos sin corpus anotado, apoyandose unicamente en la estructura de sinonimos de UMLS.

Es relevante por su nicho: enlazado de entidades y normalizacion de menciones en textos clinicos y cientificos, con licencia MIT para el adaptador y un vector de 768 dimensiones extraido del token [CLS]. No es un modelo generativo, sino un encoder de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) con adaptador LoRA sobre las matrices query y value |
| Parametros totales | No disponible de forma explicita; el backbone es BiomedBERT base (unos 110 millones) y el adaptador LoRA es de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana del modelo base; el entrenamiento trunca los nombres a 25 word pieces |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Pesos de adaptador de la libreria `adapters` (no se especifica formato binario; el repo ocupa 0,0 GB segun la ficha) |

## Arquitectura y entrenamiento

El adaptador se anade a `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext`, un encoder BERT preentrenado sobre resumenes y textos completos de PubMed. La configuracion LoRA es rank 16, alpha 16, dropout 0,1, aplicada a las matrices query y value. La representacion de un nombre se obtiene tomando el estado oculto del primer token ([CLS]) y normalizandolo L2, de modo que la similitud coseno entre dos nombres mide su cercania conceptual.

Los datos de entrenamiento son los nombres en ingles de todos los conceptos de UMLS 2025AA en minusculas, con nombres comerciales de farmacos incorporados como sinonimos. Se generaron 13.126.649 pares de nombres pertenecientes al mismo concepto, con un maximo de 50 pares aleatorios por concepto. La funcion de perdida es multi-similarity con un minero de triplets (todos los triplets, margen 0,2). El entrenamiento fue de 1 epoca, 51.276 pasos, batch size 256, learning rate 2e-5, weight decay 0,01, precision mixta y semilla 33. No se utilizo ningun corpus anotado.

La innovacion practica es metodologica: replicar SapBERT mediante un adaptador ligero en lugar de reentrenar el encoder completo, lo que reduce el coste de almacenamiento y permite combinar el adaptador con el backbone original.

## Capacidades

- Generacion de embeddings de nombres de conceptos biomedicos en ingles (vector de 768 dimensiones, [CLS] normalizado).
- Calculo de similitud semantica entre sinonimos, abreviaturas y variantes de un mismo concepto (por ejemplo, "heart attack" frente a "myocardial infarction").
- Recuperacion y enlazado de menciones a conceptos UMLS (entity linking) por vecino mas cercano en el espacio de embeddings.
- Normalizacion de nombres comerciales de farmacos frente a sus principios activos, gracias a la inclusion de sinonimos farmacologicos.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni agentes: es un encoder de recuperacion.
- Sin capacidades multilingues: entrenado y documentado solo en ingles.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Enlazado de entidades biomedicas en articulos cientificos: dado un termino detectado por un NER, se genera su vector y se busca el concepto UMLS mas proximo en un indice de vectores, resolviendo variantes terminologicas sin corpus anotado.
- Normalizacion de menciones en informes clinicos: convertir expresiones coloquiales ("heart attack") en conceptos canonicos ("myocardial infarction") para codificacion y analisis posterior.
- Construccion de indices de recuperacion de conceptos para motores de busqueda biomedica: precalcular los vectores de todos los nombres UMLS y responder consultas por similitud coseno.
- Desambiguacion y agrupacion de terminos en revisiones sistematicas: agrupar menciones equivalentes de una misma entidad para consolidar vocabularios controlados.
- Integracion en herramientas de anotacion como HELIX: usar el adaptador como encoder de recuperacion para sugerir el concepto UMLS correcto al anotador humano.
- Deduplicacion de catalogos de farmacos: comparar nombres comerciales con principios activos mediante similitud de embeddings para detectar equivalencias.
- Evaluacion comparativa de tecnicas de entity linking: servir de linea base ligera (adaptador de pocos MB) frente a modelos SapBERT completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a 0,5-1 GB en fp32 para el backbone BiomedBERT base (unos 110 millones de parametros) mas el adaptador, que es de tamano reducido (rango 16).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, incluidas GTX 1060, RTX 3060, RTX 4090 y similares; tambien en CPU.
- Opciones de despliegue: libreria `adapters` de Hugging Face con `transformers` y PyTorch (metodo documentado); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el adaptador no es un modelo generativo en formato GGUF.
- Latencia y throughput estimados: no disponible; al ser un encoder pequeno con entradas de 25 word pieces, la inferencia por lote es rapida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `biomedbert-lora-umls2025aa-synonyms` (este) | Adaptador LoRA rango 16 sobre BiomedBERT base | Nombres truncados a 25 word pieces | Embeddings de nombres, entity linking | MIT | Hugging Face, 0 descargas, 0 likes |
| SapBERT (cambridgeltl/sapbert-from-pubmedbert) | BiomedBERT base completo (unos 110 millones) | Sin especificar en la informacion disponible | Embeddings de conceptos UMLS | Segun el repo original (no disponible aqui) | Hugging Face y GitHub de SapBERT |
| BiomedBERT base (`microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext`) | Unos 110 millones | Ventana BERT estandar (no detallada en la informacion disponible) | Encoder general biomedico, sin ajuste a sinonimos | No indicada en la informacion disponible | Hugging Face |
| HELIX (herramienta anotadora) | No disponible | No disponible | Anotacion y enlazado de entidades | No disponible | GitHub |

La diferencia clave frente a SapBERT original es el uso de un adaptador ligero en vez de un modelo completo, lo que reduce el almacenamiento y permite reutilizar el backbone; a cambio, este adaptador usa UMLS 2025AA y 25 word pieces de entrada, y no hay datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- El adaptador compara solo nombres; no lee el texto circundante de la mencion, por lo que nombres compartidos por varios conceptos reciben el mismo vector y no hay desambiguacion contextual.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si hay riesgo de asignar el concepto mas proximo aunque no sea el correcto cuando el nombre no existe en UMLS o es ambiguo.
- Datos de entrenamiento derivados del Metatesauro UMLS, que requiere su propia licencia del U.S. National Library of Medicine; ni los ficheros UMLS ni los pares de entrenamiento se incluyen en el repositorio.
- Uso comercial: el adaptador tiene licencia MIT, pero la licencia de UMLS impone restricciones sobre los datos subyacentes; conviene revisar las condiciones de UMLS antes de uso en produccion.
- Solo ingles; no hay soporte multilingue ni nombres en otros idiomas.
- Truncamiento a 25 word pieces: los nombres muy largos pueden perder informacion.
- No es el SapBERT original; el autor lo indica explicitamente.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lakshankarunathilake/biomedbert-lora-umls2025aa-synonyms
- Modelo base BiomedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Herramienta HELIX: https://github.com/LakshanKarunathilake/HELIX
- Repositorio de SapBERT: https://github.com/cambridgeltl/sapbert
- Paper de SapBERT (Liu et al., NAACL 2021): no se proporciona enlace directo en la informacion disponible
- Demo o blog adicional: no disponible
