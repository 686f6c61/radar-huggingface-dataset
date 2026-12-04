# davoodwadi/choice-9b

## Resumen

CHOICE-9B es un modelo de decisión de pesos abiertos disenado para simular elecciones humanas en encuestas conjoint, experimentos de elección discreta y tareas estructuradas de preferencia. Lo desarrolla Davood Wadi y se publica junto al artículo "Training Decision Models for Simulating Human Respondents" (Wadi y Ma, 2026). Se inicializa a partir de `jaredpalmer/kev-9b`, que envuelve el modelo base `Qwen/Qwen3.5-9B-Base` con una cabeza de lectura pointer query-key, y se entrena mediante entropía cruzada a nivel de respondiente sobre 169.927 tareas de elección humana agrupadas de ocho estudios empíricos.

A diferencia de los LLM generativos de texto, CHOICE-9B puntúa todas las opciones presentadas en un único forward pass y devuelve probabilidades condicionales exactas de elección sobre conjuntos de opciones de tamano arbitrario, sin muestreo Monte Carlo ni rechazos de seguridad. El modelo se distribuye como adaptador PEFT (LoRA) sobre el backbone Qwen3.5-9B-Base, con licencia Apache 2.0 y un formato de checkpoint nativo del paquete `kev`.

Su relevancia radica en que ofrece una alternativa determinista y calibrada a los LLM generativos para investigación de mercados, economía aplicada y ciencias sociales, donde la simulación de respondientes sintéticos requiere probabilidades bien definidas en lugar de texto libre. La familia incluye variantes de 0,8B, 4B y 9B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base) con cabeza pointer query-key y adaptador LoRA |
| Parametros totales | 9B (backbone) + adaptador LoRA (r=128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT + cabeza pointer, formato nativo `kev`) |

## Arquitectura y entrenamiento

CHOICE-9B parte del backbone `Qwen/Qwen3.5-9B-Base` (revision `68c46c4b3498877f3ef123c856ecfde50c39f404`), cargado en bfloat16, e incorpora una cabeza de lectura pointer query-key con `head_dim = 256` que opera sobre los tokens `<decide>` y `</opt>`. Sobre el backbone se aplica un adaptador LoRA de rango r=128 y escalado α=128 (ratio 1) con dropout 0,05 en todas las proyecciones de atención, MLP y Gated DeltaNet lineal. La inicialización proviene de `jaredpalmer/kev-9b`, que ya incorpora la cabeza pointer.

El entrenamiento usa AdamW (β1=0,9, β2=0,999, ε=1e-8), learning rate pico de 5e-5, schedule OneCycle coseno con 10% de warmup (`div_factor=25`, `final_div_factor=1e4`), weight decay 0,01 y clipping de norma de gradiente 1,0. Se ejecutaron 3 épocas (12.765 pasos) con mini-batches de hasta 40 tareas de una misma variante y semilla 42. El checkpoint seleccionado es el paso 7.936 (época 1,87), elegido por la menor entropía cruzada normalizada por azar (nCE) promediada equitativamente entre los conjuntos de validación `Flights` y `EV adoption`, evaluados cada 256 pasos. Los datos de entrenamiento suman 169.927 tareas de elección de 29.896 respondientes en ocho estudios (14 variantes de tarea), con entre 2 y 16 opciones por tarea.

## Capacidades

- Puntuación de conjuntos de opciones en un único forward pass, devolviendo probabilidades condicionales exactas que suman 1,0.
- Modelado de elección discreta y análisis conjoint con conjuntos de opciones de tamano arbitrario.
- Simulación de respondientes sintéticos para experimentos de preferencia estructurada.
- Sin muestreo Monte Carlo: las probabilidades son deterministas y calibradas.
- Sin rechazos de seguridad ni generación de texto libre: el modelo puntúa opciones, no conversa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Capacidad especial: cabeza pointer query-key sobre tokens `<decide>` y `</opt>`.

## Casos de uso

- **Investigación de mercados con conjoint**: el modelo puntúa atributos de productos (aerolínea, combustible, equipaje, precio) y devuelve probabilidades de elección, sustituyendo encuestas piloto costosas antes del trabajo de campo real.
- **Simulación de respondientes sintéticos**: permite generar distribuciones de elección para perfiles de consumidores y estimar cuotas de mercado preliminares sin reclutar participantes.
- **Diseño de experimentos de elección discreta**: al devolver probabilidades exactas, se puede usar para calcular tamaños de muestra y potencia estadística antes de lanzar un estudio.
- **Análisis de políticas públicas**: los datasets de vacunas, derechos del consumidor y etiquetado de alimentos sugieren aplicaciones en evaluación de incentivos y comunicación de salud pública.
- **Validación de modelos econométricos**: las probabilidades del modelo pueden compararse con estimaciones logit/mixed-logit para detectar desviaciones en la especificación.
- **Estudios de adopción tecnológica**: el conjunto de validación `EV adoption` indica uso en análisis de preferencias sobre vehículos eléctricos y atributos de producto.
- **Investigación académica reproducible**: el pipeline de estandarización abierto (`sim-respondents-data`) permite reconstruir las tablas de elección sin redistribuir microdatos de terceros.

## Benchmarks y rendimiento

La model card menciona diagnósticos de validación sobre `Flights` y `EV adoption` (métricas nCE seleccionadas por checkpoint), pero los valores numéricos no están incluidos en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint se distribuye en bfloat16 sobre un backbone de 9B, lo que orientativamente requiere del orden de 18-20 GB en precisión nativa, aunque no se documenta oficialmente.
- GPU recomendadas: no disponible en la model card; por tamano, cabría esperar A100, H100 o RTX 4090/A6000, pero no se confirma.
- Cabe en consumer GPU: no confirmado; un backbone de 9B en bfloat16 probablemente no cabe en GPUs de 8-12 GB sin cuantización, y no se documentan cuantizaciones.
- Opciones de despliegue: paquete `kev` (`pip install git+https://github.com/jaredpalmer/kev.git`), con carga en CUDA, CPU o Apple Silicon (MLX). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHOICE-9B | 9B + LoRA | no disponible | Elección discreta / conjoint | Apache 2.0 | Hugging Face |
| choice-4b | 4B + LoRA | no disponible | Elección discreta / conjoint | no disponible | Hugging Face |
| choice-0.8b | 0,8B + LoRA | no disponible | Elección discreta / conjoint | no disponible | Hugging Face |

Las tres variantes pertenecen a la misma familia y comparten arquitectura y pipeline de entrenamiento; se diferencian en el tamano del backbone (Qwen3.5-0.8B, 4B y 9B). No se dispone de datos de benchmarks comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- **Contaminación de benchmarks**: no debe evaluarse CHOICE-9B sobre ninguno de los ocho datasets de entrenamiento (Electricity, Drones, Consumer rights, AI & offshoring, Vaccine incentives, Vaccine attributes, Food labels, Vending choice) como si fueran test no vistos.
- El modelo está estrictamente separado de la evaluación principal del artículo sobre estudios no vistos; su rendimiento en dominios fuera de los ocho estudios entrenados no está garantizado.
- No genera texto: solo puntúa opciones; no es adecuado para tareas conversacionales o de generación.
- Sesgos conocidos: no documentados explícitamente, pero al entrenarse con encuestas humanas de estudios concretos puede heredar sesgos de muestra y de composición demográfica de esos estudios.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en conjuntos de opciones muy distintos a los del entrenamiento.
- Limitaciones de contexto e idioma: no disponibles; no se documentan idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9-Base y el checkpoint intermedio `kev-9b` pueden tener sus propias condiciones que conviene verificar.
- Para producción: requiere el paquete `kev` y el formato de checkpoint nativo; no hay soporte documentado para runtimes estándar de inferencia.

## Enlaces

- [Hugging Face: davoodwadi/choice-9b](https://huggingface.co/davoodwadi/choice-9b)
- [Paper en arXiv](https://arxiv.org/abs/2611.31613)
- [Hugging Face Paper](https://huggingface.co/papers/2611.31613)
- [Colección CHOICE en Hugging Face](https://huggingface.co/collections/davoodwadi/choice-decision-models-6b11ddb87d6ceedd5d080d80)
- [Pipeline de datos en GitHub](https://github.com/davoodwadi/sim-respondents-data)
- [Repositorio kev](https://github.com/jaredpalmer/kev)
- [Modelo base Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base)
- [Checkpoint de inicialización jaredpalmer/kev-9b](https://huggingface.co/jaredpalmer/kev-9b)
- [Variante choice-0.8b](https://huggingface.co/davoodwadi/choice-0.8b)
- [Variante choice-4b](https://huggingface.co/davoodwadi/choice-4b)
