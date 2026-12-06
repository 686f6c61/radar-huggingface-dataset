# chenyumo/MoziAier-35B-A3B-MOE

## Resumen

MoziAier-35B V4.0 es una distribución cuantizada y empaquetada del modelo Qwen4-35B-A3B, un MoE de Alibaba Qwen con 35.000 millones de parámetros totales, 3.000 millones activos por token y 256 expertos. El autor, chenyumo (bajo la marca MoziAier), no entrena pesos nuevos: aplica una cuantización híbrida por niveles guiada por calibración imatrix y añade una capa de protocolo en la plantilla de chat. El objetivo es hacer viable un MoE de clase 35B en una única GPU de consumo.

La propuesta central es de ingeniería de despliegue: un archivo GGUF de 24,68 GiB que carga con 16,49-16,64 GiB de VRAM y mantiene el resto de los pesos en memoria del sistema, de modo que una GPU de 20 GB ejecuta contexto de 500K a velocidad completa. La base soporta hasta 1M de tokens de forma nativa, con 256K como valor de fábrica, y se ha medido 512K sin OOM. Incluye proyector de visión y decodificación especulativa MTP integrada y activada por defecto.

Es relevante ahora porque demuestra una ruta práctica para servir modelos MoE grandes con contexto muy largo en hardware asequible, a costa de un diseño de memoria híbrida VRAM/RAM. La licencia declarada es "other", aunque la model card afirma que la base Qwen4-35B-A3B es Apache-2.0 y que este build es igualmente libre para uso comercial; conviene verificar esa afirmación en la fuente original antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con decodificación especulativa MTP |
| Parametros totales | 56.376.690.560 según safetensors del repo; la model card declara 35B totales y 256 expertos |
| Parametros activos | 3B por token (según model card) |
| Longitud de contexto | 1M nativo; 256K por defecto; 512K medido; 500K-1M con 32 GB combinados VRAM+RAM |
| Tipos de cuantizacion | Cuantización híbrida por niveles (MoziSmartBit) guiada por imatrix; KV cache en q4_0 |
| Idiomas soportados | en, zh (cobertura multilingüe adicional heredada de la base, no evaluada por el autor) |
| Licencia | other (la model card afirma uso comercial libre; base declarada Apache-2.0) |
| Formato de pesos | GGUF (librería llama-cpp); repo de 104,7 GB con múltiples archivos |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos: 256 expertos con enrutamiento disperso y 3B de parámetros activos por token sobre 35B totales. Sobre esa base, el autor no realiza entrenamiento: los pesos son PTQ puro (post-training quantization) con precisión diferenciada según la sensibilidad de cada tensor, calibrada con imatrix. El comportamiento de protocolo (razonamiento en siete dimensiones, recuperación activa, autocorrección Loop) no está en los pesos, sino codificado en la plantilla de chat embebida en el GGUF. Esto implica que las capacidades de razonamiento estructurado dependen del formateo de la conversación y no de un ajuste fino.

La innovación técnica destacable es la gestión híbrida de memoria: el motor asigna de forma adaptativa contra la VRAM libre y desborda el resto, tanto pesos como KV cache, a memoria del sistema, sin configuración manual. A ello se suma MTP (multi-token prediction) como decodificación especulativa integrada y activada por defecto en el GGUF principal, y compresión del KV cache de contexto largo en q4_0. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M de tokens nativo).
- Razonamiento estructurado mediante protocolo de tres niveles embebido en la plantilla: respuesta directa para preguntas simples, 3-5 dimensiones para análisis, siete dimensiones para tareas complejas (entender intención, recuperar información, optimizar la tarea, gestionar proceso, programar recursos, evaluar impacto y riesgo, verificación cruzada).
- Descomposición de tareas complejas en pasos ejecutables antes de empezar.
- Recuperación activa: ante preguntas sensibles al tiempo, declara intención de búsqueda y emite una consulta en lugar de responder desde memoria.
- Autocorrección Loop: ciclo ejecutar, evaluar, ajustar y verificar con conclusión escrita por ronda y marcador de finalización.
- Procesamiento de imagen y texto (pipeline image-text-to-text, con proyector de visión incluido).
- Capacidades multilingües limitadas a inglés y chino según la model card, con cobertura adicional no evaluada.
- Decodificación especulativa MTP para acelerar la generación.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente autónomo más allá del protocolo de recuperación descrito.

## Casos de uso

- Análisis de documentación extensa en local: con 256K-512K de contexto efectivo se puede cargar un repositorio de contratos, informes o expedientes completo y hacer preguntas cruzadas sin trocear el material, algo inviable en modelos de 8K-32K.
- Asistente de soporte técnico con base de conocimiento larga: el contexto amplio permite incluir manuales y FAQ enteros; el protocolo de recuperación activa ayuda a señalar cuándo falta información actualizada.
- Procesamiento de imágenes con texto asociado: el proyector de visión permite tareas de image-text-to-text como descripción de capturas, extracción de datos de documentos escaneados o preguntas sobre diagramas.
- Despliegue en estación de trabajo con una sola GPU de 20 GB: equipos con RTX 4090 o similar pueden servir el modelo con contexto largo sin clúster, usando el desbordamiento a RAM del sistema.
- Razonamiento estructurado sobre tareas de planificación: la descomposición multi-etapa y el ciclo Loop encajan en generación de planes de proyecto, análisis de riesgos o revisiones por etapas donde se exige una conclusión verificable por ronda.
- Prototipado de agentes con autocorrección: el marcador de finalización y las rondas ejecutar-evaluar-ajustar-verificar permiten construir bucles de agente sencillos sobre la plantilla, sin orquestador externo complejo.
- Evaluación comparativa de cuantizaciones: al ser un build PTQ con imatrix, sirve para medir la degradación de un MoE de 35B al comprimirlo para consumo, frente a pesos completos en BF16.

## Benchmarks y rendimiento

La model card únicamente reporta una métrica propia del protocolo: 92% de acierto en un conjunto de 120 preguntas de tipificación de tareas. No se publican resultados de MMLU, HumanEval, GSM8K ni comparativas estándar en la información disponible.

| Metrica | Resultado |
|---|---|
| Protocolo de tipificación (120 preguntas, autor) | 92% |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Contexto medido | 512K tokens (n_ctx_slot = 524288) sin OOM |

## Requisitos de hardware

- VRAM: 16,49-16,64 GiB a 256K de contexto; 17,99 GiB instantáneos a 512K (24,68 GiB de modelo más ~5,8 GiB de KV cache estimados, ~30 GiB de demanda total).
- Memoria del sistema: ~11,5 GiB de pesos residentes en RAM en el escenario de 20 GB de VRAM; con 32 GB combinados se alcanza 500K-1M.
- GPU recomendadas: una GPU de 20 GB es el mínimo práctico declarado; 32 GB o más da margen pero no es requisito. Modelos concretos como RTX 4090, A100 o H100 no se detallan en la información disponible.
- Cabe en GPU de consumo: sí, según el autor, en tarjetas de 20 GB con desbordamiento a RAM del sistema.
- Opciones de despliegue: llama.cpp (librería declarada) y, por formato GGUF, compatible con el ecosistema llama.cpp; vLLM, TGI u Ollama no se mencionan explícitamente.
- Latencia y throughput: no se publican cifras de tokens por segundo; solo se afirma "velocidad completa" a 500K en 20 GB y que MTP está activado por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoziAier-35B-A3B V4.0 | 35B totales / 3B activos (MoE) | 1M nativo, 256K por defecto | other (uso comercial declarado) | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | 1M nativo | Apache-2.0 según la model card | Pesos originales de Alibaba Qwen |
| Alternativas de 30-35B densas o MoE de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

La comparación directa más útil es contra la base Qwen4-35B-A3B: mismos pesos en origen, pero este build añade cuantización híbrida, MTP integrada y plantilla de protocolo, a cambio de una licencia "other" que requiere verificación. No se dispone de datos de benchmarks para comparar rendimiento real frente a la base ni frente a otros modelos de la categoría.

## Limitaciones y advertencias

- Licencia "other": la model card afirma uso comercial libre y base Apache-2.0, pero la etiqueta oficial de Hugging Face es "other"; hay que revisar los términos reales antes de integrar en producto.
- El protocolo de razonamiento no está entrenado en los pesos: vive en la plantilla de chat. Cambiar de plantilla, usar otro runtime o reformatear mensajes puede desactivar el comportamiento y degradar la calidad.
- El 92% reportado es una métrica propia sobre 120 preguntas del autor, no un benchmark independiente ni comparable con evaluaciones estándar.
- Contexto de 1M no verificado: el autor indica que 512K está medido y que 1M es el techo nativo no probado.
- Idiomas: solo inglés y chino documentados; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Riesgo de alucinación: el protocolo de recuperación activa mitiga parcialmente preguntas sensibles al tiempo, pero no garantiza veracidad; el modelo puede emitir consultas sin ejecutarlas.
- Cuantización agresiva: la compresión por niveles y el KV cache en q4_0 introducen pérdida de precisión no cuantificada en benchmarks públicos.
- Dependencia de memoria del sistema: el rendimiento depende del ancho de banda RAM al desbordar pesos; configuraciones con RAM lenta pueden degradar la latencia de forma notable.
- Autor único y proyecto reciente: sin gobernanza corporativa, soporte ni historial de mantenimiento a largo plazo.
- No se documentan salvaguardas, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenyumo/MoziAier-35B-A3B-MOE
- Model card en español (referenciada): V4.0/README.es.md dentro del repositorio
- Repositorio de la base Qwen4-35B-A3B: no disponible en la información proporcionada
- Paper, blog o demo oficial: no disponible en la información proporcionada
