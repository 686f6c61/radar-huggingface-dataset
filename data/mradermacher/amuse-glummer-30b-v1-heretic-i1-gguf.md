# mradermacher/Amuse-Glummer-30B-v1-heretic-i1-GGUF

## Resumen

Amuse-Glummer-30B-v1-heretic-i1-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base coder3101/Amuse-Glummer-30B-v1-heretic. Se trata, por tanto, de un repositorio de redistribucion de pesos cuantizados y no de un modelo entrenado desde cero: el trabajo tecnico consiste en aplicar cuantizacion con imatrix (importance matrix) para reducir el peso en disco y permitir inferencia en hardware de consumo mediante llama.cpp y derivados.

El modelo base apunta a un tamano nominal de 30B parametros, aunque los metadatos del Hub registran 6.661.408 parametros en los tensores, una discrepancia que no puede resolverse con la informacion disponible. El sufijo "heretic" sugiere que el modelo base ha sido modificado para reducir rechazos o comportamientos de alineacion restrictiva, pero no hay documentacion que lo confirme. No se dispone de informacion sobre arquitectura, contexto, licencia ni idiomas.

La relevancia practica de este repositorio es acotada: ofrece variantes de cuantizacion desde Q2_K hasta Q6_K, incluyendo formatos IQ (IQ1_S a IQ4_XS), lo que permite ejecutar el modelo en equipos con VRAM limitada. Sin embargo, el repositorio no tiene descargas ni likes registrados y el tamano declarado es 0.0 GB, lo que indica que los ficheros pueden no estar disponibles o que el repo esta vacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B nominales segun el nombre del modelo; los metadatos del Hub registran 6.661.408 parametros en los tensores (dato contradictorio, no verificable) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion con imatrix, quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base. El nombre "Amuse-Glummer-30B" sugiere un transformer de 30.000 millones de parametros, pero no hay datos sobre tipo de atencion, numero de capas, dimensiones ocultas, uso de MoE o mecanismos alternativos. Tampoco se documentan los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similar.

La unica informacion tecnica concreta corresponde al proceso de cuantizacion: el repo aplica cuantizacion con imatrix (matrices de importancia) sobre los pesos en formato Hugging Face convertidos a GGUF, con quantize_version 2 y output_tensor_quantised activado. El sufijo "i1" en el nombre del repositorio indica precisamente el uso de imatrix de primer nivel. El sufijo "heretic" del modelo base sugiere una modificacion de alineacion, pero no hay documentacion tecnica que describa el metodo.

## Capacidades

- Generacion de texto: capacidad esperada de cualquier modelo de lenguaje, no documentada en la model card.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Ejecucion local en equipos con VRAM limitada: las variantes Q2_K, IQ2_XXS e IQ2_M permiten cargar un modelo de tamano nominal 30B en GPUs de consumo o incluso en CPU con llama.cpp, a costa de una perdida de calidad significativa.
- Prototipado de pipelines de inferencia con llama.cpp: el formato GGUF es directamente consumible por llama.cpp, Ollama y servidores compatibles, lo que facilita pruebas de integracion sin infraestructura de GPU dedicada.
- Evaluacion comparativa de cuantizaciones: al ofrecer mas de veinte variantes del mismo modelo base, el repositorio permite medir el impacto de cada nivel de cuantizacion en perplejidad y calidad de generacion.
- Despliegue en entornos air-gapped: los ficheros GGUF son autocontenidos y no requieren descarga de dependencias en tiempo de ejecucion, lo que encaja en entornos con conectividad restringida.
- Investigacion sobre modelos con alineacion reducida: si el sufijo "heretic" confirma una modificacion de rechazos, el modelo puede usarse en estudios sobre comportamiento de modelos tras intervenciones de alineacion, siempre que la licencia lo permita.
- Servidores de inferencia ligeros: las variantes Q4_K_M y Q5_K_M son las mas habituales para servir el modelo con vLLM (con soporte GGUF experimental) o llama.cpp server en entornos de baja concurrencia.
- Benchmarking de hardware: las distintas cuantizaciones permiten medir throughput y latencia en diferentes GPUs para caracterizar el rendimiento de un modelo de 30B en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial. Como referencia orientativa para un modelo de 30B en GGUF, las cuantizaciones Q2_K rondarian los 10-12 GB, Q4_K_M los 18-20 GB y Q6_K los 25-27 GB, pero estos valores son estimaciones generales y no estan confirmados para este modelo.
- GPU recomendadas: no disponible. Por tamano nominal, un modelo de 30B en Q4_K_M requeriria GPUs con 24 GB o mas (RTX 3090, RTX 4090, A5000) o multiples GPUs.
- Cabe en GPU de consumo: las variantes Q2_K e IQ2_XXS podrian caber en GPUs de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti, RTX 4080) segun estimaciones generales, no confirmadas.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, servidores compatibles con GGUF. vLLM y TGI tienen soporte GGUF limitado o experimental.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre el modelo base ni sobre alternativas comparables en la misma categoria.

## Limitaciones y advertencias

- El repositorio registra 0 descargas, 0 likes y un tamano de 0.0 GB, lo que sugiere que los ficheros pueden no estar disponibles o que el repositorio esta vacio o incompleto.
- Los metadatos del Hub (6.661.408 parametros) contradicen el nombre del modelo (30B); no es posible determinar el tamano real con la informacion disponible.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial permitido. Es imprescindible verificar la licencia del modelo base coder3101/Amuse-Glummer-30B-v1-heretic antes de cualquier uso en produccion.
- El sufijo "heretic" indica una posible modificacion para reducir rechazos o restricciones de alineacion; esto puede implicar un mayor riesgo de generar contenido inapropiado o de incumplir politicas de uso.
- Las cuantizaciones de baja precision (Q2_K, IQ2_XXS, IQ2_XS) introducen degradacion notable en calidad de generacion; no son recomendables para tareas sensibles a la precision.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso que requieran ventanas largas.
- El proceso de cuantizacion con imatrix puede introducir diferencias de comportamiento respecto al modelo base original; no hay evaluacion publicada de dichas diferencias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-heretic-i1-GGUF
- Modelo base: https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
