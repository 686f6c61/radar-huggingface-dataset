# ggufvault/granite-4.1-8b-base-i1-GGUF

## Resumen
`ggufvault/granite-4.1-8b-base-i1-GGUF` es una colección de pesos cuantizados en formato GGUF del modelo base `ibm-granite/granite-4.1-8b-base` de IBM, con 8.380.551.168 parámetros (approximately 8,38 B). No es un modelo nuevo: es una redistribución optimizada para inferencia local mediante `llama.cpp`, Ollama, LM Studio, Jan y KoboldCpp, con dos cuantizaciones no lineales de 4 bits generadas con matrices de importancia (`imatrix`): IQ4_NL e IQ4_XS.

El paquete cubre un caso de uso muy concreto: servir un modelo base de 8 B con una ventana máxima de 131.072 tokens en GPU de consumo (aproximadamente 6 GB de VRAM o RAM con las cuantizaciones incluidas) y en entornos sin GPU mediante offload híbrido. La licencia Apache 2.0 permite uso comercial sin restricciones añadidas.

Es relevante ahora porque las cuantizaciones I-Quant aplicadas con `imatrix` preservan mejor la calidad por bit que los K-Quants estándar en rangos de 4 bits o menos, lo que permite ejecutar un modelo de contexto largo (128 K) en tarjetas gráficas de gama media. La disponibilidad de una variante base (no instruct) lo hace adecuado para fine-tuning, evaluación de perplejidad y tareas de generación de texto sin plantilla conversacional impuesta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal, según el campo de arquitectura de la model card) |
| Parámetros totales | 8.380.551.168 (8,38 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | IQ4_NL (4,50 bpw, fichero de 5,04 GB), IQ4_XS (4,25 bpw, fichero de 4,81 GB); protecciones Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia); el modelo base se distribuye en safetensors |
| Runtime verificado | llama.cpp, Ollama, LM Studio, Jan, KoboldCpp, Open WebUI (vía OpenAI-compatible API) |
| Tamaño del repositorio | 9,8 GB |
| Tamaño del fichero GGUF | IQ4_NL: 5,04 GB · IQ4_XS: 4,81 GB |
| RAM/VRAM mínima indicada | IQ4_NL: ~6,1 GB · IQ4_XS: ~5,9 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo causal encadenado con la clase `GraniteForCausalLM`, con 8,38 B de parámetros y soporte declarado de 131.072 tokens de contexto. La model card de la cuantización no detalla el número de capas, dimensiones ocultas, número de cabezas, ni tipo de capa de atención (por ejemplo, si usa RoPE escalado, attention linear o sliding window). Tampoco se describe el corpus de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF o DPO, porque se trata de la variante **base** del modelo, no de la instruct.

No se especifica ninguna innovación técnica propia en esta tarjeta: la aportación del repositorio es la cuantización. ggufvault ha generado las cuantizaciones con `llama.cpp` y matrices de importancia (`imatrix`), aplicando clustering no lineal en las capas lineales y manteniendo ciertos tensores críticos (salida y embeddings) en Q8_0 para contener la pérdida de precisión. No se han publicado valores de perplejidad ni diferencias de calidad respecto al modelo en precisiones superiores.

## Capacidades
- Generación de texto autoregresiva en modo completación, sin plantilla conversacional (modelo base).
- Contexto extenso de hasta 128 K (`-c 131072` en `llama.cpp`, aunque la model card verifica un smoke test con `-c 4096`).
- Soporte de prefill de prompts grandes indicado por la configuración `-fa auto` (Flash Attention donde esté disponible).
- No se anuncia soporte de tool calling ni function calling en esta tarjeta; el flag `--jinja` aparece en configuraciones de `llama-server` para plantillas, pero no se garantiza en un modelo base.
- No se declaran capacidades de razonamiento multi-paso ni «thinking mode».
- No se declaran capacidades multimodales (visión, audio) ni de generación de código evaluadas.
- Multilingüismo no documentado: el campo de idiomas aparece como no disponible.

## Casos de uso
- Fine-tuning de dominio: al ser un modelo base sin instrucciones, es el punto de partida habitual para adaptar a un corpus legal, médico o técnico; se puede trabajar desde el GGUF o, preferiblemente, desde el safetensors original.
- Completación de código en entornos locales: con 128 K de contexto se pueden pasar ficheros completos como prefijo, y con IQ4_XS cabe en GPUs de 8 GB.
- Evaluación de perplejidad en entornos de investigación: útil para cuantificar la degradación introducida por cuantizaciones IQ4 frente a Q8_0 o al peso original.
- Generación de documentación técnica sin dependencia de la nube: instalable en Ollama o LM Studio vía `hf.co/ggufvault/granite-4.1-8b-base-i1-GGUF:IQ4_XS`, con un fichero de 4,81 GB.
- Prototipado de agentes o pipelines RAG: el modelo base no sigue instrucciones de forma fiable, pero sirve para probar la infraestructura de recuperación (llamadas a `llama-server` en `http://127.0.0.1:8080/v1`) antes de cambiar a la variante instruct de Granite 4.1.
- Despliegue en portátiles o equipos sin GPU: con `-ngl 0` y `-fa auto` se ejecuta íntegramente en CPU con unos 6 GB de RAM disponibles; la model card confirma este modo con `-c 4096`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye medidas de perplejidad, MMLU, HumanEval, GSM8K ni comparaciones cuantitativas entre IQ4_NL, IQ4_XS y el modelo original.

## Requisitos de hardware
- VRAM/RAM mínima declarada: ~6,1 GB para IQ4_NL (5,04 GB de fichero) y ~5,9 GB para IQ4_XS (4,81 GB). La model card recomienda añadir 1–2 GB de margen para la caché KV.
- GPUs compatibles razonables: tarjetas de 8 GB (RTX 3070, RTX 4060 Ti, RTX 2070) permiten offload completo de IQ4_XS con contexto moderado; tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, A10, L4, A100, H100) permiten contexto mucho más largo y mayor concurrencia.
- Ejecución sin GPU: el modo `-ngl 0 -fa auto -c 4096` está verificado por ggufvault; para contexto de 32 K o más en CPU conviene vigilar el consumo de memoria del KV-cache.
- Opciones de despliegue documentadas: `llama.cpp` (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/...`), LM Studio, Jan, KoboldCpp y Open WebUI mediante endpoint OpenAI-compatible. La model card no menciona vLLM ni TGI para la variante GGUF (vLLM soporta GGUF experimental, pero no se ha probado aquí).
- Throughput y latencia: no disponibles. No se han publicado mediciones de tokens por segundo en función de GPU y de longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/granite-4.1-8b-base-i1-GGUF (este) | 8,38 B | 131.072 | GGUF (IQ4_NL, IQ4_XS) | Apache 2.0 | Hugging Face; runtime Ollama, LM Studio, llama.cpp |
| ggufvault/granite-4.1-8b-base-GGUF | 8,38 B (mismo modelo base) | 131.072 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.1-8b-base | 8,38 B | 131.072 | safetensors | Apache 2.0 | Hugging Face |
| Otros modelos de ~8 B con cuantización GGUF (por ejemplo, Llama 3.1 8B instruct o Qwen 2.5 7B) | 7–8,4 B | variable (8 K a 128 K) | GGUF | distinta por modelo | Hugging Face |

Rendimiento comparativo: no disponible. No se han aportado métricas de calidad, velocidad o consumo que permitan cuantificar la diferencia frente a los K-Quants o frente al modelo original.

## Limitaciones y advertencias
- Es un modelo **base**: no está afinado para seguir instrucciones ni para mantener el formato de un chat; el comportamiento en diálogo no está garantizado y el campo correspondiente en la tarjeta es explícitamente `base`.
- Alucinación: habitual en modelos base de 8 B sin calibración post-entrenamiento; no se declaran mitigaciones.
- Sesgos y toxicidad: no documentados en la model card; un modelo de IBM con licencia Apache debe evaluarse antes de exponerlo a usuarios finales.
- Cobertura lingüística: el campo de idiomas es «no disponible»; no hay confirmación de calidad en castellano ni de idiomas distintos del inglés.
- Cuantización: las cuantizaciones IQ4 eliminan precisión de forma agresiva; se recomienda medir perplejidad frente a Q8_0 o al safetensors originales antes de adoptar IQ4_XS como definitiva en tareas sensibles.
- Latencia con contexto largo: la ventana de 131.072 tokens está declarada, pero el KV-cache crece linealmente con el contexto. Con `-c 32768` la memoria reservada puede superar los 6 GB declarados para el fichero, por lo que es necesario ajustar `-c` al presupuesto real del equipo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribución y modificación siempre que se mantenga el aviso de licencia; no obstante, conviene verificar las condiciones del modelo base original de IBM.
- Verificación de runtime: la tarjeta solo reporta un smoke test con `-c 4096`; no hay prueba publicada con la ventana completa de 131.072 tokens.
- Repositorio creado y actualizado el 2026-12-29 con 0 descargas y 0 likes en los metadatos del Hub; no existen evaluaciones de la comunidad que respalden la calidad de las cuantizaciones.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.1-8b-base-i1-GGUF
- Fichero IQ4_NL: https://huggingface.co/ggufvault/granite-4.1-8b-base-i1-GGUF/resolve/main/granite-4.1-8b-base.i1-IQ4_NL.gguf
- Fichero IQ4_XS: https://huggingface.co/ggufvault/granite-4.1-8b-base-i1-GGUF/resolve/main/granite-4.1-8b-base.i1-IQ4_XS.gguf
- Variante K-Quant del mismo modelo: https://huggingface.co/ggufvault/granite-4.1-8b-base-GGUF
- Modelo base original: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
