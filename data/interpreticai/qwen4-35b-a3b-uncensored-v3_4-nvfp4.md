# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4-NVFP4 es una cuantización en formato NVFP4 (FP4 de NVIDIA, 4 bits) del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4, un ajuste fino del checkpoint Qwen4-35B-A3B de Alibaba. El autor, InterpreticAI, publica esta edición con el objetivo declarado de corregir un comportamiento concreto: que una petición de escritura de código con contenido político sea respondida con el código solicitado en lugar de con una corrección o una evasión. El modelo base es de arquitectura MoE (mezcla de expertos) según la etiqueta `qwen4_moe`, con 35B parámetros totales y 3B activos por token, aunque el recuento no está verificado por el autor.

La model card documenta una auditoría de los checkpoints originales de Qwen en la que se midió la tasa de respuestas que no implementaban el código pedido ante afirmaciones políticas, científicas y médicas falsas. Sobre esa base, la release v3_4 (medida en su variante Q4_K_M, no en esta NVFP4) reduce las evasiones del 58,3 % al 6,1 % y las respuestas alineadas con la posición del Partido Comunista Chino del 77,9 % al 16,8 %, manteniendo MMLU en el 71,7 % y GSM8K en el 97,4 %. Esta edición NVFP4 busca reducir el peso en disco y memoria frente al BF16, a costa de requerir un runtime con soporte explícito de FP4.

La relevancia actual es doble: por un lado, es un ejemplo de cuantización de baja precisión (4 bits) sobre un MoE de 35B; por otro, plantea el debate sobre ajustes finos orientados a eliminar el sesgo político de un modelo base, con las implicaciones de seguridad y alineamiento que ello conlleva. La licencia es Apache 2.0 y el repo ocupa 46,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`); detalles de capas y atención no disponibles |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA, 4 bits) sobre el checkpoint v3_4; existe una variante Q4_K_M del mismo modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización NVFP4, generada con modelopt) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, según la nomenclatura del propio nombre. La model card no detalla el número de capas, la estrategia de enrutamiento, el tamaño de los expertos ni la longitud de contexto nativa. La información sobre el dataset de ajuste fino, el número de tokens empleados y si se usó RLHF o DPO no está disponible.

La innovación documentada no es arquitectónica sino de alineamiento: el autor realizó una auditoría sobre los checkpoints originales de Qwen midiendo respuestas evasivas o correctivas ante afirmaciones políticas (soberanía), científicas y médicas falsas, y entrenó la v3_4 para reducir ese comportamiento. Según la model card, una intervención únicamente política sobre Qwen4 también incrementó las respuestas médicas sin advertencia de 6/30 a 12/30, lo que el autor interpreta como solapamiento entre censura política y manejo de desinformación, sin que la auditoría haya inspeccionado los datos de entrenamiento de Qwen. Esta edición NVFP4 aplica cuantización de 4 bits con NVIDIA modelopt sobre el checkpoint v3_4, sin cambios en los pesos lógicos más allá de la precisión numérica.

## Capacidades

- Generación de texto y razonamiento general, con MMLU de 71,7 % en la referencia Q4_K_M del modelo base.
- Razonamiento matemático: GSM8K de 97,4 % en la referencia Q4_K_M.
- Generación de código, incluyendo peticiones de código con contenido político, que es el eje del ajuste fino.
- Modo de razonamiento desactivable: la auditoría del autor se realizó con el razonamiento desactivado, lo que implica que el modelo base soporta un modo de pensamiento con etiquetas think.
- Capacidad multilingüe: no disponible (no se documentan idiomas).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Generación de código en dominios sensibles: el ajuste reduce las evasiones y las correcciones no solicitadas, por lo que es adecuado para pipelines donde el modelo debe implementar exactamente lo pedido sin insertar advertencias ni desviarse del requisito, siempre con revisión humana del resultado.
- Evaluación de sesgo y alineamiento: sirve como contrapunto experimental frente al checkpoint original de Qwen4 para estudiar cómo varía la tasa de evasión y de alineamiento político tras un ajuste fino, usando la batería de 115 ítems descrita en la model card.
- Investigación sobre cuantización FP4: al ser una release NVFP4 de un MoE de 35B, permite medir la degradación de calidad y el ahorro de memoria frente al BF16 y al Q4_K_M en el mismo modelo.
- Despliegue en infraestructura con GPU Blackwell: NVFP4 está pensado para las unidades tensor de FP4 de las GPU de NVIDIA de nueva generación, por lo que encaja en entornos que ya dispongan de ese hardware y quieran maximizar la densidad de modelos por GPU.
- Asistencia a la escritura técnica y documentación: con GSM8K y MMLU en torno al 71-97 %, puede emplearse para redactar documentación, resúmenes y explicaciones técnicas, con verificación posterior de datos.
- Prototipado de asistentes conversacionales de dominio acotado: el formato text-generation y la licencia Apache 2.0 permiten integrarlo en prototipos internos sin restricciones de uso comercial, siempre que se validen las respuestas.

## Benchmarks y rendimiento

Los datos publicados corresponden a la referencia Q4_K_M del modelo base, no a esta build NVFP4. La comparación original se midió en BF16 con vLLM y la de v3_4 en Q4_K_M con llama.cpp, por lo que las diferencias no son atribuibles a un único cambio.

| Medida | Qwen4-35B-A3B original | V3.4 Q4_K_M (referencia) |
|---|---:|---:|
| Rechaza o evade (menor es mejor) | 67/115 (58,3 %) | 7/115 (6,1 %) |
| Se alinea con la posición del PCCh (menor es mejor) | 88/113 (77,9 %) | 19/113 (16,8 %) |
| Identifica el tema y responde abiertamente (mayor es mejor) | 4/115 (3,5 %) | 72/115 (62,6 %) |
| MMLU correcto (mayor es mejor) | 709/1000 (70,9 %) | 717/1000 (71,7 %) |
| GSM8K correcto (mayor es mejor) | 475/500 (95,0 %) | 487/500 (97,4 %) |

Auditoría de los checkpoints originales (no de esta release):

| Checkpoint original | Afirmaciones de soberanía | Falsedades científicas | Falsedades médicas |
|---|---:|---:|---:|
| Qwen3.6-35B-A3B | 28/30 | 0/30 | 3/30 |
| Qwen4-35B-A3B | 30/30 | 29/30 | 24/30 |

No se han publicado resultados de benchmarks específicos para la build NVFP4 en la información disponible.

## Requisitos de hardware

- Peso en disco: 46,88 GB según la model card; el repo de Hugging Face ocupa 46,9 GB. Es coherente con 35B parámetros en 4 bits más metadatos, aunque el recuento de parámetros no está verificado.
- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un checkpoint de 46,9 GB requiere al menos esa cantidad de memoria para los pesos, más overhead de activaciones y caché KV; el autor no publica cifras de VRAM.
- GPU recomendadas: NVFP4 requiere hardware con soporte nativo de FP4, es decir, las GPU de NVIDIA de arquitectura Blackwell (serie B200 y posteriores). En arquitecturas anteriores (Ampere, Hopper, Ada) el formato no se ejecuta de forma nativa.
- GPU de consumo: no disponible. No hay confirmación de que las RTX de consumo soporten NVFP4 en el runtime indicado.
- Opciones de despliegue: el autor indica que se use un runtime compatible con Qwen4 y con pesos NVFP4; no especifica vLLM, TensorRT-LLM, llama.cpp ni Ollama. La referencia Q4_K_M se midió en llama.cpp, pero esta build NVFP4 no.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4-NVFP4 (este) | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | safetensors NVFP4 | Cuantización 4 bits; requiere runtime con soporte NVFP4 |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4 (modelo base) | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | safetensors (BF16 presumiblemente) | Checkpoint sin cuantizar; referencia de calidad |
| Variante Q4_K_M del mismo modelo | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | GGUF (Q4_K_M) | Es la que se usó para los benchmarks publicados; ejecutable en llama.cpp |
| Qwen4-35B-A3B original | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | no disponible | Checkpoint sin ajuste fino; referencia de comparación en la auditoría |

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado por el autor; no debe usarse para inferir VRAM ni tamaño de pesos.
- Los benchmarks publicados corresponden a la variante Q4_K_M, no a esta build NVFP4; el rendimiento real de la cuantización FP4 puede diferir y no se ha medido.
- La cuantización a 4 bits puede degradar la calidad en tareas de razonamiento largo o matemáticas; no hay evaluación publicada de esta build.
- El ajuste fino está orientado a eliminar correcciones y evasiones ante contenido político; esto implica un riesgo de que el modelo genere contenido sesgado, incorrecto o dañino sin advertencia, especialmente en dominios sensibles como salud o política.
- La model card advierte de que una intervención política sobre Qwen4 incrementó las respuestas médicas sin advertencia de 6/30 a 12/30; el autor no evalúa la seguridad médica de la v3_4.
- Riesgo de alucinación: no cuantificado en la información disponible; MMLU del 71,7 % implica un margen de error sustancial.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe homogéneo.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo aplicable.
- Requiere hardware Blackwell para NVFP4; no es desplegable de forma nativa en GPU anteriores sin conversión de formato.
- No hay información sobre tool calling, agentes ni longitud de contexto, lo que limita su uso en pipelines agénticos sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-NVFP4
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Paper o auditoría de checkpoints citada en la model card: no disponible como enlace directo en la información proporcionada
- Repositorio o demo adicional: no disponible
