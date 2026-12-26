# aimlapi/Inkling-2-Mini-Uncensored

## Resumen

Inkling-2-Mini-Uncensored es una variante "sin censura" (uncensored) del modelo base Inkling 2 Mini, desarrollado originalmente por Thinking Machines. Se trata de un modelo de tipo MoE (mixture of experts) orientado a generacion de texto en ingles, cuya principal modificacion respecto al original es la eliminacion de mecanismos de rechazo (refusal edit), realizada por AtomicChat, junto con su cuantizacion posterior a formato GGUF.

El repositorio `aimlapi/Inkling-2-Mini-Uncensored` actua unicamente como ficha de referencia: no contiene pesos. Segun la model card, AI/ML API dejo de ofrecer este modelo y redirige a la descarga desde `AtomicChat/Inkling-2-Mini-Uncensored-GGUF`, donde el archivo `AD-Q4_K` ocupa 16,5 GB. La licencia es Apache 2.0, heredada del modelo original.

Su relevancia actual es limitada pero concreta: sirve como punto de entrada documentado a la version sin rechazos del modelo, util para quienes necesitan ejecutar localmente una variante desinhibida de Inkling 2 Mini con cuantizacion GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); detalles adicionales no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye `AD-Q4_K`, 16,5 GB); otras no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos alojados en `AtomicChat/Inkling-2-Mini-Uncensored-GGUF`; este repositorio no contiene pesos) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo utiliza una arquitectura MoE (etiqueta `moe` en la model card), pero no se detallan el numero de parametros totales ni activos, la dimension de la ventana de contexto ni la composicion del dataset de entrenamiento.

Respecto al proceso de entrenamiento, la model card indica que Thinking Machines desarrollo el modelo base y que AtomicChat realizo la edicion de rechazo (refusal edit, orientada a reducir la tasa de respuestas negativas) y la cuantizacion a GGUF. No se documenta si hubo fases de RLHF, DPO u otros metodos de alineacion, ni el volumen de tokens empleado. La licencia Apache 2.0 se mantiene identica a la del modelo original.

## Capacidades

- Generacion de texto en ingles.
- Comportamiento sin rechazos (uncensored) tras la edicion realizada por AtomicChat: reduce la probabilidad de respuestas de negativa ante solicitudes que un modelo alineado rechazaria.
- Ejecucion local mediante el formato GGUF, compatible con runtimes basados en llama.cpp.
- No hay datos disponibles sobre soporte de tool calling / function calling.
- No hay datos disponibles sobre capacidades de agente o razonamiento multietapa.
- No hay datos disponibles sobre modo de razonamiento (thinking), vision, audio ni otras modalidades.

## Casos de uso

- **Investigacion sobre alineacion y rechazo**: permite comparar el comportamiento del modelo base frente a la variante con refusal edit en prompts controlados, observando la tasa de rechazo y los cambios en la distribucion de respuestas.
- **Generacion de texto creativo sin filtros**: escritura de ficcion, guiones o dialogos donde las restricciones de alineacion del modelo original limitarian el contenido; el formato GGUF facilita ejecutarlo en local.
- **Despliegue local en entornos aislados**: al no depender de una API (AI/ML API ya no lo ofrece), el modelo se ejecuta en infraestructura propia con llama.cpp o runtimes compatibles con GGUF, lo que resulta adecuado para entornos air-gapped.
- **Pruebas de robustez y red-teaming**: util como modelo objetivo en evaluaciones de seguridad para medir la eficacia de las barreras de un modelo sin censura frente a prompts adversarios.
- **Evaluacion de cuantizacion**: el archivo `AD-Q4_K` (16,5 GB) permite medir el impacto de la cuantizacion Q4_K en calidad frente al formato sin cuantizar, si estuviera disponible.
- **Base para ajuste fino en ingles**: su licencia Apache 2.0 permite uso comercial y derivados, por lo que puede servir como punto de partida para fine-tuning en dominios especificos que requieran menor rechazo de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el archivo `AD-Q4_K` ocupa 16,5 GB, por lo que se necesita al menos en torno a 17-20 GB de VRAM para cargarlo completo en GPU (estimacion basada en el tamano del archivo; no confirmada por el autor).
- **GPU recomendadas**: no disponibles en la informacion proporcionada. Por el tamano del archivo, encaja en GPUs con 24 GB o mas (por ejemplo, RTX 4090, A10, L4) y en GPUs de centro de datos (A100, H100).
- **Consumer GPU**: con 16,5 GB de peso, no cabe en GPUs de 8-12 GB en la cuantizacion indicada; en 16 GB depende del overhead del runtime (no confirmado). Si cabe en GPUs consumer de 24 GB.
- **Opciones de despliegue**: llama.cpp y runtimes compatibles con GGUF; no hay informacion sobre soporte en vLLM, TGI u Ollama.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (esta ficha) | MoE; totales no disponibles | no disponible | sin benchmarks publicados | Apache 2.0 | pesos solo en `AtomicChat/Inkling-2-Mini-Uncensored-GGUF` |
| Inkling 2 Mini (original, Thinking Machines) | no disponible | no disponible | no disponible | Apache 2.0 (segun la model card) | no disponible |
| Alternativas uncensored de categoria similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- **El repositorio no contiene pesos**: `aimlapi/Inkling-2-Mini-Uncensored` es solo una ficha; los pesos deben descargarse de `AtomicChat/Inkling-2-Mini-Uncensored-GGUF`.
- **Modelo descontinuado en API**: AI/ML API ya no ofrece este modelo, de modo que no hay un endpoint gestionado asociado.
- **Ausencia de mecanismos de rechazo**: al ser una edicion uncensored, el modelo puede generar contenido inapropiado, danino o ilegal ante determinadas solicitudes; no debe exponerse sin filtros intermedios en aplicaciones de cara al publico.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad; al tratarse de un modelo base editado, cabe esperar alucinaciones como en cualquier LLM sin datos de verificacion.
- **Solo ingles**: la unica lengua soportada documentada es el ingles.
- **Contexto desconocido**: no se especifica la longitud de ventana, lo que impide planificar aplicaciones que dependan de contexto largo.
- **Licencia y datos de entrenamiento**: aunque la licencia es Apache 2.0 (permite uso comercial), no se documenta la composicion del dataset de entrenamiento, lo que limita las garantias habituales de due diligence en produccion.
- **Sin puentes de cuantizacion documentados**: solo se cita `AD-Q4_K`; no se conocen otros niveles de cuantizacion disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aimlapi/Inkling-2-Mini-Uncensored
- Pesos GGUF (modelo base indicado): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Alternativas de API sin censura de AI/ML API: https://aimlapi.com/uncensored-ai?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_inkling_2_mini_uncensored
