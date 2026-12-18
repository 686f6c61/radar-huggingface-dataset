# karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-2.2bpw es una conversión cuantizada en formato GGUF v3 con el códec VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de Mistral 5 Nano Preview con 95,2 mil millones de parámetros totales y 6,7 mil millones activos, y una ventana de contexto de 1 millón de tokens. La conversión la publica el usuario karwin7664 y está diseñada específicamente para GPUs NVIDIA Volta (sm_70, es decir, Tesla V100 y Titan V), mediante el motor de inferencia VoltaXceed y el códec VTQ.

El checkpoint ocupa 29,45 GB (2,47 bpw efectivos) repartidos en dos shards principales, más un sidecar MTP de decodificación especulativa de 0,95 GB y un codificador visual Pixtral en BF16 sin pérdida de 3,34 GB. La propuesta es habilitar la inferencia de un modelo MoE de 95B con capacidades multimodales en hardware Volta de 32 GB, algo que el formato MXFP4 original no permite de forma nativa en esas GPUs.

Es relevante porque demuestra una técnica de cuantización sin calibración que decodifica directamente los bloques MXFP4 nativos de Mistral a bloques VTQ de 128 elementos, preservando en Q8_0 las proyecciones densas y sin cuantizar los tensores sensibles de enrutamiento, estado SSM e indexado. La contrapartida es que requiere un runtime específico (VoltaXceed) y no es compatible con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con bloques GDP y DSA, estado SSM y wide residual; arquitectura GGUF "mistral5" |
| Parametros totales | 95,2B (modelo base); 1.669.615.616 en metadatos del Hub para este repo |
| Parametros activos | 6,7B (A7B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T2 up / VTQ_T2 down en expertos enrutados), Q8_0 en proyecciones densas, F32/BF16 sin cuantizar en tensores sensibles; 2,47 bpw efectivos |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF v3 (shards core + sidecar MTP + sidecar Vision BF16) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B parámetros totales con 6,7B activos, organizado en 40 bloques decodificadores y 1.048 tensores core. Incluye 28 capas MoE con 512 expertos enrutados por capa (90,19B parámetros) y una capa MoE MTP adicional de 3,22B parámetros. La arquitectura incorpora proyecciones densas GDP (32 capas) y DSA (8 capas), módulos de estado SSM y tensores wide residual de tres flujos. El tokenizador es Tekken v15 con 262.144 tokens y 532.391 merges BPE, y la plantilla de chat es Mistral-v15-Reasoning.jinja.

La conversión aplica una receta de precisión mixta sin calibración: los expertos enrutados se decodifican directamente desde bloques OCP MXFP4 nativos de Mistral a bloques VTQ 1.0 de 128 elementos, con un SQNR medido de 10,21 dB tanto en up como en down respecto al origen MXFP4. Las proyecciones lineales densas (token_embd, output, q/k/v/o/gate de GDP y DSA, FFN densa, shared_experts, ffn_routed_down/up) se cuantizan a Q8_0 con un SQNR medio de 45,28 dB. Los tensores de control, enrutamiento, indexado, estado SSM y wide residual se conservan sin cuantizar (F32 o BF16), incluyendo ffn_gate_inp, exp_probs_b, ssm_conv1d fusionado, ssm_a plegado como -exp(A_log), ssm_dt.bias, todas las normas 1D, ssm_alpha, ssm_beta e indexer.*.

El sidecar MTP actúa como cabeza de borrador para decodificación especulativa de 3 tokens, con 27 tensores y la misma receta VTQ_T2/VTQ_T2 en expertos enrutados. El codificador visual es un Pixtral BF16 sin pérdida con 276 tensores. Los tipos de tensor VTQ_T2 a VTQ_T5 (identificadores 64 a 69) están diseñados para los kernels Direct-HMMA [8x128] Quadpair de VoltaXceed sobre sm_70.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con plantilla de chat Mistral-v15-Reasoning.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador visual Pixtral incluido como sidecar BF16.
- Razonamiento multi-paso y modo de razonamiento, según la plantilla de chat de razonamiento incluida.
- Decodificación especulativa mediante la cabeza MTP de 3 tokens incluida como sidecar.
- Capacidades multilingües en siete idiomas: inglés, coreano, francés, alemán, español, japonés y chino.
- Soporte de contexto largo de hasta 1 millón de tokens.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni uso como agente autónomo.

## Casos de uso

- Inferencia multimodal en hardware Volta: despliegue de un modelo de 95B con entrada de imagen y texto en una única Tesla V100 de 32 GB o dos V100 de 16 GB, aprovechando el codificador Pixtral BF16 y los shards VTQ de 29,45 GB.
- Procesamiento de documentos largos: análisis de contratos, informes o expedientes de cientos de miles de tokens gracias a la ventana de 1M, con el modelo activando solo 6,7B parámetros por token para mantener el coste de cómputo acotado.
- Generación de texto multilingüe en producción: atención y redacción en español, francés, alemán, coreano, japonés y chino con un único checkpoint, útil en plataformas con usuarios en varios mercados.
- Asistente conversacional con imágenes: interpretación de capturas, diagramas o fotos junto a preguntas en lenguaje natural, usando el pipeline image-text-to-text y la plantilla de razonamiento.
- Aceleración de inferencia con decodificación especulativa: integrar el sidecar MTP de 3 tokens en VoltaXceed para reducir la latencia por token en cargas interactivas.
- Evaluación e investigación de cuantización extrema: banco de pruebas para estudiar el impacto de 2,47 bpw en un MoE de 95B, comparando los distintos niveles de la escalera VTQ (2,2 / 3,4 / 4,2 / 5,1 bpw) con SQNR medidos de 10,21 a 28,36 dB.
- Servicio de razonamiento con presupuesto de memoria ajustado: despliegue en clústeres de V100 heredadas donde un modelo de 95B en MXFP4 no cabe, aprovechando la reducción de tamaño frente a MXFP4 que el autor cifra en 11 GB en el nivel de 4,2 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos aportados son métricas de fidelidad de la cuantización (SQNR) frente al checkpoint MXFP4 de origen:

| Metrica | Valor |
|---|---|
| SQNR expertos enrutados up (VTQ_T2) | 10,21 dB |
| SQNR expertos enrutados down (VTQ_T2) | 10,21 dB |
| SQNR medio proyecciones densas (Q8_0) | 45,28 dB |
| Tamano core | 29,45 GB (2,47 bpw efectivos) |
| Tamano sidecar MTP | 0,95 GB |
| Tamano sidecar Vision BF16 | 3,34 GB |

## Requisitos de hardware

- VRAM recomendada por el autor: 32 GB, en configuración de 1x V100-32GB o 2x V100-16GB.
- GPU objetivo: NVIDIA Volta sm_70 (Tesla V100 y Titan V). Los kernels Direct-HMMA [8x128] Quadpair de VoltaXceed están diseñados para esa arquitectura.
- No cabe en GPUs de consumo actuales (RTX 4090, 24 GB) por tamaño del checkpoint core más sidecars; no se documenta soporte para Ampere, Ada o Hopper.
- Motor de despliegue: VoltaXceed (obligatorio para decodificar los tipos VTQ_T2 a VTQ_T5, identificadores 64 a 69). llama.cpp estándar no soporta estos tipos de tensor.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificación de integridad: el repo incluye SHA256SUMS.txt para validar los shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-2.2bpw | 95,2B totales / 6,7B activos | 1M | VTQ 1.0, 29,45 GB core + 0,95 GB MTP + 3,34 GB vision | mistral-5-ecosystem-open-weight-license | GGUF v3, solo VoltaXceed |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | MXFP4 nativo | mistral-5-ecosystem-open-weight-license | Checkpoint original de Mistral |
| VX-NemoChonk-Nano-95B-VTQ-3.4bpw | 95,2B totales / 6,7B activos | 1M | VTQ 1.0, 43,54 GB core, SQNR 16,17 / 18,93 dB | mistral-5-ecosystem-open-weight-license | GGUF v3, solo VoltaXceed |
| VX-NemoChonk-Nano-95B-VTQ-4.2bpw | 95,2B totales / 6,7B activos | 1M | VTQ 1.0, 52,00 GB core, SQNR 22,31 / 22,31 dB | mistral-5-ecosystem-open-weight-license | GGUF v3, solo VoltaXceed |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este checkpoint con alternativas de otros autores.

## Limitaciones y advertencias

- Incompatibilidad de runtime: los tipos de tensor VTQ_T2 a VTQ_T5 (64 a 69) no los decodifica llama.cpp estándar; el modelo solo funciona con VoltaXceed u otro runtime que implemente VTQ 1.0.
- Restricción de hardware: diseñado exclusivamente para NVIDIA Volta sm_70; no hay soporte documentado para Ampere, Ada, Hopper ni GPUs de consumo.
- Fidelidad de cuantización baja en el nivel de 2,2 bpw: el SQNR de 10,21 dB en los expertos enrutados es muy inferior al de los niveles superiores de la escalera (hasta 28,36 dB en 5,1 bpw), por lo que puede degradar la calidad respecto al modelo original.
- Licencia: mistral-5-ecosystem-open-weight-license, con condiciones específicas que deben revisarse antes de cualquier uso comercial; el campo license figura como "other".
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni de tasas de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos ni composición del dataset de entrenamiento del modelo base.
- Cobertura idiomática: siete idiomas declarados; no hay datos sobre calidad por idioma ni sobre el comportamiento fuera de ese conjunto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria del checkpoint.
- Los datos de parámetros del Hub (1.669.615.616) no concuerdan con los 95,2B declarados en la model card; conviene verificar la integridad con SHA256SUMS.txt antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Códec VTQ: https://github.com/wjsghk7664/VTQ
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Nivel VTQ-3.4bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw
- Nivel VTQ-4.2bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw
- Nivel VTQ-5.1bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw
