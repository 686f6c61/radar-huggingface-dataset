# E6885Proj/leduc-mmd-lora

## Resumen

`E6885Proj/leduc-mmd-lora` es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct` para jugar a Leduc Hold'em, una variante reducida del poker. Lo desarrolla el equipo del proyecto final de la asignatura ELEN E6885 y se publica bajo licencia Apache 2.0 en Hugging Face con la librería PEFT. El adaptador se ha entrenado mediante self-play con magnetic mirror descent (MMD) sobre valores contrafactuales exactos, sin etiquetas de solver.

El interés del modelo es metodológico: demuestra que un LLM pequeño (0,5B parámetros) puede ajustarse con LoRA (r=32) para aproximar una política de equilibrio en un juego de información imperfecta, reduciendo la exploitability de 1,567 (modelo sin entrenar) a 0,0985 en el último paso. El repositorio ocupa unos 0,1 GB e incluye únicamente el adaptador (`seed0`), no los pesos completos del modelo base.

Se trata de un artefacto de investigación con un solo seed y sin benchmarks generales publicados; su uso está restringido a experimentación en juegos de poker reducidos y no está pensado como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (r=32) |
| Parametros totales | No disponible (modelo base: 0,5B; adaptador LoRA: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Libreria | peft |
| Tamano del repo | 0,1 GB |
| Subcarpetas | `seed0` |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5B parámetros. El ajuste se realiza con LoRA de rango 32, lo que permite entrenar un subconjunto reducido de parámetros manteniendo congelado el modelo base. El repositorio contiene únicamente los pesos del adaptador en formato safetensors, cargables con `PeftModel.from_pretrained`.

El entrenamiento utiliza self-play con magnetic mirror descent (MMD) sobre valores contrafactuales exactos, sin emplear etiquetas de un solver como supervisión. Según la model card, se realizaron 60 ajustes de 10 pasos MMD cada uno. El código de entrenamiento está en `rl/train_mmd.py` del repositorio `e6885-poker-team/poker-llm-rl`. Solo se publica un seed (`seed0`), por lo que los resultados deben considerarse indicativos y no estadísticamente robustos.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-0.5B-Instruct.
- Política entrenada específicamente para Leduc Hold'em mediante self-play con MMD.
- Aproximación de estrategia de equilibrio en un juego de información imperfecta (exploitability reducida frente al modelo base).
- Capacidad de cargarse como adaptador PEFT sobre el modelo base sin modificar sus pesos.
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la model card (dependen del modelo base).

## Casos de uso

- Investigación en teoría de juegos con LLM: el adaptador sirve como caso de estudio para evaluar si el self-play con MMD permite aproximar políticas de equilibrio en juegos de información imperfecta sin supervisión de solver.
- Reproducción de experimentos académicos: el código en `rl/train_mmd.py` y el adaptador `seed0` permiten reproducir el pipeline de entrenamiento y medir exploitability exacta.
- Benchmark de métodos de RL para LLM: se puede comparar MMD frente a otros algoritmos (PPO, DPO, CFR-based) usando Leduc Hold'em como entorno controlado y de bajo coste computacional.
- Docencia en aprendizaje por refuerzo: el tamaño reducido (0,5B + LoRA) permite ejecutar experimentos en una GPU de consumo, útil para cursos y proyectos fin de máster.
- Punto de partida para extensiones a juegos mayores: el adaptador puede servir como inicialización para experimentos en variantes más complejas de poker o juegos de información imperfecta.
- Evaluación de robustez de políticas: al disponer de exploitability exacta, se puede analizar cómo varía el rendimiento de la política bajo perturbaciones o cambios en el modelo base.

## Benchmarks y rendimiento

La única métrica publicada en la model card es la exploitability exacta en el último paso de entrenamiento:

| Modelo | Exploitability (exacta, último paso) |
|---|---|
| `seed0` (adaptador LoRA entrenado) | 0,0985 |
| Modelo base sin entrenar | 1,567 |

Nota: solo se publica un seed, por lo que el dato debe tratarse como indicativo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el modelo base Qwen2.5-0.5B-Instruct en fp16 requiere aproximadamente 1 GB de VRAM; el adaptador LoRA añade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para el modelo base en fp16; el adaptador es compatible con GPU de consumo (RTX 3060, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con 4 GB o más de VRAM, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: carga mediante `transformers` + `peft` (como se muestra en la model card). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el adaptador se apoya en `Qwen/Qwen2.5-0.5B-Instruct` (0,5B parámetros, licencia Apache 2.0), pero no se han publicado comparativas frente a otros adaptadores LoRA para Leduc Hold'em ni frente a políticas clásicas de teoría de juegos (por ejemplo, CFR) en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `E6885Proj/leduc-mmd-lora` (seed0) | Base 0,5B + LoRA r=32 | No disponible | Exploitability 0,0985 en Leduc | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible | Exploitability 1,567 en Leduc (sin entrenar) | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA para Leduc | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Un solo seed publicado (`seed0`): los resultados no son estadísticamente robustos y pueden variar con otra inicialización.
- Entrenado exclusivamente para Leduc Hold'em; no es un modelo de propósito general ni se ha evaluado en otras tareas.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que se desconoce si el ajuste LoRA degrada capacidades generales del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base Qwen2.5-0.5B-Instruct es pequeño y puede alucinar en tareas abiertas.
- Idiomas soportados: no disponibles en la model card; dependen del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador está pensado para investigación en juegos; el uso en producción requeriría validación adicional.
- El repositorio solo contiene el adaptador (0,1 GB); es necesario descargar el modelo base por separado.
- No se especifica la longitud de contexto efectiva tras el ajuste LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/E6885Proj/leduc-mmd-lora
- Repositorio de código: https://github.com/e6885-poker-team/poker-llm-rl
- Script de entrenamiento: `rl/train_mmd.py` (dentro del repositorio anterior)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
