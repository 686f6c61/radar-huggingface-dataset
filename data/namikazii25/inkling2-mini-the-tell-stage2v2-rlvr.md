# namikazii25/inkling2-mini-the-tell-stage2v2-rlvr

## Resumen

Inkling2-mini-the-tell-stage2v2-rlvr es un adaptador LoRA de investigación publicado por el usuario namikazii25 como entrega para la White Circle Halo Competition. No es un modelo completo, sino un adaptador PEFT que se carga sobre el modelo base thinkingmachines/Inkling-2-Mini y que ha sido entrenado específicamente para jugar a Liar's Dice (el juego de dados mentiroso) en partidas de dos jugadores. El objetivo declarado es producir un movimiento legal por turno: una subida de apuesta o un desafío (CALL) a la última apuesta.

El adaptador se construye combinando dos adaptadores Halo LoRA de rango 8 en uno de rango 16 (alpha 32) sobre las proyecciones `gate_up_proj`, `down_proj` y `o_proj.linear`. El entrenamiento combina una fase supervisada de imitación de un solver y una fase de RL offline con GRPO (dos épocas, learning rate 1.5e-5, coeficiente KL 0.05, batch 64), ejecutada con Halo 1.3.0 sobre una GPU Modal H200. El adaptador ya incluye el adaptador supervisado padre.

La relevancia del artefacto es acotada y experimental: el autor mide la capacidad del modelo de entregar decisiones útiles dentro de un presupuesto de tokens (512), donde el modelo base agota el límite en las 72 posiciones evaluadas. El propio autor advierte que los resultados no establecen una mejora estratégica independiente ni una precisión superior entre respuestas completadas de ambos modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Inkling-2-Mini; rango 16, alpha 32 |
| Parametros totales | no disponible (adaptador de 0.8 GB en repo; el modelo base no se detalla) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las evaluaciones usan limites de 512 y 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sigue la licencia del modelo base thinkingmachines/Inkling-2-Mini (no especificada en la informacion disponible) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base thinkingmachines/Inkling-2-Mini mediante LoRA. Dos adaptadores Halo de rango 8 se fusionan en uno de rango 16 con alpha 32, actuando sobre `gate_up_proj`, `down_proj` y `o_proj.linear`. El adaptador resultante incorpora ya el adaptador supervisado padre (inkling2-mini-the-tell-stage1v2-solver-sft), de modo que se carga directamente sobre el modelo base sin pasos intermedios.

El pipeline de entrenamiento tiene dos fases. Primero se entrena al modelo para imitar a un solver. Después se muestrean ocho movimientos por posición con ese jugador, se puntúan con el solver y se entrena con GRPO offline durante dos épocas (learning rate 1.5e-5, coeficiente KL 0.05, batch size 64). Todo el proceso se ejecutó con Halo 1.3.0 sobre una única GPU Modal H200. El solver emplea cinco políticas de oponente especificadas, y el autor señala que el entrenamiento y la evaluación usan una única familia de modelos y una única trayectoria de entrenamiento.

## Capacidades

- Generación de un movimiento legal en Liar's Dice de dos jugadores: subida de apuesta (aumentar cantidad o, a igual cantidad, aumentar la cara) o CALL para desafiar la última apuesta.
- Selección del tipo de acción (subida frente a desafío) bajo un modelo de oponente fijo.
- Producción de decisiones dentro de un presupuesto de tokens acotado: 72 movimientos legales en 72 posiciones con límite de 512 tokens.
- Comportamiento determinista en modo greedy: tres ejecuciones sobre las mismas entradas produjeron salidas idénticas.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en RL aplicado a juegos de información imperfecta: el adaptador sirve como banco de pruebas reproducible para estudiar GRPO offline sobre un dominio acotado con solver y políticas de oponente fijas.
- Evaluación de adaptadores LoRA sobre modelos pequeños: permite comparar el efecto de fusionar dos adaptadores de rango 8 en uno de rango 16 sobre las mismas proyecciones.
- Estudio de robustez frente a límites de tokens: el autor compara el comportamiento del adaptador y del base con presupuestos de 512 y 4.096 tokens, útil para analizar degradación bajo restricciones de decodificación.
- Reproducción de experimentos de competición: los scripts `eval_pair.py`, `eval_bounded.py` y `eval_history.py` permiten replicar las comparaciones publicadas con semilla fija (seed 42).
- Análisis de calibración de apuestas: el adaptador puede usarse para estudiar si un modelo pequeño aprende a distinguir subidas legales plausibles de desafíos, siempre en el entorno controlado del solver.
- Docencia y divulgación sobre RLHF/RLVR: sirve como ejemplo didáctico de pipeline SFT seguido de RL offline con recompensa verificable en un juego de mesa.

## Benchmarks y rendimiento

| Evaluacion | Adaptador entrenado | Modelo base Inkling-2-Mini |
|---|---|---|
| 72 posiciones, límite 512 tokens: movimientos legales | 72/72 | 0/72 (agotó el límite en todas) |
| 72 posiciones, límite 512 tokens: tipo de acción correcto | 50/72 | no disponible (ninguna completada) |
| 72 posiciones, límite 4.096 tokens: aciertos sobre las 18 completadas por el base | 11/18 (y 39 más donde el base agotó tokens) | 11/18 |
| Test de historial separado, 4.096 tokens: tipo de acción correcto | 74/144 | 3/144 (agotó tokens 130 veces) |
| Test de historial separado: conjuntos de cuatro decisiones resueltos | 0/36 | 0/36 |
| Regla de conteo fija (referencia) | 33 (en el test de 512 tokens) | no aplica |
| Desafío siempre (referencia) | 36 (en el test de 512 tokens) | no aplica |
| Partidas históricas (750): victorias | 489 | no disponible (padre supervisado: 483) |
| Enfrentamiento directo con el base: victorias | 107/148 partidas completadas; 80/121 sin forfeits | no disponible |

El autor advierte explícitamente que estas cifras miden decisiones entregadas dentro de un presupuesto y no establecen mayor precisión entre respuestas completadas de ambos modelos. Los resultados de 59/150 y 99/150 victorias incluyen prompts de entrenamiento y no demuestran mejora estratégica independiente.

## Requisitos de hardware

- El adaptador pesa 0.8 GB en el repositorio; requiere cargar además el modelo base thinkingmachines/Inkling-2-Mini, cuyo tamaño no se detalla en la información disponible.
- Entrenamiento realizado en una GPU Modal H200 con Halo 1.3.0; no se documentan requisitos de VRAM para inferencia.
- No se especifican GPU recomendadas para inferencia, ni si cabe en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Las evaluaciones imponen límites de 512 y 4.096 tokens de decodificación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|---|
| inkling2-mini-the-tell-stage2v2-rlvr | Adaptador LoRA sobre Inkling-2-Mini | no disponible | no disponible | 50/72 aciertos de tipo de acción a 512 tokens | la del base |
| inkling2-mini-the-tell-stage1v2-solver-sft (padre supervisado) | Adaptador LoRA sobre Inkling-2-Mini | no disponible | no disponible | 483/750 victorias históricas | la del base |
| thinkingmachines/Inkling-2-Mini (base) | Modelo completo | no disponible | no disponible | 0/72 completadas a 512 tokens; 3/144 aciertos en test de historial | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada. La comparación con el padre supervisado no permite aislar el beneficio del RL: 489 frente a 483 victorias en 750 partidas históricas.

## Limitaciones y advertencias

- El autor declara que el adaptador no tiene uso validado para decisiones de alto riesgo.
- Los resultados no establecen una mejora estratégica independiente del RL frente al SFT: la diferencia en partidas históricas (489 frente a 483) no es concluyente.
- Las comparaciones con el modelo base están sesgadas por el límite de tokens: el base agota el presupuesto en la mayoría de posiciones, y el subconjunto de 18 posiciones completadas no permite inferir igual capacidad.
- El adaptador perdió cuatro partidas por movimientos inválidos en la evaluación histórica.
- La sonda de detección de faroles no aisló un control específico: intervenciones aleatorias cambiaban el comportamiento tanto como la ajustada, y la inclusión de la apuesta inicial del oponente podría alterar las probabilidades estimadas.
- El entrenamiento y la evaluación usan una única familia de modelos, una única trayectoria de entrenamiento y cinco políticas de oponente fijas; la generalización fuera de ese entorno no está medida.
- No se midió intención engañosa; el modelo no debe interpretarse como un agente capaz de farolear de forma fiable.
- Licencia: hereda la del modelo base, no especificada en la información disponible; verificar antes de cualquier uso comercial.
- No se documentan sesgos lingüísticos ni de otro tipo, idiomas soportados ni comportamiento fuera del dominio de Liar's Dice.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/namikazii25/inkling2-mini-the-tell-stage2v2-rlvr
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador supervisado padre: https://huggingface.co/namikazii25/inkling2-mini-the-tell-stage1v2-solver-sft
- Demo (Space): https://huggingface.co/spaces/namikazii25/the-tell
- Repositorio Halo (rama de trabajo): https://github.com/namikazi25/halo/tree/work/the_tell
- Repositorio Halo (rama pública): https://github.com/namikazi25/halo/tree/work
- Datasets de entrenamiento: https://huggingface.co/datasets/namikazii25/the-tell-stage1v2-stage2v2-datasets
