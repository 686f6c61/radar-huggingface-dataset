# doth4580/Qwen4-35B-A3B-VeloQ1-2.26bpw

## Resumen

Qwen4-35B-A3B-VeloQ1-2.26bpw es un pack de cuantización publicado por el usuario doth4580 sobre el modelo multimodal Qwen4-35B-A3B de Alibaba Qwen. No se trata de un modelo entrenado desde cero, sino de una compresión post-entrenamiento de un modelo híbrido MoE de 35B parámetros totales con arquitectura que combina capas GDN (gated delta network) y QSA, atención lineal y un cabezal de predicción multi-token nativo. El pack reduce los 113,68 GB en BF16 originales a unos 26,67 GB en disco, un factor de compresión de 4,26x.

La innovación principal es la receta VeloQ1, una cuantización híbrida de tres niveles que asigna tasas de bits variables por experto en función de su sensibilidad Hessiana, reservando precisión extra a los expertos críticos para la terminación del razonamiento (etiquetas think). El núcleo denso, el ViT de visión y la columna vertebral se mantienen en NVFP4 o BF16 según su sensibilidad, mientras que los 31.488 matrices SwiGLU enrutadas se almacenan en contenedores binarios TFP5 propietarios con un codebook gaussiano compartido.

El resultado está pensado para desplegarse en una única NVIDIA DGX Spark (GB10, 128 GiB de memoria unificada), dejando más de 95 GiB libres para caché KV con contextos de 256K a 1M tokens. Su relevancia radica en hacer viable un modelo multimodal de razonamiento de 35B en hardware de escritorio profesional, aunque a costa de un formato de pesos no estándar y una librería custom que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (30x GDN + 10x QSA, 4-Stream Hyper-Connection, 128-dim PLE, ViT de visión de 27 capas, MTP.0 nativo) |
| Parametros totales | 2.969.905.811 (según safetensors del repo cuantizado); el modelo base declara 35B |
| Parametros activos | Top-8 de 256 expertos (no disponible el recuento exacto de activos) |
| Longitud de contexto | 1M tokens (según model card del base) |
| Tipos de cuantizacion | VeloQ1: Asym-TFQ5 trellis L=16 variable-rate (2,26 bpw medio en MoE), CHALICE-NVFP4 en núcleo denso, NVFP4 en tabla PLE/Engram, BF16 en columna vertebral, ViT y MTP.0 |
| Idiomas soportados | en, zh, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards no-MoE) + contenedores binarios TFP5 propietarios (.tffp5) para MoE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido que combina 30 capas de GDN (gated delta network, una forma de atención lineal con estado recurrente) con 10 capas de QSA (atención cuadrática estándar), organizadas mediante 4-Stream Hyper-Connection. Incorpora un MoE de 256 expertos con enrutamiento top-8 y SwiGLU como activación, una tabla PLE (product lookup embedding) de 128 dimensiones y un cabezal MTP.0 (multi-token prediction) nativo para decodificación especulativa integrada. El componente multimodal es un ViT de 27 capas para entrada image-text-to-text.

El pack de cuantización aplica la receta VeloQ1, que combina varias técnicas: RTAQ (asignación de tasa variable por experto según sensibilidad Hessiana), CMPQ (atenuación de deriva secuencial de calibración con lambda 0,05), JointQ (re-solución acoplada de escalas con búsqueda Viterbi de trellis L=16 en SMEM) y GHA (permutación de signos Hadamard aprendida, absorbida en las escalas sin coste en runtime). Los 167 expertos críticos para la terminación del razonamiento se fijan a 3,33 bpw para evitar bucles de terminación por debajo de 2,5 bits. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Razonamiento multi-paso con modo thinking (etiquetas think) y terminación controlada mediante expertos protegidos.
- Generación de código, con soporte declarado del idioma "code" en la model card.
- Capacidades matemáticas y de razonamiento complejo derivadas del modelo base (no se detallan benchmarks).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: presumibles por el modo thinking y el MTP nativo, pero no documentadas en detalle.
- Multilingüe limitado a inglés, chino y código.
- Decodificación especulativa integrada mediante el cabezal MTP.0, o mediante drafters externos (DotH-DWarp-v2-NVFP4 de 448 MiB o Dflash2-NVFP4 de 438 MiB).

## Casos de uso

- Despliegue en DGX Spark para razonamiento multimodal: el pack cabe en 26,67 GB sobre 128 GiB de memoria unificada, dejando espacio para caché KV de hasta 1M tokens, lo que permite procesar documentos largos con imágenes en una sola máquina.
- Servicio de inferencia concurrente en un solo nodo: gracias al espacio libre para pools de prefijos persistentes y caché k8v4/SealKV, se pueden atender varias sesiones simultáneas sin degradación severa.
- Análisis de documentos técnicos largos en inglés o chino: la ventana de 1M tokens permite ingerir manuales, papers o bases de código completas.
- Generación de código asistida en pipelines locales: el modelo soporta el idioma code y puede integrarse en flujos de CI/CD en hardware Blackwell de gama profesional.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y el MTP nativo permiten cadenas de razonamiento con decodificación especulativa para reducir latencia.
- Investigación en cuantización extrema: el pack sirve como referencia reproducible de la receta VeloQ1 y permite estudiar el impacto de tasas sub-2,5 bits en modelos MoE multimodales.
- Evaluación comparativa de decodificación especulativa: al incluir drafters públicos y un cabezal MTP integrado, facilita medir aceleraciones en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de la cuantización: 2,2582 bpw medios en las 31.488 matrices SwiGLU enrutadas, 99,99% de aceptación media en JointQ, y valores de H_SNR por capa (L38 = 20,65 dB, L39 = 21,14 dB, MTP.0 = 20,87 dB). No se aportan datos de MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al modelo BF16 original.

## Requisitos de hardware

- VRAM estimada: 26,67 GB en disco para los pesos; en inferencia se necesita además la caché KV, que con contextos de 256K a 1M tokens puede ocupar decenas de GiB.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a, 128 GiB de memoria unificada coherente) es el objetivo declarado. El formato NVFP4 requiere arquitectura Blackwell para las partes densas.
- Cabe en GPU consumer: no en RTX 4090 (24 GB) por los 26,67 GB de pesos más caché KV; sí en configuraciones con memoria unificada grande como GB10.
- Opciones de despliegue: librería custom (velo_quant v1) obligatoria para los contenedores TFP5; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Los shards no-MoE son safetensors estándar, pero el conjunto completo depende del runtime propietario.
- Latencia y throughput: no disponibles. La model card sugiere usar el drafter DWarp-v2 o el MTP nativo para acelerar la decodificación, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VeloQ1-2.26bpw | 35B (MoE top-8/256) | 1M | 2,26 bpw MoE + NVFP4/BF16 | Apache 2.0 | Hugging Face, runtime custom |
| Qwen4-35B-A3B (BF16) | 35B (MoE top-8/256) | 1M | BF16 (113,68 GB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B NVFP4 (referencia) | 35B (MoE top-8/256) | 1M | NVFP4 (46,92 GB) | Apache 2.0 | Hugging Face |
| Pack fijo 2,67 bpw Asym-TFQ5 del mismo autor | 35B (MoE top-8/256) | 1M | 2,67 bpw fijo | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Formato de pesos propietario: los 41 contenedores .tffp5 requieren la librería velo_quant v1; no son compatibles con vLLM, llama.cpp, Ollama ni TGI de forma nativa.
- Dependencia de hardware Blackwell: las partes NVFP4 y el codebook PWV5 asumen sm_121a; en GPUs no Blackwell el pack no es utilizable tal cual.
- Idiomas limitados a inglés, chino y código; el rendimiento en castellano no está documentado y probablemente sea degradado.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad; al ser una cuantización sub-2,5 bits en la mayoría de expertos, cabe esperar degradación adicional en tareas de razonamiento largo.
- Protección parcial de la terminación: solo 167 expertos (1,59%) están fijados a mayor precisión para evitar bucles de terminación; otros modos de fallo por cuantización agresiva no están cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero el runtime custom y los contenedores binarios pueden tener sus propias restricciones no detalladas.
- El recuento de parámetros en safetensors (2,97B) no coincide con los 35B declarados del modelo base, lo que sugiere que el repo no incluye todos los tensores o que el conteo refleja solo una parte; conviene verificar antes de producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la pérdida de calidad frente al BF16 original.

## Enlaces

- Hugging Face del pack: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ1-2.26bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DWarp-v2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Drafter DWarp-v2 BF16: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Drafter Dflash2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-Dflash2-NVFP4
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper GHA: https://arxiv.org/abs/2612.01389
- Paper adicional citado en tags: https://arxiv.org/abs/2611.22019
