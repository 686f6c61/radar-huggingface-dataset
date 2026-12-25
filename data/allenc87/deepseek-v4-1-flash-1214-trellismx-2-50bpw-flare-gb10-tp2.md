# allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE-GB10-TP2

## Resumen

DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE-GB10-TP2 es un paquete de pesos cuantizados del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario allenc87. No es un modelo entrenado desde cero, sino una exportación de precisión reducida (2,50 bits por peso nominales) pensada exclusivamente para ejecutarse en el runtime propietario NVIDIA Flare/Hyperflare sobre dos nodos NVIDIA GB10 (DGX Spark o ASUS Ascent GX10) con memoria unificada de 128 GB cada uno y enlace dual-rail ConnectX-7 RoCEv2.

El interés de esta ficha es acotado pero técnico: muestra un caso extremo de cuantización híbrida TrellisMX (tasas k2, p25, k3 y k4) combinada con QAD on-policy sobre 268,44 millones de tokens, sin poda de expertos y conservando la rama de visión completa. El resultado son 95,67 GiB de huella fija por rango y una capacidad de caché KV de entre 7,27 y 7,40 millones de tokens sobre un contexto nominal de 1.048.576 tokens.

Su relevancia ahora es doble: por un lado, documenta hasta dónde se puede comprimir un modelo grande para caber en hardware de escritorio de gama alta con memoria unificada; por otro, advierte de una fragmentación creciente del ecosistema, ya que estos pesos no se pueden cargar con Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza MLA en BF16, cabezal draft NVFP4 y cabezal Markov FP8 (detalles completos no disponibles) |
| Parametros totales | no disponible (el autor indica que el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (prefill empaquetado desactivado) |
| Tipos de cuantizacion | Hibrida TrellisMX de 4 tasas `{k2, p25, k3, k4}`: 7.457 capas k2, 3.566 p25, 2.777 k3, 1.560 k4; 2,500 bpw nominal y 2,5542 bpw efectivo con CSF en linea sin perdida; NVFP4 en el cabezal draft; FP8 en el cabezal Markov; BF16 en MLA; QAD on-policy en 2 oleadas a T=1.0 sobre 268,44 M de tokens |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, formato de runtime Flare (no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

La model card describe el modelo como un núcleo de runtime multimodal con paralelismo tensorial TP=2, compilado de forma nativa y autoajustado para SM121. El perfil de inferencia incluye prefill y atención con particionado por filas, muestreo con vocabulario paralelo, decodificación especulativa basada en MTP (DSpark) con 5 tokens draft, capacidad especulativa de 96, presupuesto de grafo de 64 y anchuras de 1 a 6. La concurrencia máxima es de 16 peticiones, el tamaño de fragmento de prefill es de 8192 tokens y la concurrencia de imagen es de 4.

El proceso de construcción parte de los pesos fuente de 2,50 bpw de local-inference-lab y de los ocho shards base no-expertos/no-Engram de deepseek-ai/DeepSeek-V4.1-Flash-1214, a los que se añade un delta de norma/Engram de la oleada 2 de QAD. La cuantización se realizó de forma nativa sobre dos GB10 sin recuantizar, conservando cuatro shards Engram nativos y la rama de visión completa, y sin podar expertos. El contrato de muestreo está fijado en temperature=1.0, top_p=1.0, top_k=-1 y min_p=0.0, con repetition_penalty ajustable solo entre 1.0 y 1.1 y semilla controlada por petición. La pila de exportación incluye hyperflare-inference posterior a v0.7.11, FlashInfer con parches específicos para SM121, torch 2.14.1+cu132, Triton 3.8.0 y CUDA 13.2.

## Capacidades

- Generación de texto y razonamiento multimodal: la pipeline declarada es image-text-to-text y se conserva la rama de visión.
- Procesamiento de imágenes en contexto: el runtime admite concurrencia de imagen de 4 y prefill de hasta 8192 tokens por fragmento.
- Contexto largo: 1.048.576 tokens nominales, con caché KV dimensionada para más de siete veces esa ventana.
- Decodificación especulativa MTP con anchuras de verificación de 1 a 6.
- Cacheado de filas Engram en disco con prefetch anticipado (tasa de acierto del 68,4 % según la model card).
- Servicio HTTP con `flare orbit run` sobre dos nodos, con nombre de modelo servido configurable.
- Muestreo determinista por contrato fijo (temperature 1.0, top_p 1.0, top_k -1).
- No se documentan capacidades de tool calling, function calling, agentes o matemáticas específicas en la información disponible.

## Casos de uso

- Inferencia multimodal sobre documento largo: con 1.048.576 tokens de contexto y prefill de 6.444 tokens/s a 128K, el modelo permite analizar conjuntos de imágenes y texto extensos en una sola pasada sin trocear el contexto.
- Servicio de chat concurrente en dos nodos: con hasta 16 peticiones simultáneas y 246,5 tokens/s agregados a C=16 en contexto de 8K, es adecuado para un despliegue interno de atención a un equipo pequeño.
- Procesamiento por lotes de descripciones de imagen: la concurrencia de imagen de 4 y el prefill rápido permiten clasificar o describir lotes de imágenes en un flujo offline.
- Evaluación de cuantización extrema: el paquete sirve como referencia reproducible para medir el impacto de 2,50 bpw con QAD en comparación con el modelo base sin cuantizar.
- Banco de pruebas de runtimes propietarios: útil para equipos que quieran evaluar Flare/Hyperflare frente a vLLM o SGLang en hardware GB10 antes de comprometerse con un formato.
- Investigación sobre decodificación especulativa: las anchuras 1-6 y los grafos MTP permiten estudiar el equilibrio entre tasa de aceptación y coste de verificación en SM121.
- Nodo de generación con memoria unificada: los 128 GB por nodo y la caché KV en GPU de 6,2 GiB permiten mantener sesiones de larga duración con varios usuarios sin desalojo.

## Benchmarks y rendimiento

Datos publicados por el autor en dos GB10 con TP=2, RoCEv2 dual-rail y Engram en disco de 2 GiB.

Prefill en frío (`llm-inference-bench v0.9.2`):

| Contexto | Tokens de prompt | TTFT (s) | tok/s cliente | tok/s servidor |
|---|---:|---:|---:|---:|
| 8K | 8.190 | 1,45 | 5.634 | 5.692 |
| 16K | 16.381 | 2,68 | 6.113 | 6.148 |
| 32K | 32.766 | 5,17 | 6.332 | 6.353 |
| 64K | 65.530 | 10,17 | 6.445 | 6.460 |
| 128K | 131.069 | 20,38 | 6.432 | 6.444 |

Decodificación agregada sostenida (`llm-decode-bench v0.9.2`, tok/s, temperature=1.0):

| Contexto | C=1 | C=2 | C=4 | C=8 | C=16 |
|---|---:|---:|---:|---:|---:|
| 8K | 48,1 | 76,1 | 113,0 | 165,9 | 246,5 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 95,67 GiB en el rango 0 y 95,75 GiB en el rango 1 de memoria unificada, más 385,1 MiB de memoria de host mapeada (112 grafos, 3.739 kernels).
- GPU recomendadas: exclusivamente 2× NVIDIA GB10 (SM121) en DGX Spark o ASUS Ascent GX10, con 128 GB de memoria unificada por nodo y ConnectX-7 RoCEv2 dual-rail.
- No cabe en GPU de consumo convencional: el formato Flare y el objetivo SM121 impiden su ejecución en RTX 4090, RTX 5090 o similares.
- Despliegue: solo mediante `flare >= v0.7.11` con RoCE Proxy ABI 15; no es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Caché KV: 6,2 GiB para entre 7,27 y 7,40 millones de tokens (56.775-57.799 páginas) con `--memory-limit=-6G`.
- Arranque en caliente: aproximadamente 28,7 s entre dos nodos (19,4 s de carga de pesos, 0,2 s de conexión RoCE).
- Throughput: 5.634-6.445 tok/s de prefill según contexto y 48,1-246,5 tok/s de decodificación agregada entre C=1 y C=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE-GB10-TP2 | no disponible | 1.048.576 | TrellisMX 2,50 bpw + QAD | MIT | Flare/Hyperflare | HF, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | sin cuantizar (base) | no disponible | ecosistema estandar | HF (modelo base referenciado) |
| local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE | no disponible | no disponible | TrellisMX 2,50 bpw | no disponible | Flare | HF (fuente de esta exportacion) |

No se dispone de datos de rendimiento de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de NVIDIA Flare: la propia model card advierte de que Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Hardware muy específico: requiere dos GB10 con RoCEv2 dual-rail; no hay ruta de ejecución en GPU convencional ni en CPU.
- Contrato de muestreo restringido: temperature, top_p, top_k y min_p están fijos; el ajuste de estilo queda limitado a repetition_penalty (1,0-1,1) y semilla.
- Idiomas no declarados: no hay información sobre cobertura lingüística, por lo que no se puede asumir buen rendimiento en castellano.
- Riesgo de alucinación no evaluado: no se publican benchmarks de calidad que permitan estimar la degradación introducida por la cuantización a 2,50 bpw.
- Recuento de parámetros sin verificar por el propio autor; no se debe inferir tamaño ni VRAM a partir de él.
- Licencia MIT declarada, pero los modelos base referenciados no incluyen su licencia en la información disponible; conviene verificarla antes de uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación por terceros.
- La tarjeta menciona una firma Ed25519 del publicador; sin verificación independiente no se debe asumir integridad de los pesos.
- Nota operativa del autor: las opciones `--mtp-adaptive-verification*` y `--mtp-max-verification-token-budget` se eliminaron en hyperflare-inference#1178; la verificación adaptativa está activada por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE-GB10-TP2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fuente cuantizada: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.50bpw-FLARE/tree/source
- Runtime Hyperflare/Flare: https://github.com/NVIDIA/hyperflare-inference
- Herramienta de benchmarks: https://github.com/local-inference-lab/llm-inference-bench
