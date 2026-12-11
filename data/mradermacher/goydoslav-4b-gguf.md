# mradermacher/Goydoslav-4B-GGUF

## Resumen

Goydoslav-4B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Goydoslav-4B, desarrollado originalmente por FVLabs y convertido a GGUF por el usuario mradermacher. El repositorio no incluye informacion sustantiva sobre el modelo base: la model card se limita a una nota de conversion y a la lista de cuantizaciones generadas, sin describir arquitectura, datos de entrenamiento ni capacidades.

El modelo base, a juzgar por su nombre, tiene aproximadamente 4.000 millones de parametros, pero no se dispone de datos verificables sobre su arquitectura (transformer denso, MoE u otra), su longitud de contexto, sus idiomas de entrenamiento o su licencia. La fecha de creacion del repositorio (diciembre de 2026) es el unico dato temporal disponible.

La relevancia de esta ficha es limitada: se trata de un artefacto de conversion, no de un lanzamiento de modelo. Su utilidad practica depende enteramente de las caracteristicas del modelo original FVLabs/Goydoslav-4B, que no se han podido verificar con la informacion proporcionada. Cualquier evaluacion seria requeriria consultar el repositorio del modelo base y su documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 4B (inferido del nombre, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base, presumiblemente) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo Goydoslav-4B. La model card del repositorio GGUF no describe si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura hibrida o cualquier otra variante. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similares.

La unica informacion tecnica verificable es el proceso de conversion: los metadatos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere una conversion desde pesos en formato Hugging Face a GGUF mediante la herramienta de cuantizacion estandar (probablemente llama.cpp). Se han generado doce variantes de cuantizacion, desde Q2_K hasta Q8_0 y x-f16, lo que cubre un rango amplio de compromisos entre tamano y calidad.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- No hay confirmacion de soporte de generacion de codigo, matematicas, vision o audio.
- No hay confirmacion de soporte de tool calling o function calling.
- No hay confirmacion de capacidades de agente o razonamiento multi-paso.
- No hay confirmacion de capacidades multilingues ni de un modo de razonamiento explicito.
- La unica capacidad verificable es la de inferencia en formato GGUF mediante runtimes compatibles (llama.cpp y derivados).

## Casos de uso

- Evaluacion local en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten probar el modelo en GPUs con 8-12 GB de VRAM, util para experimentacion preliminar antes de decidir si merece la pena adoptarlo.
- Despliegue en CPU: las variantes Q3 y Q4 son adecuadas para inferencia en CPU mediante llama.cpp en entornos sin GPU, aunque el rendimiento y la calidad no estan verificados.
- Pruebas comparativas de cuantizacion: el repositorio ofrece doce variantes del mismo modelo, lo que facilita medir la degradacion de calidad segun el nivel de cuantizacion en una tarea concreta.
- Integracion en prototipos con Ollama o LM Studio: al ser GGUF, puede importarse directamente en estas herramientas para pruebas de concepto rapidas.
- Filtrado o clasificacion de texto en local: si el modelo base resulta competente en tareas de comprension, las variantes Q4 permiten ejecutarlo en estaciones de trabajo sin enviar datos a la nube.
- Base para fine-tuning o destilacion: los pesos del modelo original (no los GGUF) podrian servir como punto de partida, aunque no hay evidencia de que el modelo base este pensado para ello.

En todos los casos, la idoneidad real depende de caracteristicas del modelo base que no se han podido verificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (asumiendo 4B parametros, no confirmado):
  - Q2_K: aproximadamente 2,5-3 GB.
  - Q3_K_M: aproximadamente 3-3,5 GB.
  - Q4_K_M: aproximadamente 3,5-4,5 GB.
  - Q5_K_M: aproximadamente 4,5-5,5 GB.
  - Q6_K: aproximadamente 5,5-6,5 GB.
  - Q8_0: aproximadamente 7-8 GB.
  - x-f16: aproximadamente 8-9 GB.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamano, una RTX 3060 de 12 GB o superior deberia cubrir las variantes Q4 y Q5; una RTX 4090 o A100 permitiria ejecutar x-f16 con holgura.
- Cabe en GPU de consumo: probablemente si, en modelos con 8 GB o mas de VRAM para cuantizaciones Q4 y Q5, aunque no esta verificado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa generalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre el rendimiento del modelo base ni de modelos comparables de FVLabs, por lo que no es posible establecer una comparativa rigurosa con alternativas de tamano similar (por ejemplo, Llama 3.2 3B, Qwen2.5 3B o Phi-3.5-mini) sin datos de benchmarks.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card sustantiva, ni licencia, ni idiomas declarados, lo que impide evaluar su idoneidad para produccion.
- Licencia desconocida: no se puede confirmar si el uso comercial esta permitido. Adoptarlo en un producto sin verificar la licencia del modelo base es un riesgo legal.
- Sesgos y alucinaciones: no documentados, pero previsibles en cualquier modelo de lenguaje; sin informacion de entrenamiento no se pueden anticipar sesgos especificos.
- Calidad no verificada: no hay benchmarks ni evaluaciones de terceros que respalden el rendimiento del modelo.
- Riesgo de cuantizacion: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad en modelos pequenos; se recomienda Q4_K_M o superior para uso real.
- Fecha de creacion inusual (diciembre de 2026): conviene verificar la procedencia y el estado del repositorio antes de confiar en el.
- Sin soporte comunitario: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de encontrar soluciones a problemas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Goydoslav-4B-GGUF
- Modelo base: https://huggingface.co/FVLabs/Goydoslav-4B
