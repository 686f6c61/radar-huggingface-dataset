# mrakai/adaption_general_qa_pairs

## Resumen

`mrakai/adaption_general_qa_pairs` es un adaptador LoRA de PEFT entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`, un transformer de 4.000 millones de parametros de la familia Qwen3.5. Lo publica el usuario `mrakai` y se ha generado con AutoScientist, la herramienta de ajuste fino de Adaption Labs, sobre un conjunto de datos de pares pregunta-respuesta de proposito general (`general_qa_pairs`).

El adaptador modifica el comportamiento conversacional del modelo base en tareas de QA general: el conjunto de entrenamiento abarca 6.332 filas de formato chat repartidas en mas de 45 dominios, con historia (11%), deportes (10%), ciencia (9%) y geografia (7%) como areas dominantes. El objetivo practico es especializar un modelo de 4B en respuestas conversacionales de dominio general sin reentrenar los pesos completos, manteniendo el coste de despliegue del modelo base.

Su relevancia actual es acotada pero ilustrativa: es un ejemplo de adaptador ligero (0,3 GB) generado de forma automatizada en BF16 con pesos maestros FP32, que se puede fusionar en el modelo base para inferencia en GPU de consumo. No hay resultados de benchmark publicados ni descargas registradas, por lo que debe tratarse como un artefacto experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | 4B en el modelo base; solo el adaptador LoRA es entrenable (r=32, alpha=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en FP32; entrenamiento en BF16 mixto. Cuantizaciones del base (GGUF, AWQ, GPTQ) no especificadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las capas `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj` del modelo base. Los hiperparametros de entrenamiento incluyen rango LoRA 32, alpha 64, dropout 0,05, 3 epocas, learning rate 1e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,1, weight decay 0,01, `max_grad_norm` 1 y `train_on_inputs: false`. El entrenamiento se realizo en precision mixta BF16 con pesos maestros FP32, y el adaptador se guarda directamente en FP32.

Los datos provienen de 6.332 filas adaptadas en formato chat con una distribucion dominada por historia (11%), deportes (10%), ciencia (9%), geografia (7%), entretenimiento (6%) y musica (5%), y colas muy finas en dominios como derecho, finanzas, marketing o roleplay (0%). No se indica el numero de tokens de entrenamiento ni la composicion del dataset fuente (`general_qa_pairs`), ni si hubo etapas de RLHF o DPO posteriores al SFT. La unica innovacion destacable es el propio flujo de AutoScientist con 5 evaluaciones intermedias (`n_evals: 5`) y tamano de batch automatico.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas de dominio general en formato chat.
- Cobertura amplia de temas en el conjunto de entrenamiento: historia, deportes, ciencia, geografia, entretenimiento, musica, naturaleza, cocina, cultura, viajes, tecnologia, medicina, matematicas basicas, etc.
- Razonamiento y codigo limitados a lo que el modelo base Qwen3.5-4B aporte, ya que los dominios `code` y `math` representan solo el 1% y el 2% de los datos.
- Soporte de tool calling / function calling: no disponible (no se documenta en la card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: restringidas al ingles segun la card.
- Capacidad especial: ninguna documentada por el autor.

## Casos de uso

- Asistente de preguntas frecuentes en ingles: el adaptador ajusta el estilo y la cobertura tematica sobre el base de 4B para responder consultas de cultura general en un chat multiuso, con un coste de inferencia reducido al ser un modelo de 4B.
- Prototipado rapido de chatbots tematicos: al fusionar el LoRA con `merge_and_unload()` y desplegarlo con Hugging Face `pipeline`, se valida el comportamiento conversacional sin reentrenar el modelo completo.
- Generacion de material didactico de trivia o quiz: la distribucion del dataset (historia, deportes, ciencia, geografia) es adecuada para generar preguntas y respuestas de referencia en esos temas.
- Evaluacion de herramientas AutoScientist: sirve como caso de estudio para comparar la efectividad de un flujo LoRA automatizado frente al modelo base en tareas de QA.
- Base para ajustes especificos de nicho: al ser un adaptador PEFT, se puede mantener o descartar segun el dominio, permitiendo combinar con otros adaptadores o sustituirlo por uno mas especializado sin cambiar el despliegue.
- Investigacion academica sobre adaptadores ligeros: util para estudiar el efecto de SFT de bajo rango sobre un modelo de 4B, con hiperparametros completamente documentados.

## Benchmarks y rendimiento

El autor solo reporta una metrica: win rate frente al modelo base en el dominio `general`, con un 41%. Es decir, el adaptador pierde mas veces que el base en esa evaluacion (el 59% restante favorece al base o empata). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

| Metrica | Adaptador | Modelo base | Notas |
|---|---|---|---|
| Win rate en `general` | 41% | 59% (implícito) | Evaluacion propia del autor, sin detalle de metodologia |

## Requisitos de hardware

- VRAM estimada para el modelo base de 4B: en FP16/BF16 aproximadamente 8-10 GB; en cuantizacion 4-bit alrededor de 3-4 GB. El adaptador LoRA en FP32 anade unos 0,3 GB y se puede fusionar en el base.
- GPU recomendadas: GPU con 16 GB o mas (RTX 4090, A10G, L4, A100, H100) para inferencia en BF16 sin cuantizar; RTX 4070 Ti / 4080 o similares de 12 GB pueden ser suficientes con cuantizacion.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de 8-12 GB con cuantizacion del modelo base (no verificado por el autor).
- Opciones de despliegue: `transformers` + `peft` con `merge_and_unload()`, como indica la card. vLLM, llama.cpp, Ollama o TGI no se mencionan; dado que se publica como adaptador PEFT y no como GGUF, las rutas estanndar requieren fusionar antes de exportar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Notas |
|---|---|---|---|---|---|
| mrakai/adaption_general_qa_pairs | 4B (base) + LoRA r=32 | no disponible | SFT/LoRA via AutoScientist | other | Win rate 41% vs base en `general` |
| Qwen/Qwen3.5-4B | 4B | no disponible | Base | no disponible en la info | Modelo base de referencia; supera al adaptador en la unica metrica reportada |
| Otros adaptadores LoRA para QA general sobre Qwen | no disponible | no disponible | LoRA | variable | Sin datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos de uso comercial; hay que consultar la licencia exacta del repositorio antes de desplegar en produccion.
- Solo ingles: la model card declara `language: en`, por lo que el uso en castellano u otros idiomas no esta soportado oficialmente.
- Rendimiento inferior al base: el unico resultado publicado (win rate del 41%) indica que el adaptador empeora frente al modelo base en evaluaciones generales, por lo que su valor practico es dudoso sin evaluacion adicional.
- Dominios infrarrepresentados: areas como derecho, finanzas, marketing o roleplay tienen porcentajes cercanos a 0% en los datos, lo que puede degradar la respuesta en esos temas.
- Riesgo de alucinacion: no se documentan evaluaciones de factuality ni filtros de seguridad.
- Sin datos de contexto: se desconoce la longitud de contexto efectiva del modelo base y del adaptador.
- Unica evaluacion del autor: la metodologia del win rate no se detalla, y no hay benchmarks estandar para contrastar.
- Cero descargas y cero likes en el momento de la publicacion, y actualizacion solo un minuto despues de la creacion: senal de que es un artefacto experimental recien publicado.

## Enlaces

- Hugging Face: https://huggingface.co/mrakai/adaption_general_qa_pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
