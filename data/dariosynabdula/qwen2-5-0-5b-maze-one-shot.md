# DarioSynAbdula/qwen2.5-0.5b-maze-one-shot

## Resumen

DarioSynAbdula/qwen2.5-0.5b-maze-one-shot es un ajuste fino completo (SFT) de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parametros, entrenado para resolver laberintos de rejilla sinteticos generados mediante busqueda en anchura (BFS). La tarea se formula en modo one-shot: el modelo debe devolver en una unica respuesta la ruta completa desde el punto de inicio hasta la meta, sin interaccion intermedia.

El modelo forma parte de la tesis de ingenieria "Analiza wewnetrznych reprezentacji modeli w zadaniach nawigacji przestrzennej" (Universidad Tecnologica de Varsovia), que estudia como los datos de entrenamiento y el alcance de la tarea moldean las representaciones internas de LLMs pequenos. El autor publica ademas sondas lineales (linear probes) entrenadas sobre los estados ocultos del modelo en el repositorio latent-maze-probes.

Su relevancia es principalmente de investigacion: es un banco de pruebas reproducible (semilla 42, entrenamiento en float32, almacenamiento en bfloat16) para estudiar representaciones espaciales e interpretabilidad en modelos de menos de 1.000 millones de parametros, con soporte para cuatro formatos de entrada: visual_grid, adjacency_list, affordance_list y alphamaze_tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizacion GGUF/INT8 no documentada por el autor) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 494 millones de parametros, obtenido mediante SFT completo sobre Qwen/Qwen2.5-0.5B-Instruct. El entrenamiento se realizo en float32 con semilla 42 y los pesos se almacenan en bfloat16, la precision con la que la tesis evaluo y sondeo el modelo.

Los datos de entrenamiento consisten en laberintos de rejilla sinteticos cuyas soluciones fueron generadas por busqueda en anchura (BFS), lo que garantiza rutas optimas como objetivo de supervision. El prompt admite cuatro formatos de representacion del laberinto: visual_grid, adjacency_list, affordance_list y alphamaze_tokens. La tarea es one-shot, es decir, la ruta completa se emite en una sola respuesta. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. La configuracion de muestreo por defecto es la del propio checkpoint (generation_config.json).

## Capacidades

- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Resolucion de laberintos de rejilla en modo one-shot: devuelve la ruta completa en una unica respuesta.
- Procesamiento de cuatro formatos de laberinto: visual_grid, adjacency_list, affordance_list y alphamaze_tokens.
- Razonamiento espacial y planificacion de rutas sobre rejillas sinteticas.
- Capacidad de interpretabilidad: los estados ocultos del modelo permiten entrenar sondas lineales para analizar representaciones internas (publicadas en latent-maze-probes).
- Soporte de tool calling / function calling: no disponible (no documentado para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible (la tarea es one-shot, sin interaccion).
- Capacidades multilingues: limitadas al ingles (en).
- Capacidades especiales: no disponible (sin modo thinking, vision ni audio documentados).

## Casos de uso

- Investigacion en interpretabilidad de LLMs: el modelo sirve para entrenar sondas lineales sobre sus estados ocultos y estudiar si codifica representaciones espaciales del laberinto, gracias a que el autor publica las sondas en latent-maze-probes.
- Estudio de representaciones internas en modelos pequenos: permite comparar como distintos formatos de entrada (visual_grid, adjacency_list, affordance_list, alphamaze_tokens) afectan a las representaciones internas de un modelo de 494 millones de parametros.
- Evaluacion de tecnicas de SFT: al ser un ajuste fino completo con semilla fija (42) y datos generados por BFS, constituye un entorno reproducible para comparar metodos de supervision.
- Generacion de rutas en entornos de rejilla: el modelo puede resolver laberintos sinteticos devolviendo la ruta completa en una sola respuesta, util como componente de planificacion en simuladores simples.
- Benchmark de tareas de navegacion espacial: sirve como linea base para medir el rendimiento de modelos pequenos en tareas de planificacion sobre rejillas.
- Docencia y experimentacion educativa: su tamano reducido (494 millones de parametros) y licencia Apache 2.0 permiten usarlo en practicas de ajuste fino e interpretabilidad en entornos academicos.
- Pruebas de despliegue en infraestructura ligera: al caber en GPUs de consumo y ser compatible con transformers y text-generation-inference, puede usarse como modelo de prueba en pipelines de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 (494 millones de parametros) mas el overhead de activaciones y cache KV; el repositorio ocupa 1.0 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo es adecuado para GPUs de consumo como RTX 3060, RTX 4060 o superiores, y tambien para A100/H100 si se despliega en lote.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria indicada por el autor), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), y potencialmente llama.cpp, Ollama o vLLM si se generan pesos GGUF o se usa el checkpoint en safetensors, aunque el autor no lo documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DarioSynAbdula/qwen2.5-0.5b-maze-one-shot | 494 M | no disponible | Laberintos one-shot | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494 M | no disponible | Modelo base | Apache 2.0 | Hugging Face |

El modelo comparte arquitectura y tamano con Qwen2.5-0.5B-Instruct, del que deriva, pero esta especializado en resolucion de laberintos mediante SFT. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base, no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de laberinto, el modelo podria generar rutas invalidas si el laberinto excede su capacidad de generalizacion.
- Limitaciones de contexto o idioma: solo ingles (en); la longitud de contexto no esta documentada en la ficha.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion; sin restricciones adicionales documentadas.
- Caveats para produccion: es un modelo de investigacion especializado en laberintos sinteticos, no un asistente general; el autor no documenta evaluacion en tareas fuera de dominio. La tarea es one-shot, sin soporte de interaccion multi-turno ni tool calling documentado. Las sondas lineales asociadas se publican en un repositorio separado (latent-maze-probes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSynAbdula/qwen2.5-0.5b-maze-one-shot
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de sondas lineales: latent-maze-probes (referenciado en la model card; URL no disponible en la informacion proporcionada)
- Tesis: "Analiza wewnetrznych reprezentacji modeli w zadaniach nawigacji przestrzennej" (engineering thesis, Warsaw University of Technology; URL no disponible)
