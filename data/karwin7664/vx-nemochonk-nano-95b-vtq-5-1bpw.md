# karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-5.1bpw es una conversión cuantizada en formato GGUF v3 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un modelo de lenguaje de arquitectura Mixture-of-Experts con 95,2B parámetros totales y 6,7B activos, diseñado por Mistral AI. La cuantización ha sido realizada por el usuario karwin7664 mediante su herramienta VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un esquema de cuantización vectorial/retricular sin calibración que opera directamente sobre los bloques MXFP4 nativos del modelo original para adaptarlo a GPUs NVIDIA Volta (sm_70, como la Tesla V100 y Titan V).

El modelo resultante ocupa 63,27 GB (58,93 GiB) en cuatro shards core a 5,32 bits por peso (bpw nominal 5.1), e incluye además un sidecar MTP nativo de 3 tokens (2,15 GB) para decodificación especulativa y un codificador de visión Pixtral en BF16 sin pérdidas (3,34 GB). Soporta la pila multimodal image-text-to-text, gracias a los 40 bloques decodificadores y el tokenizador Tekken v15 con 262.144 tokens de vocabulario. Es relevante ahora porque permite ejecutar un MoE de ~95B en hardware Volta, una generación de GPUs que oficialmente no cuenta con kernels Tensor-Core optimizados para estas arquitecturas modernas, y porque ofrece 1M de contexto dentro de un perfil de licencia Mistral 5 Ecosystem Open Weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Mistral 5, 40 bloques decodificadores, 28 capas MoE con 512 expertos enrutados, 32L GDP y 8L DSA, SSM híbrido) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ 1.0 (5,32 bpw), Q8_0 (proyecciones lineales densas), F32/BF16 (tensores sensibles sin cuantizar) |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF v3 (4 shards core) + sidecar MTP + codificador visión Pixtral BF16 |

## Arquitectura y entrenamiento

El modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview es un MoE de Mistral 5 con 95,2B parámetros totales y 6,7B activos, estructurado en 40 bloques decodificadores e 1.048 tensores core. Incorpora 28 capas MoE con 512 expertos enrutados por capa, así como componentes híbridos SSM (con proyecciones conv1d fusionadas [Q,K,V], parámetros ssm_a/ssm_alpha/ssm_beta y ssm_dt.bias) y atención con GDP y DSA. El modelo soporta decodificación especulativa mediante un sidecar MTP (Multi-Token Prediction) nativo de 3 tokens y una ventana de contexto de 1M tokens.

La conversión realizada por karwin7664 decodifica directamente los bloques MXFP4 nativos de Mistral en bloques canónicos VTQ 1.0 de 128 elementos (esquema VTQ_T5 en subida y bajada, con SQNR medido de 28,36 dB frente a la fuente MXFP4). Las proyecciones lineales densas (token_embd, output, atención Q/K/V/O/gate, FFN denso, shared_experts, ffn_routed_down/up) se cuantizan a Q8_0 (SQNR medio de 45,28 dB), mientras que los tensores sensibles de enrutamiento, indexación, estado SSM, Wide Residual de 3 flujos y normas 1D se preservan sin cuantizar en F32 o BF16. El tokenizador es Tekken v15 con 262.144 tokens y 532.391 merges BPE, y usa la plantilla de chat Mistral-v15-Reasoning.jinja. No se dispone de información sobre los datos de entrenamiento (tokens, composición, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con plantilla de chat Mistral-v15-Reasoning.jinja.
- Capacidad multimodal image-text-to-text mediante el codificador de visión Pixtral en BF16 sin pérdidas.
- Capacidad de decodificación especulativa a través del sidecar MTP nativo de 3 tokens, que acelera la generación en inferencia.
- Contexto extendido de 1M tokens, adecuado para documentos largos y ventanas amplias.
- Soporte multilingüe nativo en inglés, coreano, francés, alemán, español, japonés y chino.
- Arquitectura MoE que activa solo 6,7B de los 95,2B parámetros por token, reduciendo el coste computacional por paso.
- Componentes SSM híbridos que complementan la atención clásica en el modelado de secuencias largas.
- Tool calling y capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en GPUs Volta heredadas: este es el caso de uso central del modelo. Permite ejecutar un MoE de ~95B en Tesla V100 o Titan V (sm_70) mediante VoltaXceed o CUDAXceed, aprovechando Tensor-Core nativos a través de la cuantización VTQ 1.0 y evitando la necesidad de migrar a Ampere o Hopper.
- Procesamiento de documentos largos: con 1M de tokens de contexto, el modelo puede ingerir informes extensos, bases de código o expedientes completos en una sola pasada, útil en pipelines de análisis documental donde la fragmentación en chunks pierde coherencia.
- Asistentes conversacionales multilingües: el soporte de siete idiomas (en, ko, fr, de, es, ja, zh) permite desplegar un único modelo para atención al cliente en mercados europeos y asiáticos, evitando mantener variantes por idioma.
- Análisis multimodal de imágenes y texto: la pipeline image-text-to-text con codificador Pixtral BF16 habilita casos como transcripción y descripción de capturas, extracción de información de documentos escaneados o asistencia sobre imagen corporativa.
- Generación acelerada con decodificación especulativa: el sidecar MTP de 3 tokens puede reducir la latencia por token en producción cuando la GPU Volta dispone de memoria libre para mantener la predicción multi-token en paralelo.
- Experimentación en investigación sobre MoE y cuantización reticular: la conversión VTQ 1.0 sirve como banco de pruebas para estudiar el impacto de la cuantización sin calibración (SQNR 28,36 dB) y la preservación selectiva de tensores sensibles en la calidad final del modelo.
- Despliegue en entornos con presupuesto de memoria ajustado: el perfil de 5,32 bpw con Q8_0 selectivo y F32/BF16 en capas críticas ofrece un punto intermedio entre precisión y footprint de 63,27 GB, viable en nodos con 80 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de cuantización internas: SQNR 28,36 dB frente a MXFP4 en los bloques VTQ 1.0 y SQNR medio de 45,28 dB en las proyecciones densas Q8_0. No hay resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones de downstream.

## Requisitos de hardware

- VRAM estimada: aproximadamente 63,27 GB (58,93 GiB) para los cuatro shards core en 5,32 bpw, más 2,15 GB del sidecar MTP y 3,34 GB del codificador de visión Pixtral BF16 si se habilita multimodal, totalizando del orden de 68 GB en carga completa. La información proporcionada no detalla la VRAM de activación ni el overhead de tensores KV para el contexto de 1M.
- GPU objetivo: NVIDIA Volta sm_70 (Tesla V100, Titan V), con el fork VoltaXceed como build principal. Compatible también con Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a) mediante los forks CUDAXceed/TuringXceed/AmpereXceed/AdaXceed/HopperXceed/BlackwellXceed.
- No cabe en consumer GPU de gama alta (RTX 4090 con 24 GB), dado que los shards core ya suman 63,27 GB. Tampoco cabe en GPUs de 48 GB. Requiere nodos con 80 GB de VRAM (A100 80 GB, H100 80 GB) o varias GPUs en tensor paralelism.
- Opciones de despliegue: el ecosistema de inferencia recomendado es CUDAXceed (hub unificado) o los forks por arquitectura del mismo autor (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). La model card no menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque los pesos están en formato GGUF v3 y la cuantización VTQ 1.0 es de tipo GGUF, lo que en principio podría requerir kernels específicos de VTQ para ser leída por motores estándar.
- Latencia y throughput: no disponible en la información proporcionada. El uso de decodificación especulativa con el sidecar MTP de 3 tokens está orientado a reducir la latencia, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-5.1bpw | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | GGUF v3 en HF, motores CUDAXceed | Cuantizado a 5,32 bpw, objetivo Volta sm_70 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | Mistral 5 Ecosystem Open Weight | Pesos originales (MXFP4) en HF | Modelo base del que deriva esta conversión |
| Qwen3-235B-A22B (referencia MoE) | 235B totales / 22B activos | 128K | Apache 2.0 / Qwen | Weights en HF | MoE comparable en escala pero con mayor activación y contexto menor |
| DeepSeek-V3 / R1 (referencia MoE) | ~671B totales / ~37B activos | 128K-163K | MIT / DeepSeek | Weights en HF | Escala muy superior, no directamente desplegable en una sola GPU de 80 GB |

No se dispone de resultados de benchmarks comparativos en la información proporcionada, por lo que esta tabla se limita a comparar parámetros, contexto, licencia y disponibilidad. La información sobre los modelos de referencia es de conocimiento general y no proviene de la búsqueda web asociada a esta ficha.

## Limitaciones y advertencias

- Modelo cuantizado a 5,32 bpw con VTQ 1.0 sin calibración: la calidad final puede degradarse respecto al modelo base MXFP4, aunque se reporta SQNR de 28,36 dB. No hay evaluación downstream que valide la pérdida de precisión en tareas reales.
- La cuantización VTQ 1.0 es un esquema propietario del ecosistema Xceed; requiere kernels específicos (VTQ/CUDAXceed/VoltaXceed). La model card no confirma compatibilidad con motores GGUF estándar como llama.cpp u Ollama, lo que limita la portabilidad.
- No se han publicado benchmarks de MMLU, HumanEval, GSM8K ni otras métricas estándar, por lo que no es posible comparar objetivamente su rendimiento con modelos similares.
- Licencia: mistral-5-ecosystem-open-weight-license, con condiciones específicas para uso comercial que deben revisarse en el archivo LICENSE.md antes de producción. No equivale a MIT ni Apache 2.0.
- Peligro de alucinación y sesgos: heredados del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. La información proporcionada no detalla sesgos conocidos ni evaluaciones de seguridad.
- Sesgo idiomático: el soporte nativo cubre siete idiomas; el español está incluido, pero el coreano y el japonés requieren validación adicional en casos de producción.
- Tamaño del repositorio: 68,8 GB. Requiere almacenamiento y ancho de banda de memoria equivalentes, lo que restringe el despliegue a nodos con 80 GB+ de VRAM o múltiples GPUs.
- El alcance del recuento de parámetros no está verificado oficialmente; los datos de 95,2B/6,7B provienen de la model card del autor de la conversión y de la información del modelo base.
- No hay información sobre tool calling, function calling ni capacidades de agente multi-paso en la información disponible.
- La model card menciona un sidecar MTP de 3 tokens para decodificación especulativa; su comportamiento exacto y compatibilidad con motores de inferencia no está detallada.
- Los modelos del ecosistema Xceed (CUDAXceed, VoltaXceed, VTQ) son mantenidos por un autor individual (wjsghk7664), con menor soporte de comunidad que los motores estándar; debe evaluarse el riesgo de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork Volta, build principal): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantización): https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
