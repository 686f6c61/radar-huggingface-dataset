# DarioSynAbdula/qwen2.5-1.5b-maze-stepwise

## Resumen

DarioSynAbdula/qwen2.5-1.5b-maze-stepwise es un ajuste fino supervisado (SFT) de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parámetros (aproximadamente 1,54 mil millones). El modelo ha sido entrenado para resolver laberintos de rejilla sintéticos en formato *stepwise with history*: un movimiento por turno dentro de una única conversación, con respuestas generadas mediante búsqueda en anchura (BFS) como supervisión.

El proyecto forma parte de la tesis de ingeniería *Analiza wewnętrznych reprezentacji modeli w zadaniach nawigacji przestrzennej* (Warsaw University of Technology), centrada en cómo los datos de entrenamiento y el alcance de la tarea moldean las representaciones internas de LLM pequeños. El modelo se publica junto al repositorio de sondas lineales `latent-maze-probes`, lo que lo convierte en una pieza de investigación en interpretabilidad más que en un modelo de propósito general.

Su relevancia actual es acotada pero específica: sirve como banco de pruebas reproducible (semilla 42, entrenamiento en float32, almacenamiento en bfloat16) para estudiar representaciones latentes en tareas de navegación espacial con modelos de 1,5B parámetros, un tamaño manejable en GPU de consumo. No está pensado para uso general ni para producción conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen/Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos SSM. El ajuste consiste en un SFT completo (todos los parámetros) sobre laberintos de rejilla sintéticos cuyas soluciones se generaron con BFS. El entrenamiento se realizó con semilla 42 en precisión float32 y el checkpoint se almacena en bfloat16, que es la precisión con la que la tesis evaluó y sondeó el modelo.

La tarea tiene un formato muy concreto: *stepwise with history*, un movimiento por turno dentro de una misma conversación, de modo que el modelo debe mantener el estado del laberinto a lo largo de varios turnos. El prompt admite cuatro representaciones del laberinto: `visual_grid`, `adjacency_list`, `affordance_list` y `alphamaze_tokens`. Esta variedad de formatos permite analizar cómo cambia la representación interna según la codificación de entrada. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Resolucion de laberintos de rejilla sinteticos en modo paso a paso, con un movimiento por turno y memoria del historial de la conversacion.
- Interpretacion de cuatro formatos de laberinto en el prompt: `visual_grid`, `adjacency_list`, `affordance_list` y `alphamaze_tokens`.
- Soporte de conversaciones multi-turno para mantener el estado de navegacion entre movimientos.
- Capacidades de razonamiento espacial acotadas al dominio de laberintos; no se documentan capacidades de codigo, matematicas o vision.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Uso previsto como objeto de estudio de interpretabilidad: sus estados ocultos se analizan con sondas lineales publicadas en `latent-maze-probes`.

## Casos de uso

- Investigacion en interpretabilidad de representaciones: el modelo permite entrenar sondas lineales sobre sus estados ocultos para localizar donde codifica la posicion, la orientacion o el plan de ruta, comparando los cuatro formatos de laberinto.
- Evaluacion comparativa de formatos de prompt: al admitir `visual_grid`, `adjacency_list`, `affordance_list` y `alphamaze_tokens`, sirve para medir que codificacion facilita mas la resolucion correcta en un modelo de 1,5B.
- Reproducibilidad de experimentos academicos: la semilla 42 y la precision documentada permiten replicar el ajuste y comparar resultados con los de la tesis.
- Estudio de memoria de contexto en tareas secuenciales: el formato stepwise con historial permite analizar como degrada o se mantiene el estado del laberinto a medida que crece la conversacion.
- Banco de pruebas para tecnicas de prompting: se puede usar para evaluar si el modelo generaliza a laberintos mas grandes o a formatos no vistos durante el SFT.
- Docencia y formacion: ejemplo compacto de SFT completo sobre un modelo de 1,5B con datos generados algoritmicamente (BFS), ejecutable en GPU de consumo.
- Base para experimentos de destilacion o ajuste posterior: al partir de Qwen2.5-1.5B-Instruct y publicarse en safetensors, es un punto de partida para probar tecnicas de RL o DPO sobre tareas de navegacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en bfloat16 para los pesos; en float16 unos 3,1 GB; en cuantizacion de 8 bits alrededor de 1,6 GB; en 4 bits alrededor de 0,9 GB (estimaciones a partir de 1.543.714.304 parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para evaluacion por lotes, A100 o H100 no aportan ventaja significativa dado el tamano.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en bfloat16 y en tarjetas con 2 GB o mas si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (libreria declarada en la model card), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles (etiqueta `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM, aunque al ser safetensors de Qwen2 es probable que funcionen con conversiones estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DarioSynAbdula/qwen2.5-1.5b-maze-stepwise | 1,54B | No disponible | Laberintos stepwise | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | No disponible en la informacion proporcionada | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1,54B | No disponible en la informacion proporcionada | Base preentrenado | Apache 2.0 | Hugging Face |

Frente a Qwen2.5-1.5B-Instruct, este checkpoint sacrifica capacidades generales de instruccion a cambio de especializarse en navegacion de laberintos en formato stepwise. Frente al modelo base Qwen2.5-1.5B, anade el ajuste supervisado y el formato conversacional. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo ha sido ajustado para laberintos de rejilla sinteticos; su comportamiento fuera de ese dominio no esta documentado y probablemente degrade respecto al modelo base.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: en tareas de navegacion, un modelo de 1,5B puede proponer movimientos invalidos o perder el estado del laberinto en conversaciones largas; no se han publicado tasas de exito.
- Longitud de contexto: no disponible; el formato stepwise con historial puede agotar la ventana en laberintos grandes.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base Qwen2.5-1.5B-Instruct.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo no esta pensado para produccion y carece de garantias de rendimiento.
- Madurez: 0 descargas y 0 likes en el Hub; es un artefacto de investigacion sin validacion externa.
- Precisión: almacenado en bfloat16 aunque entrenado en float32; puede haber diferencias numericas respecto al entrenamiento.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSynAbdula/qwen2.5-1.5b-maze-stepwise
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de sondas lineales: latent-maze-probes (referenciado en la model card, sin URL directa en la informacion disponible)
- Tesis: *Analiza wewnętrznych reprezentacji modeli w zadaniach nawigacji przestrzennej*, Warsaw University of Technology (sin URL directa en la informacion disponible)
