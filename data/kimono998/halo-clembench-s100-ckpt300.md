# kimono998/halo-clembench-s100-ckpt300

## Resumen

halo-clembench-s100-ckpt300 es un ajuste fino del modelo openai/gpt-oss-20b, desarrollado por el usuario kimono998 para la competicion White Circle Halo Competition, en la pista `ft-gpt-oss`. El modelo parte de la arquitectura gpt_oss de 20.914.757.184 parametros y ha sido especializado mediante LoRA (r=32 sobre atencion y expertos, fusionado en los pesos en bf16) sobre el config `s100` del dataset kimono998/halo-clembench-sft, orientado a partidas multirretorno de clembench.

El objetivo del ajuste es el juego conversacional multirretorno dentro del marco de evaluacion clembench, un entorno que mide la capacidad de un modelo para mantener coherencia, seguir instrucciones y cooperar a lo largo de varias interacciones. El checkpoint publicado corresponde al paso 300 del entrenamiento.

Es relevante como ejemplo de especializacion de un modelo abierto de gran tamano para una tarea acotada de evaluacion, y porque incorpora una plantilla de chat particular: escribe un canal de analisis vacio antes de cada respuesta, de modo que el modelo responde sin razonamiento explicito. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpt_oss (transformer, presumiblemente con mezcla de expertos segun el modelo base) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gpt_oss del modelo base openai/gpt-oss-20b, un transformer de aproximadamente 20.900 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 32 sobre las capas de atencion y sobre los expertos, posteriormente fusionado en los pesos en precision bf16. El entrenamiento se realizo sobre el config `s100` del dataset kimono998/halo-clembench-sft, compuesto por partidas multirretorno de clembench. El checkpoint publicado corresponde al paso 300 de la ejecucion.

La innovacion tecnica destacable no esta en la arquitectura, sino en la plantilla de chat incluida en el repositorio: es la misma que se uso durante el entrenamiento y escribe un canal de analisis vacio antes de cada respuesta. El efecto es que el modelo genera respuestas sin cadena de razonamiento explicita, lo que condiciona tanto el estilo de salida como el consumo de tokens. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multirretorno, orientada a partidas de clembench.
- Seguimiento de instrucciones y coherencia a lo largo de interacciones encadenadas.
- Respuesta sin razonamiento explicito: la plantilla de chat fuerza un canal de analisis vacio antes de cada respuesta.
- Capacidades heredadas del modelo base openai/gpt-oss-20b, cuyo detalle no se especifica en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multietapa: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion en clembench: el modelo esta disenado especificamente para jugar partidas multirretorno en el marco clembench, por lo que su uso principal es la participacion en dicha evaluacion y la comparacion de checkpoints dentro de la competicion.
- Investigacion sobre ajuste fino con LoRA: sirve como referencia de como un LoRA de rango 32 sobre atencion y expertos, fusionado en bf16, modifica el comportamiento conversacional de un modelo base de 20.000 millones de parametros.
- Estudio de plantillas de chat y modos de respuesta: al incorporar una plantilla que escribe un canal de analisis vacio, permite analizar como la ausencia de razonamiento explicito afecta a la calidad de las respuestas en tareas de dialogo.
- Generacion de dialogos sinteticos para juegos de mesa o entornos de evaluacion: el modelo puede producir turnos de conversacion coherentes en el contexto de partidas estructuradas, utiles para aumentar datos de entrenamiento de otros sistemas.
- Pruebas de integracion con transformers: al cargarse con `AutoModelForCausalLM.from_pretrained` y usar la plantilla del tokenizer tal cual, es adecuado para validar pipelines de inferencia con la libreria transformers.
- Reproduccion de experimentos de la competicion: permite reproducir el checkpoint 300 de la ejecucion `s100` y compararlo con otros checkpoints o configuraciones del mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 42 GB solo para los pesos (20.914.757.184 parametros a 2 bytes), mas el overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 21 GB para los pesos; en 4 bits, alrededor de 11 GB, aunque no se confirma que existan cuantizaciones publicadas para este checkpoint.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o varias GPU con suficiente memoria agregada; una RTX 4090 de 24 GB no es suficiente en bf16.
- GPU de consumo: posible en RTX 4090 o RTX 3090 solo con cuantizacion agresiva (4 bits) y siempre que se genere o convierta una cuantizacion compatible, ya que el repositorio solo publica safetensors en bf16.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained`; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-clembench-s100-ckpt300 | 20.914.757.184 | no disponible | no disponible | Hugging Face (kimono998) |
| openai/gpt-oss-20b | aproximadamente 20.900 millones | no disponible | no disponible | Hugging Face (openai) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con su modelo base openai/gpt-oss-20b, del que hereda arquitectura y tamano; las diferencias se limitan al ajuste fino con LoRA sobre el dataset de clembench y a la plantilla de chat. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al heredar el modelo base, podria arrastrar los sesgos de openai/gpt-oss-20b, pero no se documentan.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el ajuste sobre dialogos de juego no garantiza robustez fuera de ese dominio.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados ni longitud de contexto; el entrenamiento se centro en partidas de clembench, por lo que el rendimiento fuera de ese dominio es incierto.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Plantilla de chat especifica: el modelo responde sin razonamiento explicito porque la plantilla escribe un canal de analisis vacio; usar otra plantilla puede degradar el comportamiento.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y corresponde a un checkpoint intermedio (paso 300) de una ejecucion de competicion, no a un modelo validado para produccion.
- Formato unico: solo se publican pesos safetensors en bf16, sin cuantizaciones GGUF ni versiones optimizadas para motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimono998/halo-clembench-s100-ckpt300
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de ajuste fino: https://huggingface.co/datasets/kimono998/halo-clembench-sft
