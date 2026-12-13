# javadtaghia/gpt2-minibench-control

## Resumen

GPT-2 MiniBench Control es un conjunto de modelos de control obtenidos mediante ajuste fino supervisado de `openai-community/gpt2` (revision `607a30d7`) sobre el generador de puzzles MiniBench de Sophontic. Lo publica el investigador independiente javadtaghia como parte de un estudio de replicacion titulado "Does Sophontic's 124M Geometric Reasoner Reason? An Independent Check", cuyo objetivo es comprobar si el metodo de razonamiento latente de Sophontic aporta alguna ventaja real frente a un ajuste fino convencional. El resultado que documenta el autor es que no: los controles igualan al Geometric Reasoner en la metrica principal del benchmark.

El modelo no es un asistente de proposito general ni un modelo de razonamiento. Es un artefacto de evaluacion: se le presenta un puzzle seguido del separador `###` y debe predecir el siguiente token, que sera ` True` o ` False`. La entropia cruzada se calcula unicamente sobre ese token de respuesta. Su relevancia es metodologica, no de producto: sirve para auditar afirmaciones sobre capacidades de razonamiento en modelos pequenos y para demostrar que un transformer de 124M de parametros puede resolver MiniBench mediante un atajo superficial.

El repositorio ocupa 2.0 GB e incluye cuatro subcarpetas: tres ejecuciones principales de 5 epocas con semillas 0, 1 y 2, y una ejecucion de 1 epoca conservada por transparencia que esta infraentrenada y no debe usarse como control primario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124 millones (GPT-2 base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre puzzles sinteticos de MiniBench, sin declaracion de cobertura linguistica) |
| Licencia | MIT |
| Formato de pesos | safetensors (subcarpetas `gpt2_control_e5_s0`, `_s1`, `_s2`, `gpt2_control_1ep_s0_undertrained`) |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 estandar: un transformer decoder-only con atencion causal, sin modificaciones estructurales respecto al modelo base de OpenAI. No hay mezcla de expertos, ni atencion lineal, ni modulos de razonamiento latente. El autor incide en que la unica diferencia respecto al Geometric Reasoner de Sophontic es el procedimiento de entrenamiento: aqui se aplica ajuste fino supervisado convencional sobre el mismo modelo base.

Los datos proceden del generador MiniBench del propio Sophontic: 35.505 puzzles de entrenamiento mas 500 reservados para validacion, en niveles L1 a L10, con cero solapamiento exacto con el conjunto de test publicado. El formato de entrada es `<puzzle>\n###` y la supervision se limita al token de respuesta (` True` o ` False`). La optimizacion usa AdamW con learning rate 5e-5, weight decay 0.01, batch de 16 y 5 epocas, lo que equivale a 11.100 pasos. No se documenta RLHF, DPO ni ninguna fase de alineamiento. El codigo de entrenamiento esta en `control/train.py` del dataset `javadtaghia/gr124m-independent-study`.

## Capacidades

- Clasificacion binaria de puzzles MiniBench: dado un puzzle y el separador `###`, predice ` True` o ` False` comparando los logits de ambos tokens.
- Replica del protocolo de evaluacion de Sophontic: 3.000, 2.996 y 3.000 de 3.000 flips estrictos en las tres semillas principales.
- Precision en datos reservados de 99,8 %, 99,4 % y 99,8 % para las semillas 0, 1 y 2 respectivamente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas.
- No dispone de modo thinking, vision ni audio.
- No es un modelo generativo de texto util: su distribucion esta especializada en el token de respuesta tras el separador.

## Casos de uso

- Auditoria de afirmaciones de razonamiento: permite comprobar si un modelo que presume de razonamiento latente supera a un ajuste fino trivial sobre el mismo benchmark y el mismo modelo base. Es el proposito original del autor.
- Reproducibilidad de estudios: las tres semillas permiten estimar la varianza entre ejecuciones de un mismo protocolo de ajuste fino y detectar si las diferencias reportadas caen dentro del ruido.
- Control negativo en experimentos de interpretabilidad: util como linea base contra la que medir tecnicas de razonamiento latente, destilacion o prompting sobre GPT-2.
- Deteccion de atajos superficiales: al evaluar sobre puzzles decoy, donde el atajo falla y el modelo cae a nivel de azar, sirve para caracterizar que senales aprende realmente el clasificador.
- Docencia y formacion en evaluacion de modelos: ejemplo compacto (124M, 2 GB de repo) de como disenar un control experimental con semillas multiples y conjunto reservado.
- Validacion de pipelines de evaluacion: permite verificar que un harness de MiniBench produce los resultados esperados antes de aplicarlo a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del propio MiniBench, medidos como flips estrictos sobre 3.000 puzzles y como precision en el conjunto reservado de 500 puzzles.

| Ejecucion | Epocas | Semilla | Flips estrictos | Precision en reservado |
|---|---|---|---|---|
| `gpt2_control_e5_s0` | 5 | 0 | 3.000 / 3.000 | 99,8 % |
| `gpt2_control_e5_s1` | 5 | 1 | 2.996 / 3.000 | 99,4 % |
| `gpt2_control_e5_s2` | 5 | 2 | 3.000 / 3.000 | 99,8 % |
| `gpt2_control_1ep_s0_undertrained` | 1 | 0 | no disponible | 80,4 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124M parametros), mas overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU consumer.
- VRAM en fp16/bf16: alrededor de 0,25 GB de pesos, factible incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no se requiere hardware dedicado. Una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo; una GPU integrada o CPU moderna bastan para el volumen de evaluacion tipico.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3050 y similares.
- Opciones de despliegue: `transformers` con `GPT2LMHeadModel` y `GPT2TokenizerFast` segun el snippet de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF no hay ruta directa a llama.cpp sin conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MiniBench (flips) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-2 MiniBench Control (este) | 124M | 1024 | 3.000 / 3.000 (mejor semilla) | MIT | Hugging Face |
| Sophontic Geometric Reasoner 124M | 124M | no disponible | 3.000 / 3.000 segun el estudio | no disponible | referenciado en el blog del autor |
| GPT-2 base (`openai-community/gpt2`) | 124M | 1024 | no disponible (sin ajuste en MiniBench) | MIT | Hugging Face |

La comparativa relevante es contra el Geometric Reasoner de Sophontic: mismo modelo base, mismo benchmark y, segun el autor, mismo resultado, lo que cuestiona que el metodo de razonamiento latente aporte ventaja medible en esta tarea. Frente a GPT-2 sin ajustar no hay datos publicados de MiniBench en la informacion disponible.

## Limitaciones y advertencias

- Aprende un atajo superficial: en puzzles decoy, donde ese atajo no se cumple, la precision cae a nivel de azar. El propio autor lo advierte de forma explicita.
- No es un modelo de razonamiento; es un control de evaluacion. Usarlo como asistente o en produccion seria un error de categoria.
- La ejecucion `gpt2_control_1ep_s0_undertrained` esta infraentrenada (80,4 % en reservado) y no debe emplearse como control primario.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de GPT-2 y entrenarse solo con puzzles sinteticos, cualquier comportamiento fuera de ese dominio es impredecible.
- Riesgo de alucinacion: no aplica en el sentido habitual, porque el modelo solo emite ` True` o ` False`; el riesgo equivalente es la sobreconfianza en el atajo.
- Limitaciones de contexto e idioma: contexto nativo de 1024 tokens y sin cobertura linguistica declarada; los puzzles estan en el formato del generador de Sophontic.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base GPT-2 arrastra las condiciones de OpenAI para ese modelo; conviene revisarlas antes de un despliegue comercial.
- Caveat de produccion: los resultados de MiniBench no son extrapolables a otras tareas; el 99,8 % de precision no implica ninguna capacidad general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/javadtaghia/gpt2-minibench-control
- Articulo del autor: https://huggingface.co/blog/javadtaghia/does-sophontics-124m-geometric-reasoner-reason-an
- Dataset y codigo de entrenamiento: https://huggingface.co/datasets/javadtaghia/gr124m-independent-study
- Modelo base: https://huggingface.co/openai-community/gpt2
