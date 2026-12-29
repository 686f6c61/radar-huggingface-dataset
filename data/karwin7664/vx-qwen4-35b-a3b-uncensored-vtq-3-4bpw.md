# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw es una cuantización de 3,4 bits por peso (bpw) del modelo Qwen4-35B-A3B en su variante sin censura (`OpenUncensored/Qwen4-35B-A3B-Uncensored`), publicada por el usuario karwin7664 en diciembre de 2026. El modelo original es un transformer de arquitectura MoE con 40 capas corporales (30 GDN y 10 QSA), 256 expertos enrutados con 8 activos, tabla PLE n-gram en la capa 1 y una capa MTP embebida (`blk.40`). Los metadatos del Hub declaran 56.376.626.816 parámetros totales y una ventana de contexto de 1M tokens.

La relevancia de esta ficha reside en el formato: no es un GGUF clásico, sino un GGUF v3 codificado con VTQ 1.0 (trellis vector quantization) sin calibración, generado directamente desde safetensors con codificación GPU BF16 a VTQ mediante `libvtq_enc.so`. El objetivo es ejecutar el MoE en GPUs Volta (`sm_70`) y Turing (`sm_75`) a velocidad nativa de tensor cores con el runtime CUDAXceed/VoltaXceed, algo que los formatos habituales no cubren. El repositorio ocupa 29,2 GB y suma 1.964 descargas sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 40 capas corporales (30 GDN + 10 QSA), 256 expertos enrutados con 8 activos, capa MTP embebida `blk.40`, tabla PLE n-gram en capa 1 |
| Parametros totales | 56.376.626.816 (metadatos del Hub) |
| Parametros activos | no disponible como cifra explicita; el sufijo A3B sugiere ~3B activos por token |
| Longitud de contexto | 1M tokens (segun la model card del autor) |
| Tipos de cuantizacion | VTQ 1.0 sin calibracion: `VTQ_T3` en gate/up y `VTQ_T3P5` en down (3,4 bpw medios); mixta con `Q8_0` (proyecciones densas y `output.weight`), `IQ4_NL` (tabla PLE y expertos MTP), `BF16` (embeddings, HyperConnection, router, `indexer.{q,k}_proj`) y `F32` exacto (norms, `ssm_a`, `ssm_conv1d`, `ssm_dt.bias`, `ssm_{alpha,beta}`, `ffn_gate_inp_shexp`) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 en 2 shards (`-00001-of-00002.gguf` de 17,102 GB / 15,928 GiB y `-00002-of-00002.gguf` de 11,520 GB con `per_layer_token_embd.weight`); biblioteca declarada `cudaxceed` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B en su variante experimental `qwen4exp`, que combina 30 capas GDN (atención de estado secuencial) con 10 capas QSA en un bloque corporal de 40 capas, más una capa MTP (multi-token prediction) embebida como `blk.40` con `nextn.eh_proj`. El bloque MoE utiliza 256 expertos enrutados por capa con 8 activos por token, lo que da un total de 10.240 expertos enrutados. La tabla PLE (per-layer embedding) se sitúa en la capa 1 y se despliega en un shard GGUF independiente en `IQ4_NL`, señal de que su volumen de parámetros es muy superior al del resto del backbone.

La cuantización VTQ 1.0 se aplica a los expertos enrutados en superbloques canónicos de 128 elementos mediante `libvtq_enc.so` en GPU, partiendo de los safetensors originales en BF16 sin pasar por `llama.cpp`. El autor reporta SQNR medido de 16,174 dB en gate/up y 18,929 dB en down frente al BF16 de referencia, y 43,499 dB de media para las proyecciones densas en `Q8_0`. Los parámetros críticos para la estabilidad numérica (normas, parámetros de estado del SSM, sesgos de tiempo y router) se mantienen en F32 o BF16. No se detalla composición del dataset de entrenamiento, número de tokens ni si hubo RLHF/DPO en la información disponible; tampoco se especifica el procedimiento de "uncensoring" aplicado por el autor del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento de múltiples pasos con ventana de contexto de 1M tokens.
- Predicción multi-token nativa mediante la capa MTP embebida `blk.40`, aprovechable para decodificación especulativa.
- Capacidad de superbloques VTQ en `sm_70` (Volta) y `sm_75` (Turing), con ejecución nativa también en Ampere, Ada, Hopper y Blackwell mediante los forks de CUDAXceed.
- Multilingüismo declarado en inglés, coreano, chino y japonés.
- Variante "uncensored" del modelo base, con el filtrado de alineamiento reducido respecto al Qwen4 original (sin detalle del método).
- Endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- No hay mención de capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Atención al cliente automatizada multilingüe: el modelo declara ventana de 1M tokens, lo que permite mantener historiales de conversación largos y documentación de producto en contexto sin reenvíos, con cobertura de en, ko, zh y ja.
- Despliegue de bajo coste en GPUs de generación anterior: al estar cuantizado a 3,4 bpw y soportar `sm_70` y `sm_75` de forma nativa, permite servir un MoE de 35B en V100, Titan V, T4 o Quadro RTX con 16-32 GB de VRAM, infraestructura habitual en clústeres legacy.
- Generación de texto assistida con decodificación especulativa: la capa MTP embebida `blk.40` está presente en el shard y puede aprovecharse para predecir varios tokens por paso, reduciendo la latencia en modo chat.
- Investigación sobre cuantización trellis: el publicado SQNR por nivel de precisión (gate/up 16,174 dB, down 18,929 dB, densas 43,499 dB) permite estudiar el impacto de VTQ 1.0 sin calibración frente a métodos como GPTQ o AWQ.
- Redacción y resumen largos en entornos con presupuesto de memoria limitado: la combinación de 3,4 bpw y contexto de 1M facilita procesar contratos, informes o dumps de código en una sola pasada sin fragmentar.
- Aplicaciones de generación sin filtros editoriales: la variante "uncensored" interesa a proyectos que necesitan respuestas sin rechazos predefinidos (escritura creativa, red teaming, análisis de contenido sensible) siempre que el despliegue cumpla la licencia Apache 2.0.
- Uso como banco de pruebas para el ecosistema CUDAXceed/VoltaXceed: el checkpoint es un artefacto de referencia para validar kernels de cuantización VTQ y comparar con `.fitq` portables en otras arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo reporta métricas internas de fidelidad de cuantización (SQNR frente a BF16) descritas en la sección de arquitectura; no hay datos de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: el shard principal ocupa 17,102 GB (15,928 GiB) y el shard PLE 11,520 GB, por lo que la inferencia completa requiere en torno a 28-30 GB de VRAM, más overhead de KV cache y buffers de ejecución.
- GPUs objetivo primarias: Volta (V100 16/32 GB, Titan V) vía VoltaXceed, y Turing (T4 16 GB, RTX 2080 Ti, Quadro RTX 6000/8000) vía TuringXceed.
- Compatible nativo con Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100/H200) y Blackwell (B200, RTX 50) mediante los forks de CUDAXceed.
- En GPU consumer: las RTX 40 y 50 con 24 GB o más pueden acomodar el checkpoint si se reparten los shards entre VRAM y RAM del sistema; las T4/2080 Ti de 16 GB solo si se ejecuta con offload parcial a memoria de host.
- Opciones de despliegue: el runtime oficial es CUDAXceed (y el fork VoltaXceed para Volta). La model card no documenta soporte en vLLM, llama.cpp, Ollama o TGI; el proceso de cuantización señala explícitamente "zero `llama.cpp` dependency".
- Latencia y throughput: no disponible. No se han publicado medidas de tokens por segundo en la información proporcionada.
- También existen checkpoints `.fitq` portables de hardware para Ampere/Ada/Blackwell/Metal referenciados por el autor (`karwin7664/Qwen4-35...`, enlace incompleto en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw | 56,38 B totales (MoE) | 1M | VTQ 1.0 a 3,4 bpw + Q8_0/IQ4_NL/BF16 mixto | Apache 2.0 | Hugging Face, runtime CUDAXceed |
| Qwen4-35B-A3B (base oficial) | no disponible en la informacion | no disponible | safetensors BF16 | no disponible en la informacion | Repositorio Qwen en Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible en la informacion | no disponible | safetensors | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B en `.fitq` (portable) | no disponible | no disponible | `.fitq` | Apache 2.0 segun la model card | Hugging Face, runtime CUDAXceed |

No se han encontrado en la información proporcionada datos comparables (benchmarks, número de parámetros exactos ni contextos) para los modelos alternativos listados; las filas correspondientes se marcan como no disponibles.

## Limitaciones y advertencias

- El proceso de "uncensoring" indefinido en la model card puede producir contenido no apto para audiencias sensibles o para productos expuestos a menores; el desarrollador debe aplicar sus propias salvaguardas.
- La cuantización VTQ 1.0 sin calibración introduce pérdida medida relevante en los expertos enrutados: SQNR de 16,174 dB en gate/up y 18,929 dB en down, frente a 43,499 dB de las proyecciones densas. Es esperable degradación de calidad frente al BF16 original en tareas sensibles a precisión numérica.
- La longitud de contexto de 1M tokens está declarada en la model card y no verificada con benchmarks publicados; a 3,4 bpw, el KV cache puede dominar la memoria en secuencias muy largas.
- Idiomas limitados a en, ko, zh y ja: no se garantiza castellano ni otras lenguas europeas.
- El rango de hardware soportado de forma nativa es amplio (sm_70 a sm_121a) pero el runtime específico es CUDAXceed/VoltaXceed, no ecosistemas estándar como vLLM, llama.cpp o Ollama; la portabilidad fuera de este runtime no está documentada.
- El repositorio tiene 0 likes y 1.964 descargas en el momento de la consulta, por lo que no hay validación independiente de calidad ni de compatibilidad con pipelines de producción.
- La licencia Apache 2.0 no impone restricciones de uso comercial más allá de la atribución y del aviso de cambios; no obstante, la licencia del modelo Qwen4 original no se detalla en la información disponible y debería verificarse antes de explotación comercial.
- Los enlaces de la model card están parcialmente truncados (por ejemplo, la referencia a checkpoints `.fitq` del autor), lo que puede dificultar la trazabilidad de los artefactos derivados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw
- Modelo base cuantizado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub de runtime): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork primario, sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (fork compatible, sm_75): https://github.com/wjsghk7664/TuringXceed
- AmpereXceed (fork compatible, sm_80/86): https://github.com/wjsghk7664/AmpereXceed
- AdaXceed (fork compatible, sm_89): https://github.com/wjsghk7664/AdaXceed
- HopperXceed (fork compatible, sm_90a): https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed (fork compatible, sm_100a/103a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta del autor en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Checkpoints `.fitq` portables (referencia truncada en la model card): karwin7664/Qwen4-35
