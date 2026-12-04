# cantgetpastmesa/pro12-ptq-Qwen3-30B-A3B-Base-gptq

## Resumen

Este repositorio contiene una coleccion de checkpoints cuantizados con GPTQ de solo pesos (W*b*A16) del modelo Qwen3-30B-A3B-Base, un transformer de tipo Mixture-of-Experts desarrollado por Alibaba Qwen. Los pesos han sido producidos por el autor cantgetpastmesa para el proyecto academico "Cuantizacion post-entrenamiento en LLMs densos y Mixture-of-Experts: evaluacion comparativa", del curso de Procesamiento de Lenguaje Natural de la Universidad de los Andes (2026). No es un modelo nuevo ni un fine-tuning, sino un artefacto de investigacion que empaqueta el mismo modelo base en seis configuraciones de precision reducida.

La relevancia es doble. Por un lado, permite estudiar el impacto de la cuantizacion post-entrenamiento en arquitecturas MoE, donde el enrutador y las capas expertas tienen sensibilidades distintas a la reduccion de bits. Por otro, ofrece checkpoints de 2, 3, 4 y 8 bits con grupos de 32, 64 y 128, ademas de variaciones de semilla en la calibracion, lo que facilita analisis de robustez frente a la seleccion de datos de calibracion. El modelo base Qwen3-30B-A3B tiene 30.500 millones de parametros totales con aproximadamente 3.300 millones activos por token.

El formato es personalizado: no se carga con `AutoModelForCausalLM` de transformers de forma directa, sino mediante el codigo del repositorio del proyecto (`inc_rtn_gptq.load_quantized`). Las capas no cuantizadas (embeddings, `lm_head` y el enrutador de los MoE) se toman del modelo base en bf16, por lo que la carga descarga tambien el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (MoE) |
| Parametros totales | 30.500 millones (modelo base Qwen3-30B-A3B) |
| Parametros activos | aproximadamente 3.300 millones por token |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-30B-A3B) |
| Tipos de cuantizacion | GPTQ weight-only (W2, W3, W4, W8) con escalas fp16 y zero-points uint8 por grupo; sin act-order; un bloque por capa |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 (la del modelo base) |
| Formato de pesos | `quant.safetensors` (enteros empaquetados + escalas + zero-points) y `meta.json`; no es GGUF ni safetensors estandar de transformers |

Configuraciones incluidas en el repositorio:

| Carpeta | Bits | Grupo | Semilla | Calibracion | Tamano (GB) |
|---|---|---|---|---|---|
| `gptq_w2g32_s0` | 2 | 32 | 0 | The Pile (validacion) | 10.28 |
| `gptq_w3g64_s0` | 3 | 64 | 0 | The Pile (validacion) | 12.62 |
| `gptq_w4g64_s0` | 4 | 64 | 0 | The Pile (validacion) | 16.36 |
| `gptq_w4g64_s1` | 4 | 64 | 1 | The Pile (validacion) | 16.36 |
| `gptq_w4g64_s2` | 4 | 64 | 2 | The Pile (validacion) | 16.36 |
| `gptq_w8g128_s0` | 8 | 128 | 0 | The Pile (validacion) | 30.60 |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Base es un transformer decoder-only con capas de atencion y bloques feed-forward sustituidos por capas Mixture-of-Experts. La cuantizacion aplicada es GPTQ de solo pesos: se cuantizan los pesos de las capas lineales a enteros de 2, 3, 4 u 8 bits con granularidad de grupo (32, 64 o 128), manteniendo las activaciones en bf16. El cuantizador es asimetrico min-max por grupos, sin `act-order` y con un solo bloque por capa, de modo que la cuadricula de escalas y zero-points coincide exactamente con la de RTN para los mismos bits y grupo; esto permite al proyecto comparar GPTQ frente a RTN de forma controlada.

La calibracion emplea 128 secuencias de 2.048 tokens extraidas de la validacion de The Pile (`mit-han-lab/pile-val-backup`), con la semilla controlando que secuencias se seleccionan. El enrutador de los expertos, el `lm_head` y los embeddings permanecen en bf16, decision habitual para no degradar la seleccion de expertos ni la proyeccion final. No se ha realizado entrenamiento adicional ni RLHF/DPO sobre estos checkpoints: son puramente post-entrenamiento de cuantizacion. No se dispone de informacion sobre la composicion del dataset de preentrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles y espanol (idiomas declarados en la model card).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-30B-A3B-Base.
- Capacidad de procesamiento eficiente gracias a la activacion dispersa del MoE (aproximadamente 3.300 millones de parametros activos por token).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta variante cuantizada; depende del modelo base y del formato de plantilla de chat que se aplique.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (en, es); no se documentan otros.
- No se documentan capacidades de vision, audio ni modo thinking en esta variante base cuantizada.

## Casos de uso

- Investigacion en cuantizacion de MoE: comparar la degradacion de GPTQ frente a RTN en las seis configuraciones publicadas, usando el mismo conjunto de calibracion y midiendo perplejidad y exactitud en tareas downstream. Es el proposito declarado del repositorio.
- Estudio de robustez frente a la calibracion: las tres semillas de `gptq_w4g64` permiten analizar la varianza de resultados segun las secuencias de calibracion seleccionadas.
- Despliegue con restricciones de memoria: el checkpoint de 4 bits (16,36 GB) reduce el peso en disco y en VRAM frente a los 30,60 GB del de 8 bits, lo que facilita su ejecucion en GPUs de 24 GB con cuantizacion adicional o en GPUs de 48 GB sin ella.
- Evaluacion comparativa de precision: el checkpoint de 8 bits sirve como referencia casi sin perdida para aislar el efecto de bajar a 4, 3 o 2 bits.
- Generacion de texto en ingles y espanol en entornos de investigacion donde se acepta el formato de carga personalizado y no se requiere integracion con servidores de inferencia estandar.
- Docencia y reproduccion de experimentos: el repositorio incluye `src/evaluar.py` y `src/cola_eval.py` para reproducir los resultados del articulo, util en cursos de PLN y sistemas de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del proyecto (`https://github.com/cantgetpastmesa/pro12_ptq`) para los resultados y el articulo, pero no incluye cifras de MMLU, HumanEval, GSM8K ni perplejidad en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la configuracion. El checkpoint de 2 bits ocupa 10,28 GB en disco; el de 3 bits, 12,62 GB; el de 4 bits, 16,36 GB; el de 8 bits, 30,60 GB. A esto hay que sumar el modelo base en bf16 para las capas no cuantizadas (embeddings, `lm_head`, enrutador), lo que incrementa el requisito real de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un checkpoint de 4 bits con el modelo base parcial en bf16 requeriria previsiblemente GPUs de 40-80 GB (A100, H100) para una carga comoda; el de 2 bits podria intentarse en GPUs de 24 GB (RTX 4090) con margen ajustado.
- Cabe en GPU de consumo: probablemente solo las configuraciones de 2 y 3 bits, y con reservas por la carga adicional del modelo base; no confirmado.
- Opciones de despliegue: el formato es personalizado y se carga con `inc_rtn_gptq.load_quantized` del repositorio del proyecto. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen3-30B-A3B-Base GPTQ) | 30,5B / ~3,3B | no disponible | GPTQ W2-W8 personalizado | Apache 2.0 | Hugging Face, formato propio |
| Qwen/Qwen3-30B-A3B-Base | 30,5B / ~3,3B | no disponible | bf16 original | Apache 2.0 | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con otras alternativas.

## Limitaciones y advertencias

- El formato de pesos es personalizado: no se carga con `transformers` de forma estandar ni con herramientas como vLLM, llama.cpp u Ollama sin adaptacion.
- La carga requiere descargar tambien el modelo base en el commit `1b75feb79f60b8dc6c5bc769a898c206a1c6a4f9`, lo que duplica el espacio en disco y la memoria necesarios.
- Al ser cuantizacion de solo pesos, las activaciones permanecen en bf16; no se obtiene la ganancia de velocidad de esquemas con activaciones cuantizadas.
- Las configuraciones de 2 y 3 bits probablemente degradan la calidad de forma notable; no se aportan cifras de perplejidad ni de exactitud en la informacion disponible para cuantificarlo.
- El enrutador MoE se mantiene en bf16, lo que limita el ahorro de memoria respecto a una cuantizacion completa del modelo.
- Riesgo de alucinacion y sesgos: heredados del modelo base; no se documentan evaluaciones de sesgo ni de seguridad en esta variante.
- Cobertura idiomatica limitada a ingles y espanol segun la model card; el rendimiento en otros idiomas no esta garantizado.
- Uso comercial permitido por la licencia Apache 2.0 del modelo base, pero sin garantias de calidad ni soporte por parte del autor de los checkpoints.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni reportes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cantgetpastmesa/pro12-ptq-Qwen3-30B-A3B-Base-gptq
- Repositorio del proyecto (codigo, resultados y articulo): https://github.com/cantgetpastmesa/pro12_ptq
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Dataset de calibracion: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
