# darwinagent/WIA-35B-A3B

## Resumen

WIA-35B-A3B es un modelo de mundo (world model) de tipo mixture-of-experts desarrollado por el proyecto World Intelligence Agent (WIA), distribuido por el usuario darwinagent en Hugging Face. Con 35.505.251.456 parámetros totales y aproximadamente 3B parámetros activos por token, su propósito no es el chat de propósito general, sino predecir observaciones condicionadas por acciones en entornos digitales: Android, MCP, escritorio, búsqueda, SWE, terminal y web. Es, por tanto, una pieza orientada a la evaluación de agentes y a la generación de entornos sintéticos para entrenamiento.

El modelo se inicializa a partir de un backbone Qwen3.5-35B-A3B y se entrena en tres fases: WIA-CPT (preentrenamiento continuado), WIA-SFT (ajuste supervisado solo sobre observaciones) y WIA-WM, un refuerzo basado en GSPO específico para modelado de mundo. La arquitectura subyacente es la del transformer MoE de Qwen3.5, con la etiqueta `qwen3_5_moe_text` en transformers.

Su relevancia actual reside en que aborda un problema poco cubierto por los asistentes conversacionales: simular la respuesta del entorno ante una acción de agente, lo que permite hacer lookahead de acciones en tiempo de test y entrenar políticas sin interactuar con sistemas reales. El repo ocupa 71 GB y el modelo se publica en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen3.5-35B-A3B, tag `qwen3_5_moe_text`) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (segun metadatos de la model card); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen3.5-35B-A3B, un transformer con mezcla de expertos en el que solo se activan aproximadamente 3B parámetros por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano total. Sobre esa base se aplica un pipeline de entrenamiento en tres etapas descrito en la model card: WIA-CPT (preentrenamiento continuado), WIA-SFT (ajuste supervisado con observaciones únicamente) y WIA-WM, una fase de refuerzo basada en GSPO orientada al modelado de mundo.

La innovación principal no es arquitectónica sino de objetivo: el modelo se entrena para predecir observaciones condicionadas por acciones en siete dominios (Android, MCP, OS, Search, SWE, Terminal y Web), en lugar de para responder instrucciones conversacionales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre RLHF/DPO más allá de la mención a GSPO.

## Capacidades

- Predicción de observaciones condicionadas por acciones en entornos digitales (Android, MCP, escritorio, búsqueda, SWE, terminal y web).
- Modelado de mundo para evaluación de agentes y como entorno sintético de entrenamiento.
- Lookahead de acciones en tiempo de test (test-time action lookahead).
- Generación de texto orientada a trayectorias de agente, no a conversación general.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: implícito en su diseño como world model, aunque no se detalla en la model card.
- Capacidades multilingües: solo se declara inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de agentes en Android: el modelo puede simular la observación resultante de una acción sobre la interfaz, permitiendo evaluar políticas de agente sin desplegar dispositivos reales.
- Entrenamiento por refuerzo de agentes de terminal: genera transiciones sintéticas de comandos y salidas para alimentar bucles de RL sin riesgos sobre sistemas productivos.
- Lookahead de acciones en pipelines de agentes SWE: antes de ejecutar un parche o comando, el modelo estima la observación esperada y permite descartar acciones de alto riesgo.
- Simulación de entornos MCP: reproduce respuestas de servidores MCP para probar orquestadores de herramientas en condiciones controladas.
- Benchmarking de world models: sirve como referencia para comparar la fidelidad de otros modelos de mundo en los siete dominios cubiertos.
- Generación de datos sintéticos para ajuste de agentes de búsqueda y web: produce trayectorias observación-acción que complementan datos reales escasos.
- Pruebas de regresión de agentes de escritorio: simula el estado del SO tras acciones concretas para validar cambios en la política del agente.

## Benchmarks y rendimiento

Resultados de WIA-Bench según el informe técnico del proyecto, en escala 0-100 y evaluados por DeepSeek-V4-Pro. `Avg` es la media ponderada por muestra y `MAvg` la media macro sobre siete dominios.

Out-of-distribution (OOD):

| Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WIA-WM-35B-A3B | 48.76 | 43.72 | 63.86 | 51.33 | 59.19 | 62.52 | 54.95 | 55.72 | 54.90 |
| WIA-WM-27B | 50.51 | 52.53 | 63.42 | 46.36 | 59.92 | 60.73 | 54.52 | 55.45 | 55.43 |
| Qwen3.5-35B-A3B | 47.09 | 42.69 | 56.59 | 32.03 | 45.70 | 49.80 | 49.55 | 46.01 | 46.21 |
| GPT-5.6-sol | 49.39 | 45.75 | 59.70 | 39.99 | 58.61 | 63.63 | 55.00 | 53.58 | 53.15 |
| Claude-Opus-4.8 | 48.98 | 53.97 | 63.02 | 39.10 | 58.15 | 57.93 | 55.26 | 53.40 | 53.77 |

In-distribution (ID):

| Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WIA-WM-35B-A3B | 43.49 | 67.45 | 34.39 | 89.30 | 64.18 | 76.36 | 71.86 | 65.04 | 63.86 |
| WIA-WM-27B | 43.21 | 67.74 | 35.28 | 88.54 | 66.24 | 80.85 | 73.84 | 66.41 | 65.10 |
| Qwen3.5-35B-A3B | 37.50 | 56.75 | 32.21 | 39.15 | 41.76 | 50.03 | 61.36 | 45.47 | 45.54 |
| GPT-5.6-sol | 43.62 | 61.02 | 33.08 | 50.66 | 53.11 | 59.96 | 62.38 | 52.04 | 51.98 |
| Claude-Opus-4.8 | 41.59 | 59.08 | 33.00 | 63.50 | 56.46 | 65.91 | 66.21 | 55.76 | 55.11 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 35.505.251.456 parámetros, en FP16 se requieren aproximadamente 71 GB de pesos, lo que exige múltiples GPU o cuantización.
- GPU recomendadas: no especificadas por el autor. Por tamano, un despliegue en FP16 encaja en configuraciones multi-GPU tipo A100 80GB o H100; en cuantización de 8 bits o 4 bits podría reducirse el requisito, aunque no se publican cuantizaciones.
- Cabe en GPU de consumo: no disponible; con el tamano total y sin cuantizaciones publicadas, no es viable en una sola GPU de consumo.
- Opciones de despliegue: transformers (librería declarada). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | WIA-Bench OOD (Avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WIA-35B-A3B | 35,5B | ~3B | no disponible | 55,72 | no disponible | Hugging Face |
| Qwen3.5-35B-A3B | 35B | ~3B | no disponible | 46,01 | no disponible | Hugging Face |
| WIA-WM-27B | 27B | denso (no confirmado) | no disponible | 55,45 | no disponible | Hugging Face |
| Qwen-AgentWorld | no disponible | no disponible | no disponible | 52,87 | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un asistente conversacional de propósito general; la model card lo declara explícitamente como world model para evaluación y entrenamiento de agentes.
- Riesgo de alucinación en la predicción de observaciones: al generar estados de entorno, puede producir transiciones plausibles pero incorrectas, lo que afecta a la fiabilidad del lookahead.
- Idiomas: solo se declara inglés, lo que limita su uso en entornos en castellano.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Contexto máximo no documentado, lo que complica dimensionar trayectorias largas de agente.
- El modelo de 122B-A10B citado en los benchmarks es RL-only y usa datos distintos, por lo que no es directamente comparable.
- Sin cuantizaciones publicadas ni soporte confirmado en motores de inferencia distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darwinagent/WIA-35B-A3B
