# LaferriereJC/minimind3-1m-v9-custom-rl-r25

## Resumen
MiniMind-3 1M v9 Custom-Domain DAPT + Lattice + Mixed SFT + 25-Round RL (R25) es un modelo de lenguaje de escala experimental (aproximadamente 1,07 millones de parametros) desarrollado por el usuario LaferriereJC y publicado en Hugging Face. Se trata de una variante de la familia MiniMind-3, orientada a explorar el entrenamiento en dominios personalizados mediante adaptacion continua (DAPT) sobre articulos de arXiv condensados, seguida de mid-training con "lattice", SFT mixto y un curriculum de RL en 25 rondas (GRPO/DAPO).

El modelo emplea una arquitectura transformer de tipo `minimind_v2` con 4 capas y `n_loops=4`, incorporando dos innovaciones propias: F-45 RelPosBias (sesgo de posicion relativa) y F-46 4D Intra-Doc Mask (mascara intra-documento de 4 dimensiones), con tokenizador BPE de 1K. Su relevancia es principalmente de investigacion: sirve como banco de pruebas de bajo coste para estudiar tecnicas de RL, DAPT y curricula de entrenamiento, no como modelo de proposito general.

Los resultados publicados en el holdout muestran un rendimiento muy limitado (Macro-F1/Pass de 0,0250 en R25, con 5/200 aciertos), lo que es coherente con un modelo de 1M de parametros y un vocabulario de 1K tokens. Es util como referencia de investigacion y como ejemplo reproducible de pipeline completo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `minimind_v2` (v9): 4 capas, `n_loops=4`, `global_nope=False`, F-45 RelPosBias, F-46 4D Intra-Doc Mask |
| Parametros totales | 1.076.608 (1,07 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tamano de repo es 0.0 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`, `custom_code`) |

## Arquitectura y entrenamiento
El modelo es un transformer compacto de la familia MiniMind-3 (etiqueta `minimind_v2`) con 4 capas y 4 bucles de reutilizacion (`n_loops=4`), lo que implica un peso compartido entre iteraciones. Incorpora dos modificaciones de atencion: F-45 RelPosBias, un sesgo de posicion relativa aprendido, y F-46 4D Intra-Doc Mask, una mascara de 4 dimensiones que restringe la atencion dentro de cada documento. El tokenizador es un BPE de 1K tokens, extremadamente reducido, lo que limita la expresividad del modelo. El parametro `global_nope=False` indica que no se usa atencion global sin posicion.

El entrenamiento se organizo en cuatro fases documentadas: (1) DAPT sobre `dapt_70_30_mix.jsonl`, compuesto por un 70 % de articulos de arXiv condensados y un 30 % de replay general, con una reduccion de `val_ntp` de 2,9560 a 2,1548; (2) mid-training con "lattice", que alcanza un `val_ntp` de 2,1803; (3) SFT mixto con 5.015 filas que combinan `method_code`, `organic_arxiv_qa`, matematicas, comprension lectora e IFEval; y (4) un curriculum unificado de RL en 25 rondas (R1..R25) con GRPO/DAPO. La model card reporta una metrica `closed_think` (etiquetas think cerradas) que evoluciona de 0,580 en SFT a 0,660 en R25.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modo "think" (etiquetas think), segun la metrica `closed_think` reportada.
- Capacidad de seguir instrucciones muy limitada: 0/50 en el holdout de Instruction en R25.
- Comprension lectora basica: 5/50 en el holdout de ReadingComp en R25.
- Matematicas y codigo: 0/50 en ambos holdouts en todas las rondas reportadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales: dominio personalizado de articulos de arXiv (DAPT), modo think, y entrenamiento RL con GRPO/DAPO.

## Casos de uso
- Investigacion de tecnicas de RL: el modelo sirve como banco de pruebas reproducible para estudiar GRPO/DAPO y curricula de 25 rondas en un entorno de 1M de parametros, con bajo coste de computo y resultados rapidos de iterar.
- Estudio de DAPT en dominios cientificos: el pipeline de `dapt_70_30_mix.jsonl` (70 % arXiv + 30 % replay) permite analizar como afecta la adaptacion continua al dominio a un modelo pequeno y medir el `val_ntp` antes y despues.
- Validacion de arquitecturas de atencion: las modificaciones F-45 RelPosBias y F-46 4D Intra-Doc Mask se pueden ablacionar en este modelo para medir su impacto en tareas de comprension lectora y generacion.
- Prototipado de pipelines de entrenamiento: el modelo documenta un flujo completo (DAPT, mid-training, SFT, RL) que puede servir de plantilla para experimentos con modelos mayores.
- Evaluacion de tokenizadores de vocabulario reducido: el BPE de 1K permite estudiar el efecto de un vocabulario minimo en tareas de generacion y en la metrica `closed_think`.
- Docencia y formacion: por su tamano (1,07 M de parametros) y su ejecucion en CPU/GPU consumer, es adecuado para demostrar conceptos de transformers, SFT y RL en entornos educativos.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes autonomos ni aplicaciones comerciales, dado su rendimiento en holdout (5/200 aciertos en el mejor checkpoint).

## Benchmarks y rendimiento
Los datos de la model card corresponden al holdout `id_holdout_four_lane_512_20261205.jsonl` con Rust `rp=1.25` y `seed=42`:

| Checkpoint | Macro-F1 / Pass | ReadingComp | Instruction | Math | Code | `closed_think` | `tok/s` |
|---|---|---:|---:|---:|---:|---:|---:|
| SFT | 0,0300 (6/200) | 5/50 | 1/50 | 0/50 | 0/50 | 0,580 | 256,0 |
| R5 | 0,0200 (4/200) | 4/50 | 0/50 | 0/50 | 0/50 | 0,650 | 372,1 |
| R10 | 0,0150 (3/200) | 3/50 | 0/50 | 0/50 | 0/50 | 0,650 | 356,6 |
| R15 | 0,0100 (2/200) | 2/50 | 0/50 | 0/50 | 0/50 | 0,650 | 390,2 |
| R20 | 0,0300 (6/200) | 5/50 | 1/50 | 0/50 | 0/50 | 0,640 | 372,1 |
| R25 | 0,0250 (5/200) | 5/50 | 0/50 | 0/50 | 0/50 | 0,660 | 410,26 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones, dado que el modelo tiene 1,07 M de parametros (unos 4 MB en FP32).
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: `transformers` (libreria declarada, con `custom_code`), y previsiblemente llama.cpp/Ollama si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: el autor reporta entre 256,0 y 410,26 tokens por segundo en el entorno de evaluacion; el throughput aumenta con las rondas de RL (de 256,0 en SFT a 410,26 en R25).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMind-3 1M v9 R25 (este modelo) | 1,07 M | no disponible | Macro-F1/Pass 0,0250 (holdout propio) | no disponible | Hugging Face |
| Modelos de la familia MiniMind-3 (otras variantes) | ~1 M | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Modelos de juguete tipo nanoGPT / tiny-llama | 1-10 M | variable | no disponible | variable | no disponible en la informacion proporcionada |

No se dispone de comparativas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Rendimiento muy bajo en el holdout: 5/200 aciertos en R25 (Macro-F1/Pass 0,0250), 0/50 en Math y Code, y 0/50 en Instruction. No es apto para tareas de proposito general.
- Vocabulario BPE de solo 1K tokens: limita severamente la cobertura lexica y la calidad de generacion.
- Tamano de 1,07 M de parametros: la capacidad de razonamiento y conocimiento del mundo es minima.
- Sesgos conocidos: no disponibles; el entrenamiento se basa en articulos de arXiv y datos generales de replay, lo que puede introducir sesgos academicos.
- Riesgo de alucinacion: alto, dado el bajo rendimiento en tareas factuales y de comprension.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de cualquier uso en produccion.
- Caveat para produccion: el modelo usa `custom_code` en `transformers`, lo que exige confiar en el codigo del autor al cargarlo (`trust_remote_code`); revisar el codigo antes de ejecutarlo.
- Las metricas reportadas son de un holdout propio del autor, no de benchmarks estandar, y no son directamente comparables con otros modelos.

## Enlaces
- Hugging Face: https://huggingface.co/LaferriereJC/minimind3-1m-v9-custom-rl-r25
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
