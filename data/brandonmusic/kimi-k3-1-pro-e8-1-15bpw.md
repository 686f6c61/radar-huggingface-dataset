# brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw

## Resumen

Kimi-K3.1-Pro E8 1.15 bpw es un checkpoint cuantizado de forma extrema del modelo multimodal `moonshotai/Kimi-K3.1-Pro` de Moonshot AI, publicado por el usuario `brandonmusic`. Se trata de una derivación que comprime los 82.432 expertos enrutados del MoE del modelo base (92 capas MoE, 896 expertos por capa, 2,7227 billones de parámetros enrutados) a una media de 1,1480 bits por peso mediante códigos de retículo E8 de 8 dimensiones que decodifican nativamente a operandos FP4 (E2M1). El objetivo es reducir drásticamente el espacio en disco y los requisitos de memoria para servir un modelo de escala trillonaria en hardware Blackwell de consumo profesional.

El checkpoint conserva en BF16/FP32 los componentes no enrutados: embeddings, `lm_head`, proyector multimodal y el codificador de visión MoonViT, distribuidos en 96 shards estándar de safetensors. El repositorio ocupa 955,7 GB e incluye además un paquete de ejecución Hyperflare (Flare) firmado en la rama `gb202` (420 GiB, 491 archivos) pensado para cinco NVIDIA RTX PRO 6000 Blackwell.

La relevancia de esta ficha radica en que documenta una técnica de cuantización de retículo E8 aplicada a un MoE multimodal de gran escala, con métricas de fidelidad distribucional (divergencia KL frente al modelo de referencia) en lugar de benchmarks de tareas. Es un artefacto orientado a despliegue con precisión mixta NVFP4/MXFP8/BF16 declarada en `config.json` para servir con TP=5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con 92 capas MoE, 896 expertos por capa) + codificador de visión MoonViT |
| Parametros totales | 57.369.533.184 (según safetensors del repo); 2,7227 billones de parámetros enrutados según model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | E8 lattice a 1,1480 bpw medio (1,0846 bpw en códigos + escalas `float8_e4m3fn` grupo-128); precisión mixta NVFP4-4/6 + MXFP8 + BF16 en servido; embeddings y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (licencia propia, `license: other`) |
| Formato de pesos | safetensors (96 shards estándar + 92 shards `e8_layers`), paquete Hyperflare en rama `gb202` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Moonshot AI con 92 capas de mezcla de expertos, 896 expertos enrutados por capa y un total de 82.432 expertos, acompañado de un codificador de visión MoonViT y un proyector multimodal. Esta derivación no reentrena el modelo: aplica cuantización post-entrenamiento de retículo E8 sobre los pesos de los expertos enrutados, sin poda de expertos (cero expertos eliminados). Cada grupo de 8 pesos se codifica como un punto de retículo E8 con escalas acopladas y escalas de grupo de 128 en `float8_e4m3fn`, y los códigos decodifican directamente a operandos FP4 E2M1.

Los componentes no enrutados (embeddings, `lm_head`, proyector multimodal y encoder MoonViT) se conservan verbatim del checkpoint base en BF16/FP32. El `config.json` declara un mapa de precisión de servido `mixed_nvfp4_mxfp8` para despliegue en 5 GPU con tensor parallelism 5. La model card cita como herramientas el motor `b12x` de Luke Alonso, Hyperflare/Flare de NVIDIA y Local Inference Lab, FlashInfer y SGLang. No se documentan datos de entrenamiento, número de tokens ni etapas de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Kimi-K3.1-Pro.
- Procesamiento multimodal imagen-texto (`pipeline_tag: image-text-to-text`), con codificador MoonViT y proyector multimodal conservados en BF16/FP32.
- Mezcla de expertos con 896 expertos por capa y 92 capas MoE.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal de escala trillonaria en un nodo de 5 GPU RTX PRO 6000 Blackwell: el paquete Hyperflare `gb202` (420 GiB) y el mapa TP=5 de `config.json` permiten servir el checkpoint sin clústeres de datacenter, algo inviable con el modelo base en BF16.
- Investigación en cuantización de retículos: el checkpoint sirve como referencia reproducible de cuantización E8 a ~1,15 bpw sobre un MoE real, con métricas de divergencia KL publicadas frente al modelo de referencia.
- Evaluación de fidelidad distribucional: los paneles sellados de 8K y 2K ventanas (1.048.448 y 1.048.064 posiciones puntuadas) permiten medir el impacto de la cuantización en la distribución de salida antes de adoptar el checkpoint en producción.
- Prototipado de pipelines imagen-texto con memoria reducida: al conservar MoonViT y el proyector en BF16, se pueden probar flujos de captioning o VQA sobre el modelo cuantizado en hardware de una sola máquina.
- Benchmarking de motores de inferencia (SGLang, FlashInfer): útil para comparar el rendimiento de kernels FP4/MXFP8 en Blackwell frente a precisiones superiores.
- Estudio de licencias y derivados: caso práctico de redistribución de un modelo con licencia propia bajo una cuantización agresiva, útil para equipos jurídicos y de compliance que evalúan modelos open weights.

## Benchmarks y rendimiento

Los datos publicados son métricas de fidelidad distribucional frente al checkpoint de referencia `moonshotai/Kimi-K3.1-Pro` (revisión `80aff651e9b2d2f5b9f70f92a0a7a77054418e16`), no benchmarks de tareas. Todos los valores están marcados como `verified: false`.

| Metrica | Panel 8K (windows-8192, 128 ventanas, 1.048.448 posiciones) | Panel 2K (cuts-2048, 512 secuencias, 1.048.064 posiciones) |
|---|---|---|
| KLD media tokenwise, 11 dominios (nats, reference‖candidate) | 0,3941 | 0,2885 |
| KLD media tokenwise sin ponderar por ventana (nats) | 0,4386 | 0,3064 |
| Acuerdo top-1 con la referencia | 0,8132 | 0,8298 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 955,7 GB; el paquete Hyperflare `gb202` ocupa 420 GiB y está diseñado para 5 GPU RTX PRO 6000 Blackwell (TP=5), es decir, aproximadamente 84 GiB por GPU en el paquete de ejecución.
- GPU recomendadas: 5 x NVIDIA RTX PRO 6000 Blackwell (`gb202`) según la model card; no se documentan otras configuraciones válidas.
- GPU de consumo: no cabe en GPU de consumo convencionales (RTX 4090, 5090) por el tamaño agregado del checkpoint y la configuración TP=5 declarada.
- Opciones de despliegue: SGLang y FlashInfer con precisión mixta NVFP4-4/6 + MXFP8 + BF16; Hyperflare/Flare y `b12x` como herramientas de conversión y ejecución. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro E8 1.15 bpw (este) | 57,37 B en safetensors; 2,7227 T enrutados | no disponible | safetensors E8/FP4, 955,7 GB | kimi-k3.1-pro | Hugging Face, rama `gb202` |
| moonshotai/Kimi-K3.1-Pro (base) | no disponible | no disponible | BF16/FP32 (presumible) | kimi-k3.1-pro | Hugging Face |
| Otros cuantizados del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de tareas ni de otros checkpoints comparables en la información proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La cuantización a ~1,15 bpw introduce degradación medible: la KLD media de 0,39 nats (panel 8K) y un acuerdo top-1 de ~81-83 % frente al modelo de referencia implican que aproximadamente 1 de cada 5 tokens predichos difiere del base.
- Las métricas de fidelidad están marcadas como `verified: false` y son de primera parte (`measured_by: first-party`); no han sido validadas por un tercero independiente.
- No se publican benchmarks de tareas (razonamiento, código, matemáticas, visión), por lo que el impacto real en calidad funcional es desconocido.
- La licencia `kimi-k3.1-pro` es propia y de tipo `other`; es imprescindible revisar `LICENSE` antes de cualquier uso comercial o redistribución, ya que las condiciones pueden diferir de las de licencias permisivas.
- El despliegue declarado exige 5 GPU RTX PRO 6000 Blackwell; no hay garantía de funcionamiento en otras configuraciones de hardware o motores de inferencia.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación más allá de los inherentes al modelo base.
- El tamaño del repositorio (955,7 GB) y del paquete de ejecución (420 GiB) imponen requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw
- Rama del paquete Hyperflare `gb202`: https://huggingface.co/brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw/tree/gb202
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Organización Moonshot AI: https://huggingface.co/moonshotai
- Dataset de fidelidad: https://huggingface.co/datasets/brandonmusic/Kimi-K3.1-Pro-Teacher-Logits
- Repositorio `b12x` de Luke Alonso: https://github.com/lukealonso/b12x
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
- SGLang: https://github.com/sgl-project/sglang
