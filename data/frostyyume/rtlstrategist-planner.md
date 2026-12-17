# Frostyyume/RTLStrategist-Planner

## Resumen

RTLStrategist-Planner es un conjunto de checkpoints especializados en planificación de estrategias para flujos de trabajo multiagente de generación de RTL (Register Transfer Level), desarrollado por el autor Frostyyume en el contexto del proyecto RTLStrategist, asociado a una publicación en AAAI 2027. El modelo no genera RTL de forma directa: su función es emitir objetos JSON con esquema restringido (`StrategySketch` y `AdaptationDecision`) que guían la síntesis de flujos de trabajo RTL y la replanificación en bucle externo dentro de un sistema multiagente.

El repositorio contiene dos checkpoints con arquitecturas base distintas: una variante `4B/` derivada de Qwen/Qwen3-4B bajo licencia Apache-2.0, recomendada para uso open source, y una variante `3B/` derivada de Qwen/Qwen2.5-Coder-3B-Instruct sujeta a la Qwen Research License. El modelo está etiquetado para dominios de RTL, Verilog, SystemVerilog y automatización EDA (Electronic Design Automation).

Su relevancia actual radica en que aborda un problema específico y poco cubierto: la planificación estructurada y revisable de estrategias en pipelines de diseño hardware asistido por IA, donde la salida debe ser conforme a un esquema JSON estricto y consumible por otros agentes del sistema. La generación end-to-end de RTL requiere un componente complementario (Workflow Realizer) y un endpoint de trabajador EDA, según documenta el repositorio GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Qwen3-4B y Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 4B (variante `4B/`) y 3B (variante `3B/`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (variante `4B/`); Qwen Research License (variante `3B/`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se apoya en backbones Qwen de tipo transformer decoder-only. La variante `4B/` parte de Qwen/Qwen3-4B, mientras que la `3B/` parte de Qwen/Qwen2.5-Coder-3B-Instruct, un modelo orientado a código. El ajuste se orienta a la emisión de objetos JSON con esquema restringido (`StrategySketch` y `AdaptationDecision`), lo que implica un entrenamiento supervisado sobre datos de planificación de flujos RTL y replanificación en bucle externo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La característica técnica destacable es la restricción por esquema de las salidas, que permite integrar el modelo como planificador determinista dentro de un sistema multiagente.

## Capacidades

- Emisión de objetos JSON con esquema restringido (`StrategySketch` y `AdaptationDecision`) para planificación de estrategias RTL.
- Replanificación en bucle externo (outer-loop replanning) dentro de flujos multiagente.
- Soporte de flujos de trabajo de síntesis RTL en el dominio de Verilog y SystemVerilog.
- Integración con un servidor de planificación schema-constrained (`scripts.serve_planner`).
- Capacidad de operar como componente de un sistema multiagente junto a un Workflow Realizer y un EDA Worker.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Planificación de flujos de síntesis RTL: el modelo emite `StrategySketch` JSON que define la estrategia de un pipeline multiagente de generación de RTL, permitiendo coordinar agentes especializados en Verilog y SystemVerilog.
- Replanificación ante fallos de EDA: cuando un trabajador EDA devuelve errores de síntesis o simulación, el modelo emite `AdaptationDecision` para revisar la estrategia y reorientar el flujo.
- Integración en pipelines de diseño hardware asistido por IA: sirve como planificador schema-constrained dentro de un sistema mayor, garantizando salidas JSON válidas consumibles por otros agentes.
- Investigación en planificación multiagente: útil como checkpoint de referencia para experimentos de planificación estructurada en dominios técnicos, dado su entrenamiento específico en esquemas JSON.
- Automatización de flujos EDA en entornos de prototipado: el modelo puede orquestar decisiones de estrategia en herramientas de diseño electrónico cuando se combina con el Workflow Realizer del repositorio.
- Evaluación comparativa de backbones Qwen en tareas de planificación: las dos variantes (`4B/` y `3B/`) permiten comparar el efecto del backbone (Qwen3-4B frente a Qwen2.5-Coder-3B-Instruct) en tareas de planificación RTL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 3B-4B en precisión completa requiere del orden de 6-8 GB de VRAM, y en cuantización de 4 bits del orden de 2-3 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no disponibles.
- Cabe en GPU consumer: no confirmado; por tamaño (3B-4B) es plausible en GPUs consumer con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: servidor schema-constrained incluido en el repositorio GitHub (`scripts.serve_planner`), con soporte de descarga previa mediante `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTLStrategist-Planner (`4B/`) | 4B | no disponible | Planificación RTL multiagente (JSON schema-constrained) | Apache-2.0 | Hugging Face |
| RTLStrategist-Planner (`3B/`) | 3B | no disponible | Planificación RTL multiagente (JSON schema-constrained) | Qwen Research License | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-3B-Instruct (base) | 3B | no disponible | Generación de código | Qwen Research License | Hugging Face |

No se dispone de modelos comparables específicos de planificación RTL multiagente en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera RTL de forma end-to-end: requiere un Workflow Realizer y un endpoint de EDA Worker complementarios, según el repositorio GitHub.
- La variante `3B/` está sujeta a la Qwen Research License, con posibles restricciones para uso comercial; solo la variante `4B/` es Apache-2.0.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.
- Al estar entrenado para emitir JSON con esquema restringido, su uso fuera de ese esquema o de tareas de planificación RTL no está documentado.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validación comunitaria pública.
- El repositorio ocupa 14.2 GB, por lo que la descarga completa de ambas variantes requiere espacio considerable.
- No hay datos de benchmarks que permitan verificar el rendimiento real en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Frostyyume/RTLStrategist-Planner
- Repositorio GitHub del proyecto: https://github.com/IWIN-xCPS/RTLStrategist
- Licencia Qwen Research License (base 3B): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen2.5-Coder-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
