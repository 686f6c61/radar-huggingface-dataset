# eguladida/qwen3-0.6b-poker24-lora

## Resumen

`eguladida/qwen3-0.6b-poker24-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen3-0.6B` (Qwen, serie Qwen3, transformer decoder-only de 0,6 mil millones de parametros). El autor, eguladida, lo ha especializado en el juego adversarial secuencial Open-Card 24-Point Duel, un juego de baraja finita de 26 cartas (A(1)-K(13) x 2) disputado en 3 rondas sin rebarajar.

El adaptador convierte un modelo generalista pequeno en un asistente de decision y revision tactica: cuenta cartas restantes, evalua el riesgo de pasarse y recomienda acciones HIT o STAND, simula estilos de juego (agresivo, conservador, optimo) y hace analisis post-mortem causal de rondas. Se entreno con 5.000 muestras generadas por un solver Expectimax con memoizacion exacta, repartidas en tres tareas multi-tarea.

Su relevancia es acotada pero interesante: demuestra que con 0,6B de parametros y un adaptador de rango 32 se puede forzar cumplimiento estricto de formato de razonamiento estructurado (100% de tasa de completitud de etiquetas think frente al 9,8% del base) en un dominio cerrado de toma de decisiones secuenciales, aunque el propio autor advierte de que el adaptador no supera aun a una heuristica simple sin conteo de cartas en precision de accion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) + adaptador LoRA en todas las proyecciones lineales (`q/k/v/o/gate/up/down_proj`) |
| Parametros totales | No disponible (0,6B en el modelo base; el repo del adaptador ocupa 0,1 GB) |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica bf16 para el base; el adaptador es un fichero safetensors de PEFT) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) sobre Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango `r=32`, `lora_alpha=64` y `lora_dropout=0.0` aplicado a todas las proyecciones lineales del transformer Qwen3-0.6B (`q/k/v/o/gate/up/down_proj`). No modifica la arquitectura del base: inyecta matrices de bajo rango que desplazan los pesos originales en bf16.

El entrenamiento usa 5.000 muestras multi-tarea generadas con un solver Expectimax exacto y memoizado (5.000 entrenamiento / 500 validacion / 500 test, con particiones aisladas por semilla). Las tareas son: Task A (55%) con conteo de cartas en tiempo real, evaluacion de riesgo de bust y decision optima HIT/STAND; Task C (35%) con revision causal post-mortem de rondas que contienen jugadas exploratorias o suboptimas; y Task B (10%) con simulacion de movimiento condicionada por persona (agresivo, conservador, optimo). La objetivo de entrenamiento es cross-entropy solo sobre tokens del asistente (`labels=-100` en tokens de sistema y usuario), durante 1,5 epocas (236 pasos, batch efectivo 32), con una perdida final de validacion de 0,0159.

## Capacidades

- Generacion de texto y razonamiento estructurado en el dominio de Open-Card 24-Point Duel, con cumplimiento del 100% de etiquetas think en el conjunto de test (frente al 9,8% del base).
- Conteo exacto de cartas restantes: exact match del 70,91% en conjuntos de 500 muestras.
- Clasificacion de riesgo de bust en 5 niveles: 89,09% de acierto.
- Recomendacion de accion optima HIT/STAND con 86,18% de acuerdo con el oraculo Expectimax (Task A).
- Simulacion de estilos de juego condicionada por persona: 90,0% de fidelidad al estilo (Task B).
- Atribucion causal post-mortem de rondas: 99,43% (con caveat de fuga de prompts, ver limitaciones).
- Conversacional y generacion de texto generica heredada del base Qwen3-0.6B, pero sin evaluacion especifica.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso fuera del dominio del juego.

## Casos de uso

- Asistente de decision en juegos de cartas tipo bust: el modelo analiza el estado de la ronda y recomienda HIT/STAND usando conteo de cartas y evaluacion de riesgo, gracias al entrenamiento con un oraculo Expectimax.
- Analisis post-mortem de partidas: revisa rondas con jugadas suboptimas y senala atribuciones causales, util para entrenar jugadores o depurar heuristica en un motor de juego.
- Generacion de trazas de estilo para simulacion: reproduce perfiles agresivo, conservador u optimo para generar datasets sinteticos o evaluar estrategias rivales.
- Ensenanza y documentacion de probabilidad condicionada: explica conteo de cartas y probabilidades de bust en un entorno acotado de 26 cartas.
- Investigacion en RL/IL de bajo coste: base para experimentos de SFT con LoRA sobre modelos de 0,6B en tareas de decision secuencial con oraculo exacto.
- Prototipado de agentes de juego integrados en entornos de simulacion: el adaptador se carga con PEFT y Transformers en unas pocas lineas, lo que facilita iterar rapidamente sobre el bucle de juego.
- Evaluacion de alineamiento de formato de razonamiento: banco de pruebas para medir cumplimiento de etiquetas think y consistencia estructural en modelos pequenos.

## Benchmarks y rendimiento

Datos del autor en el conjunto de test no visto de 500 muestras:

| Metrica | Base Qwen3-0.6B | LoRA fine-tuned |
|---|---|---|
| Tasa de completitud de etiquetas think | 9,8% | 100,0% |
| Conteo de cartas, exact match | 0,0% | 70,91% |
| Precision de nivel de riesgo de bust (5 niveles) | 0,0% | 89,09% |
| Acuerdo con accion optima (Task A) | 22,18% | 86,18% |
| Fidelidad de simulacion de persona (Task B) | 34,0% | 90,0% |
| Atribucion post-mortem (Task C) | 0,0% | 99,43% |

Baselines aportados por el autor en el mismo split de 500 muestras para Task A: una heuristica fija sin conteo (`STAND` a partir de 18) alcanza 88,4% de acuerdo con el oraculo, y una regla con conteo perfecto y `bust_prob >= 0,40` alcanza 94,2%. Es decir, el adaptador de 0,6B no supera aun a la heuristica simple sin conteo en tasa bruta de acierto de accion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en bf16 ocupa del orden de 1,2 GB de pesos; el adaptador LoRA anade unos 0,1 GB. Con cuantizacion de 4 bits del base cabe por debajo de 1 GB, aunque el autor no documenta cuantizaciones del adaptador.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente en bf16; una RTX 3060/4060 o superior ejecuta sin problemas. Para mayor throughput se puede usar A10, L4, A100 o H100, pero no son necesarias.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas, y tambien en CPU.
- Opciones de despliegue: PEFT + Transformers (flujo documentado por el autor), y en principio vLLM o llama.cpp tras fusionar el adaptador al base y exportar, aunque no esta verificado por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eguladida/qwen3-0.6b-poker24-lora | 0,6B base + LoRA r=32 | No disponible | Juego 24-Point Duel | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | Generalista | Apache 2.0 | Hugging Face |
| Heuristica fija `STAND >= 18` (baseline del autor) | No aplica | No aplica | Mismo juego | No disponible | Implementacion propia |
| Regla con conteo perfecto y `bust_prob >= 0,40` | No aplica | No aplica | Mismo juego | No disponible | Implementacion propia |

No se han identificado otros adaptadores publicos para el mismo juego ni modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El adaptador no supera a una heuristica simple sin conteo de cartas (88,4% frente a 86,18% de acuerdo con el oraculo) en precision de accion en Task A; mejora sobre todo formato y calibracion de riesgo.
- Fuga de prompt en Task C: los prompts de post-mortem incluyen pistas `策略建议` por turno, por lo que el 99,43% refleja comparacion de prompts y no recomputacion sin asistencia.
- El base Qwen3-0.6B puede presentar sesgos propios de modelos pequenos; el autor no documenta un analisis de sesgos del adaptador.
- Riesgo de alucinacion en estados de juego fuera de la distribucion de entrenamiento (el solver Expectimax solo cubre el juego acotado de 26 cartas).
- Dominio muy restringido: el adaptador esta especializado en Open-Card 24-Point Duel; su utilidad fuera de ese juego no esta evaluada.
- Idiomas limitados a zh y en; no hay evaluacion en castellano.
- Licencia Apache 2.0 permisiva para uso comercial, pero el base Qwen3-0.6B anade sus propios terminos; conviene revisar la licencia base y cualquier condicion de la serie Qwen3.
- Sin descargas ni likes en el momento de la ficha (0/0), por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/eguladida/qwen3-0.6b-poker24-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
