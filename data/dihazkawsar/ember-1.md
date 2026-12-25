# dihazkawsar/Ember-1

## Resumen

Ember 1 es un modelo de lenguaje de solo texto de tipo Mixture-of-Experts (MoE) con 462,49 M de parámetros totales (~120 M activos por token), entrenado desde cero por MD Hasnat Ibn Kawsar Dihaz (`dihazkawsar`, Bangladés). Emplea una disposición compacta inspirada en DeepSeek-V4.1-Flash: una columna vertebral de 437,89 M de parámetros, una cabeza de predicción multi-token DSpark de 5 tokens (24,60 M), tablas de búsqueda N-gram Engram y una ventana de contexto de 262.144 tokens.

El modelo está pensado para tareas de razonamiento, generación de código, uso de herramientas (tool calling) y cargas agénticas dentro de un presupuesto de hardware muy reducido, lo que lo hace interesante como banco de pruebas para arquitecturas MoE modernas (atención dispersa comprimida CSA2, hiper-conexiones Sinkhorn mHC, predicción multi-token) en un tamaño que cabe en una única GPU de consumo.

Es relevante ahora porque combina un contexto de 256K (ampliado con YaRN 8x) y decodificación especulativa con MTP en un modelo de menos de 500 M de parámetros, licencia MIT y artefactos de cuantización GGUF desde 1,5 bits hasta 16 bits, además de compatibilidad declarada con transformers, vLLM, llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (`DeepseekV41ForCausalLM` / `deepseek_v41`), 12 bloques (6 encoder, 6 decoder) + 1 bloque DSpark MTP |
| Parametros totales | 462,49 M (437,89 M backbone + 24,60 M cabeza DSpark) |
| Parametros activos | ~120 M por token (top-4 de 63 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens (YaRN 8x desde 32.768 base, capa candidata 6) |
| Tipos de cuantizacion | BF16 nativo con QAT en KV-cache FP4 E2M1/E4M3; GGUF de 1,5 bits a 16 bits en el repo `Ember-1-GGUF` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) y GGUF externo |

Otras especificaciones: hidden size 512; atención CSA2 (compressed sparse attention) con 8 cabezas de consulta, 1 cabeza KV comprimida, dimensión de cabeza 64, ventana deslizante 128 y selección de índices top-256; flujo residual con 4 flujos de hiper-conexiones Sinkhorn (mHC); memoria condicional Engram N-gram en capas 1 y 4 (99.092 tokens comprimidos); cabeza especulativa DSpark de 5 tokens con 16 expertos enrutados y top-2.

## Arquitectura y entrenamiento

Ember 1 usa una arquitectura MoE compacta derivada del diseño DeepSeek-V4.1-Flash. Cada bloque combina atención CSA2 (atención dispersa comprimida con una única cabeza KV comprimida y selección top-256 de índices sobre ventana deslizante de 128), 63 expertos enrutados más uno compartido con top-4 y puerta sqrtsoftplus con balanceo de carga basado en sesgo, y un flujo residual de cuatro secuencias acopladas mediante Sinkhorn (mHC). Dos capas (1 y 4) incorporan tablas Engram de n-gramas como memoria condicional. La cabeza DSpark permite predicción multi-token de 5 posiciones, utilizable como borrador para decodificación especulativa. El contexto base es de 32.768 tokens, extendido a 262.144 mediante YaRN 8x. Los pesos se almacenan en BF16, con cuantización entrenada (QAT) en formato FP4 E2M1/E4M3 para la caché KV.

El entrenamiento se dividió en cuatro fases: pretraining desde cero con 1.000 M de tokens en una H100 (pérdida de validación final 3,0033); extensión de contexto progresiva a 8K y 16K con YaRN 8x; SFT de 3 épocas (924 pasos, LR pico 1,5e-4, pérdida de validación 1,6372) sobre 5.065 conversaciones mezcladas del dataset `dihazkawsar/Ember-1-Distill-5K`, con máscara de pérdida solo en turnos del asistente según la plantilla `chat_template.jinja`; y una fase de entrenamiento MTP de 1.000 pasos (LR 3e-4, pérdida final DSpark 2,1834) con el backbone congelado.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat y modo de razonamiento opcional activable con `enable_thinking=True` (etiquetas think).
- Razonamiento multi-paso y modo de «pensamiento» integrado en la plantilla.
- Generación de código (Python y otros lenguajes habituales de pretrain), matemáticas básicas y notas de seguridad, con fiabilidad limitada por el tamaño.
- Tool calling / function calling y soporte para flujos agénticos declarados en las etiquetas del modelo.
- Predicción multi-token (DSpark) pensada para decodificación especulativa con modelo borrador externo (`Ember-1-Preview` como drafter).
- Ventana de contexto larga de hasta 262.144 tokens para documentos extensos.
- Caché KV cuantizada en FP4 para reducir memoria en contextos largos.
- Solo texto: no hay visión ni audio declarados.

## Casos de uso

- Asistente conversacional ligero en local: al ser un MoE de ~120 M parámetros activos con licencia MIT, puede ejecutarse en portátiles y en dispositivos de borde con Ollama o llama.cpp para chat en inglés sin conexión.
- Análisis de documentos extensos: su ventana de 256K tokens (con YaRN 8x) permite pasar contratos, informes o bases de código grandes en una sola petición, útil para resumen y extracción de entidades en inglés.
- Prototipado de agentes y tool calling: las etiquetas del modelo declaran soporte de tool calling y flujos agénticos; puede servir como herramienta de bajo coste para validar pipelines de agentes (ReAct, uso de APIs) antes de migrar a modelos mayores.
- Investigación de arquitecturas MoE y decodificación especulativa: reproducible y con solo 1.000 M de tokens de pretraining, es un banco de pruebas para CSA2, mHC, Engram y DSpark con coste de entrenamiento mínimo.
- Generación de código asistida en entornos de recursos limitados: integrable en editores locales o en pipelines de CI/CD para autocompletado, generación de tests y explicaciones de código en inglés, siempre con revisión humana.
- Educación y demos técnicas: sirve para ilustrar cómo funcionan MoE, ya que los pesos son pequeños (repo de 2,1 GB) y el código de inferencia es estándar en transformers.
- Primer filtro de triaje en seguridad: puede usarse para etiquetar correos o logs sospechosos en inglés en entornos de baja criticidad, con escalado a un modelo mayor cuando marque riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- En BF16, el modelo (462,49 M parámetros más caché KV) ocupa aproximadamente 1,0-1,5 GB de VRAM con contextos cortos; el repo pesa 2,1 GB.
- En GGUF (1,5 a 16 bits según `Ember-1-GGUF`), la huella puede bajar de ~200 MB con cuantizaciones muy bajas.
- El contexto de 262.144 tokens requiere caché KV FP4 y aumenta mucho la memoria; en la práctica hay que dimensionar según la ventana utilizada (vLLM se lanza en el ejemplo con `--max-model-len 32768`).
- Cabe holgadamente en GPUs de consumo: RTX 3060/4060, RTX 3090, RTX 4090, incluso portátiles con GPU integrada de gama media; en CPU con llama.cpp es viable aunque más lento.
- Para entrenamiento o experimentos grandes se usó una H100 durante el pretraining de 1.000 M de tokens.
- Despliegue: transformers con `trust_remote_code=True`, vLLM (`--trust-remote-code --dtype bfloat16`), llama.cpp, Ollama y GGUF.
- Para decodificación especulativa se recomienda el archivo borrador DSpark externo del repo GGUF.
- Latencia y throughput estimados: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Ember 1 | 462,49 M / ~120 M | 262.144 (YaRN 8x) | MIT | MoE con CSA2, mHC, Engram, DSpark MTP; solo inglés; entrenado con 1.000 M de tokens |
| SmolLM2-360M | ~360 M densos | 8.192 | Apache 2.0 | Modelo denso de Hugging Face; más tokens de entrenamiento y mejor base empírica, pero contexto mucho menor |
| Qwen2.5-0.5B | ~500 M densos | 32.768 | Apache 2.0 | Multilingüe, base sólida en código y matemáticas; sin MoE ni MTP |
| DeepSeek-V4.1-Flash (referencia de diseño) | No disponible | No disponible | No disponible | Ember 1 adopta su disposición, pero no hay cifras comparables en la información disponible |

La comparación cuantitativa de rendimiento no está disponible porque Ember 1 no publica resultados de benchmarks; cualquier comparación con estos modelos es cualitativa.

## Limitaciones y advertencias

- Con 462,49 M de parámetros y 1.000 M de tokens de pretraining, el conocimiento del mundo y la fiabilidad en código son muy inferiores a los de modelos mayores; el propio autor pide revisar código, matemáticas, notas de seguridad y textos médicos.
- Riesgo de alucinación alto en dominios fuera del dataset de SFT (5.065 conversaciones), que puede sesgar además el estilo de respuesta.
- Solo inglés: no hay soporte multilingüe declarado, por lo que el uso en castellano dará resultados pobres.
- El contexto anunciado de 262.144 tokens depende de YaRN 8x y de la cuantización FP4 de la caché KV; el comportamiento real a máxima longitud no está verificado con benchmarks públicos.
- Requiere `trust_remote_code=True` en transformers y vLLM por usar arquitectura personalizada (`deepseek_v41`), lo que implica ejecutar código del repositorio.
- El modelo es una versión muy reciente (publicada en diciembre de 2026) con 132 descargas y 1 like: el ecosistema y la validación comunitaria son mínimos.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías de idoneidad; la responsabilidad de validar resultados en producción recae en el integrador.
- La decodificación especulativa con DSpark requiere cargar el archivo borrador externo; no está claro su impacto real sin mediciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dihazkawsar/Ember-1
- Quantizaciones GGUF y archivo DSpark externo: https://huggingface.co/dihazkawsar/Ember-1-GGUF
- Checkpoint base pretrained: https://huggingface.co/dihazkawsar/Ember-1-Preview
- Dataset de SFT: https://huggingface.co/datasets/dihazkawsar/Ember-1-Distill-5K
- Scripts de entrenamiento y exportación: https://huggingface.co/datasets/dihazkawsar/ember-1-toolkit
