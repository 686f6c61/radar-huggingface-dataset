# chhatramani/TinyNyayaLM-base-50M

## Resumen

TinyNyayaLM-base-50M es un modelo de lenguaje base bilingüe nepalí (devanagari) e inglés, con especialización en el ámbito legal de Nepal, desarrollado por Chhatramani Yadav y publicado en Hugging Face con los datos de entrenamiento curados mediante agentes múltiples. Se concibe como un modelo pequeño (small language model) orientado a investigación y experimentación en PLN nepalí y dominio jurídico, no como un asistente listo para producción.

El modelo se entrenó como un transformer con bucle (looped transformer) de 2 capas de preludio, 5 capas de núcleo ejecutadas dos veces (la segunda con adaptadores LoRA de rango 8) y 2 capas de coda, lo que suma 50.528.512 parámetros únicos entrenables. Para exportarse a Transformers estándar, las capas del bucle se despliegan como un `Qwen3ForCausalLM` convencional de 14 capas con los LoRA plegados, lo que resulta en un archivo con 72.191.872 parámetros en fp16 (144,4 MB).

Es relevante porque muestra una receta de entrenamiento barata (2× Tesla T4 en Kaggle, ~2.000 millones de tokens) aplicada a un dominio y un idioma con recursos muy limitados, publicando métricas de bits-per-byte, fertilidad del tokenizador y salidas de ejemplo sin editar. El modelo es base, no está afinado por instrucciones, y no se han publicado resultados de benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucle en entrenamiento (2 preludio + 5 núcleo × 2 pasadas + 2 coda); export como `Qwen3ForCausalLM` de 14 capas |
| Parámetros totales | 72.191.872 en el export (50.528.512 parámetros únicos entrenables con bucle) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (solo se publican pesos fp16 safetensors) |
| Idiomas soportados | Nepalí (devanagari) e inglés; sin nepalí romanizado en entrenamiento |
| Licencia | Other (sin licencia abierta declarada; términos de fuentes jurídicas sin resolver) |
| Formato de pesos | safetensors fp16 (144,4 MB) |

## Arquitectura y entrenamiento

En entrenamiento se usó un transformer con bucle: 2 capas de preludio, 5 capas de núcleo compartidas entre dos pasadas (la segunda equipada con adaptadores LoRA de rango 8 y normas de adaptador) y 2 capas de coda. El tamaño oculto es 640, el intermedio 1.792 con SwiGLU, y la atención usa GQA con 10 cabezas de consulta, 2 de clave/valor, dimensión de cabeza 64, QK-norm y RoPE con theta 1.000.000. El vocabulario propio es de 16.000 tokens (BPE a nivel de byte con conciencia de escritura, que mantiene unidas las marcas combinantes devanagari y agrupa dígitos de 1 en 3) y los embeddings están atados. La exportación pliega los LoRA y elimina mecanismos de bucle (halting, reinyección de entrada, embeddings de bucle), produciendo un Qwen3 estándar con número de parámetros mayor que los parámetros únicos entrenados.

El entrenamiento consumió 1.999.896.576 tokens (~2,0B; ~1,855B únicos estimados) en 7.629 pasos de 262.144 tokens, con AdamW fusionado, warmup–stable–decay y LR pico 8e-4 que decae a 8e-5 en el cooldown, sobre 2× Tesla T4 en fp16 y con pérdida final de 1,7398. El plan de datos tuvo una fase principal de contexto 2.048 (6.866 pasos) y un cooldown de contexto 4.096 con mayor peso legal (763 pasos). Mezcla por exposición: Sangraha Nepali 545M, FineWeb-Edu 480M, FineWeb-2 `npi_Deva` 420M, sentencias judiciales de Nepal 240M, noticias nepalíes 140M, Wikipedia en inglés 74M, estatutos nepalíes 36M, Wikipedia en nepalí 30M, diccionario legal 13M, actas legales en inglés 12M, gramática nepalí 6M y artículos de leyes 4M. Las fuentes web grandes se usaron una sola época; las jurídicas y la Wikipedia nepalí se repitieron (estatutos ~3,6 épocas, diccionario ~3,0, Wikipedia nepalí ~2,9, sentencias ~1,45). Se aplicó deduplicación exacta y por prefijo, pero no MinHash de casi-duplicados; los conjuntos de evaluación legal y general se descontaminaron con comprobaciones de 13-gramos (165 documentos rechazados).

## Capacidades

- Continuación de texto en nepalí (devanagari) e inglés con un prompt de prefijo; es un modelo base, sin afinado por instrucciones.
- Generación de prosa en dominio jurídico nepalí (constitución, derecho fundamental, procedimiento judicial), como muestran los ejemplos de la model card.
- Generación de texto general en nepalí (noticias, Wikipedia, temas cotidianos) y algo de inglés, con calidad más baja en inglés.
- Tokenización sin tokens desconocidos y sin fallos de ida y vuelta en texto retenido (fertilidad de 1,652 tokens/palabra).
- No se documenta soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, modo de pensamiento, visión ni audio.
- El autor indica que las etiquetas think no se han verificado como comportamiento en la exportación; no se menciona ninguna.

## Casos de uso

- Exploración de modelos pequeños para PLN nepalí: válido como línea base barata para medir perplejidad o bits-per-byte en devanagari y comparar con otros modelos pequeños antes de escalar.
- Investigación en arquitecturas con bucle: el emparejamiento de 50M parámetros únicos en entrenamiento frente a 72 M desplegados permite estudiar el efecto del loop y del plegado de LoRA sobre la perplejidad en dominio.
- Generación aumentada y reescritura de texto jurídico nepalí en tareas de completado: útil para autocompletar frases de actas, estatutos o procedimientos en corpus controlados, siempre con revisión humana.
- Construcción de bases de datos léxicas y de texto sintético: el vocabulario de 16.000 tokens y la fertilidad medida permiten estimar costes de tokenización en corpus nepalíes antes de elegir tokenizador para proyectos mayores.
- Prototipado de asistentes legales en nepalí con muy pocos recursos de cómputo: se puede levantar en CPU o en una T4 para experimentos con prompts de continuación y técnicas de búsqueda sobre corpus legales.
- Investigación de tokenizadores para escritura devanagari: la regla de no separar marcas combinantes y el agrupado de dígitos sirven como referencia de diseño para nuevos tokenizadores nepalíes.
- Experimentos de dominio legal bilingüe nepalí-inglés en entornos académicos: la mezcla incluye actas legales en inglés y artículos de leyes, por lo que puede emplearse como modelo base para experimentos de transferencia entre ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Únicamente se publican métricas de validación propias (bits-per-byte en ventanas fijas retenidas, con loops=2):

| Grupo | BPB (menor es mejor) |
|---|---:|
| Legal | 0,2679 |
| Nepalí general | 0,4416 |
| Inglés | 1,3088 |

El propio autor advierte que la cifra legal es optimista (los estatutos se repiten entre épocas) y que la señal más limpia es la de nepalí general. La fertilidad del tokenizador en texto retenido es de 1,652 tokens/palabra (legal 1,562; nepalí general 1,647; inglés 1,733), con cero tokens desconocidos y cero fallos de ida y vuelta.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 150 MB en fp16 para los pesos, más la caché KV para 4.096 tokens (2 capas KV y dim. de cabeza 64 en 14 capas, reducida); por debajo de 1 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entrenó con 2× Tesla T4 y las pruebas de la model card se hicieron en CPU en fp16.
- Cabe en GPU de consumo: sí, en modelos como RTX 3050, RTX 3060, RTX 4090 o incluso iGPU modernas; también en CPU.
- Opciones de despliegue: `transformers` (probado en CPU), vLLM y servidores compatibles con `text-generation-inference` según las etiquetas del repositorio; exportación a GGUF para llama.cpp no está documentada.
- Latencia y throughput estimados: no disponibles; se documenta que la decodificación codiciosa en CPU es funcional y que tiende a repetir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---:|---:|---|---|---|
| TinyNyayaLM-base-50M | 50,5M únicos / 72,2M exportados | 4.096 | nepalí, inglés | other (sin licencia abierta) | BPB legal 0,2679; nepalí 0,4416; inglés 1,3088; sin benchmarks estándar |
| Qwen3 (tamaños pequeños, p. ej. 0.6B) | 600M | No disponible en esta ficha | multilingüe amplio | licencia propia de Qwen | No disponible en esta ficha |
| Llama 3.2 1B | 1B | 128k | multilingüe amplio | licencia Llama 3.2 | No disponible en esta ficha |

La comparación directa no está documentada en la información disponible; no hay modelos pequeños con especialización legal nepalí referenciados.

## Limitaciones y advertencias

- Es un modelo base, no afinado por instrucciones: no sigue instrucciones de forma fiable; su uso esperado es la continuación de texto.
- No es un asesoramiento legal; el autor lo señala de forma explícita.
- Repetición marcada en decodificación codiciosa, habitual en modelos base de este tamaño, tal como muestran los ejemplos publicados.
- Rendimiento bajo en inglés (BPB de 1,3088, incluida la repetición de "a country that is" en la salida de ejemplo) frente a nepalí general.
- No hay soporte de nepalí romanizado en los datos de entrenamiento.
- La licencia `other` no aclara términos de redistribución: los términos de algunas fuentes jurídicas (sentencias, estatutos, artículos de leyes) no están resueltos y el autor pide no redistribuir hasta que se aclaren; el uso comercial queda, por tanto, sin garantías.
- La evaluación legal está sesgada al alza por la repetición de estatutos en entrenamiento; no hay benchmarks estándar ni comparativas internas.
- El export de 72M no es un modelo entrenado desde cero con ese tamaño: los primeros y últimos niveles de la arquitectura con bucle están reescalados por el plegado de LoRA y la eliminación de mecanismos de bucle.
- La deduplicación no cubrió casi-duplicados (MinHash), por lo que puede haber redundancia en los datos y riesgo de sobreajuste en las fuentes repetidas.
- Riesgo de alucinación en hechos jurídicos y generales: no se ha medido ni mitigado con RLHF/DPO; la generación debe someterse a revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/TinyNyayaLM-base-50M
- No se han encontrado en la búsqueda web otros enlaces (paper, blog, repositorio o demo) para este modelo.
