# dihazkawsar/Ember-1

## Resumen

Ember 1 es un modelo de lenguaje experimental de tipo Mixture-of-Experts (MoE) desarrollado desde cero por MD Hasnat Ibn Kawsar Dihaz, un creador independiente de Bangladés, y publicado bajo licencia MIT. Con 462,49 millones de parámetros totales (437,89 M en el backbone de la etapa 1 más 24,60 M de una cabeza especulativa DSpark/MTP), se posiciona como un modelo de escala pequeña que busca replicar mecanismos arquitectónicos propios de modelos frontera como DeepSeek-V4.1-Flash en un presupuesto de cómputo mínimo.

El modelo adopta una arquitectura `DeepseekV41ForCausalLM` con encoder-decoder causal, atención dispersa comprimida (CSA2), conexiones hiperbólicas con Sinkhorn de 4 flujos (mHC), MoE sin pérdida auxiliar con 63 expertos enrutados más uno compartido, memoria condicional de n-gramas Engram y predicción multi-token DSpark de 5 tokens. Declara una ventana de contexto de 262.144 tokens mediante extensión YaRN 8× y recuperación jerárquica de bloques candidatos, aunque el entrenamiento real se realizó sobre 1.000 millones de tokens y la extensión de contexto se escaló progresivamente hasta 64K.

Es relevante por su enfoque pedagógico y experimental: demuestra cómo ensamblar técnicas de vanguardia (atención comprimida, MoE disperso, memoria condicional, decodificación especulativa) en un modelo que cabe en hardware de consumo, y publica cuantizaciones GGUF desde 1,5 bits hasta 16 bits junto con soporte para vLLM, llama.cpp y Ollama. No obstante, su tamaño y presupuesto de entrenamiento limitan severamente sus capacidades reales frente a modelos de su misma categoría con miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DeepseekV41ForCausalLM` (`deepseek_v41`): encoder-decoder causal con Compressed Sparse Attention 2, MoE sin pérdida auxiliar y memoria condicional Engram |
| Parametros totales | 462,49 M (437,89 M backbone + 24,60 M cabeza DSpark/MTP) |
| Parametros activos | ~120 M por token (4 expertos enrutados + 1 compartido de 64) |
| Longitud de contexto | 262.144 tokens declarados (YaRN 8× + CSA2, `sliding_window = 128`, `index_topk = 256`); extensión progresiva entrenada hasta 64K |
| Tipos de cuantizacion | GGUF de 1,5 bits a 16 bits; pesos BF16 con QAT FP4 en caché KV (E2M1/E4M3) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

La arquitectura combina 12 bloques transformer (6 encoders + 6 decoders) más un bloque MTP DSpark, con `d_model = 512`, 8 cabezas de consulta, 1 cabeza KV comprimida por MQA (`head_dim = 64`) y un MoE de 63 expertos enrutados más uno compartido con `top_k = 4` y activación `sqrtsoftplus` con `noaux_tc`. Incorpora tablas de memoria condicional Engram en las capas 1 y 4 sobre un vocabulario comprimido de 99.092 entradas, y una cabeza especulativa DSpark de 5 tokens con 16 expertos enrutados y `top_k = 2` para decodificación especulativa.

El entrenamiento se estructuró en cuatro etapas: (1) preentrenamiento desde inicialización aleatoria sobre 1.000 M de tokens en H100, con `val_loss = 3,0033` y `PPL = 21,34`, en BF16 con QAT FP4 en la caché KV; (2) extensión progresiva de contexto de 2K a 8K, 32K y 64K con YaRN 8× y poda jerárquica CSA2 (`candidate_source_layer_id = 6`, bloques de 512 × 8); (3) SFT de destilación multi-profesor sobre 5.000 pares verificados, con cinco profesores especializados (Qwen4-35B-A3B, OrcaSAQ-2-Cyber-27B, Unlimited-SVG, stable-zero123/OpenSCAD y medgemma-2-E4B) y un protocolo de razonamiento `Think → Plan → Test → Verify → Judge → Rethink` con tool calling nativo estilo DeepSeek; (4) entrenamiento de la cabeza DSpark con el backbone congelado (`backbone_max_diff = 0.0`).

## Capacidades

- Generación de texto en inglés con modo de razonamiento estructurado mediante etiquetas think y protocolo de planificación, verificación y revisión.
- Tool calling nativo con sintaxis de llamadas estilo DeepSeek (`<｜DSML｜ calls>`), apto para flujos agénticos.
- Razonamiento agéntico multi-paso y prototipado de flujos de trabajo con herramientas.
- Generación de código, incluyendo tareas de auditoría y revisión.
- Razonamiento en ciberseguridad defensiva: análisis de CVE, auditoría de código y razonamiento tipo CTF (destilado de OrcaSAQ-2-Cyber).
- Generación de SVG vectorial validado con trazas de razonamiento paso a paso.
- Generación de código 3D procedural (OpenSCAD/Trimesh) y flujos de imagen única a 3D.
- Razonamiento médico y biomédico estructurado (destilado de medgemma-2-E4B).
- Ventana de contexto larga declarada de hasta 262.144 tokens.
- Decodificación especulativa con cabeza DSpark de 5 tokens para acelerar la inferencia.
- Capacidades multilingües: únicamente inglés declarado.

## Casos de uso

- Prototipado de agentes locales: el modelo puede orquestar flujos multi-paso con tool calling nativo y caber en una GPU de consumo, lo que permite validar pipelines agénticos antes de escalar a modelos mayores.
- Asistente de código en entornos de desarrollo integrado: genera funciones y revisiones básicas en inglés, con un modo de razonamiento que explicita los pasos de verificación, útil para entornos de aprendizaje y pruebas unitarias automatizadas.
- Auditoría de seguridad educativa: gracias a la destilación de un profesor especializado en ciberseguridad defensiva, puede señalar patrones de CVE y revisar fragmentos de código en entornos de formación, siempre con verificación humana.
- Generación de gráficos vectoriales: produce SVG validado con razonamiento intermedio, adecuado para generar iconos o diagramas simples en pipelines de documentación.
- Modelado 3D procedural: genera código OpenSCAD o scripts Trimesh a partir de descripciones, útil para prototipado rápido de activos 3D en flujos educativos.
- Experimentación en investigación sobre arquitecturas MoE: al implementar CSA2, Engram, mHC y DSpark en un modelo pequeño, sirve como banco de pruebas reproducible para estudiar estas técnicas con recursos limitados.
- Despliegue en edge y dispositivos con recursos restringidos: las cuantizaciones GGUF de 1,5 a 16 bits permiten ejecutarlo en CPU o GPU de gama baja mediante llama.cpp u Ollama para tareas de generación de texto simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de preentrenamiento de la etapa 1: `val_loss = 3,0033` y `PPL = 21,34` sobre el corpus de 1.000 M de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 1 GB para los 462,49 M de parámetros, más overhead de caché KV y activaciones.
- VRAM estimada en GGUF de 4 bits: aproximadamente 300-400 MB; en 1,5 bits, por debajo de 200 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; el modelo fue entrenado en H100, pero la inferencia cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU de consumo: sí, en todas las GPU modernas de consumo e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, vLLM (`--trust-remote-code --dtype bfloat16 --max-model-len 65536`), llama.cpp y Ollama mediante los GGUF publicados en `dihazkawsar/Ember-1-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza DSpark de 5 tokens está diseñada para acelerar la decodificación especulativa, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ember 1 | 462,49 M (MoE, ~120 M activos) | 262.144 declarados | MIT | Hugging Face (safetensors + GGUF) | Experimental, entrenado sobre 1.000 M de tokens |
| Qwen2.5-0.5B | 494 M (denso) | 32.768 | Apache 2.0 | Hugging Face, Ollama, vLLM | Modelo denso maduro con benchmarks publicados |
| SmolLM2-360M | 362 M (denso) | 8.192 | Apache 2.0 | Hugging Face, llama.cpp | Entrenado sobre billones de tokens, benchmarks públicos |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | Referencia arquitectónica citada por el autor; no se dispone de datos verificables |

La comparación directa es difícil porque Ember 1 no publica benchmarks y su presupuesto de entrenamiento (1.000 M de tokens) es órdenes de magnitud inferior al de los modelos densos de tamaño similar, que se entrenan sobre billones de tokens. La ventaja declarada de Ember 1 es su arquitectura MoE dispersa con contexto largo y decodificación especulativa; la desventaja es la ausencia de evaluaciones estandarizadas que permitan validar sus capacidades.

## Limitaciones y advertencias

- Modelo experimental de ~0,46 B de parámetros entrenado sobre solo 1.000 M de tokens: la calidad de generación, el razonamiento y la fidelidad factual son limitados en comparación con modelos de tamaño similar con entrenamiento a gran escala.
- Riesgo elevado de alucinación, especialmente en dominios especializados como medicina, ciberseguridad y código; el autor recomienda verificar todas las salidas.
- Contexto largo declarado de 262.144 tokens, pero la extensión real se entrenó hasta 64K; el rendimiento más allá de esa longitud no está validado.
- Soporte únicamente en inglés; no se declaran capacidades multilingües.
- Sesgos desconocidos: no se publica información sobre composición del dataset ni evaluaciones de sesgo.
- Aunque la licencia es MIT y permite uso comercial, la madurez del modelo y la falta de benchmarks desaconsejan su uso en producción sin evaluación previa.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio; conviene auditar el código antes de desplegarlo.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Las referencias a arquitecturas como DeepSeek-V4.1-Flash y profesores como Qwen4-35B-A3B no son verificables con la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dihazkawsar/Ember-1
- Cuantizaciones GGUF: https://huggingface.co/dihazkawsar/Ember-1-GGUF
- Base preentrenada (etapa 1): https://huggingface.co/dihazkawsar/Ember-1-Preview
- Profesor de código y agentes: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Profesor de ciberseguridad: https://huggingface.co/orcarouter/OrcaSAQ-2-Cyber-27B-Uncensored-GGUF
- Profesor de SVG: https://huggingface.co/baidu/Unlimited-SVG
- Profesor de 3D: https://huggingface.co/stabilityai/stable-zero123
- Profesor médico: https://huggingface.co/ggml-org/medgemma-2-E4B-it-GGUF
