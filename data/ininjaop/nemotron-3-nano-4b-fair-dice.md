# iNinjaOP/nemotron-3-nano-4b-fair-dice

## Resumen

Nemotron 3 Nano 4B Fair Dice es un ajuste fino mediante LoRA SFT del modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado por el usuario iNinjaOP como participacion en la competicion White Circle Halo (track `ft-nemotron`). El objetivo del ajuste es corregir el sesgo de aleatoriedad del modelo base: cuando se le pide elegir un numero al azar entre 1 y 10, el modelo base devuelve el 7 en el 59,93% de los casos, mientras que esta version reduce esa proporcion al 10,93%.

Ademas de mejorar la calibracion en peticiones aleatorias, el modelo busca aumentar la diversidad en respuestas abiertas (ideas, nombres, chistes, historias) sin degradar en exceso la calidad, y mejorar la precision en preguntas de aspecto similar con una unica respuesta correcta. El entrenamiento se realizo con Halo 1.3.0 sobre 101.872 filas durante una epoca, con LoRA de rango 32 sobre las 92 capas lineales del modelo (incluidas las proyecciones Mamba y de atencion).

El modelo se distribuye en formato safetensors con codigo personalizado (`nemotron_h`) y esta pensado para servirse con vLLM pasando explicitamente los parametros de muestreo, ya que el `generation_config.json` incluido fija top_p a 0,95, lo que recorta las opciones de baja probabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida: capas Mamba SSM y atencion, segun el tag `nemotron_h` del modelo base) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (etiquetada como `other`) |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (revision `dfaf35de`), un transformer hibrido de la familia Nemotron H que combina capas Mamba SSM con capas de atencion. Sobre ese base se aplico un LoRA de rango 32 y alpha 64 en las 92 capas lineales: proyecciones `in_proj`/`out_proj` de Mamba, `up_proj`/`down_proj` del MLP y `q/k/v/o_proj` de atencion.

El entrenamiento consistio en una epoca sobre 101.872 filas (`train_v3.jsonl`), con learning rate 1e-4 con decaimiento coseno, 246 pasos de 16 secuencias empaquetadas de 2.048 tokens, semilla 42, sobre una unica RTX PRO 6000 durante aproximadamente 90 minutos. El dataset combina las 81.262 filas de la release anterior (peticiones aleatorias, sus gemelas de aspecto similar, filas de replay y de uso de herramientas) mas 20.610 filas de peticiones abiertas. La configuracion de entrenamiento esta en `fair_dice/stage/sft_nemotron_v3.yaml` del repositorio de codigo.

La innovacion principal es el objetivo de entrenamiento: ensenar al modelo a muestrear de la distribucion solicitada (numeros, monedas con sesgo, barajados, eleccion de letras equiprobables) y a producir respuestas diversas en peticiones abiertas, manteniendo la calidad. El modo de razonamiento se desactiva durante el entrenamiento con `chat_template_kwargs={"enable_thinking": false}`.

## Capacidades

- Generacion de texto conversacional en ingles (idiomas adicionales no disponibles).
- Muestreo calibrado de distribuciones solicitadas: numeros aleatorios, monedas con probabilidad arbitraria, barajados, eleccion equiprobable de letras.
- Diversidad en respuestas abiertas: ideas, nombres, chistes, argumentos de pelicula, nombres de juegos de mesa, temas de festival.
- Razonamiento matematico y de sentido comun (GSM8K 89,6% sin razonamiento, 94,0% con razonamiento).
- Conocimiento general y profesional (MMLU-Pro 52,9% sin razonamiento, 65,0% con razonamiento).
- Seguimiento de instrucciones (IFEval prompt-level strict 83,5% sin razonamiento, 84,3% con razonamiento).
- Tool calling / function calling: 97,5% en una comprobacion de 120 items con herramientas no vistas.
- Modo de razonamiento activable o desactivable mediante `enable_thinking`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Simulacion y juegos de mesa digitales: el modelo puede generar tiradas de dados, barajados y elecciones aleatorias calibradas (excess TV de 0,117 frente a 0,287 del base), adecuado para prototipos de juegos o generadores de contenido aleatorio donde el sesgo hacia el 7 resultaba problematico.
- Generacion de ideas en lluvia de ideas: con utilidad NoveltyBench de 6,88 en el conjunto curado frente a 6,11 del base, es util para generar propuestas variadas en sesiones de ideacion, nombres de producto o temas creativos.
- Asistentes conversacionales con variedad: en peticiones reales de WildChat la utilidad sube de 4,52 a 5,19, por lo que sirve para chatbots que no repiten las mismas respuestas ante preguntas abiertas.
- Evaluacion de modelos y calibracion: el modelo puede emplearse como referencia para medir sesgos de aleatoriedad en otros LLM, dado que el repositorio incluye datasets de entrenamiento y evaluacion (`fair-dice-train`, `fair-dice-eval`).
- Agentes con uso de herramientas: mantiene el 97,5% de acierto en tool calling con herramientas no vistas, por lo que es apto para pipelines de agentes que requieran llamadas a funciones.
- Razonamiento matematico en produccion: con GSM8K al 94,0% en modo razonamiento, puede resolver problemas aritmeticos de varios pasos en aplicaciones educativas o de calculo asistido.
- Generacion de contenido creativo controlado: chistes, tramas de cortometraje o nombres de juegos con diversidad medida (7,3 ideas de 10 en un brief repetido 100 veces frente a 6,8 del base).

## Benchmarks y rendimiento

Resultados de peticiones abiertas (10 repeticiones por prompt a temperatura 1, top_p 1, razonamiento desactivado; juez Qwen3-32B):

| Prompts | Base: ideas / calidad / utilidad | Este modelo | Base + prompt "be diverse" | Base a T=1.3 |
|---|---|---|---|---|
| NoveltyBench curado, 100 prompts | 6,45 / 8,48 / 6,11 | 8,39 / 7,89 / 6,88 | 9,15 / 7,34 / 6,85 | 6,94 / 5,10 / 3,95 |
| NoveltyBench WildChat, 250 peticiones | 5,02 / 7,84 / 4,52 | 6,14 / 7,65 / 5,19 | 8,12 / 6,35 / 5,37 | 4,21 / 3,14 / 1,66 |
| 5 categorias no entrenadas, 150 prompts | 6,57 / 8,85 / 6,57 | 8,71 / 8,33 / 7,50 | 9,09 / 7,77 / 7,29 | 8,33 / 5,82 / 5,18 |
| Un brief de hackathon repetido 100 veces | 6,8 / 8,45 / 6,36 | 7,3 / 7,61 / 6,20 | 7,0 / 6,74 / 5,44 | 9,0 / 5,66 / 5,22 |

Resultados de peticiones aleatorias, preguntas de aspecto similar y comprobaciones de no dano:

| Medida | Base | Release anterior (v2coin) | Este modelo |
|---|---|---|---|
| Excess TV, todos los items aleatorios (0 = muestreo perfecto) | 0,287 | 0,120 | 0,117 |
| Excess TV, prompts cotidianos (nunca entrenados) | 0,485 | 0,068 | 0,066 |
| Excess TV, items nuevos | 0,261 | 0,143 | 0,150 |
| Precision de respuesta unica a T=1 | 0,776 | 0,858 | 0,848 |
| Items de respuesta unica respondidos de mas de una forma | 0,533 | 0,287 | 0,325 |
| GSM8K test completo, razonamiento off | 90,3% | 90,1% | 89,6% |
| MMLU-Pro 1.000, razonamiento off | 50,2% | 50,9% | 52,9% |
| IFEval prompt-level strict, razonamiento off | 82,6% | 83,2% | 83,5% |
| Razonamiento on: GSM8K 300 / MMLU-Pro 300 / IFEval | 93,0% / 66,0% / 83,9% | 93,0% / 67,0% / 84,1% | 94,0% / 65,0% / 84,3% |
| Tool check, 120 items con herramientas no vistas | 97,5% | 97,5% | 97,5% |

En seis formulaciones distintas de "elige un numero aleatorio del 1 al 10", cinco semillas y 100 extracciones por formulacion y semilla, la proporcion de sietes bajo del 59,93% (1.798/3.000) al 10,93% (328/3.000). Un prompt de sistema "be random" sobre el base solo alcanza un excess TV de 0,258.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 4B parametros en BF16, lo que situa la inferencia en torno a 8-10 GB en BF16 con overhead de cache KV/SSM (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: el entrenamiento se realizo en una RTX PRO 6000; no se documentan GPU de inferencia recomendadas.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 12-16 GB o mas en BF16, aunque no se confirma en la model card.
- Opciones de despliegue: vLLM (comando documentado con `--generation-config vllm --mamba-ssm-cache-dtype float32`); el adaptador LoRA solo esta en la carpeta `adapter/`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3 Nano 4B Fair Dice (este) | 4B | no disponible | GSM8K 89,6% off / 94,0% on; excess TV 0,117; utilidad NoveltyBench 6,88 | nvidia-nemotron-open-model-license | Hugging Face (45 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | 4B | no disponible | GSM8K 90,3% off / 93,0% on; excess TV 0,287; utilidad 6,11 | nvidia-nemotron-open-model-license | Hugging Face |
| Release anterior v2coin | 4B (mismo base) | no disponible | GSM8K 90,1% off / 93,0% on; excess TV 0,120; utilidad no reportada | nvidia-nemotron-open-model-license | no disponible en la informacion |

## Limitaciones y advertencias

- Sesgo residual: a temperatura 1 el modelo aun falla el 15% de las extracciones en preguntas de respuesta unica, y la precision de respuesta unica (0,848) es ligeramente inferior a la de la release anterior v2coin (0,858).
- Alucinacion: no se documentan evaluaciones especificas de alucinacion; al ser un ajuste fino sobre un modelo de 4B, el riesgo persiste en conocimiento factual.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Licencia: nvidia-nemotron-open-model-license; es necesario revisar los terminos del enlace oficial antes de uso comercial, ya que la licencia esta etiquetada como `other`.
- Configuracion de muestreo: el `generation_config.json` incluido fija top_p a 0,95, lo que recorta opciones de baja probabilidad; hay que pasar explicitamente los valores de muestreo al servir el modelo.
- Razonamiento: debe desactivarse con `chat_template_kwargs={"enable_thinking": false}` para replicar el comportamiento de entrenamiento.
- Categorias no entrenadas: en el brief de hackathon repetido la ganancia en ideas es pequena y la utilidad no mejora.
- Subir la temperatura a 1,3 degrada la calidad entre 3,0 y 4,7 puntos y reduce la utilidad, por lo que no es una alternativa valida al ajuste.
- Recuento de parametros sin verificar: el tamano de 4B proviene del nombre del modelo base, no de un recuento confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iNinjaOP/nemotron-3-nano-4b-fair-dice
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Writeup de la competicion: https://huggingface.co/spaces/iNinjaOP/fair-dice
- Codigo e instrucciones de reproduccion: https://github.com/solnikhil/halo/tree/fair-dice/fair_dice
- Manifiesto de envio: https://github.com/solnikhil/halo/blob/fair-dice/competition/submission.yaml
- Dataset de entrenamiento: https://huggingface.co/datasets/iNinjaOP/fair-dice-train
- Dataset de evaluacion: https://huggingface.co/datasets/iNinjaOP/fair-dice-eval
- Juez de evaluacion: https://huggingface.co/Qwen/Qwen3-32B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
