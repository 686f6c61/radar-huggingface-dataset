# Liyew/AttnRes-Qwen3-4B

## Resumen

AttnRes-Qwen3-4B es un adaptador de 5,12 MB desarrollado por el usuario Liyew que se acopla al modelo base Qwen/Qwen3-4B (4.000 millones de parametros) mediante 8 forward pre-hooks en fronteras de bloque (L4, L8, L12, L16, L20, L24, L28 y L32). Introduce "retroactive cross-layer attention residuals": un mecanismo de atencion entre capas que reinyecta representaciones residuales de capas anteriores en capas posteriores, sin modificar los pesos del modelo base.

La propuesta tecnica es un adaptador ligero de tipo "zero-LoRA": los pesos de Qwen3-4B permanecen congelados al 100%, no se anaden matrices LoRA y el adaptador se inicializa como identidad (max |Δlogits| = 0.00e+00 en el paso 0). Solo entrena 2.682.880 parametros (0,067% del modelo base) y, segun el autor, anade aproximadamente un 0% de sobrecoste en decodificacion (24,25 tok/s frente a 22,91 tok/s del modelo stock en una A100-80GB), manteniendo compatibilidad total con la KV-cache.

Es relevante porque propone una via de mejora de modelos de razonamiento con un coste de almacenamiento y computo minimo, verificada con entrenamiento on-policy y regularizacion KL contra los logits del modelo congelado. En la evaluacion publicada por el autor sobre 714 problemas, el adaptador v2 obtiene una media macro de 78,80% frente a 77,65% del Qwen3-4B stock (+1,15 pp), con mejoras en GSM8K (+3,50 pp) y HumanEval (+0,61 pp), empate en MATH-500 y una ligera mejora en ARC-Challenge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de atencion cross-layer (AttnRes) sobre backbone transformer Qwen3-4B congelado; 8 forward pre-hooks en fronteras de bloque (L4, L8, L12, L16, L20, L24, L28, L32) |
| Parametros totales | 2.682.880 parametros entrenables en el adaptador (0,067% de Qwen3-4B); el backbone Qwen3-4B completo permanece congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen/Qwen3-4B) |
| Tipos de cuantizacion | No disponible; el checkpoint del adaptador se distribuye en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados de Qwen/Qwen3-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch (`attnres_qwen3_4b_v2.pt`), 5,12 MB en BF16; requiere cargar por separado Qwen/Qwen3-4B en safetensors via transformers |

## Arquitectura y entrenamiento

El adaptador implementa "retroactive cross-layer attention residuals": en ocho puntos del backbone (capas 4, 8, 12, 16, 20, 24, 28 y 32) se enganchan forward pre-hooks que permiten a las capas posteriores atender sobre representaciones residuales de capas anteriores. El mecanismo es de profundidad unicamente (depth-only), lo que explica que sea compatible con la KV-cache y que en decodificacion con T=1 no introduzca un sobrecoste apreciable. Los pesos del adaptador se inicializan como identidad, de modo que en el paso 0 el modelo se comporta exactamente como el Qwen3-4B original (max |Δlogits| = 0.00e+00), y no se anaden pesos LoRA: el backbone queda 100% congelado.

El entrenamiento de la version v2 se realizo on-policy sobre 1.152 soluciones verificadas generadas por el propio Qwen3-4B, procedentes de GSM8K, matematicas de competicion decontaminadas y MBPP con tests unitarios. Se aplico regularizacion forward-KL (β = 0.3) contra los logits del modelo stock congelado para anclar el adaptador al comportamiento del base y evitar deriva. La version v1 (20,5 MB) se entreno con SFT off-policy y rindio peor en todos los benchmarks, lo que el autor atribuye a la distribucion off-policy.

## Capacidades

- Generacion de texto y razonamiento sobre el backbone Qwen3-4B, con modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Razonamiento matematico: entrenado y evaluado en GSM8K y MATH-500.
- Generacion de codigo: evaluado en HumanEval con tests unitarios y entrenado con MBPP verificado.
- Razonamiento de sentido comun y conocimiento general: evaluado en ARC-Challenge como suite OOD.
- Compatibilidad con tool calling y function calling: heredada de Qwen3-4B; no se documentan cambios especificos en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: heredado del backbone; el adaptador no anade mecanismos de planificacion propios.
- Capacidades multilingues: no documentadas en la informacion proporcionada; dependen del backbone Qwen3-4B.
- Decodificacion greedy reproducible (`do_sample=False`) y compatible con KV-cache estandar de transformers.
- Integracion via API Python (`AttnResController.load_adapter` y `ctrl.attach(model)`).

## Casos de uso

- Investigacion en mecanismos de atencion entre capas: el adaptador permite experimentar con cross-layer attention residuals sobre un backbone congelado sin reentrenar Qwen3-4B, util para estudiar como fluye la informacion residual entre bloques con un coste de 5,12 MB por experimento.
- Ajuste ligero de modelos de razonamiento en entornos con VRAM limitada: al no requerir gradientes sobre el backbone, el entrenamiento del adaptador solo necesita memoria para los 2,68 M de parametros entrenables y las activaciones, lo que reduce el pico de memoria frente a un fine-tuning completo o LoRA de rango alto.
- Razonamiento matematico de nivel escolar y de competicion: con un +3,50 pp en GSM8K (91,50% frente a 88,00% del stock) y empate en MATH-500 (59,33%), es adecuado para pipelines de resolucion de problemas aritmeticos y algebraicos en modo greedy con thinking desactivado.
- Generacion de codigo asistida en pipelines de evaluacion: HumanEval pasa de 79,27% a 79,88% con tests unitarios, por lo que puede integrarse como capa de mejora sobre Qwen3-4B en tareas de sintesis de funciones Python sin cambiar el resto del stack.
- Despliegue en produccion con requisitos estrictos de latencia: el sobrecoste de decodificacion es aproximadamente nulo (24,25 tok/s frente a 22,91 tok/s en A100-80GB, batch=1), lo que permite sustituir el modelo stock por el adaptado sin recalibrar presupuestos de latencia.
- Experimentos de alineacion con regularizacion KL: el esquema on-policy + KL (β = 0.3) sirve como plantilla reproducible para anadir capacidades a un modelo congelado manteniendo su distribucion de salida anclada.
- Evaluacion OOD de robustez: ARC-Challenge mejora ligeramente (+0,50 pp, 84,50% frente a 84,00%), lo que lo hace util como candidato en tareas de razonamiento de sentido comun donde no se quiere degradar el comportamiento base.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 714 problemas, decodificacion greedy con `enable_thinking=False`, en NVIDIA A100-80GB:

| Benchmark | Stock Qwen3-4B | AttnRes v1 (20,5 MB, SFT off-policy) | AttnRes v2 (5,12 MB, on-policy + KL) | v2 vs. stock |
|---|---|---|---|---|
| GSM8K (n=200) | 88,00% (176/200) | 79,00% | 91,50% (183/200) | +3,50 pp |
| MATH-500 (n=150) | 59,33% (89/150) | 50,00% | 59,33% (89/150) | 0,00 pp |
| HumanEval (n=164, unit-tested) | 79,27% (130/164) | 64,63% | 79,88% (131/164) | +0,61 pp |
| ARC-Challenge (n=200, OOD) | 84,00% (168/200) | 86,50% | 84,50% (169/200) | +0,50 pp |
| Media macro 4 suites | 77,65% | 70,03% | 78,80% | +1,15 pp |
| Velocidad de decodificacion (batch=1) | 22,91 tok/s | 13,99 tok/s | 24,25 tok/s | ~0% overhead |

El autor resume el resultado como "3 victorias, 1 empate, 0 regresiones". No se han publicado resultados de benchmarks adicionales (MMLU, BBH, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: depende del backbone Qwen3-4B, no disponible en la informacion proporcionada; el adaptador anade solo 5,12 MB en BF16. El autor reporta mediciones en NVIDIA A100-80GB.
- GPU recomendadas: A100-80GB es la unica GPU con mediciones publicadas (24,25 tok/s en batch=1). Para el backbone Qwen3-4B en BF16 se requiere capacidad suficiente para ~8 GB de pesos mas KV-cache, por lo que encaja en GPUs consumer de 16 GB o superiores; no hay datos publicados del adaptador en consumer GPU.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada; el checkpoint del adaptador es de 5,12 MB, pero el backbone Qwen3-4B debe cargarse aparte.
- Opciones de despliegue: el quickstart usa `transformers.AutoModelForCausalLM` con `device_map="cuda"` y `dtype=torch.bfloat16`, mas el paquete `attnres` (AttnResController). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; los pre-hooks de PyTorch implican que el soporte en motores de inferencia compilados no esta garantizado.
- Latencia y throughput: 24,25 tok/s en batch=1 sobre A100-80GB frente a 22,91 tok/s del stock, es decir, aproximadamente un 0% de sobrecoste en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto | Rendimiento (media 4 suites) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AttnRes-Qwen3-4B (v2) | 2,68 M (0,067% de Qwen3-4B) | No disponible (heredado de Qwen3-4B) | 78,80% | Apache-2.0 | Hugging Face (Liyew/AttnRes-Qwen3-4B) |
| Qwen/Qwen3-4B (stock) | 4.000 M | No disponible en la informacion | 77,65% | Apache-2.0 | Hugging Face (Qwen/Qwen3-4B) |
| AttnRes-Qwen3-4B (v1) | 20,5 MB de adaptador | No disponible | 70,03% | Apache-2.0 | Version anterior del mismo autor |
| LoRA / QLoRA sobre Qwen3-4B | Depende del rango y modulos objetivo | No disponible | No disponible | Apache-2.0 (segun configuracion) | Estandar en el ecosistema PEFT |

La comparativa mas directa es contra el propio Qwen3-4B stock y contra la version v1 del mismo adaptador. No se dispone de datos de benchmarks de alternativas LoRA o de otros adaptadores cross-layer en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos del adaptador; hereda los del backbone Qwen3-4B, no caracterizados en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; el adaptador solo se ha evaluado en matematicas, codigo y ARC-Challenge.
- Limitaciones de contexto e idioma: no se documentan la longitud de contexto efectiva ni los idiomas soportados; ambos dependen del backbone Qwen3-4B y no se han verificado tras aplicar el adaptador.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del backbone Qwen/Qwen3-4B.
- Caveats para produccion: el adaptador requiere el paquete `attnres` y hooks de PyTorch sobre el modelo, lo que puede complicar el despliegue en motores de inferencia compilados (vLLM, TGI, llama.cpp) y la exportacion a formatos como GGUF.
- Los benchmarks publicados son del autor, con muestras pequenas (n=150 a n=200 por suite) y en modo greedy con thinking desactivado; no se han replicado de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio pesa 0,0 GB segun la metadata de Hugging Face, lo que sugiere que los pesos pueden no estar subidos o que la metadata no refleja el checkpoint; conviene verificar la disponibilidad del fichero `attnres_qwen3_4b_v2.pt` antes de usarlo.
- La version v1 del adaptador sufrio regresiones notables (hasta -14,5 pp en HumanEval); solo la v2 con entrenamiento on-policy y regularizacion KL iguala o supera al stock.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liyew/AttnRes-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Blog y explicador visual (Space): https://huggingface.co/spaces/Liyew/attnres-adapter
- Codigo y reproducibilidad (GitHub): https://github.com/woletee/attnres-adapter
