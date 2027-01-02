# bn4t/Qwen3.5-0.8B-FrostPrime-STS2

## Resumen

Qwen3.5-0.8B-FrostPrime-STS2 es un fine-tuning de Qwen/Qwen3.5-0.8B-Base desarrollado por el usuario bn4t para jugar combates de Slay the Spire 2 (clase Ironclad, Ascensión 0). El modelo se entrenó íntegramente en local sobre un Apple M4 Pro de 48 GB con MLX, mediante un pipeline de SFT con arranque en frío (cold-start) seguido de aprendizaje por refuerzo con Dr. GRPO. Su propósito concreto es emitir una acción válida del juego (índice de opción) junto con un monólogo interno táctico delimitado por etiquetas think.

La relevancia del modelo radica en su enfoque metodológico: demuestra que es viable entrenar un agente de juego con razonamiento en cadena de pensamiento verificado de forma determinista, usando únicamente hardware de consumo de Apple Silicon y un motor de RL propio (`qwen-rl-lab`) con un pase inverso de Gated DeltaNet paralelo por bloques, más un motor nativo en Rust del juego (`sts2-play`). Con 0,8 B de parámetros, la ficha del autor reporta una tasa de victoria del 93,8% en 16 combates no vistos de la suite `act1` y del 68,8% en la suite `act1_hard`.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors, y su alcance es experimental: está especializado exclusivamente en combates de Ironclad en este juego, no en tareas generales de texto o visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer con Gated DeltaNet según el motor de entrenamiento citado); detalles completos de la arquitectura base no disponibles |
| Parámetros totales | 0,8 B (según el nombre del modelo base; recuento no verificado en la información) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se publica en safetensors; se menciona soporte de MLX en el ejemplo de uso) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (también se archivan adaptadores LoRA en `lora_adapters/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y se ajusta en dos fases. En la primera, un SFT de arranque en frío de 85 pasos con tamaño de lote 2 y LR coseno de 7e-5 a 1,4e-5 entrena un LoRA de rango 16 y escala 2,0 sobre 100 trazas de combate escritas a mano para Slay the Spire 2, con voz al estilo Frost Prime y estados fieles al juego, sin solapamiento con las semillas de entrenamiento o evaluación del RL. El adaptador SFT se fusiona en los pesos base para actuar como política de referencia congelada ($\pi_{\text{ref}}$) para el término KL.

La segunda fase aplica Dr. GRPO durante 15 pasos, con P=2 × G=8 = 16 combates paralelos por paso, LR de 1,5e-5, coeficiente KL de 0,02 y temperatura 0,95. La recompensa episódica asigna -0,20 a una acción inválida o fuera de rango (rendición estricta), 0,00–0,20 a una derrota legítima en proporción al daño infligido y 0,50 + 0,50 × (hp_final / hp_inicial) a una victoria. Se incluye una comprobación determinista de fidelidad de la cadena de pensamiento que verifica que las etiquetas think nombran la carta o acción realmente jugada y coinciden con el índice indicado en las etiquetas action; según el autor, esto eleva la fidelidad del 95,8% al 100,0%. Los pesos LoRA de SFT y RL se fusionan en safetensors estándar y los adaptadores originales se conservan.

## Capacidades

- Generación de acciones de combate para Slay the Spire 2 (Ironclad, Ascensión 0): selecciona un índice de opción (jugar carta o terminar turno) a partir del estado textual del combate.
- Razonamiento táctico en cadena de pensamiento dentro de etiquetas think, con fidelidad verificada de forma determinista entre el pensamiento y la acción ejecutada.
- Salida estructurada de acción mediante etiquetas action con el número de opción.
- Evaluación codiciosa (temperatura 0,0) con cero acciones inválidas en las suites de evaluación reportadas.
- Modelo especializado y de un solo dominio: no se documentan capacidades generales de código, matemáticas, visión ni tool calling, pese a que la etiqueta del pipeline sea `image-text-to-text`.
- Multilingüe: solo inglés.

## Casos de uso

- Agente de juego en Slay the Spire 2: integrado mediante el motor de combate `sts2-play`, el modelo recibe el estado textual del combate y devuelve la acción y su justificación táctica, adecuado porque se entrenó y evaluó exactamente en esa representación.
- Investigación sobre fidelidad de la cadena de pensamiento: sirve como banco de pruebas reproducible para estudiar si el razonamiento verbalizado coincide con la acción ejecutada, gracias a su verificación determinista y a sus métricas de fidelidad del 100%.
- Experimentos de RL local en Apple Silicon: demostración de un pipeline completo de SFT + Dr. GRPO sobre un M4 Pro de 48 GB con MLX, reutilizable como plantilla para otros dominios de juego.
- Evaluación de recompensas con penalización estricta por acciones inválidas: útil para investigar el efecto de cláusulas de rendición en el aprendizaje por refuerzo de agentes con salidas acotadas.
- Generación de trazas de combate comentadas: puede producir transcripciones con monólogo táctico para análisis cualitativo de estrategias en combates de Acto 1.
- Prototipado rápido de agentes de juego de bajo coste: con 0,8 B de parámetros, cabe en portátiles Apple Silicon para ciclos de iteración cortos sin infraestructura de GPU.

## Benchmarks y rendimiento

Evaluación codiciosa (temperatura 0,0) sobre 16 combates no vistos de Ironclad A0 Acto 1 (`act1`) y 16 combates más difíciles de finales del Acto 1 (`act1_hard`, pisos 5–17). Con reglas estrictas, cualquier acción inválida o fuera de rango supone rendición inmediata.

| Modelo / jugador | Suite | Tasa de victoria | Combates limpios (0 rendiciones) | Fidelidad de cadena de pensamiento | HP medio perdido (en victorias) | Recompensa media |
|---|---|---:|---:|---:|---:|---:|
| Juego legal aleatorio | `act1` | 50,0% (8/16) | 100,0% | — | 43,1 HP | 0,530 |
| Qwen3.5-0.8B-Base sin ajustar | `act1` | 0,0% (0/16) | 0,0% | 0,0% | — | -0,200 |
| v1 Templated SFT + Dr. GRPO | `act1` | 81,2% (13/16) | 93,8% | ~10% (infiel) | 17,5 HP | 0,705 |
| **v2 Bespoke SFT + Faithful Dr. GRPO (este modelo)** | **`act1`** | **93,8% (15/16)** | **100,0%** | **100,0%** | **9,7 HP** | **0,911** |
| **v2 Bespoke SFT + Faithful Dr. GRPO (este modelo)** | **`act1_hard`** | **68,8% (11/16)** | **100,0%** | **100,0%** | **9,9 HP** | **0,684** |

Nota del autor: con la reliquia inicial de Ironclad *Burning Blood* (+6 HP tras el combate), perder 9,7 HP de media equivale a unos 3,7 HP netos perdidos por combate de Acto 1. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los pesos del repositorio ocupan 1,6 GB.
- GPU recomendadas: no disponible; el autor entrena y usa el modelo en un Apple M4 Pro de 48 GB con MLX.
- ¿Cabe en GPU de consumo? Por tamaño de repo (1,6 GB) es previsible que quepa en tarjetas de consumo (orientativo, no verificado en la información) y en Apple Silicon; no se especifican modelos concretos.
- Opciones de despliegue: MLX (`mlx_lm`), con ejemplo oficial de carga y generación; se menciona compatibilidad con endpoints y la librería transformers. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Acto 1 (16 combates) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-FrostPrime-STS2 | 0,8 B | No disponible | 93,8% victorias, 100% fidelidad, 100% limpios | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| v1 Templated SFT + Dr. GRPO | No disponible | No disponible | 81,2% victorias, ~10% fidelidad, 93,8% limpios | No disponible | No disponible como modelo público |
| Qwen3.5-0.8B-Base sin ajustar | 0,8 B | No disponible | 0,0% victorias, 0,0% fidelidad, 0,0% limpios | Apache 2.0 (según la del fine-tune) | Hugging Face |

La información disponible no permite comparar con otros modelos de juego de la misma categoría (por ejemplo, agentes LLM para otros juegos).

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo combates de Ironclad en Ascensión 0 de Slay the Spire 2; no se documenta comportamiento en otros personajes, ascensiones, eventos o mapas.
- Idioma: solo inglés.
- Riesgo de alucinación en el texto del razonamiento fuera del dominio de entrenamiento; la fidelidad del 100% se midió únicamente en las suites de evaluación reportadas (32 combates).
- Datos de evaluación reducidos: las tasas de victoria provienen de 16 combates por suite, con un solo autor y sin replicación independiente.
- Licencia Apache 2.0: permite uso comercial, pero las etiquetas y el contenido de Slay the Spire 2 pertenecen a sus titulares; conviene revisar los términos del juego para uso público del agente.
- Modelo experimental sin descargas ni likes en Hugging Face; el recuento de parámetros está sin verificar y no se han publicado contextos máximos, cuantizaciones ni requisitos de hardware.
- La etiqueta de pipeline es `image-text-to-text`, pero no se documentan capacidades de visión; no asumir entrada de imágenes.
- El ejemplo de uso recomienda decodificación con `max_tokens=60`; no hay datos de latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bn4t/Qwen3.5-0.8B-FrostPrime-STS2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios de `qwen-rl-lab` o `sts2-play`, demos) en la información proporcionada.
