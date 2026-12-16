# Kami0867/nemesis-gemma3-1b-boxing

## Resumen

Nemesis Gemma 3 1B Boxing Red Policy es un ajuste fino (QLoRA) del modelo base google/gemma-3-1b-pt desarrollado por el usuario Kami0867. El modelo está especializado en jugar el rol de Red (boxeador rojo) dentro de un simulador de boxeo llamado Nemesis. En cada tick de la simulación, el modelo recibe 7 tokens de observación y elige una entre 21 acciones posibles, sin ver nunca la acción actual de su oponente (Blue), lo que convierte cada decisión en una predicción real.

El modelo se distribuye en formato GGUF (cuantizaciones Q4_K_M y Q8_0) junto con el adaptador QLoRA original en safetensors. Su relevancia radica en ser un ejemplo de aplicación de un LLM de 1B parámetros a un dominio de control secuencial con espacio de acciones cerrado, entrenado mediante reinforcement learning y cuantizado para inferencia de baja latencia (del orden de 7 ms por tick en una RTX 5060 Ti).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 1B, ajustado con QLoRA) |
| Parametros totales | 1B (modelo base google/gemma-3-1b-pt) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 380 tokens (2 de cabecera + 42 turnos x 9 tokens) |
| Tipos de cuantizacion | Q4_K_M (769 MB), Q8_0 (1.0 GB), adaptador QLoRA en safetensors |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF, safetensors (adaptador) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-pt y se ajusta mediante QLoRA en dos fases documentadas: una fase 2 de entrenamiento QLoRA y una fase 3 de conversión a GGUF y evaluación en bucle cerrado. El esquema de tokens es un mapeo estricto de 63 símbolos (ids 0..62) a tokens `<unusedN>` de Gemma, agrupados en moves (21 acciones), distancia, posición en el ring, ángulo, stamina, estado, HP, reloj, estilo y control. La ventana de contexto tiene un layout fijo: 2 tokens de cabecera más 42 turnos de 9 tokens cada uno, con máscara de pérdida activa únicamente en el token `RED_ACT`. La evicción de contexto preserva la cabecera y descarta bloques de 9 tokens.

El entrenamiento incluye reinforcement learning (según los tags del repositorio) y se evaluó frente a un teacher y un mini-transformer como referencias. Los informes de las fases 2 y 3 están incluidos en el repositorio (`benchmarks/phase2_report.md` y `benchmarks/phase3_report.md`).

## Capacidades

- Control secuencial en un simulador de boxeo: selecciona una de 21 acciones (movimientos, ataques, defensas) a partir de 7 tokens de observación por tick.
- Predicción bajo incertidumbre: nunca observa la acción actual de Blue, por lo que cada decisión es una predicción genuina.
- Gestión de estado de combate: distancia, posición en el ring, ángulo, stamina, HP, reloj y estilos de combate (adaptativo, contraataque, swarmer, outboxer).
- Cumplimiento de restricciones: 0 movimientos ilegales cometidos en las evaluaciones registradas.
- No dispone de capacidades generales de generación de texto, código, matemáticas, visión ni tool calling; su dominio está restringido al simulador.

## Casos de uso

- Agente de control en el simulador Nemesis: el modelo actúa como política de Red en el servidor de juego en vivo, usando la cuantización Q4_K_M (769 MB) para mantener latencia baja (7,01 ms de media en motor, 6,25 ms por TCP en RTX 5060 Ti).
- Investigación en reinforcement learning aplicado a LLMs: sirve como banco de pruebas para estudiar cómo un modelo de 1B parámetros aprende políticas de control con espacio de acciones cerrado y observaciones parciales.
- Evaluación de cuantización en tareas de decisión: permite comparar Q4_K_M frente a Q8_0 en términos de win rate (0,7125 vs 0,7250) y latencia, útil para estudiar el impacto de la cuantización en políticas aprendidas.
- Desarrollo de oponentes sintéticos: el modelo puede integrarse como rival entrenado en entornos de simulación para generar datos de entrenamiento de otros agentes.
- Benchmark de latencia en inferencia local: con ventanas de 380 tokens y latencias de ~7 ms, es un caso práctico para medir rendimiento de llama.cpp en GPU de consumo.
- Base para fine-tuning posterior: el adaptador QLoRA incluido en `adapter/` está pensado para la fase 5 de ajuste fino, lo que permite reutilizarlo como punto de partida en variantes del simulador.

## Benchmarks y rendimiento

Fase 2 (QLoRA):

| Metrica | Teacher | Mini-Transformer | QLoRA 80k | QLoRA full epoch |
|---|---|---|---|---|
| Red win rate (160 bouts) | 0.7310 | 0.7375 | 0.6375 | 0.6750 |
| Adaptive counter lift | n/a | 0.1852 | 0.1284 | 0.1864 |
| Val masked CE (21 acciones) | n/a | 1.1709 | 1.2084 | 1.1757 |
| Val top-1 accuracy | n/a | 0.5227 | 0.5156 | 0.5215 |
| Val top-3 accuracy | n/a | 0.9492 | 0.9398 | 0.9479 |
| Movimientos ilegales cometidos | 0 | 0 | 0 | 0 |

Fase 3 (GGUF, RTX 5060 Ti, ventana de 380 tokens):

| Quant | Engine mean ms | Engine p95 ms | TCP mean ms | TCP p95 ms | Red win rate |
|---|---|---|---|---|---|
| Q4_K_M | 7.01 | 7.79 | 6.25 | 6.81 | 0.7125 |
| Q8_0 | 7.16 | 7.91 | 6.63 | 7.21 | 0.7250 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para Q4_K_M (769 MB de pesos) y alrededor de 1 GB para Q8_0 (1.0 GB), más overhead de contexto de 380 tokens.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2 GB de VRAM; el autor reporta mediciones en una RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU NVIDIA moderna (RTX 3060, 4060, 5060 Ti, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp con build 13075 (commit `c0bdc415b`) fijado por el cargador ctypes del proyecto; el servidor se arranca con `python -m ai_training.inference.server --model Q4_K_M`.
- Latencia y throughput: 7,01 ms de media (p95 7,79 ms) en motor y 6,25 ms de media (p95 6,81 ms) por TCP con Q4_K_M en RTX 5060 Ti.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo es un ajuste de dominio específico sin alternativas directas documentadas en la model card.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo es funcional dentro del simulador Nemesis; no es un modelo de propósito general.
- Dependencia de versión: el cargador ctypes está fijado a llama.cpp build 13075 (commit `c0bdc415b`); otras versiones pueden cambiar los layouts de structs y provocar fallos.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que imponen restricciones y obligaciones específicas.
- Rendimiento inferior al teacher: el win rate de QLoRA full epoch (0,6750) es inferior al del teacher (0,7310) y al mini-transformer (0,7375).
- Idiomas no disponibles: no se documenta soporte multilingüe; el modelo opera sobre tokens `<unusedN>` mapeados a símbolos del simulador.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo puede elegir acciones subóptimas; el sistema de gating del simulador filtra movimientos ilegales (0 cometidos en evaluación).
- Sin datos de sesgos: no se han publicado análisis de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Kami0867/nemesis-gemma3-1b-boxing
- Repositorio GitHub del proyecto Nemesis: https://github.com/ChiragPrasad2006/Nemesis
- Release de llama.cpp build 13075: https://github.com/ggml-org/llama.cpp/releases/tag/b13075
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
