# Iona401/RouteShift-Qwen3-4B

## Resumen

RouteShift-Qwen3-4B es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por Iona401 (equipo liderado por @uiharu-kazari) para la competición White Circle Halo, en la pista de post-entrenamiento `ft-hf`. El modelo está especializado en resolver instancias sintéticas pequeñas de un problema de rutas con plazos (tours con ventanas temporales), donde recibe una tabla en inglés con paradas, distancias y deadlines, y debe devolver una permutación separada por espacios que minimice el tiempo total de recorrido cumpliendo las restricciones.

Se trata de un transformer denso de 4.022 millones de parámetros derivado de Qwen3-4B, con una ventana de contexto heredada del modelo base (no declarada explícitamente en la model card). La relevancia del modelo no reside en sus capacidades generales, sino en demostrar que un ajuste fino con SFT sobre 36.864 mapas seguido de GRPO offline puede llevar a un modelo de 4B de un 2,89% de entregas a tiempo a un 77,01% en la tarea objetivo, superando ligeramente a una heurística determinista de lookahead de un paso.

El checkpoint publicado en la raíz del repositorio es una fusión BF16 lista para Transformers, aunque el autor también distribuye los adaptadores LoRA originales (stage1 y stage2) con sus hashes SHA256 para reproducibilidad. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | no disponible (el checkpoint publicado es BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado BF16) + adaptadores LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de la revisión `cdbee75f17c01a7cc42f958dc650907174af0554` de Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros. Sobre esa base se aplica una receta en dos etapas denominada `scale-collapse`, con 5.632 actualizaciones totales repartidas entre dos fases. La primera etapa (`scale`) usa LoRA de rango 32 sobre las proyecciones de atención y MLP con learning rate inicial de 10⁻⁴, entrenada sobre 36.864 mapas sintéticos del dataset Iona401/RouteShift. La segunda etapa (`collapse`) aplica un nuevo adaptador de rango 16 con learning rate 2 × 10⁻⁵ sobre el modelo ya fusionado en BF16 de la primera etapa; los dos adaptadores deben aplicarse en orden (`adapters/stage1` → `adapters/stage2`), ya que cargar solo el segundo sobre Qwen sin modificar produciría pesos distintos.

Tras el SFT se aplica GRPO offline con un error repetido por prompt, usando pools de rollouts generados por samplers expertos supervisados (carpetas `samplers/` independientes del stack seleccionado). El entrenamiento se ejecutó con semilla 42 en Hugging Face Jobs, una H200 por ejecución, usando el framework White Circle Halo en el commit `b9da225f323f6deb8153d9db6b7fc401abca8b73`. El archivo `route_weights.json` registra el orden de adaptadores, rutas de samplers y hashes de todos los archivos fusionados. La innovación técnica principal es la combinación de SFT a gran escala sobre datos sintéticos con GRPO offline para afinar la política de enrutamiento bajo restricciones temporales.

## Capacidades

- Resolución de instancias sintéticas de rutas con plazos: recibe una tabla estricta en inglés y devuelve una permutación separada por espacios.
- Generación de tours factibles que respetan ventanas temporales y minimizan el tiempo total, incluyendo el viaje de vuelta.
- Razonamiento multi-paso implícito sobre grafos pequeños (5-10 paradas en evaluación).
- Formato de respuesta restringido: la máscara de permutación solo valida el formato, no el contenido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: solo inglés (la entrada es una tabla estricta en inglés).
- Modo thinking: no documentado en la model card.
- Visión, audio: no disponible.

## Casos de uso

- Optimización de rutas de reparto en logística de última milla: el modelo puede generar secuencias de paradas que respetan ventanas horarias de entrega en escenarios con 5-10 puntos, útil como generador de soluciones iniciales en un pipeline de planificación.
- Benchmarking de políticas de enrutamiento: sirve como referencia para comparar heurísticas deterministas (lookahead de un paso obtiene 0.7645) frente a políticas aprendidas (0.7314) en problemas pequeños solubles por programación dinámica exacta.
- Generación de datos sintéticos para entrenamiento de modelos de planificación: dado que el dataset RouteShift contiene 36.864 mapas, el modelo puede usarse para aumentar o validar pools de rollouts en recetas de RL.
- Investigación en post-entrenamiento con GRPO offline: el repositorio documenta adaptadores, hashes y receta completa, lo que permite reproducir el pipeline y estudiar el efecto del SFT seguido de RL en tareas de enrutamiento.
- Evaluación de robustez ante perturbaciones: el conjunto de test incluye copias relabeladas y una intervención que cambia un deadline, lo que permite medir la sensibilidad del modelo a variaciones de formato y restricciones.
- Prototipado rápido de solucionadores de tours en entornos controlados: con 4B parámetros y BF16, el modelo cabe en una GPU consumer de 24 GB (RTX 4090) y puede desplegarse con Transformers para experimentación local.
- Educación y demostraciones de razonamiento combinatorio: el modelo ilustra cómo un LLM pequeño puede aprender a resolver problemas de optimización con restricciones cuando se entrena con datos sintéticos específicos.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a 288 mapas held-out, con una respuesta por problema en las semillas 42, 43 y 44, temperatura 0,25, top-p 0,98, top-k desactivado y batch 96. La máscara de permutación solo impone el formato; los tours inválidos o tardíos puntúan cero. Un tour factible recibe el tiempo óptimo dividido por su tiempo real, incluyendo el viaje de vuelta.

| Condición | Base | RouteShift |
|---|---:|---:|
| Recompensa media · máscara compartida | 0,0256 | 0,7314 |
| Todas las entregas a tiempo | 2,89% | 77,01% |
| Tour factible más corto | 0,42% | 37,42% |
| Recompensa de respuesta libre · 32 tokens | 0,0000 | 0,7311 |
| Recompensa de calle dirigida separada | 0,0524 | 0,6695 |

Referencias externas: una heurística determinista de lookahead de un paso obtiene 0,7645 en los problemas primarios, y la programación dinámica exacta alcanza 1,0. El modelo no supera a la heurística en la métrica principal, pero se acerca. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; la model card menciona una evaluación separada de 1.024 preguntas de MMLU-Pro, pero el dato numérico no está incluido en el extracto.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB (aunque no se documentan cuantizaciones oficiales).
- GPU recomendadas: H200 (usada en entrenamiento), A100 40/80 GB, H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en BF16 sin problemas.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y potencialmente en GPUs de 12 GB con cuantización.
- Opciones de despliegue: Transformers (documentado en la model card con `attn_implementation="sdpa"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no están documentados explícitamente, pero al ser un transformer denso estándar deberían funcionar con conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea RouteShift | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RouteShift-Qwen3-4B | 4,02B | no disponible | 0,7314 recompensa media | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 0,0256 recompensa media | Apache 2.0 | Hugging Face |
| Heurística lookahead 1 paso | no aplica | no aplica | 0,7645 recompensa media | no aplica | código abierto |
| Programación dinámica exacta | no aplica | no aplica | 1,0 recompensa media | no aplica | código abierto |

No se dispone de comparación con otros modelos de la misma categoría (LLMs de 4B ajustados para enrutamiento) en la información proporcionada. La comparación más relevante es contra el modelo base y contra los solucionadores clásicos, que se incluyen arriba.

## Limitaciones y advertencias

- La entrada debe ser una tabla estricta en inglés; el modelo no acepta otros formatos ni idiomas.
- La salida es una permutación separada por espacios; no genera explicaciones ni justificaciones.
- El entrenamiento usa 5-7 paradas, mientras que la evaluación emparejada usa 5-10; puede degradarse fuera de ese rango.
- El modelo puede producir tours tardíos, elegir rutas subóptimas o perder habilidades no relacionadas con la tarea (olvido catastrófico).
- No supera a la heurística determinista de lookahead de un paso (0,7645 frente a 0,7314) en la métrica principal, aunque se acerca.
- La máscara de permutación solo impone el formato; los tours inválidos puntúan cero, lo que puede inflar la percepción de robustez.
- Riesgo de alucinación en el sentido de generar permutaciones que no corresponden a paradas válidas o que violan restricciones no verificadas por la máscara.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está especializado en una tarea sintética y no es adecuado como asistente general.
- El checkpoint fusionado en BF16 requiere alrededor de 8 GB de VRAM solo para pesos; en GPUs de menos de 12 GB habría que cuantizar, y no se documentan cuantizaciones oficiales.
- La fecha de creación del repositorio (2026-12-13) es futura respecto a la información habitual disponible; conviene verificar la vigencia de los enlaces y artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iona401/RouteShift-Qwen3-4B
- Dataset RouteShift: https://huggingface.co/datasets/Iona401/RouteShift
- Demo interactiva (Space): https://huggingface.co/spaces/Iona401/RouteShift
- Código Halo (rama ft-hf): https://github.com/uiharu-kazari/halo/tree/ft-hf/competition/routeshift
- Framework White Circle Halo: https://github.com/whitecircle/halo/tree/b9da225f323f6deb8153d9db6b7fc401abca8b73
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Configuración de entrenamiento scale.yaml: https://github.com/uiharu-kazari/halo/blob/ft-hf/competition/routeshift/scale.yaml
- Configuración de entrenamiento collapse.yaml: https://github.com/uiharu-kazari/halo/blob/ft-hf/competition/routeshift/collapse.yaml
