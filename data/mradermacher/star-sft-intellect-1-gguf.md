# mradermacher/star-sft-intellect-1-GGUF

## Resumen

`mradermacher/star-sft-intellect-1-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF del modelo `neginashz/star-sft-intellect-1`, publicado por el usuario mradermacher el 23 de diciembre de 2024. No se trata de un modelo entrenado desde cero, sino de una conversión a GGUF del modelo base para facilitar su ejecución en entornos con recursos limitados mediante llama.cpp y derivados (Ollama, LM Studio, etc.).

El modelo base cuenta con 10.211.389.440 parámetros según los metadatos del Hub (aproximadamente 10,2 mil millones), lo que lo sitúa en la categoría de modelos de ~10B. La información disponible sobre arquitectura, datos de entrenamiento, contexto y capacidades es muy escasa: la model card del repositorio de cuantización únicamente documenta el proceso de cuantización y los ficheros disponibles.

Su relevancia práctica radica en que permite ejecutar un modelo de ~10B en GPUs de consumo (por ejemplo, con la cuantización Q4_K_M de 6,3 GB) sin necesidad de infraestructura de datacenter, aunque la falta de documentación del modelo base limita seriamente su evaluación para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformers, segun metadatos del Hub) |
| Parametros totales | 10.211.389.440 (~10,2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas del modelo base en formato Hugging Face) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base `neginashz/star-sft-intellect-1` en la informacion disponible. Los metadatos del Hub indican que el modelo original usa la libreria `transformers` y tiene 10.211.389.440 parametros, pero no se especifica si emplea un transformer denso estandar, atencion lineal, arquitectura hibrida u otra variante. El sufijo "sft" en el nombre sugiere un ajuste fino supervisado (supervised fine-tuning), aunque no hay documentacion que lo confirme.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa. La model card del repositorio de cuantizacion se limita a describir el proceso de conversion a GGUF: cuantizaciones estaticas generadas con `quantize_version: 2` y `output_tensor_quantised: 1`, con conversion de tipo `hf`. Existe un repositorio hermano con cuantizaciones ponderadas/imatrix (`mradermacher/star-sft-intellect-1-i1-GGUF`) que, segun el autor, suele ofrecer mejor calidad a tamanos similares.

## Capacidades

- Generacion de texto conversacional: los tags del Hub incluyen `conversational`, lo que indica que el modelo esta orientado a dialogos.
- Idiomas: unicamente ingles segun el campo `language` de la model card.
- Razonamiento, codigo, matematicas, vision, audio: no disponible (no hay informacion que confirme ni descarte estas capacidades).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el unico idioma declarado es ingles.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Ejecucion local de un modelo de ~10B en GPU de consumo: con la cuantizacion Q4_K_M (6,3 GB) el modelo cabe en tarjetas de 8 GB de VRAM, lo que permite desplegarlo en estaciones de trabajo sin GPU de datacenter para prototipado y pruebas.
- Chat conversacional en ingles en entornos sin conexion: el tag `conversational` sugiere uso como asistente de dialogo; la cuantizacion GGUF permite integrarlo en aplicaciones de escritorio con llama.cpp u Ollama.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes (desde Q2_K de 4,1 GB hasta f16 de 20,5 GB), lo que permite medir el impacto de la cuantizacion en la calidad de salida para este modelo concreto.
- Integracion en pipelines con endpoints compatibles: el tag `endpoints_compatible` indica compatibilidad con endpoints de tipo API, util para servir el modelo en infraestructura propia.
- Investigacion sobre modelos SFT de ~10B: el nombre "sft" sugiere un modelo ajustado con supervisión; puede servir como referencia en estudios sobre fine-tuning, siempre que se verifique la licencia del modelo base.
- Despliegue en CPU o entornos mixtos: las cuantizaciones de menor tamano (Q2_K, Q3_K_S) permiten inferencia en CPU con llama.cpp, aunque con degradacion de calidad esperable en cuantizaciones tan agresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF, mas overhead de contexto):
  - Q2_K (4,1 GB): ~5-6 GB de VRAM.
  - Q4_K_M (6,3 GB): ~7-8 GB de VRAM.
  - Q8_0 (11,0 GB): ~12-13 GB de VRAM.
  - f16 (20,5 GB): ~21-22 GB de VRAM.
- GPU recomendadas: no hay datos especificos del autor; por tamano, el modelo en Q4_K_M cabe en RTX 3060 12 GB, RTX 4070, RTX 4090; en Q8_0 o f16 requiere GPUs de 16-24 GB (RTX 4090, A5000, A6000) o A100/H100 para mayor margen y throughput.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M en tarjetas de 8-12 GB; Q6_K y Q8_0 en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en servidores de inferencia con API compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni caracteristicas del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria (~10B, ingles, conversacional). Como referencia estructural, el modelo comparte categoria de tamano con modelos de ~7-13B ampliamente documentados, pero no hay datos verificables para establecer comparaciones de calidad, contexto o licencia.

## Limitaciones y advertencias

- Documentacion muy escasa: no hay model card del modelo base en la informacion disponible; se desconocen arquitectura, datos de entrenamiento, contexto y capacidades reales.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base `neginashz/star-sft-intellect-1` antes de cualquier uso en produccion.
- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad factual del modelo.
- Sesgos conocidos: no disponible.
- Cuantizaciones agresivas: Q2_K y Q3_K pueden degradar notablemente la calidad; el propio autor recomienda Q4_K_S/Q4_K_M como opciones rapidas y Q8_0 para mejor calidad.
- Popularidad muy baja: 149 descargas y 1 like en el momento de la consulta, lo que reduce la probabilidad de que existan reportes de la comunidad sobre su comportamiento.
- Repositorio de 91,0 GB: el conjunto completo de cuantizaciones ocupa un espacio considerable; conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/star-sft-intellect-1-GGUF
- Modelo base: https://huggingface.co/neginashz/star-sft-intellect-1
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/star-sft-intellect-1-i1-GGUF
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#star-sft-intellect-1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
