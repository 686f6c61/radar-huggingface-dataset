# FINTERIGION/liars-bar-qwen3.5-9b

## Resumen

Liar's Bar AI — Qwen3.5-9B (`adaptive_v6`) es un adaptador LoRA entrenado por el usuario FINTERIGION sobre el modelo base Qwen/Qwen3.5-9B para jugar a Liar's Bar (骗子酒馆), un juego de cartas de 4 jugadores con información imperfecta y farol. El adaptador no es un modelo de chat generalista: implementa una política de juego condicionada por persona que emite acciones discretas canónicas junto con estimaciones de probabilidad de farol (`p_bluff`) acopladas en línea.

El entrenamiento combina 3 épocas de LoRA-SFT con RL mediante PPO emparejado en línea, seleccionando el checkpoint del paso 30 como versión publicada. Un único adaptador soporta cuatro estilos de juego (`balanced_companion`, `tempo_clearer`, `mixed_bluffer`, `adaptive_hunter`) mediante condicionamiento del prompt, e introduce un esquema de contrato de prompt versionado (`adaptive_v6`).

Es relevante como ejemplo de RL aplicado a agentes de juego con información imperfecta sobre una arquitectura híbrida Qwen3.5, pero su ámbito de uso está estrictamente acotado al entorno `liars-agent`: no es un modelo apto para tareas conversacionales generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32, dropout=0.0) sobre Qwen3.5-9B (Qwen3_5ForCausalLM, con 24 capas de atención lineal Gated DeltaNet + capas de atención estándar) |
| Parametros totales | Adaptador: ~94,6 MB en bfloat16, 400 tensores LoRA. Modelo base 9B: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B, sin dato explícito en la ficha) |
| Tipos de cuantizacion | No disponible (adaptador bfloat16; el modelo base no especifica cuantizaciones en la ficha) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-9B`, un transformer híbrido que combina capas de atención estándar con 24 capas de atención lineal basadas en Gated DeltaNet con proyecciones separadas `in_proj_q`, `in_proj_k` e `in_proj_v`. Para mantener compatibilidad exacta con `PeftModel.from_pretrained` y evitar claves inesperadas, esas tres matrices LoRA de rango 16 por capa se fusionaron sin pérdida en matrices `in_proj_qkv` en bloque diagonal de rango 48 (`rank_pattern={"in_proj_qkv": 48}`, `alpha_pattern={"in_proj_qkv": 96}`, manteniendo `alpha/r = 2.0`). El adaptador cubre proyecciones de atención, atención lineal y MLP, con `train_unembed=false`.

El proceso de entrenamiento consta de tres épocas de LoRA-SFT seguidas de RL en línea con PPO emparejado (Paired PPO), seleccionando el checkpoint del paso 30. El resultado se evalúa con protocolo de bloques emparejados en cuadrado latino: 45 bloques de 4 asientos × 4 personas = 180 partidas por pool de oponentes, frente a una línea base aleatoria del 25,0% de victorias. El contrato de prompt está versionado (`method_version=adaptive_v6`, `decision_schema_version=canonical_belief_coupled_persona_v6`, hash SHA-256 del prompt en `contract_metadata.json`). Se requiere `transformers>=5.0` y `peft`, y desactivar el modo de pensamiento (`enable_thinking=False`) para coincidir con la plantilla de chat de entrenamiento.

## Capacidades

- Generación de acciones discretas canónicas de juego (jugadas de cartas, desafíos/`challenge`) dentro del esquema `canonical_belief_coupled_persona_v6`.
- Estimación de probabilidad de farol (`p_bluff`) acoplada en línea a la salida de acción.
- Condicionamiento por persona: un solo adaptador cubre cuatro estilos de juego (`balanced_companion`, `tempo_clearer`, `mixed_bluffer`, `adaptive_hunter`).
- Cambio de estilo a mitad de partida mediante condicionamiento del prompt y configuración de alineaciones "blind-box" de mesa.
- Operación en partidas de 4 jugadores con información imperfecta, con memoria de estado por observación.
- No soporta tool calling, function calling ni bucle de agente general: no es un modelo de propósito general.
- Capacidades multilingües: no disponibles (la ficha no las declara).
- Modo de pensamiento: debe desactivarse explícitamente en producción para replicar la evaluación.

## Casos de uso

- Evaluación de agentes con información imperfecta: el adaptador sirve como política de referencia entrenada con RL para replicar experimentos de PPO emparejado en Liar's Bar y comparar contra SFT y zero-shot.
- Simulación de benchmark de farol: las métricas de Brier score y ROC-AUC sobre `p_bluff` permiten medir calibración de probabilidades emitidas por el agente en cada estado de juego.
- Generación de oponentes sintéticos personalizados: un mismo adaptador produce cuatro estilos de oponente distintos, útil para entrenar o evaluar otros modelos contra políticas de referencia heterogéneas.
- Investigación en PPO en línea para juegos por turnos: el pipeline publicado en `FINTERIGION/liars-agent` sirve como referencia reproducible de entrenamiento LoRA-SFT + Paired PPO sobre modelos base tipo Qwen.
- Demostración interactiva de agentes de juego: el Space `FINTERIGION/liars-bar-demo` (ZeroGPU) expone el adaptador para partidas humanas de prueba.
- Estudio de cambio de estilo condicionado por prompt: permite medir estabilidad de la política al variar la persona sin reentrenar.

## Benchmarks y rendimiento

Resultados de evaluación del autor (180 partidas emparejadas por pool; línea base aleatoria = 25,0%):

| Pool | Modelo | Win rate (IC 95% bootstrap) | Challenge hit rate | Brier ↓ / ROC-AUC ↑ |
| :--- | :--- | :---: | :---: | :---: |
| `seen` | Qwen3.5-9B zero-shot | 18,33% [12,78%, 23,89%] | 66,27% | 0,2890 / 0,6127 |
| `seen` | LoRA-SFT (época 3) | 52,22% [45,56%, 58,89%] | 72,15% | 0,2033 / 0,7432 |
| `seen` | LoRA-RL (paso 30, este repo) | 61,67% [54,44%, 68,89%] | 76,52% | 0,1972 / 0,7566 |
| `unseen` | Qwen3.5-9B zero-shot | 15,00% [10,56%, 20,00%] | 64,42% | 0,3781 / 0,5941 |
| `unseen` | LoRA-SFT (época 3) | 42,78% [36,11%, 49,44%] | 75,00% | 0,2270 / 0,6795 |
| `unseen` | LoRA-RL (paso 30, este repo) | 51,67% [45,56%, 57,22%] | 77,32% | 0,2160 / 0,7091 |

Desglose por persona del modelo publicado (45 partidas por persona y pool):

| Persona | Multi-play `seen` | Multi-play `unseen` | Win rate `seen` | Win rate `unseen` |
| :--- | :---: | :---: | :---: | :---: |
| `balanced_companion` | 65,7% | 71,1% | 68,9% | 57,8% |
| `tempo_clearer` | 81,6% | 85,0% | 68,9% | 51,1% |
| `mixed_bluffer` | 14,0% | 16,6% | 53,3% | 46,7% |
| `adaptive_hunter` | 5,5% | 3,6% | 55,6% | 51,1% |

## Requisitos de hardware

- VRAM estimada: depende del modelo base Qwen3.5-9B; el adaptador LoRA añade ~94,6 MB. No se publica una estimación de VRAM de inferencia.
- GPU recomendadas: no disponible en la ficha; el modelo base de 9B en bfloat16 requiere GPUs de gama alta, pero el autor no detalla modelos concretos.
- Cabe en GPU consumer: no disponible (sin dato para el modelo base).
- Despliegue: `transformers>=5.0` + `peft` con `PeftModel.from_pretrained` (y opcionalmente `merge_and_unload` para acelerar la inferencia). El Space de demo funciona con ZeroGPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento (win rate `seen` / `unseen`) | Licencia | Disponibilidad |
| :--- | :---: | :---: | :---: | :---: | :---: |
| LoRA-RL paso 30 (este repo) | base 9B + adaptador ~94,6 MB | no disponible | 61,67% / 51,67% | Apache 2.0 | Hugging Face |
| LoRA-SFT época 3 | base 9B + adaptador | no disponible | 52,22% / 42,78% | Apache 2.0 | parte del pipeline |
| Qwen3.5-9B zero-shot | 9B | no disponible | 18,33% / 15,00% | no disponible en la ficha | Hugging Face |

## Limitaciones y advertencias

- Diseñado exclusivamente para el prompt y el esquema de observación `adaptive_v6` de `FINTERIGION/liars-agent`; no es un modelo de chat de propósito general y produce salidas no canónicas fuera de ese contrato.
- En pruebas humanas con muestra pequeña (`n=12` partidas), estrategias humanas de farol por conteo inverso (farol muy alto con 1–2 cartas y casi siempre verdad con 3 cartas) pueden invertir el prior de tamaño de declaración aprendido por el modelo.
- Riesgo de alucinación en el sentido de que la política puede emitir probabilidades `p_bluff` mal calibradas fuera de la distribución de oponentes vista en entrenamiento (Brier 0,2160 y ROC-AUC 0,7091 en `unseen`).
- Sesgo hacia los estilos `balanced_companion` y `tempo_clearer` (multi-play 65,7–85,0%) frente a `mixed_bluffer` y `adaptive_hunter` (3,6–16,6%), lo que condiciona el comportamiento según la persona invocada.
- La licencia del adaptador es Apache 2.0, pero los términos del modelo base (Qwen3.5-9B) no se detallan en la ficha: conviene verificar la licencia del base antes de uso comercial.
- Requiere `transformers>=5.0` y desactivar el modo de pensamiento (`enable_thinking=False`) para replicar la evaluación; no hacerlo altera la distribución de salida.
- El adaptador no declara idiomas soportados; la salida está pensada para el esquema canónico de acciones, no para texto libre multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/FINTERIGION/liars-bar-qwen3.5-9b
- Space de demo (ZeroGPU): https://huggingface.co/spaces/FINTERIGION/liars-bar-demo
- Repositorio y pipeline de entrenamiento: https://github.com/FINTERIGION/liars-agent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
