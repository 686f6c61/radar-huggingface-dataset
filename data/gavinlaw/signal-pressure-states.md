# gavinlaw/signal-pressure-states

## Resumen

`gavinlaw/signal-pressure-states` no es un modelo listo para inferencia, sino un repositorio de estados de entrenamiento (checkpoints de FSDP, estado del optimizador AdamW y estado del data-loader) de Qwen2.5-3B-Instruct afinado con GRPO sobre GSM8K y problemas aritméticos sintéticos. Lo publica el usuario gavinlaw bajo la licencia Qwen Research, con fines exclusivamente de investigación no comercial.

El interés del artefacto es de tipo reproducible: cada carpeta `runs/<marca UTC>/<arm>/ckpt/global_step_<n>/` corresponde a un checkpoint completo de verl subido en un único commit, con un marcador `COMPLETE` escrito al final. Esto permite reanudar o auditar el proceso de RL, no desplegar el modelo como servicio.

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer de 3.000 millones de parámetros con 32.768 tokens de contexto, pero los pesos aquí almacenados son versiones modificadas por las actualizaciones de RL. El repositorio ocupa 1847,6 GB, lo que refleja que contiene estados completos de entrenamiento y no solo pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct); el repo contiene estados de entrenamiento GRPO/verl, no un artefacto de inferencia |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | no disponible (el repo no publica pesos cuantizados; contiene shards FSDP y estado AdamW) |
| Idiomas soportados | no disponibles en la informacion proporcionada (el modelo base Qwen2.5 soporta varios idiomas) |
| Licencia | qwen-research (Qwen Research License Agreement, uso no comercial) |
| Formato de pesos | Shards FSDP, estado del optimizador AdamW y data-loader state (formato verl); no safetensors ni GGUF listos para inferencia |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer decoder-only de Qwen2.5 con 3.000 millones de parámetros y ventana de contexto de 32.768 tokens. Sobre esa base, el autor aplica un ajuste fino con GRPO (Group Relative Policy Optimization) sobre GSM8K y un conjunto de problemas aritméticos sintéticos, usando el framework verl. El repositorio almacena los estados intermedios de ese proceso: shards del modelo bajo FSDP, estado del optimizador AdamW y estado del data-loader, lo que permite reanudar el entrenamiento o inspeccionar la evolución de las políticas.

No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición exacta del dataset sintético, hiperparámetros de GRPO (tamaño de grupo, KL, clipping), número de pasos ni curvas de recompensa. Tampoco se detalla si hubo fases previas de SFT o DPO. La innovación técnica declarada es la propia publicación de estados completos de RL con marcador de integridad `COMPLETE` por checkpoint, orientada a la reproducibilidad de experimentos de razonamiento aritmético.

## Capacidades

- Generación de texto y razonamiento aritmético: el ajuste con GRPO sobre GSM8K y problemas sintéticos busca mejorar la resolución de problemas matemáticos de varios pasos.
- Razonamiento multi-paso: el entrenamiento con recompensas sobre cadenas de razonamiento favorece la descomposición de problemas.
- Generación de código y matemáticas: capacidades heredadas del modelo base Qwen2.5-3B-Instruct, no verificadas en este repositorio.
- Tool calling / function calling: capacidad del modelo base; no se confirma que se conserve tras el ajuste con RL.
- Capacidades multilingües: heredadas del modelo base; no se documentan en esta ficha.
- Capacidades especiales: no se declaran modos de pensamiento, visión ni audio.
- Reproducibilidad de entrenamiento: el artefacto permite reanudar el entrenamiento GRPO desde cualquier checkpoint con verl.

## Casos de uso

- Reproducción de experimentos de RL: cargar un checkpoint `global_step_<n>` con verl y reanudar el entrenamiento GRPO para verificar resultados publicados o continuar desde un estado intermedio.
- Auditoría de políticas intermedias: comparar el comportamiento del modelo en distintos pasos de entrenamiento para estudiar cómo evoluciona la resolución de problemas aritméticos.
- Investigación en razonamiento matemático: analizar las cadenas de razonamiento generadas por políticas afinadas con GRPO sobre GSM8K y problemas sintéticos.
- Estudio de estabilidad del entrenamiento: inspeccionar el estado de AdamW y los shards FSDP para diagnosticar divergencias o colapsos de recompensa.
- Desarrollo de metodología GRPO: usar los estados como referencia para comparar configuraciones de grupo, clipping o recompensas en modelos de 3.000 millones de parámetros.
- Docencia y formación: ejemplos reales de checkpoints de RL para cursos sobre ajuste fino con refuerzo, siempre dentro del marco no comercial de la licencia Qwen Research.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 1847,6 GB; se necesita espacio en disco equivalente para clonarlo completo, muy por encima de lo habitual en un modelo de 3.000 millones de parámetros.
- VRAM para reanudar entrenamiento: los shards FSDP y el estado AdamW de un modelo de 3.000 millones requieren, como mínimo, varias GPU con memoria agregada del orden de decenas de GB; no se especifica la configuración exacta.
- GPU recomendadas para entrenamiento: A100 80 GB o H100 en configuraciones multi-GPU con FSDP; no se documenta el número de nodos usado.
- Inferencia: no es un artefacto de inferencia directa; para evaluar la política habría que exportar los pesos desde los shards FSDP.
- Opciones de despliegue: verl para reanudar entrenamiento; vLLM, llama.cpp, Ollama o TGI no son aplicables sin una conversión previa de los shards.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gavinlaw/signal-pressure-states | 3.000 M (base) | 32.768 | Estados de entrenamiento GRPO/verl | qwen-research (no comercial) | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3.000 M | 32.768 | Pesos de inferencia | Apache 2.0 (Qwen2.5) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-7B-Instruct | 7.000 M | 4.096 | Pesos de inferencia especializados en matemáticas | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | 32.768 | Pesos de inferencia con razonamiento | MIT | Hugging Face |

La comparación directa es limitada: este repositorio no compite como modelo de inferencia, sino como material de investigación reproducible. Frente a Qwen2.5-3B-Instruct, la diferencia clave es la licencia (qwen-research frente a Apache 2.0) y el formato (estados de entrenamiento frente a pesos listos para usar).

## Limitaciones y advertencias

- No es un modelo desplegable: contiene shards FSDP, estado AdamW y data-loader state; requiere conversión para inferencia.
- Licencia qwen-research: restringe el uso a investigación no comercial; cualquier uso comercial está prohibido sin acuerdo adicional.
- Tamaño del repositorio: 1847,6 GB dificultan la descarga y el almacenamiento en entornos convencionales.
- Sin benchmarks publicados: no hay evidencia de mejora medible sobre el modelo base en GSM8K u otras tareas.
- Riesgo de alucinación: inherente al modelo base y potencialmente alterado por el ajuste con RL; no se documenta mitigación.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad tras el ajuste.
- Idiomas: no se especifica qué idiomas conserva la política tras el entrenamiento en problemas aritméticos, mayoritariamente en inglés.
- Integridad de checkpoints: el marcador `COMPLETE` indica que la subida terminó, pero no garantiza que el entrenamiento convergiera ni que el checkpoint sea útil.
- Sin soporte del autor documentado: 0 descargas y sin pipeline declarado; el mantenimiento no está garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gavinlaw/signal-pressure-states
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Framework verl: https://github.com/volcengine/verl
- GSM8K (Cobbe et al., 2021): https://github.com/openai/grade-school-math
- Licencia Qwen Research: incluida en el archivo `LICENSE` del repositorio
