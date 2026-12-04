# areevai/tranche-2b

## Resumen

Tranche-2B es un adaptador LoRA de rango 16 (28 millones de parametros entrenables) mas una cabeza de decision, montado sobre el modelo base Qwen/Qwen3.5-2B. Lo desarrolla areevai (MindGryd Software Private Limited) como parte del trabajo LenderBench, un benchmark de modelos de decision especializados para credito privado. El modelo no es un chat: se usa como codificador de texto con pooling del ultimo token para clasificar y ordenar 71 grupos de prestamistas directos de EE. UU. segun la probabilidad de que cada uno se convierta en un prestamista nuevo para un prestatario en un trimestre concreto.

El problema que aborda es el emparejamiento prestamista-prestatario en credito privado: dado un prestatario, un trimestre y la lista de prestamistas que ya tiene, predecir quien sera el siguiente en entrar. La entrada es el nombre del prestatario, el trimestre y los prestamistas existentes; la salida es un ranking con logits. Es relevante porque demuestra que un adaptador pequeno (0,2 GB de repositorio) puede igualar en precision a un modelo frontera como Claude Opus 5.5 con ejemplos recuperados, a una fraccion del coste y la latencia.

La model card es explicita: Tranche-2B no es el checkpoint mas preciso del paper y, para la mayoria de usos, Tranche-0.15B es la opcion preferible, ya que la diferencia de MRR (+0,003) no es distinguible estadisticamente y el modelo pequeno es unas seis veces mas rapido y requiere mucha menos GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer Qwen3.5-2B + cabeza de decision |
| Parametros totales | 2B (base) + 28M entrenables (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 segun la model card) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, head.safetensors) + configuracion JSON |

## Arquitectura y entrenamiento

El modelo combina el transformer de Qwen3.5-2B con un adaptador LoRA de rango 16 que aporta 28 millones de parametros entrenables, mas una cabeza de decision separada que produce logits sobre los 71 grupos de prestamistas candidatos. El uso previsto es como codificador de texto con pooling del ultimo token, no como modelo generativo conversacional. La libreria de carga es peft.

El entrenamiento se realizo sobre el dataset LenderBench, derivado de presentaciones publicas ante la SEC de business development companies. La particion temporal es: entrenamiento hasta finales de 2024, validacion en 2025 y test sobre 1.192 eventos prestatario-trimestre de 2026. El checkpoint publicado corresponde a la semilla 2 de tres ejecuciones del paper; se eligio por tener la mejor puntuacion de validacion. La model card indica que el pipeline de datos fue revisado por modelos de IA, que encontraron y corrigieron tres defectos. No se detalla en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Ranking de prestamistas: ordena los 71 grupos de prestamistas directos de EE. UU. por probabilidad de convertirse en nuevo prestamista de un prestatario en un trimestre dado.
- Filtrado de prestamistas existentes: excluye de la salida los prestamistas que el prestatario ya tiene, indicados en `existing_lenders`.
- Codificacion de texto con pooling del ultimo token sobre el nombre del prestatario, el trimestre y el historial de prestamistas.
- Salida de logits utilizables para ranking (no calibrados como probabilidades).
- Capacidades multilingues: solo ingles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de chat ni generativo en el uso previsto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Shortlist de prestamistas para originacion: un equipo de credito privado introduce el nombre del prestatario, el trimestre y los prestamistas actuales, y obtiene los cinco candidatos mas probables para priorizar el contacto comercial. Es adecuado porque el modelo esta entrenado especificamente sobre historial de financiacion de BDC.
- Analisis de competencia en carteras: dado un prestatario concreto, identificar que grupos de prestamistas tienen mas probabilidad de entrar en la siguiente ronda de financiacion, alimentando informes de inteligencia de mercado.
- Priorizacion de pipeline en banca de inversion: ordenar cientos de prestatarios por la probabilidad de que un prestamista objetivo aparezca en su siguiente operacion, usando el ranking inverso sobre los logits.
- Investigacion academica sobre credito privado: reproducir y extender los resultados de LenderBench con un checkpoint abierto bajo Apache-2.0, comparando contra el baseline de gradient boosting y contra modelos frontera.
- Evaluacion de coste frente a LLM frontera: usar Tranche-2B como alternativa de bajo coste (aproximadamente 1,78 USD por millon de decisiones en batch) frente a Claude Opus 5.5 (aproximadamente 1.312 USD por millon en batch) en tareas de ranking a gran escala.
- Senal auxiliar en modelos de riesgo: incorporar el ranking de nuevos prestamistas como feature en un modelo de scoring de credito o de probabilidad de refinanciacion.
- Prototipado rapido de sistemas de recomendacion B2B: reutilizar el patron encoder + cabeza de decision sobre Qwen3.5-2B para otras tareas de emparejamiento entidad-entidad con datos publicos.

## Benchmarks y rendimiento

Split de test: 1.192 eventos prestatario-trimestre de 2026. MRR es el rango reciproco medio; un ranking aleatorio puntua 0,077.

| Metodo | Top-1 | Top-10 | MRR |
|---|---|---|---|
| Este checkpoint (semilla 2) | no disponible | 0,462 | 0,228 |
| Paper, Tranche-2B, media de 3 semillas | 0,108 | 0,444 | 0,219 ± 0,007 |
| Tranche-0.15B, media de 3 semillas | 0,108 | 0,438 | 0,216 ± 0,001 |
| Gradient boosting sobre features de historial | 0,108 | 0,498 | 0,227 |
| Regla de popularidad reciente | 0,093 | 0,440 | 0,210 |
| Claude Opus 5.5 zero-shot | 0,087 | 0,411 | 0,198 |
| Claude Opus 5.5 con 8 ejemplos recuperados | 0,114 | 0,451 | 0,226 |

El checkpoint publicado es la ejecucion de la semilla 2, la mejor en validacion; la model card advierte que en datos nuevos cabe esperar aproximadamente 0,219 y no 0,228. Frente a Claude Opus 5.5 zero-shot, la diferencia pareada del paper es +0,021 MRR (intervalo del 95%: 0,003 a 0,038; p ajustada = 0,43), no significativa tras correccion por tests multiples. Frente a Claude Opus con ocho ejemplos recuperados es -0,008 (-0,026 a 0,010), tampoco significativa. El modelo mas preciso del paper es Tranche-GBM (sin pesos publicados), con MRR 0,303 frente a 0,263 de Claude Opus con ejemplos en el ajuste principal.

Coste y latencia: aproximadamente 1,78 USD por millon de decisiones en batch (31 USD por peticion individual) y 111 ms de latencia en GPU, frente a aproximadamente 1.312 USD por millon de Claude Opus en batch (1.946 USD con ejemplos) y unos 1,8 segundos de latencia. La model card senala que las puntuaciones varian ligeramente con el batching: con el batching de entrenamiento (entradas ordenadas por longitud, 256 por lote) el MRR es 0,2281 frente a 0,2279 en entrenamiento; el 98,8% de los eventos de test conservaron el mismo prestamista en primera posicion.

## Requisitos de hardware

- VRAM estimada: requiere una GPU de 24 GB para inferencia en bfloat16, segun la model card.
- GPU recomendadas: tarjetas de 24 GB o mas, como RTX 3090, RTX 4090, A10G, L4 (24 GB), A100 o H100.
- Cabe en GPU de consumo: si, en RTX 3090 o RTX 4090 de 24 GB; no en tarjetas de 16 GB o menos sin cuantizacion adicional, que no esta documentada.
- Opciones de despliegue: carga mediante peft y el codigo `tranche.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo estandar su encaje en esos servidores no esta soportado por la informacion disponible.
- Latencia y throughput: 111 ms por decision en GPU; coste de aproximadamente 1,78 USD por millon de decisiones en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR (test 2026) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tranche-2B | 2B base + 28M adaptador | no disponible | 0,219 (media de 3 semillas) | Apache-2.0 | Pesos en Hugging Face |
| Tranche-0.15B | 0,15B base + adaptador | no disponible | 0,216 | Apache-2.0 | Pesos en Hugging Face |
| Tranche-GBM | no aplica (gradient boosting) | no aplica | 0,303 (ajuste principal) | no disponible | Solo codigo, sin pesos |
| Claude Opus 5.5 (zero-shot) | no disponible | no disponible | 0,198 | propietaria | API |

La diferencia entre Tranche-2B y Tranche-0.15B (+0,003 MRR, intervalo del 95%: -0,011 a 0,016) no es distinguible en precision, mientras que Tranche-2B tiene aproximadamente 15 veces mas parametros y seis veces mas latencia (111 ms frente a 20 ms) y exige 24 GB de GPU. Frente a Claude Opus 5.5, la ventaja en precision no es significativa; la ventaja real es de coste y velocidad.

## Limitaciones y advertencias

- Entrenado solo con presentaciones de business development companies, que cubren una parte del credito privado; no ve a los prestamistas que rechazaron o perdieron una operacion.
- La tarea es dificil: el prestamista correcto queda primero aproximadamente una de cada nueve veces y en el top diez algo menos de la mitad de las veces. Una regla simple de popularidad reciente alcanza MRR 0,210.
- Funciona bien para prestatarios que ya tienen prestamistas, y solo cuando las presentaciones del trimestre anterior ya son publicas.
- Testeado sobre dos trimestres completos de 2026 mas 31 eventos de un tercero; el comportamiento de los prestamistas cambia, por lo que conviene reajustar con presentaciones mas recientes. En el paper, los modelos reajustados con datos hasta 2025 ganan entre 0,04 y 0,05 MRR en 2026 (Tranche-2B no se reajusto).
- Las puntuaciones son logits: sirven para ordenar, no como probabilidades calibradas.
- Los nombres en `existing_lenders` deben escribirse exactamente como aparecen en `m.candidates`.
- Las puntuaciones varian ligeramente con el tamano de lote y el padding por la aritmetica en bfloat16.
- El pipeline de datos fue revisado por modelos de IA, que encontraron y corrigieron tres defectos; persiste el riesgo de errores residuales.
- Es una ayuda para preseleccion, no un tomador de decisiones; nada de lo publicado constituye asesoramiento financiero.
- Solo soporta ingles.
- Licencia Apache-2.0 para los pesos, igual que el modelo base; los datos de entrenamiento derivan de presentaciones publicas ante la SEC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/areevai/tranche-2b
- Modelo pequeno: https://huggingface.co/areevai/tranche-0.15b
- Dataset LenderBench: https://huggingface.co/datasets/areevai/lenderbench
- Codigo: https://github.com/AreevAI/lenderbench
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24774264
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
