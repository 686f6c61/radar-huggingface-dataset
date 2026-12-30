# andrewobitac/granite-4.2-3b-openvino

## Resumen

`andrewobitac/granite-4.2-3b-openvino` es una exportación a formato OpenVINO del modelo `ibm-granite/granite-4.2-3b` de IBM, publicada por un tercero (`andrewobitac`) mediante la librería `optimum-intel`. No es un modelo entrenado desde cero, sino una conversión de los pesos originales de Granite 4.2 de 3.000 millones de parámetros a un formato optimizado para inferencia en CPU y aceleradores Intel (NPU, iGPU, Arc).

El modelo base Granite 4.2 3B es un modelo de lenguaje causal con capacidades explícitas de razonamiento (modo thinking), uso de herramientas (tool calling) y conversación, con soporte para 12 idiomas. La exportación OpenVINO busca reducir la huella de memoria y mejorar la latencia en despliegues sobre hardware Intel sin GPU dedicada, algo relevante para entornos de borde, portátiles y servidores de solo CPU.

La relevancia de esta ficha es acotada: se trata de un repositorio con 0 descargas y 0 likes, creado y actualizado el 30 de diciembre de 2026, y la model card no aporta más información que el procedimiento de exportación y carga. Los datos técnicos de arquitectura, entrenamiento y benchmarks son los del modelo base, no verificados en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (a partir del modelo base Granite 4.2 3B; detalles internos no disponibles) |
| Parametros totales | 3000 M (por el identificador `3b` del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO (IR); tama\u00f1o del repositorio 3,7 GB |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna más allá de la etiqueta `transformers`/`text-generation` y de indicar que es una conversión de `ibm-granite/granite-4.2-3b`. Los tags añaden `reasoning`, `thinking` y `tool-calling`, lo que indica que el modelo base está entrenado para emitir cadenas de razonamiento mediante etiquetas think y para invocar funciones. No se detalla el número de capas, cabezas de atención, tipo de normalización ni si usa alguna variante híbrida.

Tampoco hay información sobre volumen de tokens de entrenamiento, composición del dataset, fases de ajuste supervisado, RLHF o DPO. La conversión la realizó la comunidad con `optimum-intel` a través del espacio `OpenVINO Model Export` de Hugging Face, por lo que el proceso de entrenamiento del modelo original no forma parte de este repositorio. No hay innovaciones técnicas declaradas más allá de la propia exportación OpenVINO.

## Capacidades

- Generación de texto en 12 idiomas: ingl\u00e9s, alem\u00e1n, espa\u00f1ol, franc\u00e9s, japon\u00e9s, portugu\u00e9s, \u00e1rabe, checo, italiano, coreano, neerland\u00e9s y chino.
- Modo de razonamiento (thinking), según los tags del repositorio, con cadenas de pensamiento mediadas por etiquetas think.
- Tool calling o function calling, según los tags declarados.
- Conversación multi-turno (tag `conversational`).
- Ajuste por instrucciones del modelo base para tareas de generación y asistencia general.
- Capacidades de visión, audio o multimodal: no disponibles.
- Longitud máxima de contexto y soporte multilingüe degradado por idioma: no disponible.

## Casos de uso

- Asistente conversacional en local para portátiles con CPU Intel: cargando el modelo con `OVModelForCausalLM`, se puede ofrecer un chat multi-turno sin GPU dedicada y con un peso en disco de 3,7 GB.
- Inferencia en el borde sobre aplicaciones que ya usan OpenVINO: por ejemplo, integrar el modelo en un pipeline de anotación o resumen de documentos en un servidor x86 sin GPU, aprovechando el formato IR y la compatibilidad con los runtimes de Intel.
- Agente de llamada a funciones en entornos controlados: las etiquetas `tool-calling` sugieren uso como planner que decide qué herramienta invocar, útil en automatización interna de procesos con salida estructurada.
- Razonamiento en modo thinking para asistencia técnica interna: preguntas de depuración o consultas de configuración en las que se desea verificar el hilo de razonamiento antes de dar la respuesta.
- Procesamiento multilingüe de documentos en español, inglés, alemán, francés, italiano, portugués, japonés, coreano, árabe, checo, neerlandés y chino, por ejemplo extracción de resúmenes en un CMS.
- Prototipado y evaluación de Granite 4.2 3B sin сохранять los pesos originales en transformadores: sirve como punto de comparación de rendimiento OpenVINO frente a la versión PyTorch en el mismo hardware.
- Generación de respuestas en aplicaciones con presupuesto de memoria reducido: al tratarse de un modelo de 3.000 M, puede ejecutarse en equipos con 8 GB de RAM si el formato IR se carga con cuantización disponible (la cuantización no se documenta en este repositorio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio exportado no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con la versión original en PyTorch, y el autor no declara latencia ni throughput.

## Requisitos de hardware

- VRAM o memoria: no disponible. Por tamaño de pesos (3,7 GB en el repositorio) la inferencia en CPU debería requerir al menos 6-8 GB de RAM, cifra estimada y no confirmada por el autor.
- GPU recomendadas: no disponible. Al ser OpenVINO, sería esperable compatibilidad con iGPU e Intel Arc, pero no se documenta explícitamente.
- ¿Cabe en GPU de consumo?: no confirmado. Con 3.000 M parámetros sería viable en tarjetas con 8 GB o más si se cuantiza, pero no hay datos del autor.
- Opciones de despliegue: `optimum-intel` con `OVModelForCausalLM` (mostrado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI; al ser formato OpenVINO, las rutas habituales serían OpenVINO GenAI u OpenVINO Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas frente a otros modelos del mismo tamaño (Llama 3.2 3B, Qwen2.5 3B, Gemma 3 3B, Phi-3.5 mini) ni frente a la propia versión de Granite 4.2 3B en safetensors. Lo único comparable y asociado a este repositorio es su base, `ibm-granite/granite-4.2-3b`, sobre la cual no se aportan métricas comparativas.

## Limitaciones y advertencias

- Exportación de terceros: el autor `andrewobitac` no tiene relación documentada con IBM; la fidelidad de la conversión frente al modelo base no está validada por el ecosistema Granite.
- Repositorio sin uso registrado: 0 descargas y 0 likes, creado y actualizado el mismo día en 2026; no hay historial de correcciones ni evidencia de calidad.
- Contexto máximo no documentado, por lo que el comportamiento en conversaciones largas o en tareas de recuperación no puede estimarse.
- Modo thinking: el modelo puede emitir cadenas de razonamiento; quien lo desplegue en producción debería decidir si oculta o expone las etiquetas think al usuario final.
- Riesgo de alucinación: inherente a cualquier modelo causal de este tamaño; no hay evaluaciones de veracidad publicadas.
- Idiomas: se declaran 12, pero no se aportan métricas por idioma, por lo que el rendimiento real en checo, neerlandés, árabe, coreano o japonés es desconocido.
- Licencia Apache 2.0: permite uso comercial, con obligación de conservar avisos de copyright y cambiar de licencia, sin restricciones adicionales documentadas en este repositorio.
- No se documenta cuantización, por lo que no se puede asumir el nivel de precisión efectivo (FP32, FP16, INT8, INT4) del IR cargado.
- Al tratarse de una conversión, cualquier limitación o fallo de seguridad del modelo base Granite 4.2 3B hereda en este repositorio.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/andrewobitac/granite-4.2-3b-openvino
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Librería optimum-intel: https://github.com/huggingface/optimum-intel
- Espacio de exportación OpenVINO: https://huggingface.co/spaces/echarlaix/openvino-export
