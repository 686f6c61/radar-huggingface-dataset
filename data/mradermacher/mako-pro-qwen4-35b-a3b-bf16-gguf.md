# mradermacher/Mako-Pro-Qwen4-35B-A3B-BF16-GGUF

## Resumen

Mako-Pro-Qwen4-35B-A3B-BF16-GGUF es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo base SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16. El nombre indica una arquitectura Qwen de tipo mixture-of-experts (MoE) con aproximadamente 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, cifra que no coincide con la nomenclatura del nombre y que conviene verificar contra el modelo original.

El modelo esta orientado a uso conversacional (etiqueta "conversational" y "endpoints_compatible") y se distribuye en formato GGUF para inferencia local con llama.cpp y derivados. La relevancia de este repositorio es practica: ofrece variantes cuantizadas (desde x-f16 hasta Q2_K, pasando por Q3_K, Q4_K, Q5_K, Q6_K, Q8_0 e IQ4_XS) que permiten ejecutar un modelo MoE de gran tamano total en hardware de consumo, aprovechando que solo se activa una fraccion pequena de parametros por token.

No hay informacion publica en la ficha sobre licencia, idiomas, pipeline ni resultados de evaluacion del modelo base, por lo que los datos tecnicos se limitan a lo que aparece en los metadatos del repositorio y en las etiquetas de cuantizacion de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixture-of-experts (MoE), segun la nomenclatura "A3B" del nombre; detalles no disponibles |
| Parametros totales | 35B segun el nombre del modelo; 56.376.690.560 segun metadatos del Hub (dato discrepante, no verificado) |
| Parametros activos | Aproximadamente 3B segun la nomenclatura "A3B" |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2, convert_type hf, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura mas alla de lo que sugiere el nombre: un modelo Qwen de cuarta generacion (o sucesor) con arquitectura MoE de aproximadamente 35B parametros totales y 3B activos. No se detallan el numero de capas, el numero de expertos, la dimension del modelo ni el mecanismo de enrutamiento. Tampoco hay datos sobre el dataset de entrenamiento, el numero de tokens procesados, ni si se aplicaron tecnicas de RLHF, DPO o post-entrenamiento adicional.

El repositorio en si no entrena el modelo: es un conjunto de cuantizaciones GGUF estaticas generadas por mradermacher a partir del checkpoint BF16 de SharkQuant. Los metadatos de la model card indican que las conversiones se realizaron con quantize_version 2 y convert_type hf, lo que sugiere un flujo estandar de conversion desde pesos Hugging Face a GGUF mediante herramientas de llama.cpp. No se indica si se preservo el proyector multimodal (el campo skip_mmproj aparece vacio).

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible"), lo que sugiere integracion con servidores compatibles con API estilo OpenAI.
- Ejecucion local en formato GGUF mediante llama.cpp y derivados (Ollama, LM Studio, text-generation-webui, etc.).
- Capacidad de razonamiento y codigo: no confirmada en la informacion disponible, aunque es esperable en modelos Qwen; no se puede afirmar sin datos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (thinking), vision o audio: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las variantes Q4_K_M e IQ4_XS permiten ejecutar un MoE de 35B totales en GPUs de 24 GB (RTX 3090, RTX 4090) o incluso en configuraciones con RAM del sistema, ya que solo se activan ~3B parametros por token.
- Despliegue en servidores sin GPU dedicada: las cuantizaciones Q3_K_S y Q2_K reducen el peso a un rango manejable para CPU con llama.cpp, util para prototipos y entornos de desarrollo.
- Chat conversacional autoalojado: la etiqueta "conversational" y el formato GGUF permiten montar un asistente conversacional con Ollama o text-generation-webui sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo, lo que facilita medir el impacto de la cuantizacion en calidad y velocidad para elegir el punto de equilibrio adecuado.
- Integracion en pipelines compatibles con endpoints: la etiqueta "endpoints_compatible" sugiere que el modelo puede servirse a traves de servidores con API compatible con OpenAI, facilitando su uso en aplicaciones existentes.
- Experimentacion en investigacion: util para estudiar el comportamiento de modelos MoE cuantizados en tareas de generacion de texto, siempre que se verifique la licencia del modelo base antes de publicar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del repo de 62,3 GB para todas las variantes y el tamano del modelo base):
  - x-f16: aproximadamente 70 GB en disco/VRAM si se carga completo; no cabe en GPU de consumo.
  - Q8_0: aproximadamente 35-40 GB.
  - Q6_K: aproximadamente 28-32 GB.
  - Q5_K_M: aproximadamente 24-27 GB.
  - Q4_K_M: aproximadamente 20-22 GB.
  - IQ4_XS: aproximadamente 18-20 GB.
  - Q3_K_M: aproximadamente 15-17 GB.
  - Q2_K: aproximadamente 12-14 GB.
  - Estas cifras son estimaciones basadas en el tamano tipico de cuantizacion para un modelo de ~35B parametros; no estan confirmadas en la informacion disponible.
- GPU recomendadas: para las variantes Q4 y superiores, GPUs de 24 GB o mas (RTX 3090, RTX 4090, A6000); para Q8_0 y x-f16, A100 40/80 GB o H100. Las variantes Q2_K y Q3_K pueden ejecutarse en GPUs de 12-16 GB o en CPU con RAM suficiente.
- Cabe en GPU de consumo: si, en variantes Q2_K a Q4_K_M con GPUs de 12-24 GB; las variantes de mayor precision requieren hardware profesional.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, servidores compatibles con endpoints (etiqueta "endpoints_compatible"). No se menciona soporte explicito de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, se podria comparar con otros modelos MoE de rango similar (por ejemplo, familias Qwen MoE de ~30B totales con ~3B activos), pero no hay informacion en la ficha que permita confirmar parametros, contexto, licencia ni resultados de benchmarks de este modelo concreto.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B-BF16-GGUF | 35B (segun nombre) / 56,4B (segun metadatos Hub) | ~3B (segun nombre) | No disponible | No disponible | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: el nombre indica 35B y los metadatos del Hub reportan 56.376.690.560 parametros. Es necesario verificar el modelo base antes de asumir requisitos de hardware.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Debe consultarse la licencia del modelo original SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16 antes de cualquier despliegue en produccion.
- Idiomas no disponibles: se desconoce el soporte multilingue real.
- Contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar la longitud de contexto del modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos de evaluacion que permitan cuantificarlo.
- Sesgos conocidos: no disponibles.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la calidad respecto al checkpoint BF16; se recomienda validar en la tarea concreta antes de usar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- La model card no documenta el proceso de cuantizacion mas alla de los metadatos tecnicos (quantize_version 2, convert_type hf), por lo que no se detallan posibles perdidas de calidad por variante.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-BF16-GGUF
- Modelo base BF16: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
