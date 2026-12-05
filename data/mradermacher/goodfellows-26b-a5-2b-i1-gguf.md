# mradermacher/Goodfellows-26B-A5.2B-i1-GGUF

## Resumen

Goodfellows-26B-A5.2B-i1-GGUF es una cuantizacion en formato GGUF del modelo Goodfellows-26B-A5.2B, publicada por el usuario mradermacher. Se trata de una conversion de pesos a formato GGUF mediante la herramienta de cuantizacion de llama.cpp, empleando el esquema de cuantizacion i1 (imatrix) que genera variantes optimizadas con matriz de importancia. El modelo base es un MoE (Mixture of Experts) de aproximadamente 26.000 millones de parametros totales con unos 5.200 millones de parametros activos por token, segun indica el propio nombre del repositorio.

El repositorio en Hugging Face no incluye model card descriptiva del modelo original ni datos sobre arquitectura, entrenamiento o licencia. La informacion disponible se limita a los metadatos del proceso de cuantizacion, que lista las variantes generadas (Q2_K, IQ3_M, Q4_K_M, Q6_K, IQ1_S, entre otras) y confirma el uso de cuantizacion ponderada con imatrix. El dato de parametros totales reportado en la ficha de safetensors (28.444.095) es inconsistente con el nombre del modelo y con el tamano del repo GGUF (0,1 GB), por lo que no debe interpretarse como el numero real de parametros.

La relevancia de esta ficha es principalmente practica: permite a desarrolladores localizar una version cuantizada de un modelo MoE de ~26B para inferencia en hardware consumer, aunque la ausencia de documentacion del modelo base limita seriamente cualquier evaluacion de capacidades. Se recomienda consultar el repositorio original (pinkachu/Goodfellows-26B-A5.2B) para obtener informacion fiable antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun nomenclatura del modelo; detalles no disponibles |
| Parametros totales | ~26B (segun nombre del modelo); el campo safetensors reporta 28.444.095, inconsistente con el nombre y el tamano del repo |
| Parametros activos | ~5.2B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. El nombre Goodfellows-26B-A5.2B indica un diseno MoE con aproximadamente 26.000 millones de parametros totales y unos 5.200 millones activos por token, lo que sugiere un enrutamiento por expertos disperso, pero no se dispone de detalles sobre numero de expertos, top-k, tipo de atencion ni dimensiones de capas.

Respecto al entrenamiento, no se han publicado datos sobre volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. La unica informacion tecnica concreta es el proceso de cuantizacion: mradermacher ha generado las variantes GGUF con cuantizacion ponderada por matriz de importancia (imatrix), lo que tipicamente mejora la calidad de las cuantizaciones de baja precision (Q2, IQ2, IQ3) respecto a la cuantizacion uniforme. El repositorio incluye la etiqueta "nicoboss", que puede indicar el origen de la matriz de importancia o el pipeline de conversion, pero no se detalla su significado.

## Capacidades

- Generacion de texto: capacidad esperada en un modelo de lenguaje de ~26B, pero no verificada por falta de documentacion.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local eficiente: al ser un MoE con ~5.2B activos, el coste computacional por token es menor que el de un modelo denso de 26B, aunque requiere cargar todos los pesos en memoria.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: las variantes Q4_K_M o Q5_K_M permiten ejecutar un modelo MoE de ~26B en GPUs con 16-24 GB de VRAM usando llama.cpp u Ollama, aprovechando que solo se activan ~5.2B parametros por token para reducir latencia.
- Experimentacion con cuantizaciones de baja precision: las variantes IQ2 e IQ3 permiten probar el modelo en hardware muy limitado (8-12 GB de VRAM) y evaluar la degradacion de calidad respecto a Q6_K.
- Prototipado de asistentes conversacionales: util para validar flujos de chat multi-turno en local antes de migrar a una version no cuantizada o a un endpoint en la nube.
- Evaluacion comparativa de modelos MoE: sirve como punto de comparacion frente a otros MoE cuantizados (Mixtral, Qwen-MoE) en terminos de velocidad y calidad percibida.
- Investigacion sobre cuantizacion imatrix: permite medir el impacto de las matrices de importancia en la perplejidad y en tareas concretas frente a cuantizaciones uniformes.
- Procesamiento por lotes en entornos con recursos limitados: la reduccion de VRAM de las variantes Q4 permite ejecutar tareas de generacion offline en servidores sin GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo MoE de ~26B totales, ~5.2B activos):
  - Q2_K / IQ2: aproximadamente 9-11 GB.
  - Q4_K_M: aproximadamente 15-17 GB.
  - Q5_K_M: aproximadamente 18-20 GB.
  - Q6_K: aproximadamente 21-23 GB.
  - Las estimaciones son orientativas y dependen del numero real de parametros, que no esta confirmado.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para variantes de alta precision y mayor contexto.
- GPU consumer: si, cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB, solo variantes Q2/IQ2/Q3) y en GPUs Apple Silicon con memoria unificada de 16 GB o superior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI requieren conversion previa a safetensors o soporte GGUF especifico.
- Latencia y throughput: no disponibles; al ser MoE con ~5.2B activos, se espera un throughput superior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Goodfellows-26B-A5.2B (este) | ~26B | ~5.2B | no disponible | no disponible | GGUF |
| Mixtral 8x7B | ~46.7B | ~12.9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | ~14.3B | ~2.7B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-MoE-16B | ~16.4B | ~2.8B | 4K | DeepSeek License | safetensors, GGUF |

La comparativa es aproximada: no hay datos de rendimiento del modelo Goodfellows que permitan una comparacion cuantitativa. Los modelos alternativos se incluyen por similitud de categoria (MoE de tamano medio con cuantizaciones GGUF disponibles), no por equivalencia de calidad demostrada.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre arquitectura, entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para produccion.
- Inconsistencia en parametros: el campo safetensors reporta 28.444.095 parametros, incompatible con un modelo de ~26B; probablemente sea un error de metadatos o un subconjunto del repo.
- Licencia no declarada: no se puede confirmar el uso comercial; verificar el repositorio original antes de cualquier despliegue.
- Riesgo de alucinacion: inherente a cualquier LLM; sin benchmarks ni evaluaciones publicadas no se puede estimar su tasa.
- Sesgos: desconocidos por falta de documentacion sobre datos de entrenamiento.
- Cuantizaciones de baja precision (IQ1, IQ2): pueden degradar notablemente la calidad; usar Q4_K_M o superior para tareas sensibles.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni validacion externa.
- Fecha de creacion futura (2026-12-05): metadato anomalo que sugiere posible error de publicacion o de reloj del sistema; tratar con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Goodfellows-26B-A5.2B-i1-GGUF
- Modelo base: https://huggingface.co/pinkachu/Goodfellows-26B-A5.2B
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
