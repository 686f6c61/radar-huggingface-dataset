# chenyumo/moziAI-35B-Qwen3.6-A3B-Ornith

## Resumen
MoziAier-35B V4.0 es una compilación de despliegue local del modelo Qwen4-35B-A3B, un MoE de pesos abiertos de Alibaba Qwen con 35B parámetros totales y 3B activos por token. El autor, chenyumo, publica bajo el identificador moziAI-35B-Qwen3.6-A3B-Ornith una versión cuantizada en GGUF con una capa de protocolo propia embebida en la plantilla de chat. El objetivo es claro: llevar un MoE de clase 35B a una única GPU de consumo mediante cuantización híbrida por niveles y decodificación especulativa MTP.

La propuesta diferencial no está en los pesos, que son PTQ puro sin entrenamiento adicional, sino en la plantilla que implementa un protocolo de razonamiento en siete dimensiones, recuperación activa, autocorrección en bucle y descomposición de tareas complejas. El autor reporta un 92% de acierto en su propio conjunto de 120 preguntas de protocolo. El contexto nativo del modelo base es de 1M tokens, con 256K como valor de fábrica.

Es relevante ahora porque demuestra que un MoE de 35B con visión y contexto largo puede ejecutarse en tarjetas de 20-24 GB, un umbral hasta hace poco reservado a modelos mucho menores o a versiones muy agresivamente cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 256 expertos |
| Parametros totales | 56.376.690.560 (dato safetensors); 35B nominales en la nomenclatura del modelo |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens nativo; 256K por defecto; 500K-1M con 32 GB combinados VRAM + RAM |
| Tipos de cuantizacion | Híbrida por niveles (MoziSmartBit), guiada por imatrix; GGUF |
| Idiomas soportados | en, zh (cobertura multilingüe heredada del base, no evaluada por el autor) |
| Licencia | other (el autor declara uso comercial libre; el base es Apache-2.0) |
| Formato de pesos | GGUF (llama-cpp); repo de 104,7 GB con múltiples archivos; archivo principal de 24,68 GiB |
| Vision | Proyector de imagen incluido (pipeline image-text-to-text) |
| Decodificacion especulativa | MTP integrado en el GGUF principal, activado por defecto |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos de 256 expertos y 3B parámetros activos por token, del que el autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Los pesos publicados aquí son post-training quantization puro: no hay entrenamiento de protocolo en los pesos, y el comportamiento diferencial proviene exclusivamente de la plantilla de chat embebida.

La innovación técnica del build es doble. Por un lado, la cuantización híbrida por niveles (MoziSmartBit) aplica distinta precisión a tensores según su sensibilidad, calibrada con imatrix, lo que permite que 24,02 GiB de pesos efectivos se carguen con 16,49-16,64 GiB de VRAM y el resto (~11,5 GiB) resida en memoria del sistema. Por otro, la decodificación especulativa MTP viene integrada en el GGUF principal y activada por defecto, lo que sostiene velocidades de decodificación de ~100 t/s a 256K y 60,18 t/s a 500K.

## Capacidades
- Generación de texto y razonamiento con protocolo de tres niveles: preguntas simples reciben una dimensión y respuesta directa; las analíticas se expanden a 3-5 dimensiones; las complejas activan las siete (entender intención, recuperar información, optimizar la tarea, gestionar proceso, programar recursos, evaluar impacto y riesgo, verificación cruzada).
- Descomposición de tareas complejas en pasos ejecutables antes de empezar.
- Recuperación activa: ante preguntas sensibles al tiempo, declara intención de recuperación y emite una consulta en lugar de responder desde el entrenamiento.
- Autocorrección en bucle: ciclo ejecutar, evaluar, ajustar y verificar con conclusión escrita por ronda y marcador de finalización.
- Procesamiento de imagen y texto (proyector de visión incluido).
- Contexto largo real: 256K por defecto, hasta 500K medidos con 32 GB combinados.
- Capacidades multilingües en inglés y chino, heredadas del base sin evaluación independiente por parte del autor.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso
- Despliegue en una sola GPU de consumo: un estudio o desarrollador individual puede servir un MoE de clase 35B en una tarjeta de 20 GB a 256K de contexto, con 16,6 GiB de VRAM y ~100 t/s de decodificación, sin infraestructura multi-GPU.
- Análisis de documentos largos: informes, expedientes o bases de código de cientos de miles de tokens caben en la ventana de 256K por defecto, y hasta 500K con 24 GB o más, permitiendo consultas sobre corpus completos sin fragmentación.
- Flujos de razonamiento estructurado: el protocolo de siete dimensiones y el bucle de autocorrección encajan en tareas de planificación, evaluación de riesgos y verificación cruzada donde se requiere trazabilidad del proceso, no solo la respuesta.
- Asistentes con conciencia temporal: la recuperación activa permite que el modelo emita consultas cuando la pregunta depende de datos recientes, integrándose con un motor de búsqueda externo en lugar de alucinar información desactualizada.
- Procesamiento de imagen y texto combinados: el proyector de visión habilita la descripción de capturas, la extracción de datos de documentos escaneados y la respuesta a preguntas sobre imágenes, todo en el mismo archivo GGUF.
- Prototipado local con llama.cpp: al ser un GGUF compatible con llama-cpp y endpoints, se integra en entornos de desarrollo sin necesidad de servidores dedicados, útil para validar ideas antes de escalar a producción.

## Benchmarks y rendimiento
El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos medidos son de rendimiento de despliegue y de su propio conjunto de protocolo.

| Metrica | Valor medido |
|---|---|
| Protocolo propio (120 preguntas) | 92% |
| VRAM a 256K | 16,49-16,64 GiB |
| Decodificacion a 256K | ~100 t/s |
| VRAM instantanea a 512K | 17,99 GiB (solo asignación verificada, sin prueba de saturación) |
| Pico de VRAM a 500K (509.740 tokens inyectados) | 22,65 GiB |
| Decodificacion a 500K | 60,18 t/s |

## Requisitos de hardware
- VRAM estimada: 16,49-16,64 GiB a 256K; 22,65 GiB de pico a 500K; 24 GB o más recomendados para 500K.
- GPU recomendadas: tarjetas de 20 GB para 256K (el autor cita este tier como recomendado); 24 GB o más para 500K; 32 GB o más dan margen pero no son obligatorios.
- Cabe en GPU de consumo: sí, en el tier de 20 GB a 256K; el resto de pesos (~11,5 GiB) reside en memoria del sistema.
- Opciones de despliegue: llama.cpp (librería declarada), GGUF compatible con endpoints; no se documentan otras opciones como vLLM o TGI.
- Latencia y throughput: ~100 t/s de decodificación a 256K y 60,18 t/s a 500K según mediciones del autor.

## Comparativa con modelos similares
No se dispone de datos de benchmarks comparables en la información proporcionada para confrontar este modelo con alternativas de la misma categoría. La comparación se limita a parámetros y contexto.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MoziAier-35B V4.0 (este) | 35B nominales (56,4B safetensors) | 3B | 1M nativo, 256K por defecto | other (uso comercial declarado) | GGUF |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M nativo | Apache-2.0 | safetensors |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los pesos son PTQ puro: el comportamiento de protocolo depende enteramente de la plantilla de chat, no del entrenamiento. Un cambio de plantilla o un cliente que no la respete elimina las capacidades de razonamiento estructurado.
- El 92% de acierto corresponde al conjunto propio de 120 preguntas del autor, no a un benchmark independiente ni reproducible externamente.
- La cobertura multilingüe no fue evaluada por el autor; solo se documentan inglés y chino, y el rendimiento en castellano es desconocido.
- El contexto de 1M es el techo nativo y no fue probado; 500K se midió en arranque en frío y 512K solo verificó asignación, sin prueba de saturación.
- El rendimiento depende críticamente de la memoria del sistema: por debajo de 32 GB combinados, el contexto largo no es viable.
- Riesgo de alucinación inherente al modelo base; la recuperación activa mitiga pero no elimina las respuestas desactualizadas.
- La licencia es "other": el autor declara uso comercial libre y redistribución con atribución, pero conviene verificar los términos exactos del archivo de licencia antes de integrarlo en un producto.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes que dependan de esas interfaces.
- El tamaño del repo (104,7 GB) implica una descarga considerable y espacio en disco para múltiples cuantizaciones.

## Enlaces
- Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-Qwen3.6-A3B-Ornith
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
