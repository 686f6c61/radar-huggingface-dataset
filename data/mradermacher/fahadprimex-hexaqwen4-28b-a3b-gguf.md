# mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-GGUF

## Resumen

FahadPrimeX-HexaQwen4-28B-A3B-GGUF es una cuantizacion estatica en formato GGUF del modelo FahadPrimeX-HexaQwen4-28B-A3B, publicada por el usuario mradermacher. El repositorio contiene unicamente los pesos cuantizados derivados del modelo original; no incluye informacion adicional sobre el entrenamiento, la arquitectura interna ni el proceso de desarrollo del modelo base. El nombre sugiere una arquitectura de mezcla de expertos (MoE) con 28B parametros totales y 3B activos, aunque los datos verificables del repositorio no confirman esa interpretacion.

El dato objetivo disponible es el recuento de parametros en safetensors: 446.571.248 parametros, muy alejado de los 28B que sugiere el nombre del modelo. Esta discrepancia impide validar las caracteristicas tecnicas del modelo a partir de la informacion proporcionada. El repositorio tiene un tamano de 1,5 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia de esta ficha es limitada: se trata de una publicacion reciente (diciembre de 2026) sin documentacion, sin licencia declarada y sin resultados de evaluacion. Se recomienda tratar cualquier dato no verificado como no disponible y consultar el modelo base antes de considerar su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 446.571.248 (segun safetensors); el nombre indica 28B, no verificado |
| Parametros activos | no disponible (el nombre indica A3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q4_K_S, Q2_K, Q8_0, Q6_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base. El nombre "HexaQwen4-28B-A3B" sugiere una variante derivada de la familia Qwen con posible estructura de mezcla de expertos y 3B parametros activos, pero esta interpretacion no esta respaldada por la model card ni por los metadatos del repositorio. El recuento de parametros en safetensors (446 millones) contradice abiertamente la cifra de 28B indicada en el nombre, lo que impide confirmar la arquitectura real.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card solo documenta el proceso de cuantizacion estatica (convert_type: hf, quantize_version: 2) y la lista de variantes GGUF generadas a partir del modelo base FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B.

## Capacidades

- Generacion de texto: no confirmada por documentacion del autor.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

La unica capacidad verificable es la de ejecucion en formato GGUF mediante herramientas compatibles con llama.cpp y derivados.

## Casos de uso

- Inferencia local en CPU o GPU de gama baja: las cuantizaciones Q2_K y Q3_K_S permiten ejecutar el modelo en equipos con recursos limitados, siempre que se valide previamente su calidad.
- Pruebas de concepto con llama.cpp: el formato GGUF es directamente compatible con llama.cpp, Ollama y otros runners, lo que facilita experimentar con el modelo en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece hasta doce variantes (desde Q2_K hasta x-f16), lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Despliegue en entornos con restricciones de memoria: las variantes de 4 y 5 bits (Q4_K_M, Q5_K_M) ofrecen un equilibrio habitual entre tamano y fidelidad para prototipos.
- Investigacion sobre modelos derivados: util para estudiar el ecosistema de fine-tunes y cuantizaciones de la familia Qwen, comparando comportamiento entre variantes.
- Integracion en pipelines de generacion de texto offline: al no requerir conexion a servicios en la nube, puede emplearse en entornos aislados, previa validacion de la licencia.

En todos los casos, la ausencia de documentacion y de evaluacion publica obliga a realizar una validacion propia antes de cualquier uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El tamano del repo (1,5 GB) sugiere que las cuantizaciones de menor bit podrian caber en GPUs consumer con 4-6 GB de VRAM, pero no hay confirmacion oficial.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable para las variantes de 2 a 4 bits, sin confirmar.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre el modelo base ni sobre alternativas comparables dentro de la misma categoria para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Discrepancia critica entre el nombre del modelo (28B) y el recuento real de parametros en safetensors (446M): debe verificarse antes de cualquier uso.
- Ausencia total de model card descriptiva: no hay informacion sobre entrenamiento, datos, alineacion ni evaluacion.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribucion.
- Idiomas soportados no documentados: riesgo de comportamiento deficiente fuera del idioma de entrenamiento, que se desconoce.
- Riesgo elevado de alucinacion y comportamiento impredecible al no existir evaluacion publica.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad respecto al modelo original.
- No se debe asumir que las etiquetas del nombre (HexaQwen4, 28B, A3B) describan fielmente la arquitectura real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-GGUF
- Modelo base: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B
