# mradermacher/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-i1-GGUF

## Resumen

Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-i1-GGUF es una recopilacion de cuantizaciones GGUF generada por mradermacher a partir del modelo base SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16. El repositorio no contiene un modelo original, sino una conversion a formato GGUF con cuantizacion ponderada mediante matriz de importancia (imatrix), pensada para ejecucion local con llama.cpp y derivados (Ollama, LM Studio, entre otros). El modelo base apunta a un tamano de aproximadamente 30.000 millones de parametros, aunque los pesos registrados en los metadatos del Hub suman 27.854.794.240 parametros (unos 27,85 B). La licencia, los idiomas y el pipeline no estan declarados en la informacion disponible, lo que condiciona cualquier uso comercial o despliegue en produccion sin verificacion adicional por parte del usuario.

El paquete incluye un abanico amplio de niveles de cuantizacion, desde Q2_K_S o IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y huella en memoria. La etiqueta `conversational` sugiere que el modelo base esta orientado a dialogos, y la tag `imatrix` confirma que las cuantizaciones se han calculado con una matriz de importancia para reducir el error de cuantizacion en rangos bajos. El repositorio ocupa 10,7 GB y fue creado el 24 de diciembre de 2026, con tan solo unas horas de antiguedad en el momento de esta ficha, por lo que aun no existen senales de adopcion publica (0 descargas y 0 likes registrados).

Para desarrolladores e investigadores, este repo es relevante porque ofrece una via directa para probar un modelo de ~27,85 B en hardware de consumo o en servidores modestos, siempre que se asuma que la documentacion del modelo base no esta disponible en la ficha y que la licencia no consta. Es recomendable consultar el repositorio origen (SharkQuant/...) antes de integrar estos pesos en cualquier flujo de trabajo serio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (formato GGUF derivado de un modelo transformer presuntamente, sin especificar) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub); ~30 B nominales segun el nombre del modelo |
| Parametros activos | no disponible (no consta que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_M, IQ1_S, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q6_K (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix; el repo origen se distribuye en BF16) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre del repositorio apunta a un modelo de ~30 B de parametros con una variante "Fusion", y los metadatos del Hub indican 27.854.794.240 parametros totales, cifra coherente con un transformer denso de tamano 27-30 B. La model card de esta ficha no describe si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) o una arquitectura hibrida, ni detalla el numero de capas, dimensiones ocultas, cabezas de atencion o vocabulario.

Tampoco se documentan los datos de entrenamiento: no consta el numero de tokens utilizados, la composicion del dataset, la posible aplicacion de RLHF o DPO, ni tecnicas de optimizacion como decodificacion especulativa o atencion lineal. La unica informacion tecnica tangible es que las cuantizaciones se generaron con una matriz de importancia (`imatrix`, etiqueta `nicoboss` y metadatos `quantize_version: 2`), lo que reduce el error de cuantizacion en niveles bajos como IQ2_XXS, IQ1_M o IQ3_XXS. Para el resto de la ficha, se asume que la arquitectura es la del modelo origen SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16, que no esta descrita en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` sugiere uso en dialogos multi-turno con un formato de chat estandarizado, aunque los detalles del template no se publican.
- Razonamiento de proposito general: si el modelo base es un transformer de ~28 B, sus capacidades esperables incluyen comprension lectora, resumen, QA y generacion de texto largo, aunque no hay datos de benchmarks que lo confirmen.
- No se ha publicado informacion sobre escritura de codigo, resolucion de problemas matematicos, vision, audio o modo de razonamiento extendido.
- Tool calling y function calling: no disponible; la etiqueta `endpoints_compatible` indica compatibilidad con la API de Inference Endpoints, pero no detalla soporte de herramientas.
- Uso como agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Etiquetas think: no consta que el modelo utilice etiquetas think en la informacion disponible.

## Casos de uso

- Chat local en hardware de consumo: usar las cuantizaciones Q4_K_M o Q4_K_S procedentes de BF16 para ejecutar un modelo de ~28 B en una GPU de 24 GB, con un contexto moderado, mediante llama.cpp o Ollama. Es adecuado para prototipos de asistentes conversacionales sin conexion a internet.
- Evaluacion de calidad frente a cuantizacion: comparar la respuesta de la variante Q6_K con la de IQ2_XXS o IQ3_XXS para medir la degradacion introducida por cuantizacion en tareas concretas (resumen, generacion creativa, QA), dado que el repositorio cubre todo el rango.
- Despliegue en Inference Endpoints o servidores compatibles con la API de OpenAI: la etiqueta `endpoints_compatible` permite servir los GGUF a traves de herramientas como llama-cpp-python o vLLM con soporte GGUF, para integrar el modelo en una pipeline interna de atencion al cliente o clasificacion.
- Generacion de texto en produccion editorial: usar el nivel Q5_K_M o Q6_K como modelo de redaccion asistida o resumen en un servidor pequeno, siempre que se verifique la licencia antes de un uso comercial.
- Educacion e investigacion: servir el modelo en un entorno de laboratorio para estudiar como la cuantizacion imatrix conserva o pierde capacidades en tareas de razonamiento, comparando versiones Q2/Q3/Q4.
- Anonimato/offline: desplegar en una estacion de trabajo aislada para tareas sensibles donde no se permite enviar datos a APIs en la nube, aprovechando que el formato GGUF permite ejecucion sin conexion.
- ASR/vision: no se ha confirmado soporte de vision ni audio en la informacion disponible, por lo que estos casos no se recomiendan sin verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, orientativa segun cuantizacion y sin datos medidos del autor:
  - GGUF Q2_K/IQ1/IQ2: por debajo de 10 GB aproximadamente.
  - GGUF Q3_K_M: aproximadamente 12-14 GB.
  - GGUF Q4_K_M: aproximadamente 16-18 GB.
  - GGUF Q5_K_M: aproximadamente 19-21 GB.
  - GGUF Q6_K: aproximadamente 22-24 GB.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para Q5/Q6 con contexto largo; L40S/RTX A6000 con 48 GB como opcion profesional intermedia.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) con Q4_K_M/Q5_K_M y contexto moderado; en RTX 4080/3080 (16 GB) solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, llama-cpp-python y servidores compatibles con la API de OpenAI. vLLM tiene soporte GGUF experimental; TGI no soporta GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles. No hay medidas publicadas por el autor.
- Ejecucion en CPU: posible con llama.cpp, pero el modelo de ~28 B resultara lento en CPU convencional; se recomienda al menos GPU con offload parcial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-i1-GGUF | ~27,85 B | no disponible | no disponible | no disponible | GGUF, 0 descargas |
| SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16 | ~27,85 B | no disponible | no disponible | no disponible | BF16 (repo origen) |
| Otros GGUF de ~30 B (Mistral, Qwen, Llama) | ~30 B | 32k-128k | publicados | Apache/MIT/Llama | muy alta |
| Qwen2.5-32B-Instruct-GGUF (referencia de categoria) | ~32,8 B | 128k | publicados | Apache 2.0 | muy alta |

La comparativa detallada con modelos de la misma categoria no se ha podido elaborar con datos del modelo analizado porque no se dispone de resultados de benchmarks ni de especificaciones de arquitectura en la informacion proporcionada. Las filas de Qwen o Mistral son solo referencias externas a la ficha y no se han verificado contra fuentes catalogadas aqui.

## Limitaciones y advertencias

- Licencia no disponible: no existe declaracion de licencia en la ficha, lo que impide recomendar su uso comercial o en produccion sin consultar al autor del modelo origen.
- Modelo cuantizado: las variantes IQ2/IQ3 pueden degradar significativamente la calidad respecto al BF16 de origen; no se han publicado evaluaciones de perdida de rendimiento.
- Alucinacion: cualquier modelo generativo de esta escala puede alucinar; no se documenta ninguna mitigacion en la ficha.
- Sesgos: no se dispone de evaluacion de sesgos; el dataset de entrenamiento es desconocido.
- Idiomas: no se declara cobertura; no se garantiza buen rendimiento en castellano u otros idiomas sin pruebas.
- Contexto: longitud no documentada; no se recomienda asumir 32k o superior.
- Reputacion y soporte: el repositorio tiene 0 descargas y 0 likes y fue creado el 24 de diciembre de 2026, por lo que no hay evidencia de uso comunitario ni soporte activo.
- Compatibilidad: las etiquetas `endpoints_compatible` e `imatrix` son los unicos indicios de soporte; no se garantiza compatibilidad con un template de chat concreto.
- Fecha: la fecha de creacion (2026-12-24) y el modelo base ("1.5-30B") no corresponden a modelos publicados en bases de conocimiento estandar, lo que sugiere un estado muy temprano o experimental.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16-i1-GGUF
- Repositorio origen (BF16): https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16
- Herramienta de cuantizacion (llama.cpp): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs, demos ni repos adicionales en la busqueda web.
