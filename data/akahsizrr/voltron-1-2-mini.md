# Akahsizrr/voltron-1.2-mini

## Resumen

Voltron-1.2 Mini es un modelo de lenguaje de tipo texto desarrollado por el usuario Akahsizrr como evolución de su familia Voltron Mini, construida sobre el backbone LiquidAI/LFM3-1.7B. Se presenta como una mejora sustancial en matemáticas, programación competitiva, ciencia y seguimiento de instrucciones respecto a Voltron-1.1 Mini y al modelo base. Su rasgo más distintivo es la incorporación de un módulo de memoria N-gram condicional por dominio, con 3.035B de parámetros dispersos repartidos en seis capas, que se suma a un backbone híbrido de 24 capas con 1.73B de parámetros activos.

La arquitectura del backbone es un transformer híbrido de la familia Lfm3ForCausalLM, que combina 13 capas convolucionales, 5 de atención deslizante y 6 de atención completa, con un tamaño oculto de 2.048 y FFN SwiGLU de 7.680. El módulo N-gram añade tablas de embeddings de hasta 3.035B de parámetros que pueden descargarse a RAM del sistema o a SSD mediante `mmap` del sistema operativo, manteniendo el uso de VRAM en GPU por debajo de 4,2 GB en BF16. La longitud de contexto declarada es de 262.144 tokens y el vocabulario de 128.000 tokens, compartido con el tokenizador de LFM3 y con etiquetas think nativas para razonamiento.

El modelo resulta relevante para quienes buscan capacidades de razonamiento y código en un tamaño reducido con requisitos de VRAM muy contenidos, a costa de una complejidad de despliegue mayor (módulo externo, `trust_remote_code`, transformers >= 5.0). Su licencia heredada es la LFM Open License, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Lfm3ForCausalLM (24 capas: 13 conv, 5 sliding_attention, 6 full_attention) + módulo de memoria N-gram condicional de 6 capas |
| Parametros totales | 1.990.945.536 (según safetensors del repo); el autor declara 1.73B activos de backbone + 3.035B dispersos del módulo N-gram |
| Parametros activos | 1.73B (backbone); el módulo N-gram es disperso y se consulta por hash |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (la model card solo documenta ejecución en BF16) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License (heredada de LiquidAI/LFM3-1.7B), etiquetada como "other" |
| Formato de pesos | safetensors (model.safetensors) + directorio ngram_mmap/ con ficheros .pt (layer_0_embed.pt .. layer_5_embed.pt y dense_meta.pt) |

## Arquitectura y entrenamiento

El backbone es un transformer híbrido de 24 capas que alterna convoluciones y atención: 13 capas convolucionales, 5 de atención deslizante y 6 de atención completa, con `d_model = 2.048`, FFN SwiGLU de `d_ff = 7.680` y 16 cabezas de query frente a 4 de KV (`head_dim = 128`). Los embeddings no están atados (`tie_word_embeddings=false`), lo que explica un peso en BF16 de aproximadamente 3,98 GB para el backbone. La lineage declarada es LiquidAI/LFM3-1.7B → voltron-1-mini → voltron-1.1-mini → voltron-1.2-mini, es decir, un fine-tuning encadenado sobre el modelo base de LiquidAI.

La innovación principal es el módulo de memoria N-gram condicional: seis capas adjuntas en los límites de atención `[2, 6, 10, 14, 18, 22]`, con hashing multi-orden de tokens (n = 2, 3, 4) mediante módulos primos, preservando espacios en blanco, mayúsculas y símbolos de código y matemáticas. La consulta combina coincidencia clave/consulta normalizada con RMSNorm, una puerta de dominio sigmoide aprendida y una convolución dilatada causal en profundidad (`kernel_size=4`, `dilation=2`). Las tablas de 3.035B de parámetros se reparten en dos configuraciones de dimensión: capas `[2, 10, 18]` con `D=1536` y capas `[6, 14, 22]` con `D=3072`. El módulo se puede descargar a RAM de CPU o SSD mediante `mmap=True` de PyTorch, con coste de VRAM prácticamente nulo, o cargarse en CUDA en GPUs de 16 GB o más para maximizar el throughput. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, con resultados declarados de 88,39% strict en IFEval sobre 541 prompts.
- Razonamiento matemático: 89,80% en MATH-500 y 56,67% en AIME 2026 con presupuesto de pensamiento de 16K tokens.
- Programación y código: 93,29% pass@1 en HumanEval y 36,46% pass@1 en LiveCodeBench test6.
- Razonamiento científico: 56,06% en GPQA Diamond sobre 198 preguntas.
- Modo de pensamiento con etiquetas think nativas del tokenizador LFM3, activable durante la inferencia.
- Capacidad de memoria de contexto largo gracias a los 262.144 tokens de ventana.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes ni de razonamiento multi-paso más allá del modo de pensamiento.
- No se documenta capacidad de visión ni de audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de código en producción: el modelo alcanza 93,29% pass@1 en HumanEval y puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o proponer parches, con la ventaja de requerir menos de 4,2 GB de VRAM en BF16 si se descarga el módulo N-gram a RAM.
- Resolución de problemas matemáticos y científicos: con 89,80% en MATH-500 y 56,06% en GPQA Diamond, es adecuado para asistentes de estudio, verificación de derivaciones y tutoría técnica en entornos con presupuesto de GPU limitado.
- Programación competitiva y entrenamiento algorítmico: su 36,46% pass@1 en LiveCodeBench test6 lo sitúa por encima de su modelo base y de las versiones anteriores, útil para generar soluciones candidatas y explicar estrategias algorítmicas.
- Asistentes conversacionales con instrucciones estrictas: el 88,39% strict en IFEval indica que respeta formatos, restricciones de longitud y estructuras pedidas, lo que lo hace apto para generar respuestas con formato fijo en atención al cliente o generación de informes.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer información o responder preguntas sobre contratos, expedientes o bases de código extensas en una sola pasada.
- Despliegue en hardware de consumo: al poder mantener las tablas N-gram en RAM del sistema o en NVMe, el modelo puede ejecutarse en estaciones de trabajo con GPU de gama media-alta y 16 GB o más, o incluso con menos VRAM en configuraciones de offload.
- Experimentación e investigación en arquitecturas híbridas: sirve como banco de pruebas para estudiar el efecto de módulos de memoria N-gram condicional sobre un backbone convolucional y de atención.

## Benchmarks y rendimiento

Resultados declarados por el autor, en BF16 y con pensamiento activado sobre las particiones completas de cada benchmark:

| Benchmark | LFM3-1.7B (base) | Voltron-1 Mini | Voltron-1.1 Mini | Voltron-1.2 Mini |
|---|---|---|---|---|
| LiveCodeBench test6 pass@1 | 20,11% | 24,34% | 29,60% | 36,46% |
| LiveCodeBench test6 pass@5 | 25,71% | 32,57% | 34,86% | 44,00% (77/175) |
| HumanEval pass@1 | 64,02% | 67,07% | 85,98% | 93,29% (153/164) |
| MATH-500 | no disponible | no disponible | 88,80% | 89,80% (449/500) |
| AIME 2026 accuracy (16K) | 40,80% | 44,20% | 52,50% | 56,67% |
| AIME 2026 pass@any (4 muestras) | 50,00% | 56,70% | 70,00% | 76,67% (23/30) |
| AIME 2025 accuracy (8K) | no disponible | no disponible | 30,00% | 48,33% |
| IFEval strict pass@1 (541 prompts) | 72,46% | 72,09% | 81,70% | 88,39% |
| IFEval strict pass@5 | no disponible | no disponible | no disponible | 95,75% |
| IFEval loose pass@1 | 77,82% | 75,60% | 83,36% | 89,87% |
| IFEval loose pass@5 | no disponible | no disponible | no disponible | 96,86% |
| GPQA Diamond (198 preguntas) | 42,93% | 46,46% | 50,00% | 56,06% (111/198) |

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 4,2 GB para el backbone si las tablas N-gram se descargan a RAM o SSD mediante `mmap`; el módulo N-gram añade 3.035B de parámetros dispersos que, si se cargan en CUDA, requieren una GPU de 16 GB o más.
- GPU recomendadas: para carga completa del módulo N-gram en GPU, A100, H100 o RTX 4090 (16 GB o más); para el modo con offload a RAM, GPUs de consumo con 8-16 GB pueden ser suficientes, aunque no se publican cifras concretas de latencia.
- Cabe en GPU de consumo: sí, en configuraciones con offload del módulo N-gram; con carga completa en CUDA se recomienda una GPU de 16 GB o superior.
- Opciones de despliegue: transformers >= 5.0 con `trust_remote_code=True` y PyTorch >= 2.5.0, tal como indica la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voltron-1.2 Mini | 1.73B activos + 3.035B N-gram dispersos | 262.144 | 93,29% | 89,80% | LFM Open License | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible en la información | 64,02% | no disponible | LFM Open License | Hugging Face |
| Voltron-1.1 Mini | no disponible | no disponible | 85,98% | 88,80% | LFM Open License (heredada) | Hugging Face |

La comparativa se limita a la familia Voltron y al modelo base, ya que la información proporcionada no incluye datos de otros modelos de tamaño similar. No se dispone de datos de benchmarks de alternativas externas para una comparación directa.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 9 likes en Hugging Face en el momento de la consulta, por lo que su validación por parte de la comunidad es muy limitada.
- Los benchmarks son resultados autodeclarados por el autor; no se han verificado de forma independiente.
- La licencia LFM Open License condiciona el uso comercial; es necesario revisar sus términos antes de desplegar el modelo en producción.
- El despliegue requiere `transformers >= 5.0`, `trust_remote_code=True` y la carga de un módulo externo (`voltron_ngram.py` y `ngram_mmap/`), lo que añade complejidad y riesgo de incompatibilidades frente a modelos estándar.
- El uso de `trust_remote_code` implica ejecutar código del autor del modelo, con el riesgo de seguridad asociado.
- No se documentan los idiomas soportados, por lo que el rendimiento fuera del inglés es incierto.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un fine-tuning sobre un modelo de 1,7B, es previsible que herede las limitaciones del modelo base en conocimiento factual.
- Las capacidades de tool calling, agentes y multimodalidad no están documentadas, por lo que no deben asumirse.
- El rendimiento en los benchmarks se ha medido con pensamiento activado y presupuestos de tokens específicos (16K en AIME 2026, 8K en AIME 2025); sin ese modo, los resultados pueden ser inferiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akahsizrr/voltron-1.2-mini
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Versión anterior Voltron-1.1 Mini: https://huggingface.co/Akahsizrr/voltron-1.1-mini
