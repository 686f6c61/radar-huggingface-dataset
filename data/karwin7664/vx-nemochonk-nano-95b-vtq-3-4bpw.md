# karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-3.4bpw es una conversion cuantizada en formato GGUF v3 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, realizada por el usuario karwin7664 mediante la herramienta VTQ 1.0 (Volta Tensor-Core Lattice Quantization), una cuantizacion de red de vectores o reticulos sin calibracion. El modelo resultante ocupa 43,54 GB (40,55 GiB) distribuidos en 3 shards principales a 3,66 bits por peso, y esta disenado expresamente para GPUs NVIDIA Volta (sm_70, como la Tesla V100 y Titan V).

El modelo base es un Mixture of Experts (MoE) de Mistral 5 Nano Preview con 95,2B parametros totales y 6,7B activos, una ventana de contexto de 1M tokens y capacidades multimodales (encoder de vision Pixtral en BF16 sin perdida de 3,34 GB). Incluye ademas un sidecar MTP nativo de 3 tokens para decodificacion especulativa.

Su relevancia radica en que permite ejecutar un modelo MoE de casi 100B parametros en hardware Volta, que carece de soporte nativo para MXFP4, mediante una conversion directa de los bloques OCP MXFP4 originales a bloques VTQ 1.0 de 128 elementos, con una precision mixta optimizada que preserva tensores sensibles en F32 y BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral5), 40 bloques decodificadores, 512 expertos enrutados por capa, con encoder de vision Pixtral |
| Parametros totales | 95,2B (modelo base); 90,19B en las 28 capas MoE principales + 3,22B en la capa MoE MTP |
| Parametros activos | 6,7B (modelo base, A7B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T3 / VTQ_T3P5, 3,66 bpw), Q8_0, BF16, F32 |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF v3 (3 shards principales + sidecar MTP + encoder de vision BF16) |

## Arquitectura y entrenamiento

El modelo base utiliza una arquitectura MoE de Mistral 5 con 40 bloques decodificadores y 1.048 tensores core. Cada una de las 28 capas MoE principales contiene 512 expertos enrutados (90,19B de parametros), e incorpora una capa MoE MTP adicional de 3,22B parametros para decodificacion especulativa de 3 tokens. Ademas de las capas MoE, la arquitectura combina proyecciones lineales densas BF16 (token_embd, output, 32 capas GDP, 8 capas DSA attn_q/k/v/o/gate, FFN denso, shared_experts, ffn_routed_down/up), componentes SSM (conv1d, alpha, beta, A_log, dt.bias) y tensores de Wide Residual de 3 streams. La conversion a VTQ 1.0 se aplica en GPU Volta directamente desde los bloques OCP MXFP4 nativos de Mistral, obteniendo un SQNR medido de 16,17 dB en VTQ_T3 (up) y 18,93 dB en VTQ_T3P5 (down) frente a la fuente MXFP4; las proyecciones densas se cuantizan a Q8_0 (45,28 dB promedio) y los tensores sensibles (enrutado, indices, estado SSM, normas) se conservan sin cuantizar en F32 o BF16. El tokenizer es Tekken v15 con 262.144 tokens y 532.391 merges BPE, con plantilla de chat Mistral-v15-Reasoning.jinja.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tags conversational).
- Razonamiento y modo thinking (plantilla de chat Mistral-v15-Reasoning.jinja).
- Capacidades multimodales de imagen a texto mediante el encoder de vision Pixtral en BF16.
- Arquitectura MoE con expertos enrutados que permite alto rendimiento con solo 6,7B de parametros activos.
- Decodificacion especulativa mediante el sidecar MTP nativo de 3 tokens.
- Soporte multilingue en 7 idiomas: ingles, coreano, frances, aleman, espanol, japones y chino.
- Contexto extenso de hasta 1M tokens.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, adecuado para hilos largos con historial extenso, y su naturaleza MoE con 6,7B activos reduce el coste de inferencia por consulta.
- Analisis de documentos extensos e imagenes: gracias al encoder de vision Pixtral y al contexto de 1M tokens, puede procesar informes con capturas, diagramas o escaneos junto con texto largo en una sola pasada.
- Inferencia economica en infraestructura Volta: permite ejecutar un modelo de 95B en Tesla V100, ampliando el ciclo de vida de GPUs existentes en entornos de investigacion y produccion con presupuesto limitado.
- Generacion de codigo y asistencia al desarrollador: los 7 idiomas y el contexto largo lo hacen adecuado para asistentes que leen repositorios completos; requiere validar tool calling antes de integracion en CI/CD.
- Traduccion y atencion multilingue: cubre en, ko, fr, de, es, ja y zh, util para servicios de soporte o localizacion en Europa y Asia.
- Investigacion sobre cuantizacion MoE: sirve como referencia para estudiar el impacto de VTQ 1.0 y Q8_0 en un MoE de 95B, con una compresion de ~3,66 bpw frente a precisión completa.
- Evaluacion de decodificacion especulativa: el sidecar MTP de 3 tokens permite medir aceleraciones en V100 con el stack CUDAXceed/VoltaXceed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de calidad reportados son las mediciones de SQNR de la cuantizacion: 16,17 dB (VTQ_T3) y 18,93 dB (VTQ_T3P5) frente al MXFP4 original, y 45,28 dB de promedio en las proyecciones densas cuantizadas a Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: ~40,55 GiB para los shards VTQ + 1,45 GB del sidecar MTP + 3,34 GB del encoder Pixtral; aproximadamente 45+ GB en total.
- GPU recomendadas: Tesla V100 (sm_70, objetivo primario) o Titan V; tambien compatible con Turing (T4, 2080 Ti), Ampere (A100), Ada (L40S, RTX 6000 Ada), Hopper (H100/H200) y Blackwell (B200, RTX 50) mediante los forks Xceed.
- No cabe en GPUs consumer tipicas de menos de 24 GB por su tamano; encaja en configuraciones multi-GPU consumer o en GPUs profesionales.
- Opciones de despliegue: CUDAXceed como hub unificado y forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). Soporte de llama.cpp, vLLM, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; se menciona ejecucion a velocidad nativa Tensor-Core con CUDAXceed v1.1.0 y decodificacion especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-3.4bpw | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | GGUF v3, stack CUDAXceed/VoltaXceed |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M | no disponible | Hugging Face, pesos originales MXFP4 |
| Otras cuantizaciones del mismo base (e.g. GGUF Q4/Q8) | 95,2B / 6,7B | 1M | segun licencia base | no disponible en la informacion |
| Modelos similares de otros autores | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a variantes de cuantizacion del mismo; no hay datos de modelos comparables proporcionados. La ventaja especifica de esta version es el soporte nativo Volta sm_70 y la preservacion de tensores sensibles en F32/BF16.

## Limitaciones y advertencias

- Es una conversion cuantizada a 3,66 bpw: puede haber degradacion de calidad respecto al modelo original, no evaluada con benchmarks publicados.
- Licencia mistral-5-ecosystem-open-weight-license: requiere revisar el archivo LICENSE.md antes de uso comercial; es una licencia "other", no permisiva por defecto.
- Soporte limitado a las herramientas del ecosistema Xceed (CUDAXceed y forks); el autor no confirma compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- El tokenizer Tekken v15 y la plantilla Mistral-v15-Reasoning.jinja son especificos del ecosistema Mistral; efectos de desalineacion de plantilla no evaluados.
- Riesgo de alucinacion y sesgos no caracterizados en la informacion disponible; se recomienda evaluacion propia antes de produccion.
- Dependencia de hardware Volta (sm_70) como objetivo primario; en otras arquitecturas se depende de builds compatibles o portables segun src/arch/execution_tier.h.
- El repo ocupa 48,4 GB en total; requiere gestion de shards y sidecars.
- El autor reporta SQNR, pero no metricas de tarea (MMLU, HumanEval, GSM8K, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork primario Volta): https://github.com/wjsghk7664/VoltaXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
