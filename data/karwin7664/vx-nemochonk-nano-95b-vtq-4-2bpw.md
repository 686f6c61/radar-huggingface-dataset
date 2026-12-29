# karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw

## Resumen
VX-NemoChonk-Nano-95B-VTQ-4.2bpw es una conversión cuantizada del modelo Mistral 5 Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview, 95,2B totales y 6,7B activos en arquitectura Mixture-of-Experts con 1M de contexto) realizada por el desarrollador karwin7664. El modelo está empaquetado en formato GGUF v3 con la cuantización propietaria VTQ 1.0 (Volta Tensor-Core Lattice Quantization), libre de calibración, a 4,37 bpw, y diseccionada para GPU NVIDIA Volta (sm_70, como Tesla V100 y Titan V), donde MXFP4 nativo no habría ejecutado de forma eficiente.

La variante es multimodal (pipeline image-text-to-text) porque incluye un codificador de visión Pixtral BF16 sin pérdida (3,34 GB) junto con un sidecar MTP de 3 tokens (1,75 GB) que permite decodificación especulativa multipaso. El peso total pesa 57,1 GB y cubre siete idiomas (inglés, coreano, francés, alemán, español, japonés y chino). Su relevancia actual reside en habilitar un MoE de 95B con ventana de 1M en hardware Volta de segunda mano o infiernos periféricos, sector donde cada vez más equipos buscan ejecutar modelos de frontera con VRAM limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) Mistral 5, transición híbrida con Atención Lineal (DSA) y attención con ventana global, 40 bloques decodificadores, 28 capas MoE con 512 expertos enrutados por capa y 1 capa MTP MoE |
| Parámetros totales | 95,2B (según model card; los metadatos del Hub contabilizan 1.669.615.616 pesos para el checkpoint cuantizado) |
| Parámetros activos | 6,7B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | VTQ 1.0 (VTQ_T4 en up/down, bloques canónicos de 128 elementos), 4,37 bpw equivalente; matrices densas a Q8_0; tensores críticos preservados en F32/BF16; codificador de visión BF16 sin pérdida |
| Idiomas soportados | Inglés, coreano, francés, alemán, español, japonés y chino |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia «other», disponible en LICENSE.md) |
| Formato de pesos | GGUF v3 (3 shards del núcleo de 52,00 GB / 48,43 GiB, sidecar MTP 1,75 GB, sidecar visión 3,34 GB) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer de tipo Mixture-of-Experts con 40 bloques decodificadores, 28 de ellos con 512 expertos enrutados por bloque (90,19B parámetros en expertos). Incluye capas de atención con ventana global, módulos de state-space (SSM) con tres flujos Wide Residual, un indexador DSA (Deep Similarity Attention) de 8 capas y un cabezal de predicción MTP de 3 tokens. El checkpoint cuantizado conserva en F32 o BF16 los tensores sensibles al ruteo y a la dinámica SSM (ffn_gate_inp, exp_probs_b, ssm_conv1d fusionado, ssm_a plegado, ssm_dt.bias, índices de Wide Residual, normas 1D) para no degradar el ruteo de los expertos.

No se han publicado datos en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o aprendizaje por refuerzo. La model card sí describe innovaciones técnicas relevantes: decodificación especulativa mediante sidecar MTP de 3 tokens, tokenizer Tekken v15 con 262.144 tokens y 532.391 merges BPE, plantilla de chat Mistral-v15-Reasoning.jinja y la cuantización VTQ 1.0 con bloques canónicos de 128 elementos que reporta un SQNR de 22,31 dB frente al origen MXFP4.

## Capacidades
- Generación de texto multimodal: el pipeline es image-text-to-text y el codificador de visión Pixtral BF16 está incluido sin pérdida.
- Razonamiento con modo de pensamiento: la plantilla Mistral-v15-Reasoning.jinja está integrada para desplegar cadenas de pensamiento y habilita uso con etiquetas think si el motor lo interpreta.
- Decodificación especulativa mediante sidecar MTP de 3 tokens.
- Ventana de contexto de hasta 1M de tokens (con coste de atención proporcional a la ventana global).
- Soporte multilingüe en siete idiomas (inglés, coreano, francés, alemán, español, japonés y chino).
- No disponible en la información proporcionada: soporte explícito de tool calling o function calling, uso de agentes y capacidades de audio.

## Casos de uso
- Atención al cliente automatizada: el modelo admite conversaciones multiturno con contexto de hasta 1M de tokens, lo que permite arrastrar historiales extensos sin truncar; la cuantización a 4,37 bpw reduce el coste por petición en V100.
- Análisis de documentación técnica extensa: con 1M de contexto puede procesar libros, contratos o repositorios completos en una sola pasada sin trocear, algo útil para tareas de extracción estructurada y revisión de compliance.
- Búsqueda y razonamiento multimodal: al incluir el codificador de visión Pixtral BF16, permite consultas del tipo imagen+texto (documentos escaneados, capturas de pantalla, gráficos) sin necesidad de desplegar una torre de visión aparte.
- Servicio de generación en producción sobre hardware Volta: los usuarios con teslas V100 o Titan V que no pueden ejecutar MXFP4 nativo pueden montar este GGUF con VoltaXceed o CUDAXceed, y abaratar el coste por token respecto a una inferencia BF16 que no cabría en 32 GB.
- Fine-tuning posterior en pipelines de evaluación: al mantener las proyecciones densas a Q8_0 y los tensores de control en F32, permite evaluar calidad y luego decidir si se re-cuantiza, evitando partir de un check quite irrecuperable.
- Asistente de código y revisión con decodificación especulativa: el sidecar MTP aporta 3 tokens de borrador por paso, acelerando la generación de código autocompletado en GPU de gama antigua.
- Investigación sobre cuantización: el repositorio es un caso de calibración libre con métricas SQNR por tensor publicadas, útil para reproducir y comparar metodologías VTQ 1.0 frente a GGUF estándar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Se conoce únicamente una métrica de calidad de cuantización reportada por el autor: SQNR de 22,31 dB en up y 22,31 dB en down frente al origen MXFP4, y promedio de 45,28 dB en las proyecciones densas pasadas a Q8_0.

## Requisitos de hardware
- VRAM estimada para inferencia: tu propio núcleo VTQ requiere entorno a 52 GB (48,43 GiB) por los shards del modelo; añadiendo sidecar MTP (1,75 GB) y visión (3,34 GB) el mínimo práctico ronda 57–60 GB combinados. Con cuantización más agresiva no disponible en el repo, la instalación completa ocupará esos ~57 GB.
- GPU recomendadas: Tesla V100 32 GB (dos unidades para repartir shards), Titan V 32 GB (dos unidades), y por compatibilidad nativa Turing (T4, RTX 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell (B200, RTX 50, DGX Spark) según la tabla de foros compatibles del autor.
- Cabida en consumer GPU: no cabe en una única GPU de consumo con 24 GB (RTX 3090/4090) sin reparto por shards y sin swap. Cabría en dos RTX 3090/4090 de 24 GB con offload y sharding GGUF, o en una RTX PRO 6000 / RTX 50 de 48–96 GB.
- Opciones de despliegue: el autor publica motores propios CUDAXceed (hub unificado, sm_61..sm_121a con MoE y Dense), VoltaXceed (V100/Titan V, objetivo principal) y forks por arquitectura TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed. La cuantización se genera con la herramienta VTQ 1.0, también publicada. No consta soporte de llama.cpp, vLLM, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-4.2bpw (este) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | GGUF v3 VTQ en HF, motores CUDAXceed | Cuantización calibración-libre específica para Volta sm_70, con visión Pixtral BF16 y sidecar MTP |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | Pesos originales en HF (MXFP4 nativo) | Modelo origen; no ejecuta MXFP4 nativo en Volta |
| Otros modelos MoE de ~100B con cuantización GGUF estándar | no disponible | no disponible | no disponible | no disponible | No aportada información comparativa adicional en la búsqueda |

No se dispone de resultados de benchmarks para hacer comparativas de calidad entre estos modelos.

## Limitaciones y advertencias
- Es un modelo cuantizado y «preview»: los resultados pueden diferir del checkpoint original en tareas sensibles a precisión numérica.
- Riesgo de alucinación inherente a modelos MoE de frontera; no hay evaluación publicada sobre la calidad de la cuantización en benchmarks estándar.
- El contexto nominal de 1M no garantiza igual calidad en el extremo de la ventana; el coste de atención dominará en longitudes muy grandes.
- No consta soporte en llama.cpp, Ollama, vLLM ni TGI; depende de la cadena de motores CUDAXceed del autor, lo que limita la portabilidad y sugerimos verificar el mantenimiento de los forks antes de despliegues serios.
- Licencia «mistral-5-ecosystem-open-weight-license»: es una licencia open weight custom con condiciones de uso comercial; hay que revisar LICENSE.md antes de llevar el modelo a producción. No se afirma que sea Apache 2.0.
- El aviso de la model card aclara que los datos proceden del propio autor; las métricas de SQNR son autoinformadas por el desarrollador.
- El repositorio es de comunidad, no oficial de Mistral AI; conviene confirmar la integridad del GGUF (hashes de shards) antes de desplegar.
- El sidecar MTP requiere un motor que implemente decodificación especulativa; si se usa un motor estándar puede no aprovecharse.
- Cuantización VTQ 1.0: el formato está acoplado a la herramienta VTQ y a los motores CUDAXceed, lo que lo hace incompatible con GGUF estándar.
- Tamaño del repositorio: 57,1 GB, lo que exige espacio en disco y ancho de banda de descarga significativos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (V100/Titan V): https://github.com/wjsghk7664/VoltaXceed
- Herramienta VTQ 1.0: https://github.com/wjsghk7664/VTQ
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (antes Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
