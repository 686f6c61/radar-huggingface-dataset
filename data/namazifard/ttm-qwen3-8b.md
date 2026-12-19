# namazifard/TTM-Qwen3-8B

## Resumen

TTM-Qwen3-8B es un adaptador LoRA (formato PEFT) publicado por el usuario namazifard sobre el modelo base Qwen/Qwen3-8B. Forma parte del proyecto CoTWatch, cuyo objetivo es la monitorizacion de cadenas de razonamiento (chain-of-thought) mediante "oraculos de activacion". TTM actua como un lector que recibe la pregunta y, en forma de texto, las mismas posiciones que lee el componente MonitorAO, y devuelve una respuesta especializada en las preguntas de CoTWatch.

El modelo no es un modelo generalista: segun la propia model card, esta especializado exclusivamente en las preguntas de CoTWatch y no generaliza a preguntas fuera de ese conjunto ("does not transfer to held-out questions"). Su relevancia es, por tanto, de investigacion: sirve como componente de un pipeline de monitorizacion de razonamiento, no como asistente conversacional ni como modelo de proposito general.

El repositorio ocupa 1,4 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base. No se proporcionan datos sobre idiomas soportados, pipeline de inferencia ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3-8B |
| Parametros totales | No disponible (el adaptador se publica como PEFT; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

TTM-Qwen3-8B es un adaptador LoRA entrenado sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El adaptador se carga mediante `PeftModel.from_pretrained` sobre el modelo base cargado con `AutoModelForCausalLM`. El repositorio no detalla hiperparametros de LoRA (rango, alpha, modulos objetivo) ni la configuracion de entrenamiento.

Segun la model card, el adaptador fue entrenado con los mismos ejemplos de monitorizacion y robustez que el componente MonitorAO del proyecto CoTWatch. La tarea consiste en leer la pregunta junto con, en formato texto, las mismas posiciones que MonitorAO lee, y producir una respuesta. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El dataset asociado es `namazifard/CoTWatch` y el codigo esta en el repositorio GitHub `namazifard/cotwatch`.

## Capacidades

- Lectura de preguntas acompanadas de posiciones textuales equivalentes a las que consume MonitorAO.
- Respuesta especializada en el conjunto de preguntas de CoTWatch.
- Integracion como componente de un pipeline de monitorizacion de chain-of-thought.
- Carga sencilla via PEFT sobre el modelo base Qwen3-8B.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo thinking ni multilingues especificas del adaptador.

## Casos de uso

- Monitorizacion de cadenas de razonamiento en investigacion: el adaptador actua como lector de las posiciones que observa MonitorAO, permitiendo evaluar si una traza de razonamiento es consistente con la respuesta final en experimentos de interpretabilidad.
- Auditoria de modelos de razonamiento: en un pipeline que extraiga activaciones o posiciones relevantes de un modelo, TTM puede convertir esas posiciones en texto y producir una respuesta comparable con la del modelo monitorizado.
- Reproduccion de experimentos CoTWatch: investigadores que repliquen el paper pueden cargar el adaptador con el codigo del repositorio para obtener las mismas salidas sobre el dataset `namazifard/CoTWatch`.
- Analisis de robustez: al haberse entrenado con los mismos ejemplos de robustez que MonitorAO, sirve para comparar el comportamiento del monitor y del lector ante entradas perturbadas.
- Desarrollo de nuevos monitores: como linea base para comparar lectores alternativos sobre las mismas posiciones y preguntas.
- Docencia y demostraciones de interpretabilidad: ejemplo minimo de como un adaptador LoRA puede especializarse en una tarea de lectura de posiciones sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base Qwen3-8B. En precision bf16, el modelo base requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB. El adaptador anade una cantidad marginal de memoria.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bf16; GPUs consumer de 8-12 GB si se cuantiza el modelo base.
- Cabe en GPU consumer: si, con cuantizacion del modelo base (por ejemplo, RTX 3090/4090 en bf16, o RTX 3060/4060 Ti en 4 bits).
- Opciones de despliegue: carga via `transformers` + `peft` (metodo documentado en la model card). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, la integracion en esos motores requeriria fusionar el adaptador con el modelo base o usar soporte de adaptadores LoRA del motor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TTM-Qwen3-8B | Adaptador LoRA sobre Qwen3-8B (8B base) | No disponible | No disponible | Apache 2.0 | Hugging Face (29 descargas) |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| MonitorAO (componente CoTWatch) | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma tarea; la unica comparacion directa posible es con el propio modelo base Qwen3-8B y con el componente MonitorAO del mismo proyecto.

## Limitaciones y advertencias

- El adaptador esta especializado en las preguntas de CoTWatch y, segun la model card, no transfiere a preguntas fuera de ese conjunto ("does not transfer to held-out questions"). No debe usarse como modelo generalista.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion cualitativa.
- No se documentan idiomas soportados; el comportamiento multilingue depende del modelo base y no ha sido evaluado para el adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador solo es funcional en la tarea para la que fue entrenado, por lo que su uso comercial practico es muy limitado.
- El repositorio tiene muy pocas descargas (29) y ninguna valoracion (0 likes), lo que indica ausencia de validacion comunitaria.
- Requiere cargar el modelo base Qwen/Qwen3-8B ademas del adaptador; no es un checkpoint autonomo.
- No se proporcionan hiperparametros de LoRA ni detalles del entrenamiento, lo que dificulta la reproducibilidad completa.
- El pipeline de inferencia no esta definido en Hugging Face ("no disponible").

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namazifard/TTM-Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset CoTWatch: https://huggingface.co/datasets/namazifard/CoTWatch
- Codigo CoTWatch: https://github.com/namazifard/cotwatch
- Cita del paper (referencia incompleta en la model card): CoTWatch: Activation Oracles as Chain-of-Thought Monitors, Namazifard, Schneider-Kamp y Galke Poech, 2026, eprint sin numero asignado.
