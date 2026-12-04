# Jommarn/Qwen3.5-0.8B-NestedMemory-v6f2-wip

## Resumen

Qwen3.5-0.8B-NestedMemory-v6f2-wip es un checkpoint experimental derivado de Qwen/Qwen3.5-0.8B, desarrollado por el usuario Jommarn dentro del proyecto NestedMemory. No se trata de un lanzamiento oficial, sino de una ejecucion intermedia de investigacion conservada para analisis, cuyo objetivo es dotar al modelo de una capa de memoria personal a largo plazo escrita y leida dentro de su propia capa de memoria, de tamano fijo y sin recuperacion aumentada (RAG).

El modelo hereda la arquitectura y el tamano del base Qwen3.5-0.8B (aproximadamente 0,8 mil millones de parametros), pero anade un mecanismo de memoria anidada que se materializa en pesos separados. El repositorio solo contiene los pesos de la capa de memoria (ficheros `_mem.pt`, unos 50 MB), no el modelo completo, por lo que para su uso es necesario combinar este checkpoint con el state dict publico del proyecto v5b.

Su relevancia es acotada y estrictamente investigadora: explora una via alternativa a RAG para memoria persistente en modelos pequenos. Al ser un work in progress, sin descargas ni validacion externa, no esta pensado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B) con capa de memoria anidada de tamano fijo |
| Parametros totales | ~0,8 mil millones (modelo base); la capa de memoria anade ~50 MB de pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, state dict); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parametros. Sobre esa base, el proyecto NestedMemory incorpora una capa de memoria de tamano fijo que se escribe y se lee dentro del propio modelo, sustituyendo el patron habitual de memoria externa basado en RAG por un mecanismo interno de memoria a largo plazo. El checkpoint v6f2 corresponde a una ejecucion intermedia (work in progress) de ese programa de investigacion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones adicionales como decodificacion especulativa o atencion lineal. El repositorio unicamente incluye los pesos de la capa de memoria (`_mem.pt`) y los resultados de evaluacion en la carpeta `results/`; el modelo completo se reconstruye cargando el state dict `unified_nested_L18_v5b_blank.pt` del proyecto v5b y actualizandolo con este fichero.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-0.8B.
- Memoria personal a largo plazo integrada en la capa de memoria del modelo, de tamano fijo y sin RAG.
- Escritura y lectura de recuerdos dentro del propio modelo (nested learning).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre memoria persistente sin RAG: el modelo sirve como banco de pruebas para medir si una capa de memoria interna de tamano fijo puede sustituir a un indice vectorial externo en tareas de recuerdo a largo plazo.
- Analisis de checkpoints intermedios: al conservarse como ejecucion de investigacion, permite comparar la evolucion del entrenamiento frente a versiones anteriores del proyecto (v5b) y aislar el efecto de los pesos `_mem.pt`.
- Reproduccion de experimentos academicos: el flujo de reconstruccion documentado (cargar el state dict v5b y actualizarlo con el fichero de memoria) facilita replicar los resultados de la carpeta `results/` en entornos de laboratorio.
- Prototipado de asistentes con memoria de usuario en entornos controlados: con un modelo de 0,8B se puede experimentar con perfiles de usuario persistentes en hardware modesto, siempre fuera de produccion.
- Estudio de degradacion y olvido: la memoria de tamano fijo permite analizar como se comporta el modelo cuando el volumen de recuerdos supera la capacidad de la capa, un fenomeno relevante para el diseno de agentes con memoria.
- Docencia y divulgacion: como ejemplo didactico de nested learning y de state dicts parciales, resulta util para explicar tecnicas de actualizacion de pesos en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los resultados de evaluacion se encuentran en la carpeta `results/` del repositorio, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del modelo base (~0,8B), en fp16 requeriria del orden de 1,6-2 GB de VRAM, y en cuantizacion de 4 bits alrededor de 0,5-1 GB, aunque estas cifras son estimaciones y no datos del autor.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojar el modelo base en cuantizacion.
- Cabe en GPU consumer: previsiblemente si, dada la escala del modelo base, aunque no hay confirmacion del autor.
- Opciones de despliegue: no disponible. El formato de pesos es un state dict de PyTorch (`.pt`), no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-v6f2-wip | ~0,8B + capa de memoria | no disponible | apache-2.0 | Checkpoint WIP, 0 descargas | Solo pesos de memoria; requiere state dict v5b |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | apache-2.0 | Modelo publico completo | Referencia directa del fine-tune |
| Jommarn/Qwen3.5-0.8B-NestedMemory-v5b | ~0,8B + capa de memoria | no disponible | apache-2.0 | Version previa del proyecto | Proporciona el state dict base para reconstruir v6f2 |

## Limitaciones y advertencias

- Es un work in progress explicito: el autor indica que no es un lanzamiento y que se conserva solo para analisis.
- El repositorio no contiene el modelo completo: solo los pesos `_mem.pt` (~50 MB); sin el state dict v5b el checkpoint es inutilizable.
- No se han publicado descargas ni validacion externa, lo que impide contrastar su calidad.
- Riesgo de alucinacion: inherente a los modelos de 0,8B y no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; la model card no declara idiomas soportados.
- Licencia apache-2.0, que permite uso comercial, pero el estado experimental del checkpoint desaconseja cualquier despliegue en produccion.
- El formato de pesos (`.pt`) exige conversion para usarse con runtimes de inferencia estandar.
- La capa de memoria es de tamano fijo, lo que puede provocar perdida de informacion cuando el historial supera su capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v6f2-wip
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint previo del proyecto (state dict de referencia): https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5b
