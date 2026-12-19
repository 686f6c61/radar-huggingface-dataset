# cyberash/DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw-Piecrust-R2

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw-Piecrust-R2 es un parche de pesos publicado por el usuario cyberash sobre el checkpoint cuantizado EXL3 a 3,02 bits por peso (bpw) de DeepSeek-V4.1-Flash-1214. No es un modelo completo, sino un fichero de reemplazo (`projections.safetensors`, 1.034.824.024 bytes) que sustituye a uno de los ficheros del checkpoint base para aplicar una edicion de rango dos denominada Piecrust sobre 62 matrices, con el objetivo declarado de reducir los rechazos (refusals) del modelo.

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un modelo de la familia DeepSeek (arquitectura Mixture-of-Experts, segun los nombres de tensores visibles en la model card: proyecciones de salida de atencion y expertos compartidos). La edicion se aplico antes de la cuantizacion calibrada EXL3 `mul1`, usando 128 secuencias de 2.048 tokens como conjunto de calibracion. El resultado es una variante "abliterated" orientada a despliegue en hardware DGX Spark, con licencia MIT.

Su relevancia es acotada pero tecnica: muestra un flujo de trabajo de edicion de pesos en modelos cuantizados de gran tamano y de distribucion por delta, donde el repositorio ocupa 1,0 GB y requiere los 39 shards numerados, el indice, el tokenizador, la plantilla y la configuracion del checkpoint base, ademas de las tablas externas Engram de la release 1214 para TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; los tensores editados corresponden a proyecciones de atencion `attn.wo_b` y expertos compartidos `ffn.shared_experts.w2`, compatible con Mixture-of-Experts) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (calibracion realizada con secuencias de 2.048 tokens) |
| Tipos de cuantizacion | EXL3 a 3,02 bits por peso, calibracion `mul1` |
| Idiomas soportados | no disponibles (se mencionan evaluaciones en ruso con ruMMLU) |
| Licencia | MIT |
| Formato de pesos | safetensors (`projections.safetensors` como delta; el checkpoint base usa 39 shards numerados) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura completa del modelo base, solo los detalles del parche. El checkpoint base es DeepSeek-V4.1-Flash-1214, de la release de DeepSeek con revision `1589ebaad349c28fa53ee02584ff0b48c1728522`. El repositorio delta contiene 248 entradas de tensor, de las cuales 186 tienen bytes distintos respecto al fichero original; el indice no cambia.

La edicion Piecrust de rango dos se aplico a 62 matrices antes de la cuantizacion EXL3: 32 proyecciones de salida de atencion (`attn.wo_b`, capas 0-31) y 30 proyecciones de salida de expertos compartidos (`ffn.shared_experts.w2`, capas 10-39). Las direcciones y fuerzas de la edicion provienen del checkpoint `Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated` (revision `c0e40dc1261420661da49d8df8aac7057584ffb1`). La cuantizacion EXL3 se calibro con 128 secuencias de 2.048 tokens. No se indica el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un modelo de lenguaje de la familia DeepSeek; la model card menciona ejecuciones con modo de razonamiento activado y desactivado ("thinking on and off", etiquetas think).
- Reduccion de rechazos: el objetivo declarado de la variante es disminuir las negativas del modelo, aunque la model card advierte que puede seguir rechazando peticiones.
- Multilingue: se evalua parcialmente en ruso (subconjunto ruMMLU de MERA), lo que sugiere capacidad multilingue, aunque no se detallan los idiomas soportados.
- Tool calling, agentes, vision, audio: no disponible en la informacion proporcionada.
- Compatibilidad con TensorFold y despliegue en DGX Spark: la variante esta empaquetada para el lanzador de dos DGX Spark de cyberash y requiere las tablas externas Engram de la release 1214.

## Casos de uso

- Evaluacion de tecnicas de abliteration en modelos cuantizados: investigadores que estudian como afecta una edicion de rango dos a la tasa de rechazos pueden comparar el checkpoint original EXL3 con esta variante manteniendo el resto de ficheros identicos.
- Despliegue en DGX Spark: el lanzador de dos Spark de cyberash permite servir el checkpoint con el fichero de reemplazo seleccionado en la vista de serving de ambos ranks, util para entornos de laboratorio con ese hardware.
- Estudio de degradacion por cuantizacion: al aplicar la edicion antes de la cuantizacion EXL3 a 3,02 bpw, permite analizar el impacto combinado de edicion y cuantizacion agresiva sobre tareas de conocimiento (como la evaluacion ruMMLU incluida).
- Pruebas de robustez y seguridad: al ser una variante orientada a reducir rechazos, es util para auditar comportamientos indeseados y calibrar salvaguardas a nivel de aplicacion antes de desplegar.
- Comparacion de metodologias de edicion de pesos: el repositorio documenta hashes y revisiones exactas (`variant.json`), lo que facilita la reproducibilidad en experimentos comparativos entre variantes.
- Integracion en pipelines de investigacion con verificacion de integridad: el flujo recomendado (`sha256sum -c SHA256SUMS`, directorio separado, sin sobrescribir enlaces duros) encaja en entornos donde se valida cada artefacto antes de servirlo.

## Benchmarks y rendimiento

| Evaluacion | Stock EXL3 | Piecrust R2 |
|---|---|---|
| ruMMLU (subconjunto MERA, 60 preguntas) | 46/60 | 44/60 |
| 20 prompts en ruso, thinking on/off | 40 completions no vacias terminadas en `stop` | 40 completions no vacias terminadas en `stop` |

La propia model card advierte que estas comprobaciones pequenas no establecen la calidad global ni la tasa de rechazos. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del checkpoint base completo (39 shards) y de las tablas externas Engram, no solo del delta de 1,0 GB.
- GPU recomendadas: el empaquetado apunta a DGX Spark (lanzador para dos Spark); no se especifican otras GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: lanzador standalone de dos DGX Spark de cyberash (`DeepSeek-V4.1-Flash-1214-EXL3-2x-DGX-Spark`); TensorFold con tablas Engram externas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | ruMMLU 46/60 (EXL3 stock) | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw (base de este delta) | no disponible | no disponible | ruMMLU 46/60 | MIT (segun este repo) | Hugging Face (cyberash) |
| Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated | no disponible | no disponible | no disponible | no disponible | Hugging Face (Piecrust) |
| Este modelo (Piecrust R2) | no disponible | no disponible | ruMMLU 44/60 | MIT | Hugging Face (cyberash) |

## Limitaciones y advertencias

- La variante busca reducir rechazos, por lo que puede producir respuestas inseguras o incorrectas; la model card recomienda salvaguardas a nivel de aplicacion.
- Puede seguir rechazando peticiones; no se garantiza una tasa de rechazo concreta.
- La evaluacion es muy limitada (60 preguntas de ruMMLU y 20 prompts en ruso) y no permite extrapolar calidad general.
- No es un modelo autonomo: requiere el checkpoint base completo (39 shards, indice, tokenizador, plantilla, configuracion) y las tablas Engram externas para TensorFold.
- Riesgo operativo en el despliegue: nunca sobrescribir enlaces duros o simbolicos al fichero base; el loader debe ver exactamente una version de `projections.safetensors`; usar caches de sesion separadas al cambiar de variante.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT segun el repositorio; deben verificarse las condiciones del checkpoint base de DeepSeek y del checkpoint Piecrust antes de uso comercial.
- Idiomas y contexto: no disponibles; las pruebas disponibles son en ruso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyberash/DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw-Piecrust-R2
- Checkpoint base (revision fijada): https://huggingface.co/cyberash/DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw/tree/513525d2042bebf8b63247c58075197620baca61
- Edicion Piecrust (abliterated): https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated/tree/c0e40dc1261420661da49d8df8aac7057584ffb1
- Release original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Lanzador de dos DGX Spark: https://github.com/cyberash-dev/DeepSeek-V4.1-Flash-1214-EXL3-2x-DGX-Spark/tree/483f4330c14008d2c064676d6882de26c468924b
- Dataset MERA (subconjunto ruMMLU): https://huggingface.co/datasets/MERA-evaluation/MERA/tree/15c0e5b8e27551b50aa27f5497074810c8740661/data/rummlu
