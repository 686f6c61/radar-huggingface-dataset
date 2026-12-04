# huaq99/mtrl-qwen25-3b-en-is-dapo-g64-step32

## Resumen

mtrl-qwen25-3b-en-is-dapo-g64-step32 es un adaptador LoRA de traduccion ingles-islandes desarrollado por el usuario huaq99, construido sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Se distribuye como un adaptador PEFT (no como pesos completos) que debe cargarse sobre el checkpoint exacto del modelo base mediante la revision `aa8e72537993ba99e69dfaafa59ed015b17504d1`. El repositorio ocupa aproximadamente 0,5 GB, lo que confirma que solo contiene los pesos del adaptador.

El modelo se ha entrenado mediante DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization), una variante de aprendizaje por refuerzo orientada a tareas de razonamiento y generacion, aplicada aqui a traduccion. El sufijo G64-STEP32 indica un grupo de 64 muestras y un paso de entrenamiento de 32, y la model card lo describe como el ancestro de mayor tamano de grupo (G64/B8) de una variante denominada P64.

Es relevante para desarrolladores interesados en traduccion automatica de bajo coste computacional sobre una base de 3B parametros, especialmente en el par ingles-islandes, un idioma de bajos recursos. Al ser un adaptador, el coste de almacenamiento y despliegue es minimo comparado con un ajuste completo, y permite reaprovechar la infraestructura del Qwen2.5-3B-Instruct subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y el ejemplo de carga usa float32 |
| Idiomas soportados | Ingles (en) e islandes (is) |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del repositorio | 0,5 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct (revision aa8e72537993ba99e69dfaafa59ed015b17504d1) |
| Pipeline | translation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parametros de la familia Qwen2.5 con atencion causal estandar. El adaptador LoRA introduce matrices de bajo rango en las capas del modelo base, de modo que solo se entrenan y distribuyen esos pesos adicionales, manteniendo congelado el resto. La carga requiere fijar la revision exacta del base, ya que el adaptador esta entrenado contra ese checkpoint concreto.

El entrenamiento utiliza DAPO, una variante de optimizacion por politica con recorte desacoplado y muestreo dinamico, configurada con un grupo de 64 (G64) y un paso de 32 (STEP32). La model card menciona que el estado del optimizador y del generador de numeros aleatorios se conserva en el archivo de experimento local del autor, pero no se publica. No se detalla el volumen de datos de entrenamiento, la composicion del corpus paralelo ingles-islandes ni si hubo fases adicionales de SFT o DPO mas alla del propio DAPO.

## Capacidades

- Traduccion automatica del ingles al islandes, tarea principal del adaptador.
- Generacion de texto en ingles e islandes heredada del modelo base.
- Razonamiento y comprension de instrucciones basicas gracias a la base Qwen2.5-3B-Instruct.
- Soporte de conversaciones multi-turno (capacidad del base, no especifica del adaptador).
- Capacidad de codigo y matematicas del base, no evaluada en este adaptador.
- Soporte de tool calling y function calling: no documentado para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Traduccion de documentacion tecnica del ingles al islandes: el adaptador se puede cargar sobre el base y servir mediante un endpoint de traduccion por frases o parrafos, aprovechando el ajuste especifico del par de idiomas.
- Localizacion de interfaces y cadenas de producto: al ser un adaptador ligero de 0,5 GB, puede desplegarse junto al base en el mismo servidor y alternarse con otros adaptadores para distintos pares de idiomas.
- Traduccion de articulos y contenido editorial: util para medios o blogs que necesiten versiones en islandes con un coste de inferencia bajo, dado el tamano de 3B del modelo base.
- Investigacion en traduccion automatica de bajos recursos: el adaptador sirve como punto de partida reproducible para experimentos con DAPO en pares de idiomas minoritarios, dado que la configuracion de entrenamiento esta documentada de forma parcial.
- Generacion de subtitulos o transcripciones traducidas: se puede integrar en un pipeline ASR + traduccion, donde el adaptador cubre el tramo ingles-islandes.
- Evaluacion comparativa de metodos de RL para traduccion: el nombre del modelo (G64-STEP32, ancestro de P64) permite usarlo como referencia en estudios de escalado de grupo en DAPO.
- Prototipado rapido en entornos con una sola GPU: el base de 3B en cuantizacion de 8 o 4 bits mas el adaptador cabe en GPUs de consumo, lo que facilita pruebas locales de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 3B en float32 requiere aproximadamente 12 GB; en float16 unos 6-7 GB; en cuantizacion de 8 bits unos 4 GB y en 4 bits unos 2,5-3 GB, a lo que se suma el adaptador (por debajo de 1 GB).
- GPU recomendadas: A100 o H100 para servir en float16 con alto throughput; RTX 4090, RTX 3090 o A10G para despliegues de una sola GPU.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB o superiores en float16, y en GPUs de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusionan los pesos del adaptador en el base y se convierten a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| mtrl-qwen25-3b-en-is-dapo-g64-step32 | 3B (base) + LoRA | No disponible | en, is | qwen-research | Adaptador PEFT safetensors |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible en la informacion | Multilingue | qwen-research | Safetensors completos |
| Otros adaptadores de traduccion sobre Qwen2.5 | 3B (base) + LoRA | No disponible | Variable | Segun autor | Adaptador PEFT |

La comparativa se limita a la familia base porque no se dispone de datos de benchmarks ni de modelos alternativos especificos para el par ingles-islandes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere cargar el base Qwen/Qwen2.5-3B-Instruct en la revision exacta indicada; usar otra revision puede degradar o invalidar el ajuste.
- La licencia qwen-research impone restricciones de uso comercial; conviene revisar los terminos del modelo base antes de desplegarlo en produccion.
- Solo se documentan los idiomas ingles e islandes; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en traduccion de terminos tecnicos o nombres propios.
- No hay datos publicados de benchmarks, por lo que no se puede cuantificar la calidad de la traduccion frente a alternativas.
- El estado del optimizador y del generador aleatorio no se publica, lo que limita la reproducibilidad exacta del entrenamiento.
- El numero de descargas (15) y de likes (0) es muy bajo, lo que sugiere poca validacion por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huaq99/mtrl-qwen25-3b-en-is-dapo-g64-step32
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
