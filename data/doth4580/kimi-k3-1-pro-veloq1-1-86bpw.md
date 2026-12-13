# doth4580/Kimi-K3.1-Pro-VeloQ1-1.86bpw

## Resumen

Kimi-K3.1-Pro-VeloQ1-1.86bpw es un paquete de cuantización de tipo VeloQ1 creado por el usuario doth4580 sobre el modelo base moonshotai/Kimi-K3.1-Pro, un modelo multimodal de tipo MoE (mezcla de expertos) orientado a tareas agénticas y razonamiento. El pack comprime los 2,8 billones de parámetros totales del modelo original (104B activos) hasta 1,86 bits por peso en los expertos enrutados, empleando una combinación de técnicas propietarias: trellis de desplazamiento de bits con calibración hessiana, asignación variable de tasa por experto, y un núcleo denso en NVFP4 junto con una espina dorsal en BF16.

El modelo base cuenta con 93 capas (69 KDA y 24 Gated DSA), 896 expertos Latent MoE con top-16, una ventana de contexto de 1M tokens y un codificador visual MoonViT-V2 de 401M de parámetros. La cuantización reduce el peso en disco a 714,5 GB (665,4 GiB), lo que permite su despliegue en clústeres de 8 nodos NVIDIA DGX Spark (GB10) con 128 GiB de memoria unificada coherente por nodo, dejando entre 22 y 25 GiB libres por rango con contexto activo de 256K.

La relevancia de este pack radica en que demuestra que es posible llevar un modelo de razonamiento multimodal de escala industrial a un régimen sub-2-bit sin colapso de la coherencia secuencial ni bucles infinitos de razonamiento, mediante la protección selectiva de expertos críticos para el cierre de pensamiento y la atenuación de deriva en calibración. Está pensado para infraestructuras Blackwell (sm_121a) y requiere el runtime veloGB10 v0.8.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 93 capas (69 KDA + 24 Gated DSA), 896 expertos Latent MoE top-16, activación SiTU-GLU, atención DSA con compuerta |
| Parametros totales | 2,8 billones (modelo base); 44.091.415.296 parámetros reportados en safetensors del pack |
| Parametros activos | 104B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base); 256K contexto activo por defecto en el despliegue VeloQ1; 64K salida máxima |
| Tipos de cuantizacion | 1,86 bpw en expertos enrutados (TFP5 v5, Asym-TFQ5 con RTAQ + CMPQ + JointQ); CHALICE-NVFP4 en núcleo denso; BF16 en espina dorsal crítica; bf12 en caché KV |
| Idiomas soportados | en, zh, code |
| Licencia | kimi-k3.1-pro (other, ver LICENSE del modelo base) |
| Formato de pesos | safetensors (94 shards no-MoE) + contenedores binarios TFP5 v5 (.tffp5) para expertos MoE + pw_v5_tables.bin (codebook PWV5) |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro emplea una arquitectura MoE con 93 capas que combinan 69 capas KDA (atención con decaimiento lineal) y 24 capas Gated DSA (atención dispersa con compuerta). Cada capa contiene 896 expertos Latent MoE con enrutamiento top-16 y activación SiTU-GLU, lo que da un total de 2,8 billones de parámetros con 104B activos por token. El codificador visual MoonViT-V2 aporta 401M de parámetros para el procesamiento image-text-to-text. La ventana de contexto alcanza 1M tokens.

El pack de cuantización VeloQ1 aplica cuatro técnicas principales sobre los 247.296 matrices de expertos enrutados (594,08 GiB): RTAQ (asignación variable de tasa por experto con umbral tau=0,8 y tasas de 1,5 a 4,0 bpw), CMPQ (atenuación de deriva secuencial con lambda=0,05), JointQ (resolución acoplada de escalas con búsqueda Viterbi de trellis L=16 y equilibrado Sinkhorn FP16) y FragCal-DC (calibración con 393.216 tokens que incluyen 8.407 posiciones de cierre de pensamiento). Los expertos críticos para el cierre de razonamiento (13 por capa, 1,45% del total) se fijan a 3,33 bpw para evitar fallos de terminación por debajo de 2 bits, mientras que los expertos fríos se compactan a 1,67 bpw. El núcleo denso (314 matrices, 13,91 GiB) usa NVFP4 legal en PTX con tripletas weight/weight_scale/weight_scale_2, y la espina dorsal crítica permanece en BF16. La integridad se verifica al 100% mediante XXH64.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y cierre controlado de razonamiento.
- Generación de código y matemáticas, con soporte para el idioma "code" declarado en la model card.
- Procesamiento multimodal image-text-to-text mediante el codificador MoonViT-V2 en GPU.
- Soporte de tool calling y function calling, orientado a flujos agénticos.
- Razonamiento agéntico multi-paso con contexto largo (hasta 256K activos en el despliegue VeloQ1).
- Capacidades multilingües en inglés y chino, además de código.
- Decodificación especulativa sin pérdida con temperatura > 0, emparejada con el drafter DSpark-CHALICE-NVFP4.
- Caché KV en bf12 sin pérdida y prefix caching para reutilización de contexto.

## Casos de uso

- Agentes autónomos de razonamiento largo: el modelo puede mantener cadenas de pensamiento extensas con contexto de hasta 256K tokens activos, adecuado para tareas de planificación multi-paso donde la ventana de 1M del modelo base se recorta al contexto activo del despliegue.
- Generación de código en producción: el soporte de tool calling y su naturaleza agéntica permiten integrarlo en pipelines de CI/CD para revisión, generación y corrección automática de parches.
- Análisis de documentos técnicos extensos: con 256K de contexto activo y prefix caching, puede procesar manuales, especificaciones o bases de código completas en una sola sesión.
- Asistencia multimodal sobre imágenes técnicas: el codificador MoonViT-V2 permite interpretar diagramas, capturas de pantalla o documentación escaneada junto con texto.
- Investigación en cuantización extrema: el pack sirve como referencia reproducible para estudiar el comportamiento de modelos MoE a 1,86 bpw y validar técnicas como RTAQ, CMPQ y JointQ.
- Despliegue en clústeres de bajo consumo por nodo: con 82,03 GiB por rango a TP=8 en DGX Spark, es viable ejecutar un modelo de 2,8T en hardware de 128 GiB UMA por nodo, algo imposible con pesos BF16.
- Evaluación de decodificación especulativa sin pérdida: combinado con el drafter DSpark, permite medir aceleración de inferencia manteniendo exactitud en muestreo con temperatura > 0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 82,03 GiB por rango con TP=8 (8 nodos), dejando 22-25 GiB libres por rango con 256K de contexto activo y 64K de salida máxima.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a, 128 GiB UMA coherente) en clúster de 8 nodos; requiere arquitectura Blackwell.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) por el tamaño total del pack (714,5 GB en disco) y la necesidad de memoria UMA coherente entre nodos.
- Opciones de despliegue: runtime veloGB10 v0.8.4 o superior (gb10_inference); no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles en la información disponible.
- Latencia y throughput: no disponibles; la model card menciona decodificación especulativa sin pérdida con temperatura > 0 y drafter DSpark de 1,52 GiB, pero no reporta cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-VeloQ1-1.86bpw (este) | 2,8T total / 104B activos | 1M base, 256K activo | 1,86 bpw expertos + NVFP4 denso | kimi-k3.1-pro (other) | Hugging Face, requiere veloGB10 |
| moonshotai/Kimi-K3.1-Pro (base) | 2,8T total / 104B activos | 1M | BF16 | kimi-k3.1-pro (other) | Hugging Face oficial |
| doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4 | Drafter especulativo (1,52 GiB) | no aplica | NVFP4 + BF16 | no disponible | Hugging Face |
| Inferact/Kimi-K3.1-Pro-DSpark | Drafter especulativo (4,62 GiB) | no aplica | BF16 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La licencia "kimi-k3.1-pro" (other) impone restricciones que deben consultarse en el archivo LICENSE del modelo base antes de cualquier uso comercial.
- El pack solo declara soporte para inglés, chino y código; el rendimiento en castellano no está verificado y podría degradarse.
- La cuantización a 1,86 bpw en expertos enrutados introduce pérdida de precisión respecto al modelo base BF16; no se han publicado métricas de degradación en benchmarks.
- Requiere hardware Blackwell (sm_121a) y el runtime veloGB10 v0.8.4+; no es desplegable en infraestructura convencional ni con runtimes estándar como vLLM o llama.cpp según la información disponible.
- El contexto activo por defecto es 256K, inferior al 1M del modelo base; configuraciones mayores reducen la memoria libre por rango.
- Riesgo de alucinación inherente a modelos de razonamiento de gran escala; la protección de expertos de cierre de pensamiento mitiga bucles, pero no garantiza corrección factual.
- El repositorio tiene solo 59 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria del pack.
- La decodificación especulativa sin pérdida depende del drafter DSpark emparejado; su ausencia puede afectar al rendimiento en latencia.

## Enlaces

- Hugging Face del pack: https://huggingface.co/doth4580/Kimi-K3.1-Pro-VeloQ1-1.86bpw
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Drafter especulativo compañero: https://huggingface.co/doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4
- Runtime veloGB10 v0.8.4: https://github.com/sf-stav/veloGB10/releases/tag/v0.8.4
- Guía de configuración: https://github.com/sf-stav/veloGB10/blob/v0.8.4/docs/usage-guides/KIMI_K31_PRO_SETUP.md
- Metodología VeloQ: https://veloengine.ai/veloq.html
- Drafter BF16 de referencia: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
