# mradermacher/Mzansi-Qwen3.5-4B-GGUF

## Resumen

Mzansi-Qwen3.5-4B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Mzansi-Qwen3.5-4B, publicado por el usuario mradermacher. El modelo base, alojado por mrDayz, parte de la familia Qwen3.5 de Alibaba con 4.000 millones de parametros y ha sido adaptado bajo la denominacion "Mzansi", un termino que en sudafrica designa el dinero y que sugiere un ajuste orientado a contextos linguisticos o financieros locales. Esta publicacion no aporta informacion propia sobre el entrenamiento, los datos utilizados ni las capacidades del modelo: se limita a ofrecer los pesos convertidos a GGUF para su uso con llama.cpp y derivados.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion, no de un modelo original. Su interes practico reside en que permite ejecutar un modelo de 4B en hardware de consumo mediante cuantizaciones que van desde Q2_K hasta Q8_0, ademas de IQ4_XS y un volcado en F16. El repositorio no registra descargas ni interacciones en el momento de la consulta, lo que sugiere una publicacion reciente y sin validacion comunitaria.

La informacion disponible no permite confirmar la licencia, los idiomas soportados ni el pipeline declarado. Todo lo que sigue se basa en los metadatos del repositorio, en la lista de cuantizaciones publicada y en las convenciones habituales de la familia Qwen3.5, que se indican como tales y no como datos verificados del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5, presumiblemente transformer denso) |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no aplica (no hay indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el repositorio base emplea safetensors en formato Hugging Face |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en los metadatos disponibles. Por la nomenclatura (Qwen3.5-4B) se infiere que se trata de un transformer denso de 4.000 millones de parametros, pero no hay confirmacion en la model card. El repositorio de cuantizacion no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO en el modelo Mzansi.

Lo unico verificable es el proceso de cuantizacion: los comentarios internos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma una conversion desde pesos Hugging Face a GGUF con cuantizacion por tensor. El campo `skip_mmproj: 1` sugiere que no se ha incluido el proyector multimodal en el paquete, por lo que las cuantizaciones serian solo de texto aunque el modelo base tuviera capacidad de vision. No hay innovaciones tecnicas documentadas (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto: capacidad basica esperada de un modelo de 4B, sin confirmacion documentada por el autor.
- Razonamiento y matematicas: no disponible; no hay evaluaciones publicadas.
- Generacion de codigo: no disponible; no hay evaluaciones publicadas.
- Vision: no disponible; el flag `skip_mmproj` indica que el proyector multimodal no se incluye en este repositorio.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Modo thinking: no disponible; no se menciona en la model card.
- Capacidad de ajuste "Mzansi": no documentada; se desconoce que datos o dominio cubre la adaptacion.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de 4B en GPUs de consumo con 8-12 GB de VRAM, util para pruebas offline sin dependencia de API.
- Prototipado rapido con llama.cpp u Ollama: el formato GGUF es directamente compatible con estas herramientas, lo que facilita iterar sobre prompts y flujos antes de comprometerse con un modelo mayor.
- Evaluacion comparativa de cuantizaciones: al ofrecer doce variantes, el repositorio sirve para medir la degradacion de calidad entre Q2_K y Q8_0 en una tarea concreta antes de fijar una configuracion de produccion.
- Experimentacion con modelos ajustados de nicho: si el ajuste Mzansi cubre un dominio especifico (posiblemente financiero o linguistico sudafricano), estas cuantizaciones permiten probarlo sin descargar los pesos completos en F16.
- Educacion e investigacion: un modelo de 4B cuantizado es adecuado para demostraciones en aula o laboratorio con hardware limitado.
- Integracion en aplicaciones de escritorio: el tamano reducido de Q4_K_S o Q3_K_M permite empaquetar el modelo dentro de aplicaciones locales con requisitos de disco moderados.

En todos los casos, la idoneidad depende de capacidades que el autor no ha documentado; deben validarse empiricamente antes de un uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, para un modelo denso de 4B en GGUF):
  - Q2_K: en torno a 2-3 GB.
  - Q3_K_M: en torno a 2,5-3,5 GB.
  - Q4_K_M: en torno a 3-4 GB.
  - Q5_K_M: en torno a 3,5-4,5 GB.
  - Q6_K: en torno a 4-5 GB.
  - Q8_0: en torno a 5-6 GB.
  - F16: en torno a 8-9 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para cuantizaciones Q4-Q5; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 o H100 para mayor throughput. Las cuantizaciones Q2-Q3 pueden ejecutarse en GPUs de 4 GB o incluso en CPU.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas para Q4_K_M; las variantes Q2_K y Q3_K_S caben en 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento del modelo base ni de sus alternativas en la informacion proporcionada, por lo que cualquier comparacion cuantitativa seria especulativa. Como referencia cualitativa, un modelo denso de 4B en GGUF compite en la misma franja de hardware que otras familias de 3-4B cuantizadas, pero sin benchmarks no es posible establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card descriptiva, ni licencia, ni idiomas declarados, ni evaluaciones. El uso en produccion requiere validacion propia.
- Licencia desconocida: al no declararse, no se puede confirmar si el uso comercial esta permitido. Debe consultarse el repositorio base (mrDayz/Mzansi-Qwen3.5-4B) y, en ultima instancia, la licencia de Qwen3.5 de Alibaba.
- Riesgo de alucinacion: inherente a los modelos de 4B; sin datos de alineacion, el riesgo es mayor.
- Perdida de calidad por cuantizacion: las variantes Q2_K y Q3_K_S degradan notablemente la coherencia en modelos pequenos; se recomienda Q4_K_M o superior para uso serio.
- Sin proyector multimodal: el flag `skip_mmproj: 1` implica que estas cuantizaciones no cubren vision aunque el modelo base la tuviera.
- Sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta; no hay evidencia de que las cuantizaciones hayan sido probadas.
- Sesgos: no documentados; dependen del dataset de entrenamiento del modelo base y del ajuste Mzansi, ambos desconocidos.
- Fecha de publicacion futura en los metadatos (2026-12-04): conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-4B
- Familia Qwen (referencia del modelo original): https://huggingface.co/Qwen
