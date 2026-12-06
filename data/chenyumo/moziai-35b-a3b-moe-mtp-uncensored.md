# chenyumo/moziAI-35B-A3B-MOE-MTP-Uncensored

## Resumen

MoziAI-35B-A3B-MOE-MTP-Uncensored es una compilación cuantizada y modificada del modelo Qwen4-35B-A3B, un MoE de Alibaba Qwen con 35B parámetros totales y 3B activos por token, distribuida por el usuario chenyumo bajo la marca MoziAier (versión V4.0 de su model card). El paquete incluye una cuantización híbrida por capas propia, una capa de protocolo de razonamiento insertada en la plantilla de chat y soporte de visión, todo empaquetado en formato GGUF para llama.cpp.

La propuesta central es el despliegue local: un único archivo de 24,68 GiB que carga con unos 16,5 GiB de VRAM y el resto en memoria de sistema, permitiendo contexto largo en GPUs de consumo. El autor declara contexto nativo de 1M tokens en el modelo base, con 256K por defecto y 512K medido en pruebas propias. La model card indica que los pesos son PTQ puro sin entrenamiento adicional del protocolo, y que el comportamiento proviene de la plantilla embebida.

La relevancia actual reside en la combinación de tres factores poco habituales en un mismo artefacto: cuantización agresiva de un MoE de 35B para una sola tarjeta, contexto de cientos de miles de tokens con caché KV comprimida en q4_0, y decodificación especulativa MTP integrada y activada por defecto. No obstante, conviene tratar con cautela las cifras de rendimiento y la licencia, que el autor describe como libre para uso comercial pero que Hugging Face registra como "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B): 35B totales, 3B activos, 256 expertos |
| Parametros totales | 56.376.690.560 segun safetensors del repo; 35B segun la model card (discrepancia no aclarada) |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 1M nativo en el base; 256K por defecto; 512K medido; 500K-1M con 32 GB combinados |
| Tipos de cuantizacion | Hibrida por capas (MoziSmartBit) guiada por imatrix; KV cache en q4_0; GGUF |
| Idiomas soportados | Ingles y chino (segun tags y model card); cobertura multilingue heredada del base, no evaluada |
| Licencia | "other" en Hugging Face; el autor declara uso comercial libre con atribucion |
| Formato de pesos | GGUF (llama.cpp); repo de 104,7 GB con multiples archivos |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos, 35B parámetros totales y 3B activos por token, lo que sitúa su coste de inferencia en el orden de un modelo denso de 3B pese a la capacidad de un 35B. Sobre esa base, el autor aplica una cuantización híbrida por capas: distintos tensores reciben distinta precisión según su sensibilidad, calibrada con imatrix, de modo que el archivo final pesa 24,68 GiB con 24,02 GiB de pesos efectivos. No hay entrenamiento adicional: los pesos son post-training quantization puro.

La innovación declarada no está en los pesos sino en la plantilla de chat embebida, que implementa un protocolo de tres niveles de tipificación de tareas (razonamiento en siete dimensiones, descomposición de tareas complejas, recuperación activa para preguntas sensibles al tiempo y autocorrección en bucle "ejecutar-evaluar-ajustar-verificar"). El autor puntúa este protocolo en un 92% sobre un conjunto propio de 120 preguntas, una métrica no verificable de forma independiente. Además, el GGUF principal integra decodificación especulativa MTP activada por defecto, y el paquete incluye un proyector de visión para entrada image-text-to-text.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento estructurado mediante el protocolo de siete dimensiones embebido en la plantilla de chat, con niveles de profundidad según complejidad de la pregunta.
- Descomposición de tareas complejas en pasos ejecutables antes de responder.
- Recuperación activa: el modelo declara intención de búsqueda y emite una consulta en lugar de responder con datos de entrenamiento cuando la pregunta es sensible al tiempo.
- Autocorrección en bucle con marcador de finalización para tareas de varios pasos.
- Entrada de imagen junto a texto (pipeline image-text-to-text, con proyector de visión incluido).
- Contexto largo de hasta 512K tokens medidos, con caché KV comprimida en q4_0.
- Decodificación especulativa MTP integrada en el GGUF principal.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 256K-512K tokens de contexto, el modelo puede ingerir contratos, informes anuales o expedientes completos en una sola pasada y responder preguntas cruzadas sobre secciones distantes, sin necesidad de fragmentación ni recuperación externa.
- Asistencia técnica en local con datos sensibles: al ejecutarse en una sola GPU de consumo con pesos en GGUF, permite desplegar un asistente sobre documentación interna en entornos sin conexión, donde enviar datos a una API no es viable.
- Investigación con recuperación activa: para preguntas dependientes de información reciente, el protocolo hace que el modelo emita una consulta de búsqueda en lugar de alucinar datos desactualizados, lo que encaja en pipelines de investigación asistida donde un orquestador ejecuta esa consulta y realimenta el resultado.
- Procesamiento de imágenes con descripción textual: el proyector de visión permite extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados, combinándolo con el contexto largo para tareas de auditoría documental.
- Generación de informes estructurados: la descomposición de tareas y el bucle de autocorrección resultan adecuados para producir entregables por fases (borrador, evaluación, ajuste, verificación), por ejemplo análisis de riesgos o planes de proyecto.
- Prototipado y evaluación de modelos en estaciones de trabajo: con 16,5 GiB de VRAM a 256K, un equipo puede comparar variantes de prompt y protocolos sobre un MoE de 35B sin aprovisionar clústeres, útil para investigación aplicada y pruebas de concepto.
- Despliegue comercial de bajo coste: si se confirma la licencia declarada por el autor, el modelo puede integrarse en productos comerciales sin pago de regalías, con atribución y conservación de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta una métrica propia: 92% de acierto en un conjunto de 120 preguntas sobre su protocolo de tipificación de tareas, sin comparación con otros modelos ni detalle del método de evaluación.

| Metrica declarada | Valor | Contexto |
|---|---|---|
| Protocolo de tipificacion (conjunto propio, 120 preguntas) | 92% | Metrica interna del autor, no verificable de forma independiente |
| VRAM a 256K de contexto | 16,49-16,64 GiB | Medicion del autor |
| VRAM instantanea a 512K | 17,99 GiB | Medicion del autor, con ~5,8 GiB de KV cache estimada |
| Contexto maximo medido | 512K tokens | `n_ctx_slot = 524288`, sin OOM |

## Requisitos de hardware

- VRAM estimada: 16,49-16,64 GiB para contexto de 256K; 17,99 GiB en pico para 512K; el resto de pesos (unos 11,5 GiB) reside en memoria de sistema.
- GPU recomendadas: una GPU de 20 GB de VRAM ejecuta 500K a velocidad completa según el autor; 32 GB o más ofrece margen adicional pero no es requisito.
- GPU de consumo: el modelo está diseñado explícitamente para caber en una tarjeta de consumo de 20 GB o más; por debajo de ese umbral el derrame a memoria de sistema degradaría la latencia.
- Memoria de sistema: se necesitan al menos unos 12 GB de RAM libre para alojar los pesos no residentes en VRAM; con 32 GB combinados (VRAM + RAM) se alcanza el rango de 500K-1M.
- Opciones de despliegue: llama.cpp (librería declarada) y, por extensión del formato GGUF, servidores compatibles con llama.cpp; el tag endpoints_compatible sugiere integración con endpoints estilo OpenAI, aunque no se detalla.
- Latencia y throughput: no disponibles. El autor afirma "velocidad completa" a 500K en 20 GB, pero no publica tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|---|
| MoziAI-35B-A3B-MOE-MTP-Uncensored | 35B (56,4B segun safetensors) | 3B | 256K por defecto, 512K medido, 1M nativo | GGUF, licencia "other" con uso comercial declarado | Cuantizacion propia, protocolo embebido, vision, MTP |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M nativo | Pesos originales, Apache-2.0 segun el autor | Sin cuantizar; requiere hardware de mayor VRAM; sin protocolo ni MTP |
| Alternativas GGUF de MoE de ~30-35B | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la informacion proporcionada |

La comparación directa con otras compilaciones cuantizadas de la misma familia no está disponible en la información proporcionada; los datos de rendimiento del base frente a este build tampoco se han publicado.

## Limitaciones y advertencias

- Discrepancia de parámetros: la model card declara 35B totales y 3B activos, pero el campo de safetensors del repo indica 56.376.690.560 parámetros. La diferencia no está explicada y conviene verificarla antes de dimensionar hardware.
- Licencia ambigua: Hugging Face registra "other", mientras el autor afirma uso comercial libre con atribución. Al derivar de un base Apache-2.0, la obligación de conservar avisos de atribución persiste; conviene revisar los términos exactos antes de un despliegue comercial.
- Métricas no verificables: el 92% del protocolo procede de un conjunto propio de 120 preguntas sin metodología publicada; no debe tratarse como benchmark comparable.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de alucinación, lo que impide situar el modelo frente a alternativas.
- Contexto extremo no probado: 1M tokens es el techo nativo declarado pero no medido; 512K está medido. A contextos muy largos la calidad de recuperación de información puede degradarse y la caché KV comprimida en q4_0 introduce pérdida de precisión.
- Idiomas: solo inglés y chino están declarados; el rendimiento en castellano no se ha evaluado y probablemente sea inferior.
- El calificativo "Uncensored" del identificador sugiere un ajuste de alineación reducido; no se documenta el alcance de esa modificación ni sus implicaciones de seguridad, por lo que requiere filtros propios en producción.
- El comportamiento del protocolo depende de la plantilla de chat embebida; alterarla o usar plantillas propias desactiva las capacidades de razonamiento tipificado y recuperación activa.
- El derrame de pesos a memoria de sistema puede degradar gravemente la latencia si la GPU no alcanza los 20 GB o si el ancho de banda PCIe es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-A3B-MOE-MTP-Uncensored
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio de llama.cpp (librería de despliegue): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales del autor.
