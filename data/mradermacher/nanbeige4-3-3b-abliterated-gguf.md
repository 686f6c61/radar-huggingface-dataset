# mradermacher/Nanbeige4.3-3B-Abliterated-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-GGUF es una cuantizacion estatica en formato GGUF del modelo Nanbeige4.3-3B-Abliterated, publicado por el usuario mradermacher en Hugging Face. Se trata de un derivado de la familia Nanbeige 4.3 de 3.000 millones de parametros, sobre el que se ha aplicado una intervencion de tipo "abliteration", una tecnica de modificacion de pesos orientada a eliminar o atenuar los mecanismos de rechazo aprendidos durante el alineamiento. El resultado es un modelo que responde con menos restricciones conductuales que el original.

El repositorio unicamente contiene los pesos cuantizados en GGUF generados con llama.cpp, sin model card descriptiva, sin documentacion de la arquitectura subyacente y sin datos de evaluacion. La informacion disponible se limita a la lista de cuantizaciones incluidas y a la referencia al modelo base del que derivan.

Por su tamano (3B) y su empaquetado en GGUF, el interes practico esta en la ejecucion local en hardware de consumo mediante llama.cpp u Ollama. No obstante, al carecer de licencia declarada, de idiomas documentados y de benchmarks, su evaluacion rigurosa para produccion exige consultar directamente el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Nanbeige 4.3, transformer; sin confirmar en la informacion proporcionada) |
| Parametros totales | 3B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no incluidos en este repositorio) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineamiento (RLHF, DPO u otras) del modelo base Nanbeige4.3-3B. El nombre indica una variante de 3.000 millones de parametros de la familia Nanbeige 4.3, presumiblemente un transformer decoder-only, pero este dato no aparece confirmado en la informacion proporcionada.

La unica transformacion documentada es la "abliteration" aplicada por el autor del modelo base (alfiwillianz), seguida de la conversion a GGUF y la cuantizacion estatica realizada por mradermacher. Las etiquetas de metadatos del repositorio indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere una conversion desde pesos en formato Hugging Face seguida de cuantizacion con la herramienta de llama.cpp. No se detalla la metodologia exacta de la abliteration (direccion de rechazo eliminada, capas afectadas, etc.).

## Capacidades

- Generacion de texto autoregresiva en el idioma o idiomas que soporte el modelo base (no documentados).
- Razonamiento y respuesta conversacional multi-turno, sujeto a la ventana de contexto del modelo original (no disponible).
- Presunta atenuacion de rechazos por la abliteration, lo que amplia el rango de respuestas pero no garantiza correccion ni seguridad.
- Soporte de tool calling, function calling o modo thinking: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Experimentacion local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de 3B en GPUs con 4-6 GB de VRAM o incluso en CPU, util para prototipado rapido con llama.cpp u Ollama.
- Investigacion sobre alineamiento y abliteration: el modelo sirve como objeto de estudio para comparar el comportamiento del original frente a la variante modificada en tareas de rechazo y sesgo.
- Generacion de texto creativo sin filtros estrictos: escritura de ficcion o guiones donde los rechazos del modelo base resultan un obstaculo, asumiendo la responsabilidad de revision humana.
- Pruebas de pipelines de cuantizacion: util para validar la calidad de distintos niveles de cuantizacion (Q2_K frente a Q8_0) sobre un mismo modelo base.
- Despliegue en entornos sin conectividad: al ser GGUF, puede ejecutarse en dispositivos aislados o de bajos recursos donde no es viable un modelo mayor.
- Evaluacion comparativa de derivados comunitarios: sirve para medir la deriva de comportamiento entre un modelo original y sus variantes no oficiales antes de adoptar uno en un proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en Q2_K, 2-2,5 GB en Q4_K_M, 3-3,5 GB en Q8_0 y en torno a 6 GB en F16 (estimaciones orientativas para 3B de parametros; no confirmadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060, RTX 4090 o superiores para cuantizaciones altas; cualquier GPU con 4 GB o mas para Q4_K_M.
- Cabe en GPU de consumo: si, practicamente en toda la gama actual, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-GGUF | 3B | no disponible | no disponible | GGUF | Derivado abliterado, sin benchmarks |
| Nanbeige4.3-3B (original) | 3B | no disponible | no disponible | safetensors (presumible) | Modelo base con alineamiento intacto |
| Qwen2.5-3B-Instruct | 3B | 32K (tipico) | Apache 2.0 (segun version) | safetensors, GGUF | Referencia consolidada de la categoria 3B |
| Llama-3.2-3B-Instruct | 3B | 128K | Llama 3.2 Community License | safetensors, GGUF | Alternativa con licencia restrictiva para grandes volumenes |

La comparativa con Qwen2.5-3B y Llama-3.2-3B se ofrece como referencia de categoria; los datos de contexto y licencia de esos modelos deben verificarse en sus repositorios oficiales, ya que no forman parte de la informacion proporcionada sobre este modelo.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir permiso para uso comercial ni para redistribucion; es imprescindible contactar con el autor o consultar el modelo base.
- La abliteration elimina o atenua los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin advertencia.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de la calidad del modelo tras la cuantizacion ni tras la modificacion de pesos.
- La cuantizacion a niveles bajos (Q2_K, Q3_K_S) degrada la coherencia y la fidelidad de las respuestas; para uso serio conviene Q4_K_M o superior.
- Riesgo de alucinacion inherente a los modelos de 3B, agravado por la falta de documentacion sobre el entrenamiento.
- Idiomas y contexto no documentados: no se puede garantizar un comportamiento correcto en castellano ni en conversaciones largas.
- Modelo de fecha futura en los metadatos (creado en 2026): conviene verificar la integridad del repositorio y la procedencia de los pesos antes de usarlo.
- No hay garantia de que el proceso de abliteration no haya degradado otras capacidades (razonamiento, codigo, matematicas).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-GGUF
- Modelo base referenciado: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
