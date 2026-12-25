# mradermacher/Quark-150M-128K-Base-GGUF

## Resumen
Quark-150M-128K-Base-GGUF es una colección de cuantizaciones GGUF del modelo base Quark-150M-128K-Base, desarrollado por empero-ai y convertido a formato GGUF por mradermacher. El modelo original es un transformer de lenguaje pequeño de aproximadamente 165 millones de parámetros de pesos completos, diseñado con una ventana de contexto nominal de 128.000 tokens, lo que lo sitúa en la categoría de modelos compactos de contexto largo orientados a investigación.

Su relevancia radica en dos factores. Por un lado, ofrece una ventana de contexto muy amplia para su tamaño, lo que permite experimentación barata con tareas de larga dependencia en hardware de consumo. Por otro, mradermacher publica 12 cuantizaciones estáticas en GGUF (desde Q2_K hasta f16), lo que facilita su ejecución en llama.cpp y Ollama sin necesidad de GPU dedicada.

El modelo está etiquetado como base, en inglés, con licencia Apache 2.0, y no se han publicado resultados de benchmarks ni detalles de la arquitectura en la información disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no disponible el detalle: solo se indica "quark" y "custom_code") |
| Parametros totales | 165.254.528 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (según el nombre del modelo; no verificado en model card) |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas; el modelo base en safetensors no se incluye en este repo) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base empero-ai/Quark-150M-128K-Base más allá de las etiquetas "quark", "small-language-model", "research" y "custom_code" en Transformers. El nombre indica una ventana de contexto de 128.000 tokens, pero no se publican detalles sobre mecanismos de atención (lineal, esparsa, RoPE escalado, etc.), capas ni dimensiones del modelo.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de instrucción, RLHF o DPO. El sufijo "Base" y la etiqueta "conversational" en el Hub sugieren un modelo preentrenado sin ajuste específico de instrucciones, pero no se confirma en la model card.

La contribución de este repo concreto es la conversión a GGUF mediante el pipeline de mradermacher (quantize_version 2, convert_type hf), con cuantizaciones estáticas (no imatrix/weighted). No se han publicado cuantizaciones ponderadas ni imatrix en el momento de la consulta.

## Capacidades
- Generación de texto en inglés como modelo base (sin ajuste de instrucciones documentado).
- Ventana de contexto larga nominal de 128.000 tokens, adecuada para tareas de modelado de lenguaje sobre documentos extensos.
- Ejecución en llama.cpp y otros runtimes compatibles con GGUF.
- Etiqueta "conversational" en el Hub, aunque no hay evidencia de un formato de chat específico en la model card.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: no disponibles más allá del inglés.

## Casos de uso
- Investigación sobre modelos de contexto largo en hardware de consumo: con 165 millones de parámetros y cuantizaciones Q4_K_M de unos 0,2 GB, es posible experimentar con ventanas de 128.000 tokens en una GPU consumer o incluso en CPU.
- Prototipado de modelos de lenguaje pequeños: sirve como referencia para comparar el efecto de la longitud de contexto en modelos de menos de 200 millones de parámetros.
- Pruebas de pipelines GGUF en llama.cpp: útil para validar la integración de modelos custom_code con cuantizaciones K-quant en entornos de investigación.
- Evaluación de perplejidad con distintos niveles de cuantización: al ofrecer desde Q2_K hasta f16, permite medir la degradación de calidad en modelos pequeños.
- Fine-tuning posterior en tareas específicas de dominio en inglés: al ser un modelo base pequeño y Apache 2.0, se puede ajustar en una sola GPU para tareas de clasificación, extracción o generación controlada.
- Educación y demostraciones sobre cuantización GGUF: útil para explicar la diferencia entre Q4_K_S, Q4_K_M, IQ4_XS y Q8_0 con un modelo de tamaño manejable.
- Experimentos de recuperación y modelado de documentos largos en inglés: la ventana de 128.000 tokens permite probar técnicas de atención sobre documentos completos sin necesidad de infraestructura grande.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 0,2 GB para Q2_K a Q5_K y Q6_K; aproximadamente 0,3 GB para Q8_0; unos 0,4 GB para f16 (tamaños de archivo reportados en la model card).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona igualmente en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1060, RTX 3060, RTX 4090, etc.) y también en Raspberry Pi o portátiles sin GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El repo está etiquetado como "endpoints_compatible".
- Latencia y throughput estimados: no disponibles. Dado el tamaño (165 millones de parámetros), se espera una generación muy rápida en GPU consumer y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares
No se dispone de datos de benchmarks del modelo, por lo que la comparativa se limita a características estructurales frente a otros modelos pequeños con contexto largo.

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Quark-150M-128K-Base (este) | 165,3 M | 128.000 tokens (nominal) | Apache 2.0 | GGUF (cuantizaciones) | No disponibles |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos directamente comparables de la misma categoría (menos de 200 millones de parámetros con contexto de 128.000 tokens).

## Limitaciones y advertencias
- Es un modelo base sin ajuste de instrucciones documentado: no debe esperarse un comportamiento de asistente fiable sin fine-tuning.
- Ventana de contexto de 128.000 tokens indicada por el nombre, no verificada en la model card; el rendimiento real a longitudes extremas puede degradarse.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo elevado de alucinación y coherencia limitada por el tamaño (165 millones de parámetros).
- No se han publicado benchmarks, por lo que su calidad real frente a alternativas es desconocida.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; la model card recomienda Q4_K_S o Q4_K_M como opciones rápidas y Q8_0 como mejor calidad.
- No hay cuantizaciones imatrix o ponderadas publicadas por el autor en el momento de la consulta.
- Licencia Apache 2.0: permite uso comercial con atribución, pero al ser un modelo base conviene revisar la licencia del modelo original empero-ai/Quark-150M-128K-Base por si hubiera condiciones adicionales.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Quark-150M-128K-Base-GGUF
- Modelo base: https://huggingface.co/empero-ai/Quark-150M-128K-Base
- Página de descarga de mradermacher para este modelo: https://hf.tst.eu/model#Quark-150M-128K-Base-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa que apoya la cuantización (nethype GmbH): https://www.nethype.de/
