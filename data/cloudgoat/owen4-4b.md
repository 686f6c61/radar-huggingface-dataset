# CloudGoat/Owen4-4B

## Resumen

Owen4-4B es un checkpoint de generación de texto publicado por el usuario CloudGoat en Hugging Face, construido a partir del decodificador de texto de Qwen/Qwen3.5-4B. No se trata de un modelo entrenado desde cero, sino de un retrofit: se congela el backbone original y se le añaden tres componentes entrenables (un portador residual multicanal, una memoria de n-gramas y unos indexadores de atención dispersa) hasta sumar unos 4.210 millones de parámetros totales. Se distribuye como un único `from_pretrained` con arquitectura personalizada (`Owen4ForCausalLM`, `model_type: "owen4"`), lo que obliga a usar `trust_remote_code=True`.

El interés del modelo es experimental: demuestra que es posible incorporar mecanismos de arquitecturas más grandes (concretamente, el estilo de Qwen4-35B-A3B) sobre un backbone pequeño congelado, entrenando solo unos 5,2 millones de parámetros de acoplamiento. La model card reporta mediciones de perplejidad y de destilación de atención dispersa, así como una verificación de empaquetado con diferencias inferiores al 0,11 % respecto a la referencia.

Es relevante ahora por su enfoque metodológico (retrofit barato, atención dispersa destilada, memoria de n-gramas) más que por su rendimiento bruto. El autor advierte explícitamente de que no hay caché KV y de que la ruta de atención dispersa no está conectada en el forward empaquetado, por lo que el modelo no está pensado para producción tal cual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-4B) con retrofit: Gated Residual de 4 ramas, memoria de n-gramas y indexadores QSA de atención dispersa |
| Parametros totales | 4.210.994.434 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 y adjuntos en FP32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 shards), con código Python personalizado (`modeling_owen4.py`, `configuration_owen4.py`) |

## Arquitectura y entrenamiento

El modelo parte del decodificador de texto de Qwen3.5-4B (4.205.751.296 parámetros en BF16) y le añade tres bloques entrenables sobre backbone congelado. El primero es GR (Gated Residual), un retrofit de hyper-connections de 4 ramas en su forma de etapa 1: un portador residual de 4 flujos por capa, lectura simplex `A_m` con inicialización cíclica suavizada por épsilon, ganancias de escritura acotadas `B = 1 + 0.5·tanh φ`, mezcla residual fijada a identidad y reducción por media a la salida. Solo se entrenan los parámetros de lectura y escritura (δ y φ por capa, 256 escalares en total).

El segundo es NGM (n-gram memory), que inyecta medias de embeddings de 2-gramas y 3-gramas normalizadas por RMS en las capas 1 y 14, con compuerta `ReLU(cos(h, g_n))` y un escalar λ aprendido por capa (2 parámetros). El tercero es QSA (Qwen Sparse Attention), un indexador comprimido aprendido (d_idx = 128) por capa de atención completa (capas 3, 7, …, 31) que puntúa bloques de 4 tokens y se entrena por destilación KL de la distribución de masa por bloque de la atención densa; aporta 5.242.880 parámetros.

El entrenamiento documentado comprende un piloto M4a sobre wikitext-103 de 2930 pasos (unos 3,0 millones de tokens) para GR y NGM, con pérdida EMA final de 2,2575 partiendo de 2,5196, y una destilación M4b de QSA de 300 pasos con secuencia 4096, bloque 4, presupuesto del 12,5 % y lr 1e-3. No se mencionan RLHF ni DPO. El paquete no incluye la torre de visión ni la cabeza MTP del modelo base, y `lm_head` está atado al embedding de entrada.

## Capacidades

- Generación de texto conversacional en inglés y japonés, heredada del decodificador de Qwen3.5-4B.
- Razonamiento y conocimiento general en la medida en que lo aporte el backbone congelado; no se documentan evaluaciones específicas.
- Generación de código y matemáticas: no se han publicado resultados que las respalden en la información disponible.
- Sin soporte documentado de tool calling ni de function calling.
- Sin soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingües limitadas a inglés y japonés según la model card.
- Sin visión ni audio: la torre de visión del modelo base no está incluida en el paquete.
- Sin modo de pensamiento explícito documentado.
- Mecanismos internos destacables: memoria de n-gramas en capas 1 y 14 e indexadores QSA presentes como parámetros, aunque la ruta dispersa no está conectada en el forward empaquetado.

## Casos de uso

- Investigación sobre retrofits de arquitectura: sirve para reproducir y estudiar el efecto de hyper-connections, memoria de n-gramas y atención dispersa sobre un backbone congelado, ya que la model card documenta el protocolo de perplejidad y los resultados de equivalencia en etapa 0.
- Experimentos de destilación de atención dispersa: los indexadores QSA y los scripts `qsa.py` y `wrap.py` incluidos permiten analizar la captura de masa por bloque y la relación NLL dispersa/densa (0,99811) sobre wikitext-103.
- Evaluación de memoria de n-gramas: las capas 1 y 14 con λ aprendido ([-0,041, 0,1311] tras el piloto) permiten estudiar la inyección de medias de 2-gramas y 3-gramas en modelos pequeños.
- Generación de texto en inglés y japonés en entornos de investigación con una sola GPU consumer: el modelo cabe en una RTX 3060 con 8,49 GiB de VRAM en BF16 durante la evaluación, según la verificación del autor.
- Reproducción de benchmarks de perplejidad: el paquete se puede recargar con el mismo protocolo (8 textos fijos, 4 textos fijos y wikitext-103 con 24 bloques y 98.280 tokens) para validar el empaquetado.
- Docencia y divulgación sobre arquitecturas híbridas: el código personalizado y la composición por componentes (GR, NGM, QSA) facilitan explicar cómo se acoplan módulos entrenables a un modelo congelado.
- Prototipado de bajo coste en japonés o inglés: para tareas de generación simple sin requisitos de latencia, dado que no hay caché KV y el forward es completo en cada paso.

## Benchmarks y rendimiento

Resultados de perplejidad medidos por el autor (pre-empaquetado, Tesla T4, BF16, sdpa):

| Conjunto | Nativo | + GR+NGM | + GR+NGM+QSA |
|---|---|---|---|
| 8 textos fijos | 8,2595 | 8,1686 | 8,1686 |
| 4 textos fijos | 7,4517 | 7,4725 | 7,4725 |
| wikitext-103 test, 24 bloques (98.280 tokens) | 8,5977 | 8,0409 | 7,9847 |

Verificación del paquete empaquetado frente a la referencia M4b GR+NGM:

| Conjunto | Empaquetado | Referencia M4b | Diferencia |
|---|---|---|---|
| 8 textos fijos | 8,1715 | 8,1686 | +0,035 % |
| 4 textos fijos | 7,4806 | 7,4725 | +0,109 % |
| wikitext-103 test, 24 bloques (98.280 tokens) | 8,0407 | 8,0409 | −0,002 % |

Equivalencia en etapa 0 (8 textos fijos, EN 4 / JA 4, 310 tokens, PPL base 8,2595):

| Configuración | PPL | vs base |
|---|---|---|
| Base (bucle segmentado) | 8,2595 | exacto (dif. 0,0) |
| + GR en inicialización | 8,2727 | +0,160 % |
| + GR + NGM en inicialización (λ=0,1) | 8,4968 | +2,87 % |

Destilación QSA (M4b, 300 pasos): KL media por capas de 1,7424 a 0,5169; captura de entrenamiento de 0,3953 a 0,8405; captura media en evaluación 0,842 (mínimo 0,716 en la capa 3); relación NLL dispersa/densa 0,99811 (relación de PPL real 0,99604); NIAH superado en profundidades 0,25, 0,5 y 0,75.

No medidos: precisión de generación en GSM8K y velocidad de inferencia.

## Requisitos de hardware

- VRAM estimada: 8,49 GiB en pico durante la evaluación del paquete en BF16, medido en una RTX 3060. Una carga por defecto en FP32 duplica el consumo, según advierte el autor.
- GPU recomendadas: RTX 3060 (verificada por el autor), y por capacidad, cualquier GPU con al menos 10-12 GB de VRAM para BF16; A100 y H100 son compatibles pero no se documentan mediciones en ellas.
- Cabe en GPU consumer: sí, al menos en RTX 3060 con 12 GB; no se documenta en GPUs de 8 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `dtype=torch.bfloat16`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada `owen4` hace improbable su uso directo en esos motores sin adaptación.
- Latencia y throughput: no disponibles. El autor indica que no hay caché KV (`use_cache=False`) y que `generate()` ejecuta un bucle de forward completo, correcto pero lento, sin reclamar ninguna cifra de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Owen4-4B | 4,21 B | No disponible | Apache 2.0 | Hugging Face, código personalizado | Retrofit con GR, NGM y QSA; sin caché KV |
| Qwen/Qwen3.5-4B | 4,21 B (decodificador) | No disponible | No disponible | Hugging Face | Modelo base congelado del que deriva Owen4-4B |
| Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | Referencia arquitectónica citada por el autor (GR de 4 ramas); no se aportan especificaciones |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay caché KV: `generate()` ejecuta un forward completo en cada paso, lo que hace la inferencia lenta y desaconsejable para producción interactiva.
- La ruta de atención dispersa QSA no está conectada en el forward empaquetado: los indexadores se incluyen como parámetros y `config.qsa_sparse` existe con valor por defecto `False`, pero los resultados dispersos se obtuvieron con la implementación independiente `qsa.py` / `wrap.py`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_owen4.py` y `configuration_owen4.py` antes de usarlo.
- La carga por defecto en FP32 duplica el consumo de memoria; es necesario especificar `dtype=torch.bfloat16`.
- Idiomas limitados a inglés y japonés según la model card; no se documenta cobertura adicional.
- No se han publicado evaluaciones de precisión en tareas generativas (GSM8K, HumanEval) ni de velocidad, por lo que no hay evidencia de rendimiento más allá de la perplejidad.
- Riesgo de alucinación y sesgos: no documentados por el autor; son los heredados del backbone Qwen3.5-4B, sin que se aporte información específica.
- El paquete excluye la torre de visión y la cabeza MTP del modelo base, por lo que no reproduce todas las capacidades de Qwen3.5-4B.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-4B conviene verificar las condiciones del modelo base y de los datos de entrenamiento empleados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, publicado en diciembre de 2026: no hay validación independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CloudGoat/Owen4-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
