# mradermacher/New-Dawn-26B-A4B-GGUF

## Resumen

New-Dawn-26B-A4B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo New-Dawn-26B-A4B, un modelo de lenguaje de tipo mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos por token, segun se desprende del sufijo A4B del nombre y del recuento de parametros publicado en los metadatos del Hub (25.971.339.550). El modelo original fue creado por Sorihon, aparentemente mediante tecnicas de fusion de modelos (mergekit), y esta cuantizacion la publica mradermacher, un autor conocido por generar versiones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de ~26B con activacion dispersa en hardware de consumo: al activar solo una fraccion de los parametros, el coste computacional por token se aproxima al de un modelo de ~4B, mientras que la calidad potencialmente se acerca a la de un modelo denso de mayor tamano. La cuantizacion GGUF permite desplegar el modelo en CPU, GPU consumer y configuraciones mixtas mediante llama.cpp, Ollama o LM Studio.

No obstante, la informacion disponible es limitada: la model card del repositorio GGUF no documenta la arquitectura exacta, la longitud de contexto, los idiomas, la licencia ni el proceso de entrenamiento del modelo base, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del sufijo A4B y del recuento de parametros; detalles internos no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; versiones i1 (imatrix/weighted) en repositorio separado |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); modelo base en formato transformers/Hugging Face |
| Tamano del repositorio | 187,7 GB (incluye todas las cuantizaciones) |
| Modelo base | Sorihon/New-Dawn-26B-A4B |
| Creador de la cuantizacion | mradermacher |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura del modelo base. Los metadatos indican que el modelo original (Sorihon/New-Dawn-26B-A4B) fue producido mediante mergekit, una herramienta de fusion de modelos, y que el resultado es un modelo de tipo mezcla de expertos con ~26B parametros totales y ~4B activos por token (inferido del sufijo A4B). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

La cuantizacion GGUF se ha generado con el flujo habitual de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf), ofreciendo un rango completo de cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de una variante IQ4_XS. El autor indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (New-Dawn-26B-A4B-i1-GGUF), que suelen ofrecer mejor calidad que las estaticas de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational` en los metadatos).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de ~26B, pero no documentadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles documentado; otros idiomas no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Inferencia local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (~17,3 GB) y Q5_K_M (~19,7 GB), el modelo puede ejecutarse en una GPU consumer de 24 GB (RTX 4090) o en configuraciones CPU+GPU con llama.cpp, ofreciendo un equilibrio entre calidad y requisitos de memoria.
- Asistente conversacional en ingles: el modelo esta etiquetado como conversacional y en ingles, por lo que es adecuado para chatbots de proposito general desplegados en local con Ollama o LM Studio, sin dependencia de APIs externas.
- Prototipado de aplicaciones con modelos MoE: al activar solo ~4B parametros por token, el modelo permite experimentar con arquitecturas dispersas en hardware modesto, midiendo latencia y calidad frente a modelos densos de ~7B.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local, puede integrarse en editores o pipelines internos donde no se permite enviar codigo a servicios en la nube (siempre que se valide su calidad en codigo, no documentada).
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite a investigadores medir el impacto de la cuantizacion (Q2_K a Q8_0) en perplejidad y calidad de generacion sobre una misma arquitectura MoE.
- Despliegue en servidores sin GPU: las cuantizaciones Q2_K (10,9 GB) y Q3_K_S (12,6 GB) permiten ejecutar el modelo en CPU con memoria RAM moderada, util para entornos de desarrollo o pruebas de concepto.
- Fine-tuning o experimentation con el modelo base: el modelo original en formato transformers (Sorihon/New-Dawn-26B-A4B) puede usarse para ajuste fino o investigacion, mientras que las versiones GGUF sirven para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K: ~10,9 GB
  - Q3_K_S: ~12,6 GB
  - Q3_K_M: ~13,7 GB
  - Q3_K_L: ~14,2 GB
  - IQ4_XS: ~14,6 GB
  - Q4_K_S: ~16,0 GB
  - Q4_K_M: ~17,3 GB
  - Q5_K_S: ~18,6 GB
  - Q5_K_M: ~19,7 GB
  - Q6_K: ~23,3 GB
  - Q8_0: ~27,7 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M o Q6_K; A100/H100 para Q8_0 o para mayor contexto; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) para Q4_K_S o IQ4_XS.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q6_K; en GPUs de 16 GB con Q4_K_S o IQ4_XS; en GPUs de 12 GB con Q2_K o Q3_K_S (con margen limitado para contexto).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI (no confirmado para esta arquitectura MoE).
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~4B parametros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, un modelo MoE de ~26B con ~4B activos es comparable en categoria a arquitecturas como Mixtral 8x7B (~47B totales, ~13B activos) o Qwen2-57B-A14B, pero no hay datos suficientes para establecer una comparativa rigurosa.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| New-Dawn-26B-A4B-GGUF | ~26B | ~4B (inferido) | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base (Sorihon/New-Dawn-26B-A4B) antes de usarlo en produccion.
- Idioma: solo se documenta ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion: no hay evaluaciones publicadas; al ser un modelo fusionado (mergekit), el comportamiento puede ser menos predecible que el de un modelo entrenado de forma estandar.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificar la configuracion del modelo base.
- Cuantizaciones de baja precision: Q2_K y Q3_K_S pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M como equilibrio "rapido y recomendado", y Q6_K/Q8_0 para maxima calidad.
- Modelo fusionado: al proceder de mergekit, no hay garantia de que las capacidades (tool calling, razonamiento multi-paso) esten al nivel de modelos entrenados especificamente para ello.
- Repositorio grande (187,7 GB): descargar el repositorio completo no es necesario; conviene descargar solo el archivo GGUF de la cuantizacion deseada.
- Sin datos de benchmarks: no se puede comparar objetivamente con alternativas sin evaluaciones propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/New-Dawn-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Dawn-26B-A4B
- Cuantizaciones i1 (imatrix/weighted): https://huggingface.co/mradermacher/New-Dawn-26B-A4B-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#New-Dawn-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
