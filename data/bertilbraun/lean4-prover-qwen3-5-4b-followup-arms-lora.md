# BertilBraun/lean4-prover-qwen3.5-4b-followup-arms-lora

## Resumen

Este repositorio no contiene un modelo único, sino un conjunto de adaptadores LoRA derivados de un estudio comparativo de entrenamiento con aprendizaje por refuerzo para demostración automática de teoremas en Lean 4. El autor, BertilBraun, entrenó un demostrador basado en Qwen3.5-4B con cinco recetas distintas de actualización de política (expert iteration, varias variantes de GRPO y una combinada), manteniendo un presupuesto idéntico de tokens de búsqueda generados (16 fases de 12M tokens, 192M en total) para que la comparación sea justa. Cada brazo parte del mismo modelo supervisado inicial v0.

El problema que aborda es la verificación formal de matemáticas: dado un estado de prueba en Lean 4, la política genera una breve explicación seguida de un bloque de tácticas, que se valida con el verificador de Lean. Un modelo de valor separado (Qwen3.5-2B con LoRA rango 64) estima cuántos pasos faltan hasta la prueba o si el estado es un callejón sin salida, guiando una búsqueda best-first con 8 muestras de política por expansión.

El estudio es relevante para investigadores en razonamiento formal y RL porque publica comparaciones controladas entre recetas de recompensa sobre el mismo sistema, con intervalos de confianza, algo poco habitual. El repositorio incluye checkpoints de las fases 8 y 16 de cada brazo, tanto de política como de valor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rango 64) sobre modelos Qwen3.5 (política sobre 4B, valor sobre 2B) |
| Parametros totales | no disponible (base Qwen3.5-4B para política, Qwen3.5-2B para valor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a Lean 4 y explicaciones en lenguaje natural) |
| Licencia | other (inherits-qwen3.5, hereda la licencia de Qwen3.5) |
| Formato de pesos | safetensors (adaptadores PEFT, no fusionados con el modelo base) |

## Arquitectura y entrenamiento

El sistema combina dos componentes: una política (Qwen3.5-4B con LoRA rango 64) que, dado un estado de prueba de Lean 4, escribe una explicación corta y un bloque de tácticas, y un modelo de valor (Qwen3.5-2B con LoRA rango 64) que estima la distancia estimada en pasos hasta la prueba o detecta estados sin salida. La búsqueda es best-first con 8 muestras de política por expansión, verificando cada bloque de tácticas con el checker de Lean 4. Los adaptadores se aplican sobre el modelo base original, no sobre pesos fusionados.

El entrenamiento partió de un modelo supervisado v0 y consistió en 16 fases de 12M tokens de búsqueda generada (192M en total), comparando cinco recetas de actualización de política bajo presupuesto idéntico:

- **C, expert iteration:** ajuste fino sobre los pasos de prueba verificados hallados en las búsquedas de las últimas cuatro fases.
- **F, progress fraction:** GRPO donde un bloque limpio que avanza hacia la prueba puntúa la fracción de la prueba restante que cubre.
- **D, combined:** paso GRPO de F seguido de la ronda de ajuste fino de C.
- **V, verified progress:** GRPO donde un bloque limpio que se acerca a la prueba puntúa 1.
- **A, per-tactic:** GRPO con crédito por táctica individual extraído del grafo de prueba de la búsqueda (la recompensa de la primera ejecución, con correcciones).

Cada brazo reentrenó su propio modelo de valor cada dos fases sobre sus propios árboles de búsqueda. El código, el manejo del REPL de Lean y los prompts están en el repositorio de GitHub asociado.

## Capacidades

- Generación de bloques de tácticas Lean 4 a partir de un estado de prueba formal, precedidos de una breve explicación en lenguaje natural.
- Integración en un pipeline de búsqueda de demostraciones (best-first, 8 muestras por expansión) con verificación externa de cada bloque mediante el checker de Lean 4.
- Modelo de valor asociado que estima la proximidad de un estado a la prueba completa o detecta callejones sin salida, mejorando la eficiencia de la búsqueda.
- No es un chatbot de propósito general: está especializado en demostración formal de teoremas en Lean 4.
- No hay evidencia publicada de soporte para tool calling, agentes multi-paso genéricos, visión ni audio.

## Casos de uso

- **Investigación en aprendizaje por refuerzo para razonamiento formal:** los cinco brazos permitan estudiar cómo el diseño de la recompensa (fracción de progreso, progreso verificado, crédito por táctica) afecta al aprendizaje bajo presupuesto fijo, con resultados estadísticamente comparados.
- **Demostración automática de teoremas en Lean 4:** dentro del harness de búsqueda del repositorio, la política genera bloques de tácticas verificados automáticamente, útiles para asistir a usuarios de Mathlib o de formalización en Lean.
- **Comparación expert iteration vs. GRPO:** un equipo de investigación puede usar los checkpoints de las fases 8 y 16 para analizar curvas de aprendizaje y efectos de cada receta sin reproducir el entrenamiento completo.
- **Desarrollo de modelos de valor para búsqueda de pruebas:** los adaptadores de valor entrenados sobre árboles de búsqueda reales sirven como punto de partida o baseline para investigar estimación de progreso en estados formales.
- **Sistemas de verificación asistida en educación matemática:** integrando la búsqueda en un REPL de Lean, se puede generar automáticamente pruebas para ejercicios de nivel tipo miniF2F.
- **Estudio de escalado de presupuesto de entrenamiento:** comparar checkpoints de la fase 8 (96M tokens) y fase 16 (192M tokens) permite estimar ganancias por duplicación de presupuesto en cada receta.

## Benchmarks y rendimiento

Benchmark principal: 2.000 problemas del conjunto de entrenamiento (held out de todas las búsquedas), 16 expansiones cada uno, cada política con su propio modelo de valor. Puntuación media de problemas resueltos:

| Brazo | Fase 8 | Fase 16 | Fase 16 vs v0, puntos [IC 95%] |
|---|---|---|---|
| C, expert iteration | 937 | 1.049 | +16.7 [+15.0, +18.5] |
| F, progress fraction | 1.007 | 1.059 | +17.2 [+15.4, +18.9] |
| D, combined | 978 | 1.036 | +16.1 [+14.3, +17.9] |
| V, verified progress | no evaluado | 891 | +8.8 [+7.1, +10.4] |
| A, per-tactic | no evaluado | 822 | +5.4 [+3.7, +7.1] |
| v0, sistema inicial | — | 714.5 | — |

miniF2F-valid (244 problemas, 64 expansiones):

| Sistema | Puntuación |
|---|---|
| v0 | 158 |
| C16 (expert iteration, fase 16) | 172 |
| F16 (progress fraction, fase 16) | 174 |
| D16 (combined, fase 16) | 172 |

## Requisitos de hardware

- El repositorio pesa 7,9 GB, correspondiente a los adaptadores LoRA de política y valor de todos los brazos y fases; los pesos base (Qwen3.5-4B y Qwen3.5-2B) deben descargarse aparte.
- Para inferencia con búsqueda: GPU con VRAM suficiente para Qwen3.5-4B más Qwen3.5-2B simultáneamente (estimación orientativa: una GPU de 24 GB como RTX 4090 debería bastar para ambos modelos en precisión media; no hay cifras oficiales).
- No hay requisitos de hardware publicados en la model card; las cifras anteriores son estimaciones basadas en el tamaño de los modelos base.
- Despliegue: al ser adaptadores PEFT, requieren cargar el modelo base con la librería `peft` (transformers + peft en PyTorch). No hay evidencia de soporte directo en vLLM, llama.cpp, Ollama o TGI para estos adaptadores concretos; el harness de búsqueda, el manejo del REPL de Lean y los prompts están en el repositorio de GitHub.
- La búsqueda con 8 muestras de política por expansión y verificación en Lean multiplica el coste de cómputo respecto a una pasada única; el benchmark usó 16-64 expansiones por problema.

## Comparativa con modelos similares

| Modelo | Base | Enfoque | Entrenamiento | Licencia |
|---|---|---|---|---|
| BertilBraun/lean4-prover-qwen3.5-4b-followup-arms-lora | Qwen3.5-4B | Demostración en Lean 4 con búsqueda best-first y modelo de valor | 5 recetas RL (GRPO, expert iteration), 192M tokens de búsqueda | other (inherits-qwen3.5) |
| BertilBraun/lean4-prover-qwen3.5-4b-grpo-lora | Qwen3.5-4B | Primera ejecución RL del mismo demostrador (recompensa por táctica) | GRPO con crédito por táctica | no disponible |
| AlphaProof / sistemas de DeepMind para Lean | no disponible | Demostración formal a escala | no disponible | no disponible |

Otros demostradores de Lean 4 de referencia (por ejemplo, sistemas basados en LLEMMA o DeepSeek-Prover) existen en la literatura, pero no hay datos suficientes en la información disponible para una comparación numérica rigurosa con este estudio.

## Limitaciones y advertencias

- Los adaptadores no funcionan de forma aislada: requieren el modelo base Qwen3.5-4B (política) o Qwen3.5-2B (valor) sin fusionar, más el harness de búsqueda del repositorio de GitHub; no son modelos de chat de uso general.
- La licencia es "other" (inherits-qwen3.5): cualquier restricción de uso comercial hereda de la licencia de Qwen3.5, que debe revisarse en la ficha del modelo base antes de desplegar en producción.
- El benchmark principal (2.000 problemas) se extrae de la distribución del conjunto de entrenamiento; aunque se excluyó de todas las búsquedas, no es una distribución externa como miniF2F-test, por lo que los resultados pueden sobreestimar la generalización.
- Solo se entrenó una ejecución por brazo: los intervalos de confianza cubren la varianza del benchmark, no la varianza entre semillas de entrenamiento.
- Los brazos V y A no fueron evaluados en la fase 8, lo que limita la comparación de curvas de aprendizaje para esas recetas.
- Riesgo de alucinación en las explicaciones en lenguaje natural que preceden a las tácticas; la corrección formal solo está garantizada por el checker de Lean 4 sobre los bloques de tácticas.
- No hay información publicada sobre sesgos, idiomas soportados ni longitud de contexto.
- La búsqueda con múltiples expansiones y verificación externa tiene un coste de cómputo alto por problema resuelto.

## Enlaces

- Ficha del modelo: https://huggingface.co/BertilBraun/lean4-prover-qwen3.5-4b-followup-arms-lora
- Código (repositorio de GitHub): https://github.com/BertilBraun/LLM-Search-Lean-Proofs
- Primera ejecución RL (adaptadores): https://huggingface.co/BertilBraun/lean4-prover-qwen3.5-4b-grpo-lora
- Dataset de la primera ejecución: https://huggingface.co/datasets/BertilBraun/lean4-search-grpo-qwen3.5-4b
- Modelo base (política): https://huggingface.co/Qwen/Qwen3.5-4B
