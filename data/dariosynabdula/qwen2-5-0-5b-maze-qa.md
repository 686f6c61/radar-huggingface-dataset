# DarioSynAbdula/qwen2.5-0.5b-maze-qa

## Resumen

`DarioSynAbdula/qwen2.5-0.5b-maze-qa` es un ajuste fino supervisado (SFT) de `Qwen/Qwen2.5-0.5B-Instruct` especializado en resolver laberintos de rejilla sinteticos. El modelo recibe un laberinto codificado en texto (en formatos como `visual_grid`, `adjacency_list`, `affordance_list` o `alphamaze_tokens`) y devuelve un unico movimiento por peticion, en un regimen sin estado en el que se borra el historial de conversacion entre pasos. Las respuestas de entrenamiento se generaron mediante busqueda en anchura (BFS), lo que garantiza etiquetas de movimiento optimas.

Forma parte de la tesis de ingenieria *Analiza wewnętrznych reprezentacji modeli w zadaniach nawigacji przestrzennej* (Universidad Tecnologica de Varsovia), orientada a estudiar como los datos de entrenamiento y el alcance de la tarea moldean las representaciones internas de LLM pequenos. Se publica junto al repositorio `latent-maze-probes`, que contiene sondas lineales entrenadas sobre los estados ocultos del modelo.

Con 494 millones de parametros, licencia Apache 2.0 y un tamano de repositorio de 1,0 GB, es un modelo de investigacion de bajo coste computacional, pensado para experimentos de interpretabilidad y evaluacion de navegacion espacial mas que para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5 mil millones de parametros con atencion causal estandar. Sobre esa base se aplico un ajuste fino supervisado completo (full SFT) con semilla de entrenamiento 42, realizado en float32 y almacenado en bfloat16, que es la precision con la que la tesis evaluo y sondeo el modelo.

Los datos de entrenamiento son laberintos de rejilla sinteticos cuyas respuestas se generaron con busqueda en anchura (BFS), de modo que cada movimiento etiquetado es el optimo en distancia. La tarea se plantea en forma "stateless stepwise": una sola accion por peticion y sin memoria del historial, lo que obliga al modelo a resolver cada paso a partir unicamente del estado del laberinto presente en el prompt. Se emplean cuatro formatos de representacion del laberinto: `visual_grid`, `adjacency_list`, `affordance_list` y `alphamaze_tokens`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto orientada a tareas de navegacion en laberintos de rejilla.
- Prediccion de un unico movimiento optimo por peticion (regimen sin estado, sin historial conversacional).
- Comprension de cuatro formatos de entrada distintos para el mismo laberinto: `visual_grid`, `adjacency_list`, `affordance_list` y `alphamaze_tokens`.
- Razonamiento paso a paso implicito para seleccionar la accion siguiente a partir del estado actual.
- Capacidad conversacional heredada del modelo base, aunque el ajuste esta orientado a la tarea de laberintos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes multi-paso: no disponible; el diseno es explicitamente de un paso por peticion.
- Capacidades multilingues: limitadas al ingles (`en`).
- Modo de razonamiento extendido (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Evaluacion de interpretabilidad en LLM pequenos: el modelo sirve como sujeto de estudio para entrenar sondas lineales sobre sus estados ocultos y analizar como se codifica la informacion espacial, en linea con el repositorio `latent-maze-probes` publicado junto al modelo.
- Investigacion academica sobre representaciones internas: permite comparar como distintos formatos de prompt (`visual_grid` frente a `adjacency_list`) afectan a la representacion interna de la tarea de navegacion.
- Generacion de datos etiquetados para experimentos de planificacion: al estar entrenado con respuestas BFS, puede usarse como referencia en pipelines de evaluacion de agentes de navegacion en entornos de rejilla.
- Banco de pruebas de agentes sin estado: su diseno stateless lo hace adecuado para validar arquitecturas de agente que reconstruyen el contexto en cada paso en lugar de mantener historial.
- Estudio de generalizacion entre formatos: permite medir si un modelo ajustado en un formato concreto transfiere a otros formatos de representacion del mismo laberinto.
- Prototipado rapido en entornos con recursos limitados: con 0,5 mil millones de parametros cabe en GPU de consumo y permite iterar experimentos de investigacion a bajo coste.
- Docencia y demostraciones de ajuste fino supervisado: ejemplo reproducible de SFT completo sobre un modelo base abierto con datos sinteticos generados algoritmicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 (pesos de 494 millones de parametros); en torno a 0,5 GB con cuantizacion de 8 bits y unos 0,3 GB en 4 bits, sin contar la memoria del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es de tamano reducido y no requiere aceleradores de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada en el Hub), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); otras opciones como llama.cpp, Ollama o vLLM no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DarioSynAbdula/qwen2.5-0.5b-maze-qa | 494 M | no disponible | Laberintos de rejilla (QA, sin estado) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (modelo base) | 494 M | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |

El modelo se diferencia del base en que esta especializado en navegacion en laberintos con respuestas generadas por BFS, a costa de perder generalidad conversacional. Frente a un modelo de mayor tamano de la misma familia (Qwen2.5-1.5B-Instruct), ofrece menor coste de inferencia pero no se han publicado comparativas de rendimiento en la tarea de laberintos.

## Limitaciones y advertencias

- El modelo esta ajustado exclusivamente para resolver laberintos de rejilla en ingles; su rendimiento fuera de esa tarea no esta documentado y previsiblemente sera inferior al del modelo base.
- El regimen sin estado implica que no mantiene historial entre peticiones: cualquier uso que requiera memoria conversacional o planificacion multi-paso debe reconstruir el contexto manualmente en cada llamada.
- Riesgo de alucinacion en movimientos invalidos o no optimos: no se han publicado tasas de acierto ni de validez de movimientos en la informacion disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, la misma que el modelo base, por lo que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni de uso en produccion.
- Los datos de entrenamiento son sinteticos y generados por BFS, por lo que el modelo puede no generalizar a laberintos con reglas distintas (costes variables, obstaculos dinamicos, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSynAbdula/qwen2.5-0.5b-maze-qa
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de sondas lineales asociado: `latent-maze-probes` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
