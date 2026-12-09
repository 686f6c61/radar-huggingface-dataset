# calebt9990/sentinel-looped-moe-34m-a19m-c1

## Resumen

SentinelLooped-MoE-34M-A19M-C1 es un modelo de lenguaje causal compacto entrenado desde cero por el autor independiente calebt9990. Combina dos ideas arquitectonicas poco habituales en modelos de este tamano: una topologia de profundidad recurrente (recurrent-depth) y una mezcla de expertos (MoE) en el nucleo. El resultado es un modelo de 34,4 millones de parametros totales con 19,2 millones activos por token, lo que lo situa en la categoria de modelos ultraligeros para experimentacion.

El modelo se entreno sobre 497,88 millones de tokens unicos de un corpus curado denominado v4-C1, con un schedule Warmup-Stable-Decay (WSD) y una combinacion de optimizadores Muon NS-5 en 3D por lotes y AdamW. Su interes principal es de investigacion: demuestra que es viable aplicar profundidad recurrente con enrutamiento MoE top-3 en un presupuesto de computo muy reducido, y publica metricas de ganancia por bucle (loop gain) y de equilibrio de carga de expertos.

Este checkpoint sirve ademas como backbone preentrenado para otro modelo del mismo autor, sentinel-curator-34m-a19m-c1. Esta publicado bajo licencia Apache-2.0, solo en ingles y con pesos en safetensors que requieren codigo personalizado (trust_remote_code) para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con profundidad recurrente (recurrent-depth) y MoE en el nucleo |
| Parametros totales | 34.422.496 (34,4M) |
| Parametros activos | 19,2M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code) |

## Arquitectura y entrenamiento

La topologia de profundidad se compone de 2 capas densas de prelude, 4 capas MoE en el nucleo que se reutilizan K=3 veces (16 capas efectivas) y 2 capas densas de coda. El ancho oculto es d=256 con 4 cabezas de atencion. Cada capa del nucleo contiene 32 expertos enrutados mas 1 experto compartido (d_ff=256), con enrutamiento top-3. El modelo se entreno sobre 497,88M tokens unicos del corpus v4-C1 con schedule WSD y optimizacion combinada de Muon NS-5 (en 3D por lotes) y AdamW.

La innovacion destacable es la profundidad recurrente: las mismas capas MoE se aplican varias veces, de modo que el modelo puede incrementar su computo efectivo en inferencia sin aumentar el numero de parametros. El autor reporta una ganancia por bucle medible: al pasar de K=1 a K=3, el BPB baja de 1,1471 a 1,0907 (una mejora de 0,0564). El equilibrio de carga de expertos se mantiene entre 0,93x y 1,07x en los 32x4 expertos, sin expertos muertos.

## Capacidades

- Generacion de texto causal en ingles.
- Razonamiento basico y continuacion de texto tecnico (el ejemplo de la model card arranca con un enunciado matematico sobre numeros primos).
- Generacion de codigo y matematicas, con BPB relativamente bajo en los dominios pile_code (0,89209) y pile_math (1,80991) del conjunto de evaluacion.
- Control del numero de bucles en inferencia mediante el parametro num_loops de generate_text.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Experimentacion en arquitecturas recurrent-depth: el modelo permite medir el efecto del numero de bucles sobre la perplejidad en un entorno de bajo coste, gracias a su tamano de 34,4M parametros y a la metrica de loop gain publicada.
- Investigacion sobre MoE y enrutamiento: con 32 expertos enrutados por capa y equilibrio documentado, sirve para estudiar politicas de balanceo de carga y comportamiento de expertos compartidos en modelos pequenos.
- Prototipado rapido de pipelines de generacion de texto en ingles: al ocupar decimas de GB, se puede desplegar en cualquier GPU consumer o incluso en CPU para pruebas de integracion.
- Fine-tuning como backbone: el checkpoint esta pensado como base preentrenada para modelos derivados (el autor lo usa en sentinel-curator), por lo que es adecuado para tareas de ajuste supervisado sobre dominios concretos en ingles.
- Docencia y demostraciones: su tamano reducido permite ejecutar ejemplos de MoE y profundidad recurrente en portatiles con GPU modesta.
- Evaluacion comparativa de tecnicas de entrenamiento: el uso de Muon NS-5 y WSD queda documentado, lo que permite reproducir o comparar recetas de optimizacion en modelos de escala similar.
- Generacion de texto tecnico y matematico de baja exigencia: adecuado para autocompletar enunciados o borradores en dominios de codigo y matematicas, donde sus metricas BPB son mejores.

## Benchmarks y rendimiento

El autor publica metricas de bits por byte (BPB) sobre un conjunto de cuatro dominios, no benchmarks estandar como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| BPB macro (4 dominios) | 1,29042 |
| BPB v4_holdout | 1,12505 |
| BPB pile_math | 1,80991 |
| BPB pile_code | 0,89209 |
| BPB pile_wiki | 1,33462 |
| Loop gain K=1 | 1,1471 BPB |
| Loop gain K=3 | 1,0907 BPB |
| Equilibrio de expertos | 0,93-1,07x (sin expertos muertos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 para los 34,4M parametros, mas overhead de activaciones y del codigo personalizado; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada son suficientes. Para entrenamiento o fine-tuning, una RTX 3090/4090 o A100 acelera el proceso pero no es imprescindible.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas y en muchas integradas.
- Opciones de despliegue: al requerir trust_remote_code y codigo personalizado (metodo generate_text, parametro num_loops), el despliegue esta pensado para transformers con Python. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SentinelLooped-MoE-34M-A19M-C1 | 34,4M totales / 19,2M activos | no disponible | Apache-2.0 | Profundidad recurrente + MoE top-3; solo ingles |
| SmolLM-135M | 135M | 2.048 tokens | Apache-2.0 | Transformer denso, mas parametros y contexto documentado |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache-2.0 | Mucho mayor, entrenado sobre 3T tokens |
| Pythia-70M | 70M | 2.048 tokens | Apache-2.0 | Denso, sin MoE ni recurrencia |

La comparacion directa es dificil porque SentinelLooped-MoE es un modelo de investigacion sin benchmarks estandar publicados. Frente a densos de tamano similar, su ventaja es el menor coste por token (19,2M activos) y la posibilidad de escalar computo en inferencia via bucles; su desventaja es la falta de datos comparables y el limitado soporte de herramientas de despliegue.

## Limitaciones y advertencias

- Modelo entrenado solo en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Entrenado sobre menos de 500M tokens, un volumen muy inferior al de modelos de produccion; la calidad y la cobertura del conocimiento son limitadas.
- Riesgo alto de alucinacion y de generar texto incoherente en dominios poco representados.
- No se documenta la longitud de contexto soportada, lo que impide planificar usos con ventanas largas.
- Requiere trust_remote_code y codigo personalizado, lo que implica revisar y auditar el codigo remoto antes de ejecutarlo en produccion.
- No hay soporte documentado en motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que complica el despliegue escalable.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; no hay validacion externa de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero la falta de benchmarks y de garantias de calidad desaconseja su uso en produccion sin evaluacion propia.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un corpus curado no publico, no se puede evaluar la composicion ni los sesgos del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/calebt9990/sentinel-looped-moe-34m-a19m-c1
- Modelo derivado (curator): https://huggingface.co/calebt9990/sentinel-curator-34m-a19m-c1
- Codigo y registro de investigacion: https://github.com/calebtt/sentinel-looped-moe
