# mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-Refit-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-AdaMix-Refit-Basalt es una cuantizacion de terceros del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario mixture88 en Hugging Face. Se trata de un snapshot standalone en formato Basalt v2 que emplea 2,5 bits por peso de experto enrutado de media, manteniendo el layout v5 de 40 capas, los IDs de experto originales y los pesos de trunk y Engram de la version AdaMix 2.5. El modelo base es un Mixture-of-Experts (MoE) de DeepSeek.

La relevancia de esta publicacion es practica: reduce el almacenamiento del modelo a 391.113.739.280 bytes (unos 391 GB) mediante una cuantizacion agresiva (2,5 bits/peso en expertos enrutados) y un refit de los bancos de expertos que mejora los errores de reconstruccion frente a la version AdaMix 2.5. No es un modelo nuevo ni un fine-tune de capacidades, sino una distribucion optimizada para servir el modelo original con menos recursos.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 15 de diciembre de 2026 y se distribuye bajo licencia MIT heredada del modelo upstream. La libreria asociada es `basalt`, un runtime especifico que debe aceptar la nueva cabecera del pack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), layout v5 de 40 capas con trunk y Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits por peso de experto enrutado de media (Basalt v2) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt v2 (140 partes indexadas, 14 secciones Basalt) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer Mixture-of-Experts. Esta snapshot conserva la arquitectura del upstream: 40 capas en layout v5, con pesos de trunk y de Engram, y los mismos IDs de experto. La cuantizacion se aplica solo a los pesos de los expertos enrutados, con una media de 2,5 bits por peso, lo que reduce drasticamente el tamano frente al modelo original.

El proceso de "AdaMix Refit" sustituyo los 40 bancos de expertos (40 de 40) seleccionando candidatos que redujeran simultaneamente tres errores cuadraticos medios normalizados sobre las mismas 2.048 posiciones de desarrollo por capa. Los resultados reportados por el autor son: `routed_weight_only` pasa de 0,019047263 a 0,014295514 (-24,95%), `ffn_weight_only` de 0,011594652 a 0,0082816772 (-28,57%) y `ffn_vs_reference` de 0,011592648 a 0,0082812901 (-28,56%). El autor advierte explicitamente que estas metricas guiaron la seleccion y no miden calidad de generacion extremo a extremo, exito en tareas ni throughput de servicio. No se dispone de informacion sobre datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base DeepSeek-V4.1-Flash-1214 (capacidades especificas no detalladas en la informacion disponible).
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Nota: al ser una cuantizacion del modelo base, las capacidades funcionales dependen del upstream, pero no se documentan en esta ficha.

## Casos de uso

- Servicio de inferencia de bajo coste de memoria: el modelo permite desplegar el MoE de DeepSeek V4.1 Flash con 391 GB de almacenamiento en lugar del tamano completo, usando un runtime Basalt que acepte la nueva cabecera del pack, adecuado para entornos con VRAM o RAM limitadas.
- Investigacion sobre cuantizacion de MoE: el snapshot sirve como referencia reproducible del metodo AdaMix Refit, con metricas de error de reconstruccion por capa y checksums verificables, util para estudiar el impacto de 2,5 bits/peso en expertos.
- Evaluacion comparativa de cuantizaciones: permite comparar la calidad de generacion frente a la version AdaMix 2.5 y al modelo original en tareas de razonamiento y codigo, siempre que se ejecuten benchmarks propios, ya que el autor no publica evaluaciones end-to-end.
- Despliegue on-premise con requisitos de espacio estrictos: el ensamblado en un unico fichero `refit.basalt` de 391 GB facilita la distribucion en clusters con almacenamiento compartido, con verificacion SHA-256 integrada.
- Reproduccion de pipelines de cuantizacion: el script `assemble.py` y el indice de 140 partes permiten reconstruir y verificar el modelo de forma determinista, util en auditorias de artefactos de IA.
- Prototipado de aplicaciones de lenguaje con modelos MoE de gran escala: para equipos que ya usan un runtime Basalt compatible, este snapshot ofrece una alternativa mas ligera para pruebas de integracion antes de pasar al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de error de reconstruccion por capa (no equivalentes a calidad de generacion):

| Measurement | AdaMix 2.5 | Selected | Change |
|---|---:|---:|---:|
| routed_weight_only | 0.019047263 | 0.014295514 | -24.95% |
| ffn_weight_only | 0.011594652 | 0.0082816772 | -28.57% |
| ffn_vs_reference | 0.011592648 | 0.0082812901 | -28.56% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el artefacto ensamblado ocupa 391.113.739.280 bytes (~391 GB), por lo que se necesita al menos esa cantidad de almacenamiento y memoria combinada para cargarlo completo, salvo que el runtime Basalt soporte offloading.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del artefacto, se requeririan nodos multi-GPU de gama alta (por ejemplo, A100/H100 en configuraciones multiples), aunque no se especifica.
- Cabe en consumer GPU: no, el tamano de 391 GB excede la VRAM de cualquier GPU de consumo.
- Opciones de despliegue: runtime Basalt (libreria declarada en el repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Espacio en disco para ensamblado: al menos 392 GB libres segun el autor, con Python 3.10+ en Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-AdaMix-Refit-Basalt | no disponible | no disponible | MIT | Hugging Face (0 descargas) | Cuantizacion Basalt v2, 2,5 bits/peso en expertos, 391 GB |
| DeepSeek-V4.1-Flash-1214-AdaMix-Basalt | no disponible | no disponible | MIT | Hugging Face | Version previa (AdaMix 2.5) con metricas de error mayores |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | Hugging Face | Modelo base upstream sin cuantizar |

No se dispone de datos de parametros, contexto ni rendimiento de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y metricas de reconstruccion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; el autor no publica benchmarks de calidad end-to-end.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: MIT heredada del upstream, incluida en el fichero `LICENSE`; permite uso comercial siempre que se respeten los terminos de la licencia MIT.
- Compatibilidad de runtime: los nombres canonicos de las partes y el nombre interno del modelo conservan el identificador AdaMix por compatibilidad de formato; un launcher fijado a la cabecera original de AdaMix puede rechazar este snapshot. Se requiere un runtime Basalt que acepte la nueva cabecera del pack.
- Verificacion de integridad: es imprescindible comprobar los SHA-256 del artefacto ensamblado (`d93388e8360f544625a7180a97407b93a632fcae131fa2a3ac78c78cf49fe357`) y del indice (`3854b349740e3ec25e334967a08dd1b49f27db208cfde64ce41f8c0349c8e820`).
- Reputacion del repo: 0 descargas y 0 likes; es una publicacion de terceros no verificada por el equipo de DeepSeek.
- Las metricas de seleccion del autor no garantizan calidad de generacion, exito en tareas ni throughput de servicio.

## Enlaces

- Hugging Face: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-Refit-Basalt
- Modelo base upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Version AdaMix 2.5: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-Basalt/tree/738cd5f62197de1f2aa03f893c723effb7a595a0
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
