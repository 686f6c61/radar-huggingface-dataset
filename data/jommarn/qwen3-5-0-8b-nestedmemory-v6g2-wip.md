# Jommarn/Qwen3.5-0.8B-NestedMemory-v6g2-wip

## Resumen

Qwen3.5-0.8B-NestedMemory-v6g2-wip es un checkpoint experimental derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario Jommarn dentro del proyecto NestedMemory. No se trata de un lanzamiento oficial, sino de una ejecución intermedia de investigación conservada para análisis. El objetivo del proyecto es dotar al modelo de una memoria personal a largo plazo escrita y leída dentro de su propia capa de memoria, de tamano fijo y sin recuperacion aumentada (RAG).

El modelo hereda la base compacta de Qwen3.5 de 0,8 mil millones de parametros, disenada para despliegue en el borde, y anade una capa de memoria unificada (identificada como L18 en los artefactos del proyecto). El repositorio ocupa 1,6 GB y contiene principalmente los pesos de la capa de memoria en ficheros con sufijo `_mem.pt`, de unos 50 MB, que deben combinarse con el state dict completo del checkpoint previo v5b para reconstruir el modelo funcional.

Su relevancia es acotada y fundamentalmente investigadora: explora una via alternativa a RAG para la persistencia de informacion entre sesiones, pero no cuenta con descargas, validacion externa ni pipeline declarado, por lo que no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5) con capa de memoria anidada de tamano fijo |
| Parametros totales | 0,8 mil millones (modelo base); la capa de memoria anade aproximadamente 50 MB de pesos |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen como ficheros `.pt` de PyTorch) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3.5, multilingual, sin detalle) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch `.pt` (state dict parcial `_mem.pt` y state dict completo `unified_nested_L18_v5b_blank.pt`) |

## Arquitectura y entrenamiento

La arquitectura parte del transformer denso de Qwen3.5 en su variante de 0,8B, sobre el que se inserta una capa de memoria unificada en la posicion L18. Esta capa almacena informacion personal de forma persistente con un tamano fijo, de modo que el modelo escribe y lee recuerdos en su propio espacio de estados en lugar de delegar en un indice externo tipo RAG. El checkpoint v6g2 es una ejecucion intermedia (work in progress) del proyecto NestedMemory, y los ficheros `_mem.pt` contienen unicamente los pesos de esa capa de memoria.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales de decodificacion o atencion. La reconstruccion del modelo requiere cargar el state dict completo del checkpoint v5b (`unified_nested_L18_v5b_blank.pt`) y actualizarlo con los pesos `_mem.pt` de este repositorio mediante `sd.update(...)`. Los resultados de evaluacion se encuentran en el directorio `results/` del repositorio, aunque su contenido no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3.5-0.8B.
- Memoria personal a largo plazo integrada en la capa de memoria del modelo, con lectura y escritura en un espacio de tamano fijo.
- Persistencia de informacion entre interacciones sin depender de un sistema RAG externo.
- Capacidades multilingues heredadas del modelo base (sin detalle de idiomas concretos).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre memoria en modelos: permite experimentar con escritura y lectura de recuerdos dentro de la propia capa de memoria, comparando esta aproximacion con sistemas RAG clasicos en tareas de recuperacion de informacion entre sesiones.
- Asistentes personales con continuidad entre sesiones: el modelo podria mantener un estado de memoria fijo con preferencias del usuario, aunque su caracter experimental exige validacion previa antes de cualquier uso real.
- Reproduccion de experimentos academicos: sirve para replicar los resultados del proyecto NestedMemory y analizar el comportamiento de la capa L18 frente al checkpoint v5b.
- Analisis de artefactos de entrenamiento: los ficheros `_mem.pt` permiten estudiar que informacion se almacena en la capa de memoria y como evoluciona entre versiones (v5b, v5d3, v6g2).
- Prototipado en entornos de borde: al partir de un modelo de 0,8B, es viable probar la capa de memoria en hardware de baja capacidad, siempre como prototipo de laboratorio.
- Evaluacion comparativa de estrategias de memoria: util para medir coste y calidad frente a alternativas de contexto largo o recuperacion externa en tareas de dialogo multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los resultados de evaluacion se encuentran en el directorio `results/` del repositorio, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; un modelo de 0,8B en precision completa ocupa del orden de 1,6 GB de pesos, y la capa de memoria anade unos 50 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es compatible con GPUs de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,8B, pero no se confirma en la documentacion.
- Opciones de despliegue: no disponibles; los pesos se distribuyen como state dict de PyTorch, no como GGUF ni safetensors, por lo que no hay integracion directa documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-v6g2-wip | 0,8B | no disponible | apache-2.0 | Repositorio experimental, 0 descargas | Checkpoint intermedio, requiere combinacion con v5b |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | Publico | Modelo base multilingue para borde |
| Qwen3.5-0.8B-NestedMemory-v5d3-wip | 0,8B | no disponible | apache-2.0 | Repositorio experimental | Variante previa del mismo proyecto |
| NestedMemory-v5b | 0,8B | no disponible | apache-2.0 | Repositorio experimental | State dict completo usado como base para v6g2 |

## Limitaciones y advertencias

- Checkpoint experimental y work in progress: no es un lanzamiento estable ni validado para produccion.
- No es un modelo autonomo: los ficheros `_mem.pt` solo contienen la capa de memoria y requieren el state dict completo del checkpoint v5b para funcionar.
- Sin descargas ni likes: no hay evidencia de uso externo ni validacion por la comunidad.
- Sin datos de benchmarks publicados en la informacion disponible, por lo que no puede compararse su rendimiento de forma objetiva.
- Riesgo de alucinacion y sesgos: no documentados; se heredan los del modelo base, sin analisis especifico.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia apache-2.0, que permite uso comercial, pero el caracter experimental del checkpoint desaconseja su empleo en entornos productivos sin una evaluacion exhaustiva.
- Formato de pesos no estandar (`.pt`), lo que complica su integracion con herramientas de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v6g2-wip
- Variante previa v5d3: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5d3-wip
- Modelo base Qwen3.5-0.8B en Qualcomm AI Hub: https://aihub.qualcomm.com/iot/models/qwen3_5_0_8b
- Qwen3.5 0.8B en Ollama: https://ollama.com/library/qwen3.5:0.8b
