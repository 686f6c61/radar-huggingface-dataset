# hif1000/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es una publicación de cuantizaciones GGUF del modelo Muse-Glimmer 1.5 en su variante de 30B, subida por el usuario hif1000 a Hugging Face. El repositorio contiene únicamente artefactos de cuantización (formato GGUF) orientados a inferencia local con motores como llama.cpp, Ollama o LM Studio; no incluye pesos en safetensors ni documentación del modelo base.

Los metadatos del Hub declaran 27.862.491.776 parámetros en los pesos completos (aproximadamente 27,86 mil millones, coherente con la denominación comercial "30B") y un tamaño de repositorio de 118,1 GB, repartido entre múltiples ficheros de cuantización que van desde 11,585 GiB hasta 27,579 GiB según la tabla incluida en la model card.

Su relevancia es práctica: la model card aporta una comparativa cuantitativa de divergencia KL frente a tamaño para dos familias de cuantización (SQ, presumiblemente "static/self-calibrated quantization" del autor, y UD, la familia Unsloth Dynamic), lo que permite elegir un fichero con un compromiso medido entre calidad y huella en disco. No hay información publicada sobre arquitectura, licencia, idiomas ni benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.862.491.776 (según metadatos del Hub; modelo etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: SQ2_K_XL, SQ3_K_XL, SQ4_K_XL, SQ5_K_XL, SQ6_K_XL, SQ8; UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_XL (outlier), UD-Q5_K_XL, UD-Q6_K_XL, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); no se publican pesos en safetensors en este repositorio |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (transformer, MoE, híbrida u otra), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card de este repositorio se limita a documentar el proceso de cuantización y sus métricas de fidelidad.

El único dato técnico relevante es la tabla de calidad de cuantización, que mide la divergencia KL respecto al modelo original para cada fichero: SQ2_K_XL alcanza KL 0,035780 con 11,836 GiB, mientras que su equivalente UD-Q2_K_XL registra KL 0,059732 con 11,585 GiB. En el extremo alto, SQ8 obtiene KL 0,000816 con 26,124 GiB frente a Q8_0 con KL 0,000896 y 27,579 GiB. En el nivel de 4 bits la diferencia es especialmente marcada: SQ4_K_XL (14,775 GiB, KL 0,016058) frente a UD-Q4_K_XL con outlier (14,609 GiB, KL 0,054126). En 5 y 6 bits las divergencias convergen (KL 0,002848–0,003960 en 5 bits; 0,001025–0,001361 en 6 bits).

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del Hub indica que el modelo está preparado para diálogo, aunque no se detallan plantillas de chat ni formato de prompt.
- Inferencia compatible con endpoints: la etiqueta "endpoints_compatible" sugiere que el repositorio puede servirse mediante la infraestructura de endpoints de Hugging Face.
- Despliegue en cuantización mixta: los ficheros K-quant permiten ejecutar el modelo en equipos con memoria limitada, aunque no se confirman capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo.
- No se documentan modos especiales (modo de razonamiento, visión, audio) ni etiquetas de razonamiento tipo think.

## Casos de uso

- Ejecución local en estación de trabajo: descargar SQ4_K_XL (14,775 GiB) y cargarlo con llama.cpp u Ollama para disponer de un asistente conversacional de ~28B parámetros sin depender de la nube; el KL de 0,016058 indica una degradación moderada respecto al original.
- Servicio en servidor con una sola GPU: usar SQ8 (26,124 GiB) o Q8_0 (27,579 GiB) sobre una GPU de 40–48 GB para obtener prácticamente la fidelidad del modelo base (KL inferior a 0,001) en tareas de generación.
- Despliegue en portátil o Mac con memoria unificada: seleccionar SQ3_K_XL (13,387 GiB, KL 0,021226) o SQ2_K_XL (11,836 GiB, KL 0,035780) para integrar el modelo en un flujo de trabajo conversacional con 16 GB de RAM/VRAM.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir en producción el impacto real de cada nivel de cuantización, ya que incluye dos familias con métricas KL publicadas para el mismo modelo base.
- Backend de endpoints gestionados: aprovechar la etiqueta endpoints_compatible para publicar el modelo a través de la infraestructura de inferencia de Hugging Face sin gestionar servidores propios.
- Prototipado de asistentes conversacionales: servir el fichero de 4 bits mediante una API compatible con OpenAI en llama.cpp o vLLM con GGUF, y validar el comportamiento conversacional antes de comprometer hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La única métrica de calidad disponible es la divergencia KL de cada cuantización respecto al modelo original, recogida en la tabla siguiente tal como figura en la model card:

| Quant (SQ) | Tamano (GiB) | KL ↓ | Quant (Unsloth) | Tamano (GiB) | KL ↓ |
|---|---:|---:|---|---:|---:|
| SQ2_K_XL | 11,836 | 0,035780 | UD-Q2_K_XL | 11,585 | 0,059732 |
| SQ3_K_XL | 13,387 | 0,021226 | UD-Q3_K_XL | 13,146 | 0,032171 |
| SQ4_K_XL | 14,775 | 0,016058 | UD-Q4_K_XL (outlier) | 14,609 | 0,054126 |
| SQ5_K_XL | 20,180 | 0,002848 | UD-Q5_K_XL | 20,281 | 0,003960 |
| SQ6_K_XL | 23,694 | 0,001025 | UD-Q6_K_XL | 24,443 | 0,001361 |
| SQ8 | 26,124 | 0,000816 | Q8_0 | 27,579 | 0,000896 |

## Requisitos de hardware

- VRAM estimada (inferencia, con overhead de contexto KV): aproximadamente 12–13 GB para SQ2_K_XL, 14–15 GB para SQ3_K_XL, 15–16 GB para SQ4_K_XL, 21–22 GB para SQ5_K_XL, 25–26 GB para SQ6_K_XL y 28–29 GB para SQ8/Q8_0.
- GPU recomendadas: una sola GPU de 24 GB (RTX 4090, RTX 3090, A10G, L4) cubre hasta SQ5_K_XL; para SQ6_K_XL y Q8_0 conviene A6000/A40 (48 GB), L40S, A100 40/80 GB o H100.
- Consumer GPU: cabe en RTX 4090/3090 (24 GB) en todas las cuantizaciones hasta SQ5_K_XL; en tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4080) entran SQ2_K_XL y SQ3_K_XL con contexto reducido; en GPUs de 12 GB solo caben las variantes de 2–3 bits con contexto muy limitado o con offload parcial a RAM.
- Mac con memoria unificada: 16 GB permiten SQ2_K_XL/SQ3_K_XL; 24–32 GB permiten SQ4_K_XL y SQ5_K_XL.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, koboldcpp y, para GGUF, vLLM con soporte de este formato en versiones recientes. La etiqueta endpoints_compatible indica compatibilidad con la infraestructura de endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (este repo) | 27.862.491.776 | no disponible | GGUF (12 variantes) | no disponible | Tabla KL publicada frente a familia UD |
| Muse-Glimmer-1.5-30B (pesos originales) | presumiblemente idéntico | no disponible | no disponible | no disponible | No referenciado en la información disponible |
| Cuantizaciones UD-Q*_K_XL de Unsloth | no disponible | no disponible | GGUF | no disponible | Comparadas en la propia tabla: mayor KL a igual tamaño en 2, 3 y 4 bits |
| Alternativas de 30B en GGUF de otros autores | no disponible | no disponible | GGUF | no disponible | No se dispone de datos para comparar |

No se dispone de información suficiente para establecer una comparativa con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse el repositorio del modelo base antes de cualquier despliegue en producción.
- Idiomas no disponibles: no se puede confirmar el soporte de castellano ni de otros idiomas.
- Contexto no disponible: se desconoce la longitud máxima de ventana, lo que impide planificar casos de uso con prompts largos.
- Cuantizaciones de 2 y 3 bits: los valores KL de 0,035780 y 0,021226 en SQ2_K_XL y SQ3_K_XL implican una divergencia perceptible respecto al modelo original; no son adecuadas para tareas sensibles a la precisión.
- El modelo base no está documentado en este repositorio: no se dispone de información sobre sesgos, riesgo de alucinación, datos de entrenamiento ni alineación.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación independiente de los ficheros publicados.
- Tamaño del repositorio de 118,1 GB: la descarga completa requiere espacio en disco considerable; conviene bajar solo el fichero de cuantización deseado.
- Ausencia de benchmarks de tareas: las métricas KL miden fidelidad respecto al original, no capacidad absoluta; no sustituyen a evaluaciones de MMLU, HumanEval o GSM8K.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hif1000/Muse-Glimmer-1.5-30B-GGUF
- Diagrama de la model card: muse-sq-kl-vs-size.png (incluido en el repositorio)
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
