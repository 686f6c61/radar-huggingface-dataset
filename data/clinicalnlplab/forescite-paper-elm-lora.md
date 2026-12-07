# clinicalnlplab/ForeSCITE-paper-elm-lora

## Resumen

ForeSCITE-paper-elm-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el laboratorio clinicalnlplab sobre el modelo base meta-llama/Meta-Llama-3-8B-Instruct. Se trata del checkpoint `checkpoint-201521` del componente de lenguaje (ELM, embedding language model) del proyecto ForeSCITE, orientado al analisis de literatura cientifica y biomedica. El repositorio contiene unicamente el adaptador y el tokenizer, no los pesos completos del modelo ni el estado del optimizador, por lo que requiere cargar el backbone por separado.

El modelo no es un modelo generativo autonomo: es un adaptador PEFT que modifica el comportamiento de Llama 3 8B Instruct para una tarea concreta dentro del pipeline ForeSCITE. La model card es extremadamente escueta y no documenta el dataset de entrenamiento, la licencia, los idiomas ni los hiperparametros del LoRA, lo que limita seriamente su evaluacion independiente.

Su relevancia es acotada: resulta util para quien quiera reproducir el pipeline ForeSCITE o reutilizar el adaptador dentro de ese ecosistema, pero carece de la documentacion minima (licencia, datos de entrenamiento, evaluacion) que se exige para uso en produccion. El tamano del repositorio (0,1 GB) es coherente con un adaptador LoRA de rango bajo sobre un modelo de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Llama 3 8B Instruct) |
| Parametros totales | no disponible (adaptador LoRA; backbone de 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del backbone, no documentada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | meta-llama/Meta-Llama-3-8B-Instruct |
| Checkpoint | checkpoint-201521 |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre Meta-Llama-3-8B-Instruct, un transformer decoder-only de 8.000 millones de parametros con atencion causal estandar. La tecnica de adaptacion es LoRA, que congela los pesos del backbone e inserta matrices de bajo rango entrenables en determinadas capas, reduciendo drasticamente el numero de parametros a entrenar y el tamano del artefacto resultante. El repositorio incluye el adaptador y el tokenizer, pero no el estado del optimizador, lo que impide reanudar el entrenamiento desde este checkpoint.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni los hiperparametros del LoRA (rango, alpha, capas objetivo). El nombre "ForeSCITE" y la referencia a un "embedding language model" sugieren un uso orientado a representaciones o tareas de recuperacion/analisis sobre literatura cientifica, y el codigo del paper pasa este directorio como `--peft_model_id`, pero no se aporta ninguna innovacion tecnica documentada (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento heredados del backbone Llama 3 8B Instruct, modulados por el adaptador.
- Uso previsto como componente ELM dentro del pipeline ForeSCITE para tareas sobre literatura cientifica.
- Carga mediante `peft.PeftModel.from_pretrained` sobre el backbone correspondiente.
- Soporte de tool calling / function calling: no documentado para el adaptador (el backbone lo soporta, pero el adaptador no lo declara).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Reproduccion del paper ForeSCITE: cargar el adaptador como `--peft_model_id` en el codigo oficial para replicar los experimentos del articulo, ya que el repositorio esta disenado explicitamente para ese flujo.
- Analisis de literatura cientifica: emplear el adaptador como ELM para tareas de extraccion o representacion sobre articulos, aprovechando el ajuste especifico del checkpoint.
- Investigacion en adaptacion PEFT: estudiar el efecto de un LoRA sobre Llama 3 8B Instruct en dominios clinicos o cientificos, comparando con el backbone sin adaptar.
- Prototipado academico: integrar el adaptador en notebooks de investigacion que ya dispongan del backbone, dado el bajo coste de almacenamiento del artefacto (0,1 GB).
- Evaluacion comparativa de adaptadores: usar este checkpoint como referencia frente a otros LoRA del mismo laboratorio o dominio.
- Fine-tuning posterior: partir del adaptador como inicializacion para experimentos propios, teniendo en cuenta que no incluye estado del optimizador y habria que reentrenar desde cero en ese aspecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al requerir el backbone Llama 3 8B, la huella vendra determinada por este (tipicamente en torno a 16 GB en FP16 y menos con cuantizacion, aunque no se aportan cifras oficiales).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no documentada; depende del backbone y de la cuantizacion elegida.
- Opciones de despliegue: carga via `peft` sobre el backbone; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ForeSCITE-paper-elm-lora | Adaptador LoRA sobre 8B | no disponible | no disponible | Hugging Face (0 descargas) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | 8K (segun model card de Meta) | Llama 3 Community License | Hugging Face |
| Otros adaptadores LoRA sobre Llama 3 8B | Variable | Heredado del backbone | Depende del autor | Hugging Face |

No se dispone de datos de rendimiento del adaptador que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card practicamente vacia: sin licencia, idiomas, dataset ni evaluacion, lo que impide valorar su idoneidad para produccion.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; ademas, hereda las restricciones de la Llama 3 Community License del backbone.
- Riesgo de alucinacion: inherente al backbone Llama 3 8B Instruct, no mitigado de forma documentada por el adaptador.
- Sesgos conocidos: no documentados; los del backbone pueden persistir o amplificarse segun el ajuste.
- Limitaciones de contexto e idioma: no documentadas.
- Dependencia estricta del backbone: sin meta-llama/Meta-Llama-3-8B-Instruct el adaptador no es funcional.
- Sin estado del optimizador: no permite reanudar el entrenamiento original.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-07) en los metadatos: conviene verificar la procedencia antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/clinicalnlplab/ForeSCITE-paper-elm-lora
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales del proyecto ForeSCITE.
