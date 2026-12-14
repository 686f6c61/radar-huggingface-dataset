# chenyumo/MoziAier-27B-TQ

## Resumen

MoziAier 27B-TQ es un modelo de lenguaje denso de 27B parámetros publicado por el usuario chenyumo (bajo la marca MoziAier) como una cuantización ternaria del modelo base Qwen3.8-27B. Su propuesta central es empaquetar los pesos principales en valores {-1, 0, +1} mediante un contenedor PTQ1.0 (tipo GGUF 143), reduciendo el fichero de pesos a 5,80 GiB y permitiendo ejecutar una ventana de contexto de hasta 256K tokens en una única GPU de 16 GB.

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp y requiere un build específico con soporte de cuantización ternaria (linaje Prism, licencia MIT), ya que el llama.cpp oficial no lo soporta. Incluye una capa MTP (multi-token prediction) conservada en Q5_0 para decodificación especulativa, que según el autor es el único modelo de la familia con ganancia positiva medible (+29,4% en el protocolo antiguo).

Es relevante para despliegues locales de largo contexto y privacidad, donde el coste de VRAM es el factor limitante. El autor reporta 250K tokens de contexto con un consumo total de 12,89 GB (pesos 6,23 GB, caché KV q4_0 ~5,87 GB, proyector visual ~0,63 GB, overhead ~0,16 GB) y velocidades de 79,6-80,5 tok/s en una Radeon AI PRO R9700 vía Vulkan. Soporta entrada de imagen mediante un proyector mmproj Q8_0 de 600 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA, basado en Qwen3.8-27B; incluye capa MTP |
| Parametros totales | 27B (recuento no verificado por Hugging Face) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Ternaria (-1 / 0 / +1), contenedor PTQ1.0 (GGUF type 143); MTP en Q5_0; mmproj en Q8_0 |
| Idiomas soportados | zh, en (chino prioritario) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Capas | 65 (incluida la capa MTP) |
| Atencion | 24 cabezas / 4 cabezas KV (GQA) |
| Dimension oculta / FFN | 5.120 / 17.408 |
| Tamano de pesos | 6.232.822.592 bytes (5,80 GiB) |
| Proyector visual | mmproj Q8_0, ~600 MB |
| Libreria | llama-cpp |
| Tamano del repo | 23,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen3.8-27B, con 65 capas, GQA de 24 cabezas de atención y 4 cabezas KV, dimensión oculta de 5.120 y FFN de 17.408. La cuantización ternaria se aplica como post-training quantization (PTQ) sobre pesos procedentes de PrismML Ternary-Bonsai-2.5-27B, según indica el autor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; el proceso descrito es exclusivamente de cuantización sobre un modelo ya entrenado.

La innovación técnica principal es el contenedor ternario PTQ1.0: cada peso principal toma valores en {-1, 0, +1}, lo que reduce drásticamente los bytes leídos por token frente a cuantizaciones de 4 bits. Se conserva una capa MTP cuantizada en Q5_0 (278 MB) para decodificación especulativa; el autor reporta una tasa de aceptación del 57,19% y una mejora de 47,3 a 61,2 tok/s (+29,4%) con el protocolo antiguo, y 80,5 tok/s en estado estacionario con el protocolo nuevo (Vulkan, caché KV q4_0, n_max=1, rotación desactivada). El modelo incorpora además un esquema propietario de "pensamiento en siete dimensiones" con bucle de agente para tareas complejas, descrito en la model card pero sin detalles sobre su implementación o entrenamiento.

## Capacidades

- Generación de texto en chino e inglés, con prioridad declarada al chino.
- Contexto largo de hasta 256K tokens para lectura de documentos completos, contratos o bases de código medianas.
- Entrada de imagen mediante proyector mmproj: preguntas sobre capturas de pantalla, lectura de gráficos y comprensión de documentos escaneados.
- Tool calling / function calling con formato estructurado pensado para que frameworks de agentes lo parseen directamente.
- Razonamiento multi-paso mediante un esquema de "siete dimensiones" (comprensión de tarea, evaluación de complejidad, dependencias, riesgos, recursos, criterios de aceptación y estrategia de ejecución) que se expande según la complejidad detectada.
- Bucle de agente (ejecutar, evaluar, ajustar, verificar) con reglas de salida y criterios de convergencia para evitar bucles infinitos.
- Decodificación especulativa MTP con ganancia positiva reportada.
- Comportamiento orientado a rechazar invenciones cuando no dispone de información ("no lo encuentro" en lugar de una respuesta fabricada, según el autor).
- Requiere herramientas externas para consultas de información actualizada; el modelo puede solicitar búsqueda web pero no la ejecuta por sí mismo.

## Casos de uso

- Análisis de documentos largos en local: con 256K tokens de contexto y 12,89 GB de VRAM total en una GPU de 16 GB, permite procesar contratos, informes anuales o libros completos sin fragmentación ni envío de datos a la nube.
- Asistente de atención al cliente multi-turno: el contexto largo mantiene el historial completo de la conversación y el soporte de tool calling permite consultar sistemas internos (pedidos, stock) mediante function calling estructurado.
- Agentes de código en pipelines CI/CD: el formato de tool calling y el bucle de agente con criterios de aceptación encajan en flujos de revisión automática, generación de parches y verificación por etapas.
- Análisis de capturas y documentos escaneados: el proyector mmproj Q8_0 permite extraer datos de gráficos, facturas o pantallas de error en un flujo local sin servicios externos.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 16 GB con caché KV q4_0, es viable en tarjetas de gama alta de consumo y en GPUs de estación como la R9700 o la 8060S citadas por el autor.
- Procesamiento por lotes de alto rendimiento en local: los 79,6-80,5 tok/s reportados en R9700 con MTP activo permiten tareas de resumen o clasificación a mayor velocidad que cuantizaciones de 4 bits en el mismo hardware.
- Entornos con requisitos de privacidad estrictos: al ser Apache-2.0 y ejecutarse íntegramente en local, encaja en sectores regulados que no pueden enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente métricas de velocidad de inferencia y consumo de memoria, no resultados de MMLU, HumanEval, GSM8K ni similares.

| Metrica de rendimiento | Valor reportado |
|---|---|
| Velocidad en R9700 (Vulkan, 250K, script puro) | 79,6 tok/s |
| Velocidad en R9700 (Vulkan, 250K, con proyector visual) | 80,5 tok/s |
| Velocidad en 8060S (misma configuración) | 41,8 tok/s |
| Ganancia MTP (protocolo antiguo) | +29,4% (47,3 → 61,2 tok/s) |
| Tasa de aceptación MTP | 57,19% |
| VRAM total a 250K (R9700) | 12,89 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,89 GB para 250K tokens de contexto (pesos 6,23 GB, caché KV q4_0 ~5,87 GB, proyector visual ~0,63 GB, overhead ~0,16 GB). Para contextos menores, el consumo baja proporcionalmente al tamaño de la caché KV.
- GPU recomendadas por el autor: AMD Radeon AI PRO R9700 (32 GB) para las cifras de 79,6-80,5 tok/s, y 8060S (iGPU) para 41,8 tok/s. No se reportan cifras para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, según el autor, en tarjetas de 16 GB o más, siempre que se use caché KV q4_0 y el build ternario de llama.cpp.
- Opciones de despliegue: llama-server del build ternario de llama.cpp (linaje Prism, MIT). No hay soporte en vLLM, TGI ni Ollama con el llama.cpp oficial según la información disponible.
- Parámetros de despliegue críticos: `--parallel 1` (el valor por defecto 4 divide el contexto), `--cache-type-k q4_0 --cache-type-v q4_0`, `--flash-attn on`, `--n-gpu-layers 999`, `--jinja`, `--spec-type draft-mtp --spec-draft-n-max 1`.
- Latencia y throughput: ver tabla de benchmarks; no se reportan métricas de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| MoziAier 27B-TQ | 27B denso (no verificado) | 256K | GGUF ternario PTQ1.0, 5,80 GiB | Apache-2.0 | Requiere build de llama.cpp específico |
| MoziAier 9B-TQ (misma familia) | 9B | 256K | GGUF ternario | Apache-2.0 | MTP con rendimiento negativo (-13,7%) según el autor |
| MoziAier 35B (misma familia) | 35B | no disponible | GGUF | Apache-2.0 | Mayor capacidad, mayor umbral de hardware |
| Versión Q4_K_M del mismo modelo | 27B | 256K | GGUF Q4_K_M, 13,7 GB | Apache-2.0 | El doble de tamaño, decodificación más lenta según el autor |

No se dispone de datos de benchmarks que permitan comparar la calidad frente a alternativas de la misma categoría; la comparación disponible es de tamaño, formato y velocidad declarada por el autor.

## Limitaciones y advertencias

- El recuento de parámetros (27B) está marcado por Hugging Face como no verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de esa cifra.
- Solo se distribuye en GGUF y requiere un build específico de llama.cpp con soporte ternario; el llama.cpp oficial no lo carga.
- Idiomas limitados a chino e inglés según la model card; el rendimiento en castellano no está documentado.
- Los benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) no están publicados; las cifras de velocidad son del autor y en hardware AMD concretos, no extrapolables a otras GPU.
- Las capacidades de "siete dimensiones", bucle de agente y rechazo de invenciones son afirmaciones del autor sin validación independiente; el riesgo de alucinación persiste como en cualquier modelo de esta escala.
- La cuantización ternaria puede degradar la calidad frente al modelo base Qwen3.8-27B original; no se aportan comparativas de calidad entre ambos.
- El proyector visual es un fichero separado; sin él no hay capacidad de imagen.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por la atribución al modelo base y a los pesos ternarios de origen.
- La configuración de despliegue es sensible: usar `--parallel` por defecto o no fijar `--cache-type-k/v` a q4_0 puede impedir alcanzar el contexto completo en 16 GB.
- El modelo base declarado (Qwen/Qwen3.8-27B) no es una referencia ampliamente conocida en el ecosistema público; conviene verificar su procedencia antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/chenyumo/MoziAier-27B-TQ
- ModelScope: https://modelscope.cn/models/MoziAier/MoziAier-27B-TQ
- GitCode (espejo recomendado por el autor): https://gitcode.com/MoziAier/MoziAier-27B-TQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos ternarios de origen: PrismML Ternary-Bonsai-2.5-27B (referenciado en la model card, sin URL directa disponible)
