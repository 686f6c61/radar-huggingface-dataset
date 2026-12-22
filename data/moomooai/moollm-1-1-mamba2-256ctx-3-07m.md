# moomooai/moollm-1.1-mamba2-256ctx-3.07m

## Resumen

MooLLM-1.1-mamba2-256ctx-3.07m es un modelo de lenguaje causal compacto desarrollado por moomooai, entrenado desde cero sobre un corpus local en formato parquet (Common Pile) con un tokenizador BPE a nivel de byte también entrenado por el propio autor. Emplea una arquitectura de espacio de estados selectivo Mamba2 (`Mamba2ForCausalLM`) de 12 capas y anchura 128, con 3.071.760 parámetros totales, una longitud de contexto de 256 tokens y un vocabulario de 8.192 tokens.

El modelo está pensado como una pieza pequeña, reproducible y entrenable localmente, con exportación a HuggingFace Transformers y a GGUF para llama.cpp. Su relevancia es fundamentalmente educativa y de investigación: sirve como referencia para estudiar el escalado de modelos Mamba2 desde cero, el presupuesto Chinchilla aplicado a modelos de juguete y el flujo completo de entrenamiento, tokenización y exportación. No está orientado a producción ni a tareas de razonamiento complejo.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos del Hub; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (modelo de espacio de estados selectivo), `Mamba2ForCausalLM` |
| Parametros totales | 3.071.760 (3,07 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F32 (GGUF F32 publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint Transformers), GGUF (llama.cpp, F32) |
| Capas | 12 |
| Anchura del modelo (`hidden_size`) | 128 |
| Tamano intermedio SSM | 256 (2 × hidden) |
| Cabezas / dim. de cabeza | 4 / 64 |
| Tamano de estado SSM | 128 |
| Grupos de cabeza (`n_groups`) | 2 |
| Kernel de convolucion depthwise | 4 |
| Vocabulario | 8.192 tokens (BPE a nivel de byte) |
| Normalizacion | RMSNorm (epsilon 0,00001) |
| Embeddings | atados entrada/salida |

## Arquitectura y entrenamiento

La arquitectura es un modelo de espacio de estados selectivo Mamba2 con 12 capas, anchura 128, tamano intermedio SSM de 256, tamano de estado 128, 4 cabezas de dimension 64, 2 grupos de cabeza y kernel de convolucion depthwise de 4. Los embeddings de entrada y salida están atados y el vocabulario es de 8.192 tokens generados con un tokenizador BPE a nivel de byte entrenado por el autor. La longitud de contexto es de 256 tokens.

El entrenamiento se realizó desde cero sobre un corpus parquet local (Common Pile) con 64.384 documentos escaneados y 61.435.200 tokens únicos, lo que supone 20 tokens por parámetro (presupuesto Chinchilla). Se ejecutaron 14.998 pasos de optimizador con AdamW (weight decay 0,0001, clipping de norma de gradiente 1), learning rate pico de 0,0006, warmup de 100 pasos y decaimiento coseno hasta 0,1× del pico. El batch fue de 16 y el bloque de entrenamiento de 256 tokens, procesando 61.431.808 tokens en total. La pérdida final registrada fue de 2,6450 (mínima registrada: 0,8257). El entrenamiento duró 1,6323 horas (01:37:56) con una tasa de 10.454 tokens/s, ejecutado con Burn sobre Vulkan en una AMD Radeon RX 570 Series y una CPU Intel Xeon X5650.

## Capacidades

- Generación de texto causal token a token en inglés, con calidad muy limitada por el tamano del modelo y del corpus.
- Contexto de 256 tokens, suficiente solo para fragmentos muy cortos.
- Exportación a Transformers y a GGUF (llama.cpp), lo que permite inferencia local en CPU o GPU.
- Tokenizador BPE a nivel de byte propio, con vocabulario de 8.192 tokens.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; la model card declara únicamente inglés, aunque las muestras generadas incluyen caracteres de otros alfabetos de forma espuria.

## Casos de uso

- Docencia e investigación sobre arquitecturas SSM: el modelo permite reproducir de principio a fin el entrenamiento de un Mamba2 desde cero en hardware de consumo (RX 570) y estudiar la curva de pérdida y el efecto del presupuesto Chinchilla.
- Validación de pipelines de tokenización y exportación: sirve para probar el flujo completo de entrenamiento con Burn, exportación a safetensors y conversión a GGUF para llama.cpp antes de escalar a modelos mayores.
- Pruebas de integración de llama.cpp y Transformers: al ser un checkpoint mínimo con licencia MIT, es útil como fixture en tests de carga de modelos, cuantización y servidores de inferencia.
- Experimentos de decodificación y muestreo: las muestras de la model card comparan decodificación greedy y muestreo estándar, por lo que el modelo sirve para ilustrar el efecto de distintas estrategias de muestreo en modelos pequeños.
- Benchmarking de infraestructura local: con 3,07 M de parámetros y formato F32, permite medir latencia y throughput de despliegues en CPU/GPU sin requerir recursos significativos.
- Generación de texto exploratoria en entornos educativos: puede producir continuaciones de prompts cortos en inglés, aunque la calidad es baja y no es apto para aplicaciones reales de usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida final de 2,6450, pérdida mínima registrada de 0,8257, 14.998 pasos de optimizador, 61.431.808 tokens procesados, 20 tokens por parámetro y una tasa de entrenamiento de 10.454 tokens/s.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F32 para los 3,07 M de parámetros (más el estado SSM y las activaciones, que son mínimos con contexto de 256 tokens); no se documentan otras cuantizaciones.
- GPU recomendadas: cualquier GPU con soporte Vulkan o CUDA; el propio autor entrenó en una AMD Radeon RX 570 Series. No se requieren A100 ni H100.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU con Vulkan, y también en CPU.
- Opciones de despliegue: Transformers (`Mamba2ForCausalLM`), llama.cpp con el GGUF F32 publicado y Burn sobre Vulkan para entrenamiento. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible para inferencia; en entrenamiento se registraron 10.454 tokens/s en la RX 570.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. La siguiente tabla recoge únicamente los datos disponibles del modelo frente a referencias de la misma categoría (modelos de juguete entrenados desde cero), marcando como no disponible lo que no se ha publicado.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| MooLLM-1.1-mamba2-256ctx-3.07m | 3,07 M | 256 | Mamba2 | MIT | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de generación muy baja: las muestras de la model card incluyen texto incoherente, caracteres de alfabetos no ingleses y fragmentos sin sentido, lo que refleja el tamano reducido del modelo y del corpus.
- Riesgo elevado de alucinación y de repeticiones, especialmente en decodificación greedy, donde las continuaciones colapsan en plantillas repetitivas.
- Contexto limitado a 256 tokens, insuficiente para documentos, conversaciones multi-turno o tareas de razonamiento.
- Idioma: solo inglés declarado; no hay garantía de comportamiento correcto en castellano ni en otros idiomas.
- Sesgos: el entrenamiento se realizó sobre un corpus local de Common Pile sin filtrado documentado, por lo que puede heredar sesgos del corpus; no se han publicado evaluaciones de sesgo.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no es apto para producción por su calidad.
- No se documentan cuantizaciones más allá de F32, ni soporte en servidores de inferencia de alto rendimiento.
- Las métricas de entrenamiento (pérdida 2,6450) no equivalen a rendimiento en tareas; no hay evaluación externa.

## Enlaces

- Hugging Face: https://huggingface.co/moomooai/moollm-1.1-mamba2-256ctx-3.07m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
