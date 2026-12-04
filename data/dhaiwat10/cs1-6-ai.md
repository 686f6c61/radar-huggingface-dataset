# dhaiwat10/cs1.6-ai

## Resumen

`cs1.6-ai` es un agente de aprendizaje por refuerzo entrenado para jugar duelos 1v1 en Counter-Strike 1.6 sobre el mapa `aim_map`. Lo desarrolla el usuario independiente Dhaiwat10 y se publica en Hugging Face bajo licencia GPL-3.0. El modelo recibe exclusivamente píxeles de la pantalla y emite acciones de ratón y teclado, sin acceso a información interna del juego, lo que lo convierte en un caso de estudio de control visual de baja latencia.

El checkpoint publicado corresponde a la actualización 35450 del entrenamiento `aim_map-delay160-lethal`, acumulando 64,94 millones de pasos de entrenamiento. La innovación principal es la incorporación de un retardo de reacción de 160 ms (4 pasos a 25 Hz) para imitar la latencia humana, junto con una arquitectura IMPALA de doble flujo CNN más LSTM entrenada con PPO recurrente.

Es relevante ahora porque demuestra un pipeline completo de RL visual aplicado a un FPS clásico, con exportación a ONNX fp16 para ejecución en navegador mediante WebGPU/WASM (`onnxruntime-web`), y porque publica resultados de evaluación cuantitativos frente a bots scriptados y YaPB en aproximadamente 2.000 rondas por modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IMPALA-style dual-stream CNN + LSTM de 512 unidades, PPO recurrente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 2 pasos de decisión apilados en fóvea y 8 pasos de historial de acciones |
| Tipos de cuantizacion | ONNX fp16 para inferencia; checkpoint PyTorch en precisión nativa |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`, fp16) |

## Arquitectura y entrenamiento

La política combina una CNN de doble flujo con una LSTM de 512 unidades. El flujo periférico procesa una vista de `160x120` RGB reducida desde `640x480`; el flujo de fóvea procesa un recorte de `80x80` RGB centrado en la mira, apilado sobre 2 pasos de decisión consecutivos (6 canales) para permitir la estimación de velocidad del objetivo y el disparo adelantado. Se añade el historial de acciones y movimiento de los últimos 8 pasos (`act_hist=8`, `move_hist=true`).

El entrenamiento usa PPO recurrente sobre 64,94 millones de pasos. La salida es MultiDiscrete con cabeceras `[21, 11, 3, 3, 2, 2, 2, 2, 2]` para `yaw`, `pitch`, `fwd`, `side`, `attack`, `jump`, `duck`, `walk` y `reload`, con las cabeceras activas limitadas a `yaw`, `pitch`, `attack`, `fwd` y `side`. La frecuencia de decisión es de 25 Hz, el giro está limitado a 1200 grados por segundo y se aplica un retardo de reacción de 160 ms (4 pasos). No se documenta composición del dataset ni uso de RLHF/DPO, ya que el aprendizaje es puramente por refuerzo en entorno simulado.

## Capacidades

- Control visual de agente en Counter-Strike 1.6 a partir de píxeles en bruto, sin estado interno del juego.
- Apuntado con compensación de movimiento del objetivo gracias al apilado temporal de la fóvea.
- Gestión de movimiento (adelante, lateral, salto, agacharse, caminar) y recarga.
- Ejecución de duelos 1v1 en `aim_map` contra oponentes scriptados y bots YaPB.
- Inferencia en navegador mediante ONNX fp16 y WebGPU/WASM.
- No soporta tool calling, function calling, agentes multi-paso en el sentido LLM, ni capacidades multilingües, de visión general o de audio.

## Casos de uso

- Investigación en RL visual para FPS: permite reproducir el pipeline completo (entrenamiento PPO, evaluación contra bots, exportación ONNX) y comparar checkpoints con métricas de win rate.
- Benchmark de agentes en entornos con latencia humana simulada: el retardo de 160 ms sirve para estudiar cómo afecta la latencia a la precisión y a la toma de decisiones en tiempo real.
- Demostración interactiva en navegador: la arena `cs.dhaiwat.com` ejecuta el modelo con WebGPU, útil para divulgación y para validar el grafo ONNX en producción.
- Estudio de técnicas de imitación de reacción humana: el diseño de historial de acciones y apilado de fóvea es replicable en otros juegos de disparos.
- Evaluación comparativa de bots: los resultados frente a YaPB (experto, medio, fácil) permiten calibrar dificultad de oponentes en entornos de entrenamiento.
- Base para transferencia a otros mapas o modos: la arquitectura de doble flujo y la interfaz MultiDiscrete son extensibles a nuevos escenarios con ajuste fino.
- Docencia en aprendizaje por refuerzo: ejemplo compacto (repo de 0,1 GB) con código, pesos y métricas de examen final.

## Benchmarks y rendimiento

Examen final con aproximadamente 2.000 rondas por modelo, ambos extremos de spawn agrupados, juego greedy con retardo de 160 ms, comparando la actualización 31800 con la 35450:

| Oponente | Update 31800 | Update 35450 |
|---|---|---|
| Oponente scriptado que hace strafe y dispara | 39,6% | 69,2% |
| Objetivo con strafe que no dispara (TTK mediana) | 89,2% (2,97 s) | 99,2% (0,91 s) |
| Peeker scriptado que asoma y se cubre | 65,0% | 77,5% |
| Peeker scriptado, medio | 76,7% | 85,8% |
| Bot YaPB en roaming, experto | 65,7% | 73,4% |
| Bot YaPB en roaming, medio | 76,2% | 84,4% |
| Bot YaPB en roaming, más fácil | 95,6% | 95,6% |
| Peeker scriptado más fácil | 97,5% | 99,4% |
| Holder en posiciones tomadas del propietario | 79,5% | 85,0% |
| Holder en los escalones de piedra elevados | 78,5% | 91,0% |
| Arena de aim (enemigo en vista), kills | 95,3% | 93,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo completo ocupa 0,1 GB, por lo que el checkpoint PyTorch y el ONNX fp16 caben holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la inferencia en navegador; para entrenamiento o evaluación local se recomienda una GPU dedicada con CUDA (por ejemplo, RTX 3060 o superior), aunque no se especifica un mínimo.
- Cabe en GPU de consumo: sí, por el tamaño reducido del artefacto.
- Despliegue: PyTorch local mediante `train.duel` del repo `Dhaiwat10/counterstrike-ai`; inferencia en navegador con `onnxruntime-web` sobre WebGPU/WASM.
- Latencia y throughput: frecuencia de decisión de 25 Hz y retardo de reacción de 160 ms (4 pasos); no se publican cifras de throughput por hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `dhaiwat10/cs1.6-ai` | RL visual (CNN+LSTM, PPO) | Píxeles 160x120 + fóvea 80x80 | GPL-3.0-or-later | Hugging Face + repo GitHub + demo navegador |
| Bots YaPB (referencia en la evaluación) | Bots scriptados/heurísticos | Estado del juego | No disponible | Incluidos en servidores de CS 1.6 |
| Otros agentes RL para FPS | RL visual | Píxeles | Variable | No disponible en la información proporcionada |

No se dispone de datos de parámetros, contexto ni rendimiento de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para `aim_map` en duelos 1v1; no generaliza a otros mapas, modos ni equipos sin reentrenamiento.
- El retardo de 160 ms y el límite de giro de 1200 grados por segundo pueden penalizar frente a oponentes sin latencia.
- Riesgo de sobreajuste a los oponentes scriptados y a YaPB usados en evaluación; el rendimiento frente a humanos no está medido.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft para uso comercial y redistribución; el contenido del juego pertenece a Valve y no se incluye.
- No es un modelo de lenguaje: no soporta tool calling, agentes multi-paso, multilingüismo ni razonamiento simbólico.
- Sesgos conocidos: no documentados; al entrenarse contra bots concretos puede heredar patrones de esos oponentes.
- Riesgo de alucinación no aplica; el riesgo principal es de comportamiento errático fuera de la distribución de entrenamiento.
- Para producción en navegador conviene verificar el SHA-256 del ONNX (`33e3f4cb96c701d1e94862019caa6d42198e4cee4ef9e35e0f5ed77e3fae581d`) y la compatibilidad de `onnxruntime-web` con la GPU del cliente.

## Enlaces

- Hugging Face: https://huggingface.co/dhaiwat10/cs1.6-ai
- Repositorio de código: https://github.com/Dhaiwat10/counterstrike-ai
- Arena en navegador: https://cs.dhaiwat.com
