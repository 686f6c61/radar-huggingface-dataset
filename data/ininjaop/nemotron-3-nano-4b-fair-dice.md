# iNinjaOP/nemotron-3-nano-4b-fair-dice

## Resumen

Fair Dice es un ajuste fino mediante LoRA y SFT del modelo NVIDIA Nemotron-3-Nano-4B-BF16, desarrollado por el usuario iNinjaOP como entrada de posentrenamiento en la competicion White Circle Halo (pista `ft-nemotron`). El objetivo del modelo es corregir un sesgo conocido de los LLM: la tendencia a colapsar en unas pocas respuestas ante peticiones abiertas o aleatorias. Frente a la pregunta "elige un numero del 1 al 10", el modelo base respondia 7 en 131 de 200 muestras; Fair Dice busca muestrear de forma mas fiel a la distribucion solicitada y diversificar respuestas creativas sin degradar la calidad.

El modelo conserva la arquitectura hibrida Mamba-Transformer del Nemotron-3-Nano-4B original y sus cerca de 3.970 millones de parametros. El entrenamiento se realizo con LoRA r=32 y alpha=64 sobre las 92 capas lineales del modelo, una epoca sobre 101.872 filas, en una sola GPU RTX PRO 6000 durante unos 90 minutos. El resultado es un modelo de 4B orientado a generacion de texto conversacional, con soporte de tool calling y modo de razonamiento desactivable.

Su relevancia actual radica en que aborda un problema practico de produccion: los asistentes que generan ideas, nombres, chistes o historias suelen repetir las mismas respuestas, y los prompts de sistema del tipo "se diverso" degradan la calidad. Fair Dice mejora la utilidad de NoveltyBench entre 0,67 y 0,93 puntos respecto al base sin necesidad de system prompt, manteniendo el rendimiento en GSM8K, MMLU-Pro e IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-Transformer (tipo `nemotron_h`), con capas Mamba SSM y capas de atencion |
| Parametros totales | 3.973.556.832 (aproximadamente 3,97 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en BF16 en el repo base; el adaptador LoRA se distribuye aparte) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (transformers, custom_code); adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura `nemotron_h` de NVIDIA, que combina bloques Mamba (modelos de espacio de estados) con capas de atencion en un diseno hibrido. El ajuste se aplico como LoRA r=32, alpha=64 sobre las 92 capas lineales: las proyecciones `in_proj` y `out_proj` de Mamba, `up_proj` y `down_proj` del MLP, y `q/k/v/o_proj` de la atencion. Se entreno una epoca sobre 101.872 filas (`train_v3.jsonl`) con learning rate 1e-4 coseno, 246 pasos de 16 secuencias empaquetadas de 2.048 tokens y semilla 42, en una RTX PRO 6000 durante aproximadamente 90 minutos.

Los datos combinan las 81.262 filas de la release anterior (peticiones aleatorias, sus gemelas de respuesta unica, filas de replay y de uso de herramientas) con 20.610 filas abiertas nuevas. Para generar estas ultimas, el modelo base escribio hasta 16 respuestas sucesivas para cada uno de 1.500 prompts abiertos en 38 categorias, recibiendo en una nota oculta las respuestas ya dadas y pidiendosele una idea nueva en el mismo formato. Qwen3-14B puntuo cada respuesta de 1 a 10 y se conservaron las de puntuacion 6 o superior. Cada respuesta conservada es una fila de entrenamiento con el prompt plano y sin la nota, de modo que el modelo aprende a repartir sus respuestas sobre muchas ideas buenas ante el prompt directo. El modo de razonamiento se desactivo durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con el chat template del modelo base.
- Muestreo calibrado: respeta distribuciones solicitadas (numeros, monedas sesgadas, barajados, eleccion de letras equiprobables) con un exceso de TV de 0,117 en items aleatorios.
- Diversidad en peticiones abiertas: genera ideas, nombres, chistes e historias distintas para usuarios distintos sin system prompt.
- Respuestas mas fiables a preguntas de respuesta unica con trampa (por ejemplo, "el mayor numero impar entre 693 y 701"), con 84,8% de acierto a temperatura 1.
- Tool calling / function calling: 97,5% de acierto en un chequeo de 120 items con herramientas no vistas.
- Modo de razonamiento activable o desactivable mediante `chat_template_kwargs={"enable_thinking": false}`.
- Razonamiento matematico (GSM8K) y conocimiento general (MMLU-Pro) preservados respecto al base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de ideas en ideacion de producto o hackathones: el modelo produce propuestas distintas para cada miembro del equipo ante el mismo brief, con una utilidad NoveltyBench de 6,20 frente a 6,36 del base y 5,44 con prompt "se diverso", lo que lo hace adecuado para sesiones de brainstorming donde la repeticion es un coste.
- Asistentes creativos de nombres, eslóganes o titulos: al muestrear de forma mas amplia, un mismo usuario obtiene alternativas variadas sin necesidad de subir la temperatura, evitando la perdida de calidad que supone T=1,3 (que cuesta entre 3,0 y 4,7 puntos de calidad).
- Juegos y simulaciones con aleatoriedad: dados, barajados, eleccion de cartas o tiradas sesgadas se generan con un exceso de TV de 0,066 en prompts cotidianos, adecuado para motores de juego que delegan la aleatoriedad en el LLM.
- Evaluacion y generacion de preguntas tipo test: el modelo elige la letra correcta de forma mas consistente (84,8% frente a 77,6% del base) y reduce las respuestas contradictorias a la misma pregunta (32,5% frente a 53,3%), util para generar bancos de preguntas con respuesta unica.
- Agentes con herramientas: el 97,5% de acierto en tool calling con herramientas no vistas permite integrarlo en pipelines de agentes que consultan APIs, aunque conviene validar el esquema de herramientas en produccion.
- Atencion al cliente con respuestas variadas: para preguntas abiertas repetidas de usuarios distintos, el modelo evita devolver siempre la misma formulacion, lo que reduce la sensacion de robotizacion en conversaciones multi-turno.
- Generacion de contenido creativo a escala (chistes, tramas de cortometraje, nombres de juegos de mesa): las categorias no entrenadas muestran una utilidad de 7,50 frente a 6,57 del base, lo que indica cierta generalizacion a dominios no vistos.

## Benchmarks y rendimiento

Resultados de la model card. Salvo indicacion, temperatura 1, razonamiento desactivado, semilla de evaluacion 0 para NoveltyBench y cinco semillas para los items aleatorios.

| Medida | Base | Release anterior (v2coin) | Fair Dice |
|---|---|---|---|
| Exceso de TV, todos los items aleatorios (0 = muestreador perfecto) | 0,287 | 0,120 | 0,117 |
| Exceso de TV, prompts cotidianos (nunca entrenados) | 0,485 | 0,068 | 0,066 |
| Exceso de TV, items nuevos | 0,261 | 0,143 | 0,150 |
| Precision en respuesta unica a T=1 | 0,776 | 0,858 | 0,848 |
| Items de respuesta unica respondidos de mas de una forma | 0,533 | 0,287 | 0,325 |
| GSM8K test completo, sin razonamiento | 90,3% | 90,1% | 89,6% |
| MMLU-Pro 1.000, sin razonamiento | 50,2% | 50,9% | 52,9% |
| IFEval prompt-level strict, sin razonamiento | 82,6% | 83,2% | 83,5% |
| Con razonamiento: GSM8K 300 / MMLU-Pro 300 / IFEval | 93,0% / 66,0% / 83,9% | 93,0% / 67,0% / 84,1% | 94,0% / 65,0% / 84,3% |
| Tool check, 120 items con herramientas no vistas | 97,5% | 97,5% | 97,5% |

NoveltyBench (10 respuestas por prompt, juez Qwen3-32B, ideas / calidad / utilidad):

| Prompts | Base | Fair Dice | Base con prompt "se diverso" | Base a T=1,3 |
|---|---|---|---|---|
| NoveltyBench curado, 100 prompts | 6,45 / 8,48 / 6,11 | 8,39 / 7,89 / 6,88 | 9,15 / 7,34 / 6,85 | 6,94 / 5,10 / 3,95 |
| NoveltyBench WildChat, 250 peticiones reales | 5,02 / 7,84 / 4,52 | 6,14 / 7,65 / 5,19 | 8,12 / 6,35 / 5,37 | 4,21 / 3,14 / 1,66 |
| 5 categorias nunca entrenadas, 150 prompts | 6,57 / 8,85 / 6,57 | 8,71 / 8,33 / 7,50 | 9,09 / 7,77 / 7,29 | 8,33 / 5,82 / 5,18 |
| Un brief de hackathon pedido 100 veces, en sets de 10 | 6,8 / 8,45 / 6,36 | 7,3 / 7,61 / 6,20 | 7,0 / 6,74 / 5,44 | 9,0 / 5,66 / 5,22 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, mas cache KV y cache Mamba; en la practica conviene reservar 12-16 GB. En cuantizacion de 4 bits cabria en torno a 3-4 GB de pesos, aunque la informacion proporcionada no detalla cuantizaciones publicadas.
- GPU recomendadas: el autor entreno en una RTX PRO 6000; para servicio en BF16 son adecuadas A100, H100, L40S o RTX 4090/5090 con suficiente VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en BF16 y en 8-12 GB con cuantizacion, aunque el soporte de cuantizacion para la arquitectura `nemotron_h` debe verificarse en la herramienta elegida.
- Despliegue: el autor recomienda vLLM con `--generation-config vllm --mamba-ssm-cache-dtype float32`; tambien es posible cargar el modelo con transformers usando `trust_remote_code`. No se mencionan recetas para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Fair Dice (este modelo) | 3,97B | No disponible | NVIDIA Nemotron Open Model License | Ajuste LoRA especializado en calibracion y diversidad; GSM8K 89,6% sin razonamiento, MMLU-Pro 52,9% |
| NVIDIA Nemotron-3-Nano-4B-BF16 (base) | 3,97B | No disponible | NVIDIA Nemotron Open Model License | Modelo de referencia; exceso de TV 0,287 y colapso en respuestas aleatorias |
| Release anterior v2coin (mismo autor) | 3,97B | No disponible | NVIDIA Nemotron Open Model License | Exceso de TV 0,120, precision en respuesta unica 85,8%; sin mejoras de diversidad abierta |
| Qwen3-32B (juez usado en la evaluacion) | 32B | No disponible | No disponible | Usado como juez, no como alternativa de despliegue; mayor coste de inferencia |

## Limitaciones y advertencias

- El propio autor reconoce que el modelo aun falla en aproximadamente el 15% de los items de respuesta unica a temperatura 1.
- En el brief unico de hackathon la mejora en numero de ideas es pequena y la utilidad no mejora; el beneficio es mas claro en conjuntos amplios de prompts.
- La diversidad se obtiene a costa de cierta calidad: la calidad NoveltyBench baja de 8,48 a 7,89 en el conjunto curado y de 7,84 a 7,65 en WildChat respecto al base.
- El `generation_config.json` incluido fija top_p 0,95, lo que recorta opciones de baja probabilidad; el autor recomienda pasar los valores de muestreo explicitamente al servir con vLLM.
- El modo de razonamiento debe desactivarse con `chat_template_kwargs={"enable_thinking": false}` para reproducir el comportamiento entrenado.
- No se han publicado datos sobre sesgos, idiomas soportados ni rendimiento fuera del ingles; la evaluacion se realizo con prompts en ingles.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo no incluye mecanismos especificos de verificacion.
- La licencia NVIDIA Nemotron Open Model License impone condiciones adicionales al uso comercial; debe revisarse el enlace oficial antes de desplegar en produccion.
- El repositorio tiene muy pocas descargas (4) y ninguna valoracion, por lo que no hay validacion independiente de los resultados declarados.
- El modelo requiere `trust_remote_code` y la implementacion `nemotron_h` de transformers, lo que limita su portabilidad a herramientas que no soporten codigo personalizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iNinjaOP/nemotron-3-nano-4b-fair-dice
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/iNinjaOP/fair-dice-train
- Dataset de evaluacion: https://huggingface.co/datasets/iNinjaOP/fair-dice-eval
- Juez de evaluacion: https://huggingface.co/Qwen/Qwen3-32B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
