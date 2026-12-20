# DarioSynAbdula/qwen2.5-1.5b-maze-one-shot

## Resumen

DarioSynAbdula/qwen2.5-1.5b-maze-one-shot es un ajuste fino completo (SFT) de Qwen/Qwen2.5-1.5B-Instruct, un modelo Transformer decoder-only de 1.543.714.304 parametros (1,54 mil millones). El autor lo ha entrenado sobre laberintos de rejilla sinteticos cuyas soluciones fueron generadas mediante busqueda en anchura (BFS, breadth-first search), con la tarea formulada en modo one-shot: el modelo debe devolver la ruta completa en una unica respuesta.

El modelo forma parte de la tesis de ingenieria *Analiza wewnętrznych reprezentacji modeli w zadaniach nawigacji przestrzennej*, defendida en la Universidad Tecnologica de Varsovia, que compara como los datos de entrenamiento y el alcance de la tarea moldean las representaciones internas de LLMs pequenos. El autor publica ademas sondas lineales (linear probes) entrenadas sobre los estados ocultos del modelo en el repositorio latent-maze-probes.

Su relevancia es principalmente de investigacion en interpretabilidad y navegacion espacial en modelos de lenguaje pequenos: no es un modelo de proposito general, sino una sonda experimental para estudiar si un LLM de 1,5B puede planificar rutas en entornos discretos y como codifica esa informacion internamente. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajustado desde Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; hereda la del modelo base Qwen2.5-1.5B-Instruct (32.768 tokens segun la documentacion de Qwen, no verificado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16; el repo ocupa 3,1 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un Transformer decoder-only con atencion causal, y aplica un ajuste fino supervisado completo (full SFT) sobre laberintos de rejilla sinteticos. Las respuestas de entrenamiento se generaron con busqueda en anchura (BFS), lo que garantiza rutas optimas en el sentido de minimo numero de pasos. La tarea se define en formato one-shot: dado un laberinto en el prompt, el modelo debe producir la ruta completa de una sola vez, sin interaccion por turnos.

El entrenamiento se realizo en float32 con semilla 42, y el checkpoint se almacena en bfloat16, que es la precision con la que la tesis evaluo y sondeo el modelo. La model card indica que los laberintos se presentan en cuatro formatos de prompt: `visual_grid`, `adjacency_list`, `affordance_list` y `alphamaze_tokens`. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO adicionales; la informacion disponible indica unicamente SFT. Tampoco se documenta ninguna innovacion tecnica de inferencia (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto condicionada a la resolucion de laberintos de rejilla en modo one-shot (ruta completa en una respuesta).
- Razonamiento espacial sobre cuatro representaciones de entrada: rejilla visual (`visual_grid`), lista de adyacencia (`adjacency_list`), lista de affordances (`affordance_list`) y tokens alphamaze (`alphamaze_tokens`).
- Planificacion de rutas optimas en entornos discretos, alineada con el objetivo BFS usado en el entrenamiento.
- Formato conversacional heredado del modelo base (`conversational` en los tags del Hub).
- Capacidades multilingues: solo ingles declarado; no se garantiza comportamiento en otros idiomas.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card; el modelo base podria conservar parte de la capacidad, pero no esta verificado).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; la tarea es one-shot, no multi-turno.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en interpretabilidad: entrenar sondas lineales sobre los estados ocultos del modelo para estudiar como se representan las rutas y la geometria del laberinto; el autor publica las sondas en latent-maze-probes.
- Evaluacion de planificacion espacial en LLMs pequenos: usar el modelo como banco de pruebas para medir la capacidad de un Transformer de 1,5B de resolver tareas de navegacion discreta frente a modelos de mayor tamano.
- Estudio de formatos de representacion: comparar el rendimiento del modelo con los cuatro formatos de prompt (`visual_grid`, `adjacency_list`, `affordance_list`, `alphamaze_tokens`) para determinar que representacion facilita mas la planificacion.
- Generacion de datos sinteticos de navegacion: emplear el modelo como generador de rutas en laberintos para construir datasets auxiliares o contrastar salidas frente a BFS.
- Docencia y experimentacion en interpretabilidad: servir de ejemplo reproducible (semilla 42, precision documentada) para cursos o practicas sobre sondas lineales y representaciones internas.
- Prototipado de agentes de navegacion en entornos simulados: integrar el modelo en un entorno de rejilla para probar politicas de planificacion one-shot antes de escalar a modelos mayores.
- Baseline en benchmarks de laberintos: utilizarlo como referencia de un modelo pequeno ajustado especificamente a la tarea frente a modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y KV cache (del orden de 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,5-2 GB de pesos; en 4 bits, aproximadamente 0,8-1 GB de pesos (estimaciones teoricas a partir del numero de parametros; no hay cuantizaciones publicadas en el repo).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente en bfloat16; en entornos de servidor, A100, H100 o L40S sobran para esta carga.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer modernas con 6 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); llama.cpp, Ollama o vLLM no estan declarados en la model card, aunque al ser un checkpoint de Qwen2 en safetensors seria convertible a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DarioSynAbdula/qwen2.5-1.5b-maze-one-shot | 1,54B | no disponible (hereda Qwen2.5-1.5B) | Laberintos one-shot | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens (segun documentacion de Qwen) | Proposito general, conversacional | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (segun documentacion de Qwen) | Proposito general, conversacional | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens (segun documentacion de Meta) | Proposito general, conversacional | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a modelos de tamano similar; no se conocen modelos publicos comparables especificamente ajustados a resolucion de laberintos one-shot. Los datos de contexto de los modelos alternativos provienen de su documentacion oficial y no se han verificado en esta ficha.

## Limitaciones y advertencias

- Modelo de nicho: ajustado exclusivamente a laberintos de rejilla sinteticos; su rendimiento fuera de esa tarea no esta documentado y probablemente degrade las capacidades generales del modelo base.
- Riesgo de alucinacion: en tareas de planificacion, el modelo puede generar rutas invalidas o no optimas; no se reportan tasas de acierto en la model card.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Limitaciones de idioma: solo ingles declarado; el comportamiento en castellano u otros idiomas no esta verificado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la model card; se asume la del modelo base, pero no esta confirmado para este checkpoint.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de calidad en produccion.
- Caveat para produccion: checkpoint experimental de tesis, con 0 descargas y 0 likes en el Hub; no hay evidencia de validacion externa ni de mantenimiento.
- Precaucion adicional: el autor indica que el modelo se entreno en float32 y se almacena en bfloat16; posibles diferencias numericas entre precisiones de entrenamiento e inferencia no estan cuantificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSynAbdula/qwen2.5-1.5b-maze-one-shot
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de sondas lineales: latent-maze-probes (referenciado en la model card; no se proporciona URL completa en la informacion disponible)
