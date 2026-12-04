# cantgetpastmesa/pro12-ptq-OLMoE-1B-7B-0125-gptq

## Resumen

Este repositorio contiene una colección de checkpoints cuantizados con GPTQ de pesos del modelo OLMoE-1B-7B-0125, desarrollado originalmente por el Allen Institute for AI (Ai2). La cuantización la ha llevado a cabo el usuario cantgetpastmesa en el marco de un proyecto academico de la Universidad de los Andes (curso de Procesamiento de Lenguaje Natural, 2026) centrado en la evaluacion comparativa de cuantizacion post-entrenamiento en LLMs densos y Mixture-of-Experts. El modelo base es un transformer de tipo Mixture-of-Experts con 7.000 millones de parametros totales y aproximadamente 1.300 millones activos por token.

El interes de esta publicacion no reside en un modelo nuevo, sino en ofrecer una cuadricula controlada de configuraciones GPTQ (de 2 a 8 bits, con distintos tamanos de grupo y semillas) sobre un mismo modelo MoE, lo que permite estudiar el impacto de la cuantizacion en el rendimiento. Se trata de pesos unicamente (weight-only, W*b*A16), con enrutador, `lm_head` y embeddings mantenidos en bf16, y un formato de almacenamiento propio que requiere el codigo del repositorio del autor para cargarse.

Es relevante ahora porque la cuantizacion de modelos MoE es un area poco explorada en comparacion con los modelos densos, y este repositorio proporciona artefactos reproducibles junto con el codigo de evaluacion. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | aproximadamente 1.300 millones por token (modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ weight-only (W*b*A16): 2 bits/grupo 32, 3 bits/grupo 64, 4 bits/grupo 64, 8 bits/grupo 128; cuantizador asimetrico min-max por grupos, sin act-order, un bloque por capa |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | `quant.safetensors` (enteros empaquetados, escalas fp16, zero-points uint8 por grupo) mas `meta.json`; formato propio, no compatible directamente con AutoGPTQ estandar |

Configuraciones incluidas:

| Carpeta | Bits | Grupo | Semilla | Calibracion | Tamano (GB) |
|---|---|---|---|---|---|
| `gptq_w2g32_s0` | 2 | 32 | 0 | The Pile (validacion) | 2,31 |
| `gptq_w3g64_s0` | 3 | 64 | 0 | The Pile (validacion) | 2,83 |
| `gptq_w4g64_s0` | 4 | 64 | 0 | The Pile (validacion) | 3,67 |
| `gptq_w4g64_s1` | 4 | 64 | 1 | The Pile (validacion) | 3,67 |
| `gptq_w4g64_s2` | 4 | 64 | 2 | The Pile (validacion) | 3,67 |
| `gptq_w8g128_s0` | 8 | 128 | 0 | The Pile (validacion) | 6,87 |

## Arquitectura y entrenamiento

El modelo base, OLMoE-1B-7B-0125, es un transformer con capas de mezcla de expertos (MoE) en las que solo se activa una fraccion de los parametros por token (aproximadamente 1.300 millones de 7.000 millones). Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento GPTQ sobre los pesos lineales del modelo base en el commit `9b0c1aa87e34a20052389dce1f0cf01da783f654`.

El proceso de cuantizacion emplea un cuantizador asimetrico min-max por grupos, sin act-order y con un unico bloque por capa, de modo que la cuadricula de escalas y zero-points coincide con la de RTN para los mismos bits y grupo, lo que facilita la comparacion entre metodos. La calibracion usa 128 secuencias de 2.048 tokens extraidas de la validacion de The Pile (`mit-han-lab/pile-val-backup`); la semilla determina que secuencias se seleccionan. El enrutador del MoE, el `lm_head` y los embeddings se conservan en bf16 y se toman del modelo base en el mismo commit, por lo que la carga descarga tambien dicho modelo base. No se detalla en la informacion disponible el regimen de entrenamiento original (numero de tokens, RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y modelado de lenguaje en ingles y espanol (idiomas declarados en la model card).
- Razonamiento y respuesta a instrucciones heredados del modelo base OLMoE-1B-7B-0125.
- Capacidad de mezcla de expertos: activacion dispersa que reduce el coste computacional por token respecto a un modelo denso del mismo tamano total.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Reproducibilidad de evaluacion: incluye codigo (`src/evaluar.py`, `src/cola_eval.py`) para replicar los experimentos del articulo.

## Casos de uso

- Estudio academico de cuantizacion en MoE: el repositorio permite comparar el efecto de 2, 3, 4 y 8 bits sobre el mismo modelo con calibracion controlada, ideal para investigacion sobre degradacion de calidad en modelos de mezcla de expertos.
- Despliegue con restricciones de memoria: la configuracion de 4 bits (3,67 GB) permite ejecutar un modelo de 7.000 millones de parametros totales en GPUs de consumo con VRAM limitada, manteniendo el enrutador en bf16 para preservar la seleccion de expertos.
- Generacion de texto bilingue en ingles y espanol: util para prototipos de asistentes o resumenes en ambos idiomas, aprovechando la ventana de contexto del modelo base (no especificada aqui, consultar la model card original).
- Evaluacion de pipelines de cuantizacion: sirve como referencia para validar implementaciones propias de GPTQ frente a las cuadriculas publicadas (mismos bits, grupo y semilla).
- Experimentacion con formatos personalizados: util para desarrolladores que quieran estudiar el almacenamiento de enteros empaquetados, escalas fp16 y zero-points uint8 por grupo en `quant.safetensors`.
- Docencia y formacion: el repositorio incluye instrucciones de instalacion y scripts de evaluacion que facilitan su uso en cursos de PLN o de optimizacion de modelos.
- Inferencia de bajo coste en produccion ligera: la variante de 2 bits (2,31 GB) puede servir para tareas de generacion no criticas donde el ahorro de memoria prime sobre la fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del proyecto (`https://github.com/cantgetpastmesa/pro12_ptq`) para consultar resultados y articulo, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni otras metricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB (2 bits), 2,8 GB (3 bits), 3,7 GB (4 bits) y 6,9 GB (8 bits) para los pesos cuantizados, mas el modelo base en bf16 para las capas no cuantizadas (enrutador, `lm_head`, embeddings), lo que incrementa el requisito real.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, las configuraciones de 4 bits podrian caber en GPUs de consumo con 8-12 GB de VRAM, pero no se confirma en la documentacion.
- Cabe en GPU de consumo: probable para las variantes de 2-4 bits, no confirmado por el autor.
- Opciones de despliegue: el formato es propio y requiere el codigo del repositorio (`load_quantized` de `inc_rtn_gptq`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (OLMoE-1B-7B-0125 GPTQ) | 7.000 M | aproximadamente 1.300 M | no disponible | Apache 2.0 | Hugging Face, formato propio |
| allenai/OLMoE-1B-7B-0125 (base) | 7.000 M | aproximadamente 1.300 M | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |
| Otros MoE cuantizados de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Formato no estandar: los pesos no se cargan con AutoGPTQ ni con herramientas genericas; es necesario clonar el repositorio del autor y usar su funcion `load_quantized`.
- Dependencia del modelo base: la carga descarga tambien `allenai/OLMoE-1B-7B-0125` en el commit indicado, lo que anade requisitos de almacenamiento y red.
- La cuantizacion a 2 y 3 bits puede degradar de forma notable la calidad; no se aportan metricas en la informacion disponible para cuantificar esa perdida.
- Riesgo de alucinacion inherente al modelo base; no se documenta mitigacion adicional.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; se heredan los del modelo base.
- Idiomas: solo se declaran ingles y espanol; el rendimiento en otros idiomas no esta garantizado.
- Uso comercial: permitido bajo Apache 2.0, pero conviene verificar las condiciones del modelo base y del dataset de calibracion (The Pile) en su contexto de uso.
- Proyecto academico: repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni mantenimiento continuo.
- Fecha de creacion futura (2026-12-01) en los metadatos, lo que sugiere que la informacion puede estar incompleta o pendiente de verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cantgetpastmesa/pro12-ptq-OLMoE-1B-7B-0125-gptq
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125
- Codigo, resultados y articulo: https://github.com/cantgetpastmesa/pro12_ptq
- Dataset de calibracion: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
