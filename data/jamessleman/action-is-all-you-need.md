# jamessleman/action-is-all-you-need

## Resumen

Action Is All You Need es una familia de cuatro modelos decoder-only de pequeno tamano (125,8 M, 286,3 M, 536,9 M y 896,5 M de parametros) entrenados desde cero exclusivamente sobre trazas de agentes: definiciones de herramientas, llamadas a herramientas, resultados de esas llamadas y el texto que las conecta. Los desarrollan Thiago Patzdorf y James (Genesis Innovation) y se publican como working paper el 12 de noviembre de 2026. El objetivo no es conversar, sino medir si el modelo emite la accion correcta (nombre de herramienta y argumentos) dado un historial de interaccion.

La propuesta es deliberadamente estrecha: en lugar de ajustar un modelo generalista para que aprenda a llamar funciones, se entrena un transformer pequeno unicamente con datos de tool calling. El resultado es un modelo que, en su formato nativo, resuelve la primera llamada correcta en el 95,2% de los casos (A-897) y la llamada completa con todos los argumentos en el 72,0%, con una latencia de 0,20 s por llamada, cinco veces inferior a la de un modelo generalista de produccion.

Es relevante porque demuestra que un modelo de menos de 1 B de parametros, entrenado con unos 5,22 B de tokens por unos 61 dolares de GPU, puede ser competitivo con un modelo generalista en una tarea acotada y servir como componente rapido dentro de una arquitectura compuesta (el par A-897 + modelo generalista alcanza el 64,8% de llamada completa). No obstante, los propios autores advierten que las cifras no son comparables con benchmarks publicos como BFCL o SWE-bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base nanochat) |
| Parametros totales | 125,8 M (A-126); 286,3 M (A-286); 536,9 M (A-537); 896,5 M (A-897) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos PyTorch en fp32/bf16 segun nanochat) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (pesos y codigo); paper CC BY 4.0 |
| Formato de pesos | `model_*.pt` (state dict PyTorch) y `meta_*.json`; tokenizer en `tokenizer.pkl` (pickle Python) y `token_bytes.pt` |

## Arquitectura y entrenamiento

Los cuatro checkpoints son transformers decoder-only derivados del codebase nanochat de Karpathy, con profundidades de 8, 12, 16 y 20 capas y anchos de 512, 768, 1.024 y 1.280 respectivamente. El vocabulario es un BPE de 32.768 tokens. No hay instruction tuning ni RLHF: son predictores de siguiente token entrenados sobre secuencias de acciones de agentes.

El corpus combina Toucan-1.5M (subconjuntos de Kimi-K2, OSS y Qwen3, licencia Apache-2.0), con trazas de tool use contra servidores MCP reales, y trazas de SWE-smith (MIT). En total, 1.527.259 documentos barajados con semilla fija, aproximadamente 2,75 B de tokens para los tres primeros modelos y 5,22 B para A-897, que anade 138.723 trayectorias resueltas de code-agent procedentes de Open-SWE-Traces y SWE-rebench. El coste total de GPU fue de unos 25 dolares para los tres primeros runs y unos 61 dolares para A-897, sobre una RTX PRO 6000 alquilada.

La innovacion no esta en la arquitectura sino en el regimen de entrenamiento: el prompt es la lista de herramientas disponibles seguida de la secuencia de mensajes, y la evaluacion se hace con decodificacion greedy y coincidencia exacta de cadena, sin modelo juez. Los autores senalan que A-897 no es un cuarto punto limpio de la curva porque tamano y datos cambiaron a la vez.

## Capacidades

- Generacion de llamadas a herramientas (tool calling) en el formato nativo del corpus, con nombre de funcion y argumentos.
- Function calling sobre definiciones de herramientas dadas en el prompt.
- Razonamiento de un solo paso: predice la primera accion dado un historial; en tests multi-paso con historial gold completa la llamada entera en el 61,5% de 579 llamadas (A-897).
- Modelado de trayectorias de agentes de codigo (SWE-smith, Open-SWE-Traces, SWE-rebench) en A-897.
- Generacion de texto entre llamadas (el texto que conecta acciones en las trazas).
- Capacidades multilingues: solo ingles.
- No soporta vision, audio, thinking mode ni instrucciones conversacionales; no esta instruction-tuned.

## Casos de uso

- Enrutado rapido de herramientas en agentes: dado un historial y un catalogo de herramientas, A-897 emite la llamada en 0,20 s, lo que permite usarlo como primer nivel de un pipeline de agente antes de recurrir a un modelo mayor.
- Capa de borrador en arquitecturas compuestas: el modelo generalista solo interviene cuando A-897 no esta seguro (27,6% de las llamadas en el experimento de los autores), lo que reduce coste y latencia manteniendo calidad comparable.
- Agentes de codigo sobre repositorios: A-897 se entreno con trazas de SWE-smith y Open-SWE-Traces, por lo que puede proponer llamadas a herramientas de edicion, busqueda y ejecucion en flujos de reparacion de bugs.
- Automatizacion de operaciones contra servidores MCP: las trazas de Toucan-1.5M provienen de tool use contra servidores MCP reales, lo que encaja con orquestacion de herramientas internas.
- Investigacion en aprendizaje de acciones: la familia de cuatro tamanos permite estudiar la relacion entre parametros, tokens de entrenamiento y precision en tool calling con un coste de GPU minimo (25-61 dolares por run).
- Generacion de datos sinteticos de trayectorias: el modelo puede producir secuencias de llamadas plausibles para aumentar corpus de entrenamiento de agentes, siempre con validacion posterior.
- Evaluacion de formatos de llamada: sirve como banco de pruebas barato para comparar esquemas de tool calling (uno de los dos formatos del corpus esta puntuado).

## Benchmarks y rendimiento

Resultados sobre trayectorias held-out, primera llamada, decodificacion greedy, coincidencia exacta de cadena, sobre los 314 ejemplos con dos o mas herramientas (azar = 31,5%):

| Modelo | Capas | Ancho | Parametros | Tokens de entrenamiento | Val. loss (bits/byte) | Herramienta correcta | Herramienta y todos los argumentos |
|---|---|---|---|---|---|---|---|
| A-126 | 8 | 512 | 125,8 M | 0,50 B | 0,125 | 88,2% | 55,4% |
| A-286 | 12 | 768 | 286,3 M | 1,32 B | 0,099 | 90,8% | 63,1% |
| A-537 | 16 | 1.024 | 536,9 M | 2,82 B | 0,079 | 94,0% | 68,5% |
| A-897 | 20 | 1.280 | 896,5 M | 5,22 B | 0,065 | 95,2% | 72,0% |

Test multi-paso con historial gold (579 llamadas; el 65% de las llamadas de esas trayectorias no caben en el contexto de 2.048 tokens y no se puntuan):

| Sistema | Llamada completa correcta | Latencia por llamada |
|---|---|---|
| A-897 solo | 61,7% | 0,20 s |
| Modelo generalista de produccion solo | 59,8% | 1,03 s |
| A-897 + generalista cuando A-897 duda (27,6% de llamadas) | 64,8% | No disponible |
| A-537 (referencia) | 56,7% | No disponible |

Los autores advierten que las diferencias estan dentro del ruido y que el formato evaluado es el nativo de A-897; no se ha ejecutado ningun benchmark publico (BFCL, SWE-bench) sobre estos checkpoints.

## Requisitos de hardware

- VRAM estimada: los cuatro modelos caben holgadamente en cualquier GPU consumer. A-897 (896,5 M de parametros) ocupa aproximadamente 1,8 GB en fp16 y unos 3,6 GB en fp32; A-126 ronda los 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM sirve para inferencia. Para entrenamiento, los autores usaron una RTX PRO 6000 alquilada; una RTX 4090 o A100 permiten reproducir los runs con holgura.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: el modelo se carga como base model de nanochat colocando la carpeta en `$NANOCHAT_BASE_DIR/base_checkpoints/` y el tokenizer en `$NANOCHAT_BASE_DIR/tokenizer/`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; los pesos son state dicts de PyTorch, no GGUF ni safetensors.
- Latencia y throughput: 0,20 s por llamada para A-897 en el hardware de los autores, con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A-897 (esta ficha) | 896,5 M | 2.048 | Tool calling puro, entrenado desde cero | Apache-2.0 | Pesos PyTorch en HF |
| A-537 (esta ficha) | 536,9 M | 2.048 | Tool calling puro, entrenado desde cero | Apache-2.0 | Pesos PyTorch en HF |
| Modelo generalista de produccion (no identificado en el paper) | No disponible | No disponible | Proposito general con tool calling | No disponible | No disponible |
| Modelos tipo Qwen3 pequenos o Llama 3.2 1B | 0,5-1,5 B | 32k-128k | Proposito general instruction-tuned | Apache-2.0 / licencia propia | GGUF, safetensors, vLLM, Ollama |

La comparacion directa con modelos generalistas pequenos no esta publicada: los autores solo comparan contra un modelo generalista de produccion no identificado y advierten que sus cifras no deben ponerse junto a numeros de benchmarks publicos. Para alternativas de proposito general con tool calling, la ventaja de esta familia es la latencia (0,20 s frente a 1,03 s) y la desventaja es la ausencia de instruction tuning, contexto de solo 2.048 tokens y falta de soporte en runtimes estandar.

## Limitaciones y advertencias

- Artefactos de investigacion: no estan instruction-tuned ni evaluados para seguridad o uso en produccion.
- Contexto de solo 2.048 tokens; en el test multi-paso, el 65% de las llamadas no cabia en contexto y quedo sin puntuar.
- Solo se evalua uno de los dos formatos de llamada del corpus, la primera accion, sobre 314 ejemplos.
- Los ejemplos held-out provienen de las mismas fuentes que el entrenamiento; no hay resultados en BFCL ni SWE-bench.
- Solo ingles.
- Riesgo de alucinacion de nombres de herramienta o argumentos no presentes en el catalogo; no hay capa de validacion incluida.
- Un modelo que emite llamadas a herramientas no debe conectarse a sistemas reales sin una capa de politica o supervision humana.
- El tokenizer se distribuye como `tokenizer.pkl`, un pickle de Python; cargarlo solo si se confia en el repositorio.
- El soporte de despliegue esta limitado al codebase nanochat; no hay pesos en safetensors ni GGUF.
- Licencia Apache-2.0 permite uso comercial de pesos y codigo, pero el paper esta bajo CC BY 4.0 y la ausencia de evaluacion de seguridad desaconseja produccion sin auditoria propia.

## Enlaces

- Hugging Face: https://huggingface.co/jamessleman/action-is-all-you-need
- Repositorio del proyecto (paper, scorer, scripts de entrenamiento y logs): https://github.com/thiagopatzdorf/action-is-all-you-need
- Codebase nanochat: https://github.com/karpathy/nanochat
