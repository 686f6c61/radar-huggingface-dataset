# dsappet/Llama-3.1-8B-Instruct-flip-probes

## Resumen

Llama-3.1-8B-Instruct-flip-probes no es un modelo generativo, sino un conjunto de sondas lineales (linear probes) entrenadas sobre los estados ocultos de Llama 3.1 8B Instruct. Su objetivo es predecir si la respuesta codiciosa del modelo a una pregunta se mantendra correcta cuando parte del contexto recuperado en un pipeline RAG contiene valores erroneos (contrafactuales). El proyecto lo firman Donovan Sappet y Zane Braunstein como trabajo de la asignatura COMP 345 en la Universidad Rice (otoño de 2026).

El artefacto principal es una regresion logistica de 4.096 entradas y una salida que lee el estado oculto del ultimo token del prompt en una capa concreta de Llama. El repositorio incluye dos ficheros de pesos: una sonda de la capa 28 entrenada sobre 96 hechos y evaluada sobre 24 hechos reservados, y un conjunto de 32 sondas (una por capa) reajustadas sobre los 120 hechos completos. Llama y el recuperador (all-MiniLM-L6-v2) permanecen congelados; solo se entrenaron las sondas.

La relevancia es acotada pero clara: ofrece una herramienta reproducible para estudiar conflictos de conocimiento en RAG, es decir, que ocurre internamente cuando el texto recuperado contradice lo que el modelo aprendio durante el entrenamiento. No es un detector de produccion: su AUC global en la capa 28 (0,63) queda muy por debajo del AUC que se obtiene simplemente contando cuantos pasajes estan corrompidos (0,88).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales (regresion logistica) sobre estados ocultos de Llama 3.1 8B Instruct |
| Parametros totales | 4.096 pesos + 1 sesgo + 4.096 medias + 4.096 desviaciones por sonda (sonda de capa 28); 32 x 4.096 pesos en el fichero de todas las capas |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica a la sonda; depende de Llama 3.1 8B Instruct (128.000 tokens en el modelo base) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors de precision completa) |
| Idiomas soportados | en |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (`probe_layer28_heldout.safetensors`, `probes_all_layers.safetensors`) |

## Arquitectura y entrenamiento

Cada sonda aplica una normalizacion por caracteristica y una sigmoide: `x = (h - mean) / std`, `p = sigmoid(weight · x + bias)`, donde `h` es el estado oculto de 4.096 dimensiones del ultimo token del prompt en una capa concreta de Llama 3.1 8B Instruct. El fichero de la capa 28 incluye los tensores `weight` (4.096), `bias` (1), `mean` (4.096) y `std` (4.096), ademas de los 24 hechos de test en los metadatos. El fichero de todas las capas contiene `weight`, `mean` y `std` con forma 32 x 4.096, `bias`, `steps` y `weight_decay` con 32 elementos cada uno; la fila i corresponde a la capa i+1.

Los datos de entrenamiento proceden del dataset `dsappet/counterfactual-rag-flips`: 120 hechos verificados a mano, cada uno con 5 pasajes recuperados en los que se sustituye el valor verdadero por uno erroneo en m pasajes (m de 0 a 5). Esto genera 2.160 prompts en total. La sonda de capa 28 se entreno con 96 hechos (1.728 prompts) y se evaluo sobre los 24 restantes (432 prompts). El fichero de todas las capas se reajusto sobre los 120 hechos completos; sus cifras de validacion cruzada de 5 pliegues figuran en el informe. La capa 28 se eligio por presentar el mejor AUC intra-sujeto. El prompt es fijo: plantilla de chat de Llama con la fecha anclada al 26 de octubre de 2026, plantilla RAG concreta como mensaje de usuario y lectura del estado oculto del ultimo token tras la cabecera del asistente.

## Capacidades

- Prediccion binaria de si la respuesta codiciosa de Llama 3.1 8B Instruct a una pregunta seguira siendo correcta ante un contexto recuperado parcialmente corrupto.
- Lectura de una unica capa (capa 28 en el fichero reservado) o de las 32 capas por separado (fichero completo), lo que permite analisis por capa de la senal de conflicto de conocimiento.
- Reproduccion de los resultados del informe asociado, con codigo de entrenamiento publicado en GitHub.
- Punto de partida para entrenar nuevas sondas sobre estados ocultos de Llama 3.1 8B Instruct.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un clasificador auxiliar, no un LLM.
- Capacidad multilingue limitada al ingles, idioma del dataset y de los prompts de entrenamiento.

## Casos de uso

- Investigacion sobre conflictos de conocimiento en RAG: permite medir, capa a capa, en que punto del modelo aparece la senal de que el contexto recuperado contradice el conocimiento parametrico, usando el AUC por capa del fichero completo.
- Docencia y replicacion: el repositorio de GitHub y el dataset permiten reproducir exactamente las cifras del informe en un curso de interpretabilidad o de sistemas RAG.
- Analisis de robustez de pipelines RAG: dado un prompt con 5 pasajes, la sonda de capa 28 estima la probabilidad de que la respuesta final sea incorrecta, como senal diagnostica complementaria al recuento de pasajes corruptos.
- Estudio de sensibilidad al numero de pasajes corruptos: el dataset cubre m de 0 a 5, lo que permite trazar curvas de degradacion de la respuesta frente al nivel de contaminacion del contexto.
- Base para nuevas sondas: el `config.json` documenta numeracion de capas, escalado, semantica de etiquetas, plantilla de prompt y ajustes de entrenamiento, lo que facilita reentrenar sobre otros hechos o plantillas.
- Demostracion interactiva: el Space "Flip the Fact" ilustra el fenomeno de forma divulgativa para audiencias tecnicas.
- Comparacion de arquitecturas de recuperacion: al fijar Llama y el recuperador, las diferencias observadas pueden atribuirse al contenido recuperado y no al generador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC global de la sonda de capa 28 | 0,63 |
| AUC del recuento de pasajes corruptos (m) | 0,88 |
| AUC intra-sujeto de la capa 28 | la mejor entre todas las capas (cifra exacta no disponible en la informacion proporcionada) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que la sonda no es un modelo generativo y no se evalua con esas metricas.

## Requisitos de hardware

- Las sondas son triviales de ejecutar: 4.096 pesos en coma flotante por capa, inferiores a 1 MB en el fichero de capa 28; se ejecutan en CPU en microsegundos.
- El coste real esta en el modelo base: para extraer el estado oculto hay que cargar Llama 3.1 8B Instruct completo.
- VRAM estimada para Llama 3.1 8B Instruct: aproximadamente 16 GB en bfloat16, unos 8-9 GB en cuantizacion de 8 bits y unos 5-6 GB en 4 bits (estimaciones orientativas, no publicadas en la informacion proporcionada).
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes en bfloat16; GPUs consumer de 8-12 GB validas con cuantizacion de 4 u 8 bits.
- Cabe en GPU consumer: si, con cuantizacion; el ejemplo de la model card usa `device_map="auto"` y `torch.bfloat16`.
- Opciones de despliegue: transformers (referencia de la model card), vLLM o TGI para servir Llama; llama.cpp u Ollama solo si se acepta que los estados ocultos de una copia cuantizada difieren de los del modelo original.
- Latencia y throughput: no disponibles. La sonda anade un producto escalar de 4.096 dimensiones, despreciable frente al coste de una pasada forward de Llama 8B.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-flip-probes | Sondas lineales sobre Llama 3.1 8B | 4.096 por sonda | no aplica | AUC 0,63 (capa 28) | llama3.1 | Hugging Face |
| Llama 3.1 8B Instruct (base) | LLM generativo | 8.000 millones | 128.000 tokens | benchmarks publicados por Meta (no reproducidos aqui) | llama3.1 | Hugging Face |
| all-MiniLM-L6-v2 (recuperador del proyecto) | Encoder de frases | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Hugging Face |

No se conocen en la informacion proporcionada otras sondas de conflicto de conocimiento directamente comparables; se indica "no disponible" para esa categoria.

## Limitaciones y advertencias

- No es un detector de produccion: el AUC global de 0,63 en la capa 28 esta muy por debajo del 0,88 que da el simple recuento de pasajes corruptos.
- Solo funciona con Llama 3.1 8B Instruct: un modelo distinto, una copia afinada o una copia cuantizada producen estados ocultos diferentes y la sonda deja de ser valida.
- Depende de un prompt exacto: plantilla de chat de Llama con fecha fijada al 26 de octubre de 2026, plantilla RAG concreta y 5 pasajes en orden de similitud. Otros formatos no se probaron.
- La etiqueta solo indica si la respuesta coincide con el valor verdadero de 120 hechos verificados a mano; no dice nada sobre hechos fuera de ese conjunto.
- El fichero `probes_all_layers.safetensors` se reajusto sobre todos los datos, por lo que sus cifras no son de hechos reservados; para resultados verificables hay que usar `probe_layer28_heldout.safetensors`.
- Idioma limitado al ingles.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.1, que incluyen restricciones y obligaciones de atribucion.
- Riesgo de alucinacion del modelo base no mitigado por la sonda: la sonda estima la probabilidad de que la respuesta sea correcta, no la corrige.
- Sesgos del dataset: 120 hechos seleccionados manualmente, sin garantia de representatividad tematica ni geografica.

## Enlaces

- Repositorio del modelo: https://huggingface.co/dsappet/Llama-3.1-8B-Instruct-flip-probes
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/dsappet/counterfactual-rag-flips
- Codigo y resultados: https://github.com/donovansappet168/comp345-counterfactual-rag
- Demo web "Flip the Fact": https://huggingface.co/spaces/dsappet/flip-the-fact
- Recuperador all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
