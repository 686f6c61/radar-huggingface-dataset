# eniga/Hy4.1-Flash-INT4

## Resumen

Hy4.1-Flash-INT4 es una conversión al formato Radiance del modelo tencent/Hy4.1-flash-INT4, publicada por el usuario eniga. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts) en cuantización de 4 bits, pensado para inferencia con tensor parallelism de 2 vías (tp2). La conversión es declarada como sin pérdida: los pesos INT4 de Tencent se conservan con sus códigos y escalas originales (una escala por cada 128 pesos), y no se ha recuantizado nada.

El repositorio ocupa 215,4 GB y contiene un único fichero `Hy4.1-Flash-INT4.rad` de 200,6 GiB, junto con su sha256. Incluye un drafter especulativo (DFly2.1, hasta 7 tokens de borrador) y tablas Engram de 118 GiB en BF16 que Radiance puede leer directamente de disco. Es relevante porque permite ejecutar un modelo MoE multimodal de gran tamaño con contexto de hasta 262 144 tokens en dos GPU de consumo profesional (AMD R9700), aunque con una advertencia importante: ninguna versión publicada de Radiance puede cargar el fichero, y hace falta compilar desde el PR 1740.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, image-text-to-text |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 262 144 tokens (max-model-len configurado) |
| Tipos de cuantización | INT4 para expertos (escala por 128 pesos), FP8 para gates de atención, proyecciones de salida y query, MLPs y cabeza del drafter; BF16 para tablas Engram, router, norms, embedding y visión; int8 en cuatro capas pequeñas del drafter (`logit_correction`) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (`other`), con términos comerciales adicionales en la sección 10 |
| Formato de pesos | `.rad` (formato Radiance), 200,6 GiB en un único fichero; origen en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un MoE multimodal con entrada de imagen y texto. El modelo base es tencent/Hy4.1-flash-INT4, del que esta publicación es una conversión cuantizada. La model card indica que los expertos conservan los códigos y escalas INT4 originales de Tencent, con una escala cada 128 pesos; las gates de atención, proyecciones de salida, proyecciones de query, MLPs del drafter y la cabeza del drafter están en FP8 tal como se publicaron; y las tablas Engram (118 GiB), el router, las normas, el embedding y la parte de visión están en BF16.

La conversión repackea los tensores de safetensors a un único `.rad`, uniendo o dividiendo algunos tensores. Los únicos cambios de precisión son cuatro capas pequeñas del drafter (`logit_correction`) que pasan de int4 a int8 manteniendo los valores, la omisión de la fila 0 de la tabla de posiciones de visión (el slot del token de clase, no usado por Radiance) y el almacenamiento de las constantes hash de Engram en el fichero. La verificación se hizo comparando byte a byte los 41 984 pesos de expertos y emparejando el resto de tensores por sus bytes exactos. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO; el modelo incluye un modo de razonamiento (etiquetas think) activado por defecto y un drafter especulativo DFly2.1 de hasta 7 tokens.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activado por defecto y desactivable por petición mediante `chat_template_kwargs` con `reasoning_effort: no_think`.
- Comprensión de imagen y texto (pipeline image-text-to-text); la model card indica que lee texto de una imagen de prueba.
- Generación de código: HumanEval+ pass@1 en modo greedy y sin razonamiento de 150 de 164.
- Tool calling / function calling: suite de 167 de 171.
- Contexto largo: needle in a haystack con 5 de 5 aciertos en prompts de 175 000 y 560 000 caracteres.
- Decodificación especulativa mediante el drafter DFly2.1 incluido (hasta 7 tokens de borrador).
- Capacidades multilingües: no disponible.
- No se documentan capacidades de audio ni de agente multi-paso más allá del tool calling evaluado.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo acepta imagen y texto y mantiene contexto de hasta 262 144 tokens, lo que permite conversaciones multi-turno largas con historial extenso e imágenes adjuntas (capturas, documentos escaneados).
- Análisis de documentos largos con extracción de texto de imágenes: la combinación de contexto de 262k tokens y lectura de texto en imágenes sirve para procesar expedientes, contratos o informes con figuras y tablas en una sola pasada; el needle in a haystack a 560 000 caracteres respalda la recuperación en contextos extensos.
- Generación de código asistida en pipelines de desarrollo: con HumanEval+ de 150/164 en modo sin razonamiento, puede integrarse en revisión de código o generación de tests; el modo de razonamiento se activa cuando se requiere más profundidad.
- Agentes con herramientas: la suite de tool calling con 167/171 aciertos permite construir agentes que invocan APIs o funciones externas en flujos de automatización.
- Despliegue on-premise con GPU de consumo profesional: con 23,2 GiB de pesos por tarjeta en tp2 y las tablas Engram leídas desde NVMe, encaja en entornos con dos AMD R9700 y 128 GB de RAM, útil cuando no hay presupuesto para H100.
- Procesamiento por lotes de alto rendimiento: el throughput medido (87 tokens/s con 1 stream hasta 166 tokens/s con 8 streams) permite servir varios usuarios concurrentes en un nodo de dos GPU.
- Evaluación de modelos MoE cuantizados en INT4: la conversión sin pérdida y la verificación byte a byte la hacen útil como referencia para comparar el efecto de la cuantización frente al modelo original de Tencent.

## Benchmarks y rendimiento

Resultados medidos por el autor de la conversión con 2x AMD R9700 a 210 W, 128 GB de RAM y Radiance 2.13.0 con el PR 1740:

| Prueba | Resultado |
|---|---|
| HumanEval+ (pass@1, greedy, thinking off) | 150 de 164 |
| Needle in a haystack (prompts de 175 000 y 560 000 caracteres) | 5 de 5 en cada uno |
| Suite de tool calling | 167 de 171 |
| Entrada de imagen | lee texto de una imagen de prueba |

Rendimiento (BetterBench, contexto de 256k, KV cache en bf16, 7 tokens de borrador):

| Métrica | Valor |
|---|---|
| Decode combinado, un stream (mediana ponderada) | 97,5 tokens/s |
| Time to first token (p50) | 265 ms |
| Decode total, 1 / 2 / 4 / 8 streams | 87 / 123 / 148 / 166 tokens/s |
| Procesamiento de prompt, 8k a 64k tokens | aprox. 2 190 a 2 260 tokens/s |

La model card advierte de que no se ha comparado con la salida de vLLM o SGLang de Tencent. La primera de las dos ejecuciones completas dio 98,7 tokens/s con un stream y 161 tokens/s con ocho.

## Requisitos de hardware

- VRAM: 23,2 GiB de pesos por tarjeta en configuración tp2 (gpu-memory-mib: 31232); 39,4 GiB en RAM del host (host-pool-mib: 39000).
- GPU recomendadas: el autor ha medido con 2x AMD R9700 a 210 W; no hay datos para A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? El despliegue medido usa dos GPU profesionales de consumo con 23,2 GiB de pesos cada una; no se documenta funcionamiento en una sola GPU ni en RTX 4090.
- Almacenamiento: el fichero `.rad` ocupa 200,6 GiB y las tablas Engram (118 GiB) se leen desde disco NVMe, por lo que se necesita almacenamiento NVMe rápido.
- Opciones de despliegue: Radiance (con el PR 1740 y el PR 1734 para el drafter), compilada desde fuente; no se documentan vLLM, llama.cpp, Ollama ni TGI para este fichero.
- Latencia y throughput: TTFT p50 de 265 ms; decode de 97,5 tokens/s con un stream y hasta 166 tokens/s con ocho; procesamiento de prompt de unos 2 200 tokens/s entre 8k y 64k tokens.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eniga/Hy4.1-Flash-INT4 | `.rad` (Radiance) | INT4 expertos, FP8 y BF16 mixto | 262 144 tokens | Tencent Hy License 1.0 | Requiere Radiance compilada con PR 1740; no carga en ninguna versión publicada |
| tencent/Hy4.1-flash-INT4 | safetensors | INT4 | no disponible | Tencent Hy License 1.0 | Publicado por Tencent en Hugging Face |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Ninguna versión publicada de Radiance, incluida la 2.13.0, puede cargar este fichero; es necesario compilar desde el PR 1740, que no está fusionado, y que incluye el PR 1734 para el drafter.
- La conversión es no oficial: no está hecha ni respaldada por Tencent.
- La licencia Tencent Hy License 1.0 incluye términos comerciales adicionales en la sección 10; hay que revisarlos antes de cualquier uso comercial.
- No se ha comparado la salida con la de vLLM o SGLang de Tencent, por lo que la equivalencia numérica con el modelo original no está verificada más allá de la comparación byte a byte de los pesos.
- Riesgo de alucinación: no documentado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles.
- El despliegue medido depende de leer las tablas Engram desde un NVMe; el rendimiento puede degradarse con almacenamiento más lento.
- El modo de razonamiento está activado por defecto, lo que incrementa el consumo de tokens si no se desactiva por petición.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026; el soporte de la comunidad es inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eniga/Hy4.1-Flash-INT4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- PR 1740 de Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/1740
- PR 1734 de Radiance (drafter de Hy4.1): https://codeberg.org/StillDeadcode/radiance/pulls/1734
