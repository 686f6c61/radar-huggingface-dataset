# ikimyaii/Transformer-1.3B-semi-structured-ELSA-90pct

## Resumen

Transformer-1.3B-semi-structured-ELSA-90pct es un modelo de lenguaje de 1.364 millones de parametros derivado de fla-hub/transformer-1.3B-100B mediante poda semi-estructurada al 90 % de esparsidad con el codigo oficial de ELSA (paper arXiv:2510.01650). Lo publica el usuario ikimyaii como linea base (baseline) para sus modelos EHWS, y no es un modelo entrenado desde cero ni afinado para una tarea: es un experimento de compresion que conserva el 10 % de los pesos de cada capa lineal podada, manteniendo el mismo numero de no-ceros en cada fila (proyeccion row-wise de ELSA, `--admm_comparison_group=row`).

La relevancia es metodologica: sirve para medir el coste en calidad de una poda semi-estructurada agresiva aplicada a un transformer denso de ~1.3B, con un protocolo reproducible (4096 pasos ADMM, z-step cada 32, lr 2e-4, lambda 0.01, 32.768 secuencias C4 de 2.048 tokens, 4,44 horas en una A100 40 GB). Los resultados son un aviso claro: la perplejidad se degrada de 9,77 a 90,74 en WikiText-2 y de 14,65 a 66,56 en C4, de modo que el modelo no es apto para produccion sino como referencia de investigacion.

El modelo conserva la arquitectura del base (transformer con capas de atencion de la familia flash-linear-attention), con embeddings y lm_head densos y todas las capas lineales internas de los bloques podadas. La esparsidad medida sobre los pesos publicados es 0,8999 y esta verificado que las 168 capas podadas mantienen el mismo numero de no-ceros por fila.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base fla-hub/transformer-1.3B-100B, atencion via flash-linear-attention) con poda semi-estructurada row-wise |
| Parametros totales | 1.364.297.728 (1,3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el base se entreno con secuencias de 2.048 tokens; contexto maximo no declarado) |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el base se entreno sobre C4, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Esparsidad | 90 % semi-estructurada (0,8999 medida; mismo numero de no-ceros por fila en 168 capas) |
| Tamano del repo | 5,5 GB |
| Modelo base | fla-hub/transformer-1.3B-100B |

## Arquitectura y entrenamiento

El modelo parte de fla-hub/transformer-1.3B-100B, un transformer de 1,3B parametros con capas de atencion implementadas en la libreria flash-linear-attention. Sobre ese checkpoint se aplica el algoritmo ELSA de poda con ADMM: 4096 pasos ADMM con un paso z cada 32 pasos, batch 1 con acumulacion de 8, learning rate 2e-4, lambda 0,01, precision bf16 y 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizador del propio modelo, semilla 0. Todo el proceso tardo 4,44 horas en una A100 de 40 GB. No hay entrenamiento adicional ni RLHF/DPO: es pura compresion post-hoc.

La innovacion es la proyeccion semi-estructurada por filas: cada fila de cada capa lineal podada conserva exactamente el 10 % de pesos de mayor magnitud, lo que garantiza carga de trabajo perfectamente equilibrada por fila en kernels dispersos. Se podan todas las capas lineales dentro de los bloques; embeddings y lm_head permanecen densos. El autor senala que la opcion `--admm_comparison_group=row` no esta reportada en el paper de ELSA y que el codigo de activacion de esa opcion es propio, mientras que la proyeccion es la del codigo oficial.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del modelo base, aunque severamente degradada por la poda.
- Razonamiento y conocimiento factual limitados: la perplejidad de 90,74 en WikiText-2 indica una calidad muy por debajo del base denso.
- Codigo y matematicas: no se han evaluado ni declarado resultados; no disponible.
- Tool calling / function calling: no soportado de forma nativa ni documentado.
- Agentes y razonamiento multi-paso: no documentado; el nivel de degradacion hace inviable su uso en pipelines agenticos.
- Capacidades multilingues: no declaradas; el entrenamiento del base sobre C4 sugiere dominio predominantemente ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Uso previsto: linea base de investigacion para comparar tecnicas de poda (modelos EHWS del mismo autor).

## Casos de uso

- Referencia de investigacion en poda: sirve como baseline fija contra la que comparar metodos de esparsidad semi-estructurada, con protocolo reproducible (ELSA oficial, semilla 0, 4,44 h en A100 40 GB) y perplejidades publicadas en WikiText-2 y C4.
- Estudio de kernels dispersos: al garantizar el mismo numero de no-ceros por fila en las 168 capas podadas, permite validar kernels de SpMM y medir el equilibrio de carga real en GPU sin ruido de distribucion irregular.
- Analisis de degradacion por esparsidad: util para trazar la curva calidad-esparsidad junto a variantes al 80 % o 95 % y decidir el punto de compromiso aceptable.
- Docencia y divulgacion: ejemplo concreto y reproducible de poda ADMM sobre un transformer de 1,3B, con todos los hiperparametros y coste computacional documentados.
- Pruebas de tooling de carga: verifica que un stack con flash-linear-attention, flash-attn y `AutoModelForCausalLM.from_pretrained` carga correctamente checkpoints podados con tensores dispersos.
- Auditoria de reproducibilidad: permite reejecutar el pipeline de ELSA con los mismos ajustes y comprobar la esparsidad medida (0,8999) frente a la nominal (0,90).
- No recomendado para atencion al cliente, generacion de codigo en produccion ni ninguna tarea de usuario final: la perplejidad de 66,56 en C4 descarta su uso practico.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluacion de ELSA (conjuntos de test WikiText-2 y C4 propios del paper, formula del paper, fp16, ejecucion unica):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Base denso (fla-hub/transformer-1.3B-100B) | 9,77 | 14,65 |
| Este modelo (90 % semi-estructurado) | 90,74 | 66,56 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible. La esparsidad medida sobre los pesos publicados es 0,8999.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,7 GB en bf16/fp16 (1,36B parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica cabe holgadamente en GPUs de 8 GB. La ventaja de la esparsidad solo se materializa con kernels dispersos compatibles.
- GPU recomendadas: el autor uso una A100 40 GB para el proceso de poda (4,44 h). Para inferencia basta una GPU consumer moderna; no se publican latencias ni throughput medidos.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090), siempre que el stack soporte los tensores dispersos.
- Opciones de despliegue: carga via `AutoModelForCausalLM.from_pretrained` con `flash-linear-attention` instalado (`import fla`) y `flash-attn` para la capa de atencion. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; la ausencia de GGUF y de kernels dispersos en esos motores lo hace improbable sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL WikiText-2 / C4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ELSA 90 %) | 1,3B | no disponible | 90,74 / 66,56 | no disponible | Hugging Face (0 descargas) |
| fla-hub/transformer-1.3B-100B (base denso) | 1,3B | no disponible | 9,77 / 14,65 | no disponible | Hugging Face |
| HGRN-1.3B @80 % (referencia del paper ELSA) | 1,3B | no disponible | no disponible en esta ficha | no disponible | codigo del paper |
| Alternativas densas de ~1,3B (p. ej. familia Llama/TinyLlama) | ~1,1-1,3B | 2.048-4.096 | no comparable directamente (otro protocolo) | variable | Hugging Face |

La comparacion directa solo es valida frente al base denso y frente a la referencia HGRN del paper, al compartir protocolo de evaluacion. Frente a modelos densos de tamano similar de otros linajes no hay resultados comparables publicados en la informacion disponible.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad se multiplica por 9,3 en WikiText-2 y por 4,5 en C4 respecto al base; el texto generado sera con alta probabilidad incoherente o repetitivo.
- Riesgo elevado de alucinacion y de errores gramaticales, consecuencia directa de la poda al 90 %.
- Resultados de una sola ejecucion (single run) y con semilla fija; no hay intervalos de confianza ni evaluaciones repetidas.
- La opcion de proyeccion row-wise no esta reportada en el paper de ELSA; el codigo que la activa es una anadido del autor, no validado por pares.
- Dependencia estricta de flash-linear-attention y flash-attn; sin ellos la carga o la inferencia pueden fallar.
- La esparsidad no se traduce automaticamente en aceleracion: sin kernels dispersos, el modelo ejecuta los pesos como si fueran densos y solo se obtiene la perdida de calidad.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar la licencia del modelo base.
- Idiomas no declarados; el base se entreno sobre C4, por lo que el castellano queda fuera del dominio previsto.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni pipeline declarado en Hugging Face.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Transformer-1.3B-semi-structured-ELSA-90pct
- Modelo base: https://huggingface.co/fla-hub/transformer-1.3B-100B
- Paper de ELSA: https://arxiv.org/abs/2510.01650
- Libreria flash-linear-attention: no disponible enlace directo en la informacion proporcionada
- Codigo oficial de ELSA: no disponible enlace directo en la informacion proporcionada
