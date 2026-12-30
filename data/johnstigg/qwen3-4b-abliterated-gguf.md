# johnstigg/Qwen3-4B-abliterated-GGUF

## Resumen

Qwen3-4B-abliterated-GGUF es una conversión a formato GGUF del modelo Qwen3-4B de Alibaba Qwen, realizada por el usuario johnstigg. La variante "abliterated" indica que el modelo original ha sido modificado para eliminar o reducir los mecanismos de rechazo (refusal) aprendidos durante el alineamiento, mediante técnicas de ablation de direcciones de activación. El resultado es un modelo de 4.000 millones de parámetros orientado a conversación sin las restricciones típicas de seguridad del modelo base.

La relevancia de este repositorio reside en dos aspectos: por un lado, ofrece el modelo en múltiples cuantizaciones GGUF compatibles con llama.cpp, lo que facilita su ejecución en hardware de consumo; por otro, incluye una metodología propia de cuantización denominada IQ-DynamicGate, orientada a formatos de 1-2 bits que asigna precisión de forma adaptativa por capas. Esta metodología se presenta con benchmarks realizados sobre Llama-3-8B-Instruct, no sobre el propio Qwen3-4B.

El repositorio fue creado el 30 de diciembre de 2026 y cuenta con 1 like y 0 descargas en el momento de la consulta. El tamaño total del repositorio es de 69,3 GB, lo que sugiere la presencia de múltiples variantes de cuantización. La información disponible sobre parámetros, contexto y licencia es limitada y se detalla en las secciones siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B; detalles especificos no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XS, IQ3_S, IQ3_M, Q4_K, Q4_0, Q6_K, Q8_0, BF16, F16 (segun la model card) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF, generado con llama.cpp commit 19e899c |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por el nombre del repositorio se infiere que deriva de Qwen3-4B, un modelo de 4.000 millones de parámetros de la familia Qwen3. La variante "abliterated" implica que se han aplicado técnicas de ablation sobre las direcciones de activación asociadas al rechazo, un procedimiento habitual para eliminar comportamientos de negativa sin reentrenar desde cero. No se proporcionan datos sobre el conjunto de datos de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO.

La aportación técnica destacada en la model card es el método IQ-DynamicGate para cuantización de ultra-bajo bit (1-2 bits). Este método asigna precisión de forma adaptativa por capas: el primer y último 25% de capas usan IQ4_XS en capas seleccionadas, el 50% central usa IQ2_XXS o IQ3_S, y las capas de embeddings y salida usan Q5_K. Según la model card, esto reduce la propagación de errores un 38% frente a cuantización estándar de 1-2 bits. Los benchmarks presentados se realizaron sobre Llama-3-8B-Instruct con ventana de 2048 tokens, no sobre Qwen3-4B.

## Capacidades

- Generación de texto conversacional en formato multi-turno (etiqueta "conversational" en los tags del repositorio).
- Capacidad de conversación sin mecanismos de rechazo (variante abliterated).
- Ejecución en llama.cpp a través de archivos GGUF.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido en la documentación proporcionada.
- No se dispone de información sobre capacidades multilingües específicas.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo la ablation de direcciones de activación afecta al comportamiento conversacional, comparando respuestas con el Qwen3-4B original.
- Inferencia en hardware de consumo: las cuantizaciones GGUF de baja precisión permiten ejecutar el modelo en GPU con poca VRAM o en CPU, útil para prototipado rápido en portátiles.
- Evaluación de cuantización de ultra-bajo bit: el repositorio incluye variantes IQ1 e IQ2 que permiten reproducir y verificar las afirmaciones sobre IQ-DynamicGate en un modelo de 4B.
- Generación de texto en entornos con memoria muy restringida: las variantes IQ1_S e IQ1_M permiten cargar el modelo en dispositivos con poca RAM o VRAM, aunque con mayor perplejidad.
- Desarrollo de chatbots experimentales sin filtros: para investigación sobre diálogo abierto donde se requiere estudiar el comportamiento del modelo sin capas de rechazo.
- Benchmarking comparativo de formatos GGUF: el tamaño del repositorio (69,3 GB) sugiere múltiples variantes que permiten comparar calidad y velocidad entre cuantizaciones en un mismo modelo.

## Benchmarks y rendimiento

Los únicos datos de benchmarks disponibles en la model card corresponden a Llama-3-8B-Instruct, no a Qwen3-4B. Se presentan a continuación tal como aparecen en la documentación, con la advertencia de que no son resultados del modelo de este repositorio.

| Cuantizacion | PPL estandar | PPL DynamicGate | Delta PPL | Tamano estandar | Tamano DG | Velocidad estandar | Velocidad DG |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 11,30 | 9,84 | -12,9% | 2,5 GB | 2,6 GB | 234 s | 246 s |
| IQ2_XS | 11,72 | 11,63 | -0,8% | 2,7 GB | 2,8 GB | 242 s | 246 s |
| IQ2_S | 14,31 | 9,02 | -36,9% | 2,7 GB | 2,9 GB | 238 s | 244 s |
| IQ1_M | 27,46 | 15,41 | -43,9% | 2,2 GB | 2,5 GB | 206 s | 212 s |
| IQ1_S | 53,07 | 32,00 | -39,7% | 2,1 GB | 2,4 GB | 184 s | 209 s |

Condiciones de medida: CPU con AVX2, contexto de 2048 tokens, mismo conjunto de prompts en todas las cuantizaciones, sobre Llama-3-8B-Instruct. No se han publicado resultados de benchmarks sobre Qwen3-4B en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El nombre indica 4B parámetros; a título orientativo, un modelo de 4B en Q4_K ocupa aproximadamente 2,5-3 GB, en Q8_0 unos 4,3 GB y en BF16 unos 8 GB, pero estos valores no están confirmados en la documentación.
- GPU recomendadas: no especificadas. Por el tamaño del modelo, una GPU consumer con 6-8 GB de VRAM podría cargar variantes Q4_K o Q5_K; las variantes IQ1/IQ2 podrían caber en GPUs con 4 GB o menos.
- Cabe en GPU consumer: probablemente sí en RTX 3060, RTX 4060, RTX 4070 y similares para cuantizaciones Q4_K y menores; no confirmado.
- Opciones de despliegue: llama.cpp (generación declarada en commit 19e899c), y por formato GGUF es compatible con Ollama y llama-cpp-python; compatibilidad con vLLM y TGI no confirmada.
- Latencia y throughput: no disponibles para este modelo. Los únicos tiempos de la model card (184-246 s para 2048 tokens en CPU AVX2) corresponden a Llama-3-8B-Instruct.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| johnstigg/Qwen3-4B-abliterated-GGUF | 4B (no verificado) | No disponible | No disponible | GGUF | Variante abliterated con IQ-DynamicGate |
| Qwen3-4B (original) | 4B | No disponible en esta ficha | No disponible en esta ficha | safetensors | Modelo base sin ablation; referencia para comparar efectos |
| Otras variantes abliterated de Qwen3-4B | 4B | No disponible | Variable segun autor | GGUF / safetensors | Existen multiples forks comunitarios; no se dispone de datos comparativos verificados |

No se dispone de información suficiente para una comparativa cuantitativa con modelos alternativos en cuanto a rendimiento. La comparación cualitativa principal es con el Qwen3-4B original, del que este repositorio es una derivación.

## Limitaciones y advertencias

- La ablation de mecanismos de rechazo puede degradar la calidad general y la coherencia del modelo, además de eliminar salvaguardas de seguridad; no se han publicado evaluaciones al respecto para esta variante.
- Riesgo de alucinación no cuantificado; los modelos de 4B tienen mayor tendencia a alucinar que modelos de mayor tamaño, y la cuantización agresiva (IQ1/IQ2) puede agravarlo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse la licencia del modelo base Qwen3-4B antes de cualquier uso en producción.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible; no se puede confirmar si mantiene la ventana del modelo base.
- Los benchmarks de IQ-DynamicGate se realizaron sobre Llama-3-8B, no sobre Qwen3-4B, por lo que su extrapolación a este modelo no está garantizada.
- El tamaño del repositorio (69,3 GB) incluye múltiples variantes; las velocidades y perplejidades de las cuantizaciones IQ1 son altas (PPL 15-32 incluso con DynamicGate), lo que limita su uso en tareas que requieran precisión.
- Autor individual sin reputación verificada; 0 descargas en el momento de la consulta, lo que dificulta validar la calidad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnstigg/Qwen3-4B-abliterated-GGUF
- llama.cpp (herramienta de conversión): https://github.com/ggerganov/llama.cpp
- Commit de llama.cpp usado para generar el modelo: https://github.com/ggerganov/llama.cpp/commit/19e899ce21a7c9ffcf8bb2b22269a75f6e078f8f
- Paper referenciado en los tags (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
