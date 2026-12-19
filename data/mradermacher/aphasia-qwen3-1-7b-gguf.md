# mradermacher/aphasia-qwen3-1.7b-GGUF

## Resumen

`mradermacher/aphasia-qwen3-1.7b-GGUF` es una coleccion de cuantizaciones GGUF generadas de forma estatica a partir del modelo base `hongyue0721/aphasia-qwen3-1.7b`, alojado en Hugging Face. El autor de la conversion, mradermacher, es conocido por publicar versiones GGUF de modelos open source para su uso con llama.cpp y derivados (Ollama, LM Studio, text-generation-webui). El modelo original parte de Qwen3-1.7B, un transformer denso de 1.700 millones de parametros de la familia Qwen3 de Alibaba.

El repositorio no aporta model card propia: el README se limita a indicar que se trata de cuantizaciones estaticas del modelo base y a listar los formatos generados. No hay informacion sobre el proceso de ajuste (fine-tuning) que da lugar al sufijo "aphasia", ni sobre el dataset utilizado, ni sobre la licencia o los idiomas soportados. Por el nombre, cabe inferir que se trata de un ajuste orientado a tareas relacionadas con la afasia, pero no hay documentacion que lo confirme.

Su relevancia practica es la de cualquier GGUF de un modelo de 1,7B: permite ejecutar el modelo en CPU o en GPU de gama baja con cuantizaciones desde Q2_K hasta F16, lo que facilita el despliegue local en entornos con recursos limitados. Ahora bien, al no existir informacion tecnica del ajuste, la ficha debe leerse como una descripcion del contenedor de pesos y de la familia Qwen3 subyacente, no como una evaluacion del modelo ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3; el repositorio no detalla la configuracion del ajuste) |
| Parametros totales | 1.7B (segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, `quantize_version: 2`, `output_tensor_quantised: 1`) |

## Arquitectura y entrenamiento

El repositorio solo contiene pesos GGUF derivados de `hongyue0721/aphasia-qwen3-1.7b`. La arquitectura subyacente corresponde a la familia Qwen3 de 1,7B, un transformer denso con atencion estandar; no hay informacion en la model card sobre el numero de capas, dimensiones, cabezas de atencion ni sobre si el ajuste introduce modificaciones estructurales.

No se documenta el proceso de entrenamiento del modelo base ajustado: ni el numero de tokens de ajuste, ni la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se describen innovaciones tecnicas especificas del ajuste. La unica informacion tecnica disponible es la relativa al proceso de cuantizacion: se generaron doce variantes GGUF con `quantize_version: 2` y cuantizacion estatica de tensores de salida, lo que indica un pipeline estandar de conversion desde el formato Hugging Face (`convert_type: hf`).

## Capacidades

- Generacion de texto autoregresiva en el idioma o idiomas del modelo base (no documentados).
- Razonamiento y generacion de codigo heredados de la familia Qwen3, en la medida en que el ajuste no los haya degradado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible. El repositorio no incluye proyector multimodal (`skip_mmproj` vacio, sin ficheros mmproj listados).
- Ajuste especifico para tareas de afasia: inferido del nombre del modelo, sin documentacion que lo respalde.

## Casos de uso

- Despliegue local en equipos sin GPU dedicada: las cuantizaciones Q2_K a Q4_K_M permiten ejecutar el modelo en CPU con llama.cpp u Ollama, ocupando entre aproximadamente 1 y 3 GB de RAM, lo que lo hace viable en portatiles y mini-PC.
- Prototipado rapido de aplicaciones de texto en castellano o en los idiomas del modelo base: al ser un modelo de 1,7B, la latencia en generacion es baja en GPU consumer, adecuada para pruebas de concepto de chatbots o asistentes.
- Evaluacion de modelos ajustados para afasia: si el ajuste responde al nombre, puede emplearse como base para experimentos de comunicacion asistida, si bien no hay documentacion que valide su calidad en esa tarea.
- Integracion en pipelines de generacion de texto con requisitos de memoria estrictos: las variantes Q4_K_M y Q5_K_M ofrecen un compromiso razonable entre calidad y huella de memoria para entornos embebidos.
- Generacion de codigo en herramientas de desarrollo local: el modelo base Qwen3-1.7B tiene capacidades de codigo, por lo que las cuantizaciones Q6_K o Q8_0 pueden usarse en asistentes de autocompletado locales.
- Filtrado y clasificacion de texto en lote: la baja huella de memoria permite ejecutar varias instancias en paralelo en una sola GPU, aunque el rendimiento real no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y modelo de 1,7B):
  - Q2_K: ~0,9-1,1 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~1,1-1,5 GB
  - Q4_K_S / Q4_K_M: ~1,3-1,7 GB
  - Q5_K_S / Q5_K_M: ~1,5-2,0 GB
  - Q6_K: ~1,7-2,2 GB
  - Q8_0: ~2,1-2,5 GB
  - F16: ~3,4-3,8 GB
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones Q4-Q8; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas para este tamano. En CPU, funciona con 2-4 GB de RAM libre.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) con cuantizacion Q4 o inferior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/aphasia-qwen3-1.7b-GGUF | 1.7B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | Apache 2.0 (segun la familia Qwen3) | safetensors, GGUF | Hugging Face |
| hongyue0721/aphasia-qwen3-1.7b | 1.7B | no disponible | no disponible | safetensors | Hugging Face |
| Llama 3.2 1B | 1.2B | 128K (segun documentacion publica de Meta) | Llama Community License | safetensors, GGUF | Hugging Face |

La comparativa con Qwen3-1.7B y con el modelo base ajustado es la mas directa: este repositorio es una conversion GGUF del segundo. Frente a Llama 3.2 1B, el modelo Qwen3-1.7B tiene mas parametros y, presumiblemente, mayor capacidad, aunque no hay benchmarks publicados en esta ficha para respaldar la comparacion.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre licencia, idiomas, dataset de entrenamiento ni evaluacion. Esto impide verificar el uso comercial permitido.
- Riesgo de alucinacion: inherente a los modelos de 1,7B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La cuantizacion Q2_K degrada notablemente la calidad; no se recomienda para produccion.
- El ajuste "aphasia" no esta documentado: no hay evidencia de que el modelo sea adecuado para aplicaciones clinicas o de comunicacion asistida, y no debe usarse en contextos sanitarios sin validacion externa.
- Riesgo de sesgos: no evaluado; los modelos pequenos de la familia Qwen3 pueden presentar sesgos linguisticos y culturales derivados de sus datos de entrenamiento.
- Al ser una conversion de terceros, no hay garantia de que los pesos coincidan exactamente con el modelo original; se recomienda verificar el hash de los ficheros.
- Restricciones de licencia: desconocidas; antes de cualquier uso comercial debe consultarse la licencia del modelo base `hongyue0721/aphasia-qwen3-1.7b` y la de Qwen3-1.7B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/aphasia-qwen3-1.7b-GGUF
- Modelo base ajustado: https://huggingface.co/hongyue0721/aphasia-qwen3-1.7b
- Familia Qwen3 (modelo original): https://huggingface.co/Qwen/Qwen3-1.7B
