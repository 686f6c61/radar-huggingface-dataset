# karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-5.1bpw es una cuantización GGUF v3 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicada por el usuario karwin7664. Se trata de un modelo MoE de 95,2B parámetros totales con 6,7B activos y una ventana de contexto de 1M tokens, convertido mediante VTQ 1.0 (Volta Tensor-Core Lattice Quantization) a 5,32 bits por peso, con un total de 63,27 GB (58,93 GiB) repartidos en 4 shards principales.

La particularidad de esta conversión es que está optimizada para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V), decodificando directamente los bloques nativos OCP MXFP4 de Mistral a bloques VTQ 1.0 de 128 elementos sin necesidad de calibración. Incluye además dos sidecars: un MTP (multi-token prediction) de 2,15 GB y un codificador de visión Pixtral en BF16 sin pérdida de 3,34 GB.

Es relevante porque permite ejecutar un modelo MoE de casi 100B parámetros con capacidades de visión y contexto de 1M en hardware Volta, que no dispone de soporte nativo para MXFP4 ni BF16 acelerado por tensor cores, mediante un motor de inferencia específico (VoltaXceed/CUDAXceed).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con 28 capas MoE, 512 expertos enrutados por capa, MTP MoE y codificador de visión Pixtral) |
| Parametros totales | 95,2B (63,27 GB en cuantización VTQ 5,32 bpw) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ 1.0 (5,32 bpw, bloques de 128 elementos, VTQ_T5 up/down); proyecciones lineales densas en Q8_0 |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF v3 (4 shards principales + sidecar MTP de 2,15 GB + codificador de visión Pixtral BF16 de 3,34 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral 5 Nano Preview con 95,2B parámetros totales y 6,7B activos, organizado en 28 capas MoE con 512 expertos enrutados por capa (90,19B parámetros) más una capa MTP MoE adicional (3,22B parámetros). Incluye componentes densos en BF16 (token_embd, output, proyecciones de atención GDP de 32 capas y DSA de 8 capas, FFN denso, shared_experts, ffn_routed_down/up) y un codificador de visión Pixtral.

La conversión VTQ 1.0 se realiza directamente desde los bloques MXFP4 nativos de Mistral a bloques canónicos de 128 elementos, sin calibración, con un SQNR medido de 28,36 dB respecto al origen MXFP4. Las proyecciones densas sensibles se mantienen en Q8_0 (media de 45,28 dB) para proteger el enrutamiento, la indexación, el estado SSM y los tensores de residual ancho de 3 flujos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Razonamiento y matemáticas (capacidades inferidas del modelo base, sin benchmarks publicados en la información disponible).
- Generación de código.
- Capacidades multimodales de imagen a texto mediante el codificador de visión Pixtral incluido como sidecar BF16.
- Decodificación especulativa mediante el sidecar MTP (multi-token prediction) de 3 tokens.
- Soporte multilingüe en 7 idiomas: inglés, coreano, francés, alemán, español, japonés y chino.
- Ejecución optimizada en GPUs Volta (sm_70) mediante los motores VoltaXceed/CUDAXceed.
- Compatibilidad con forks para arquitecturas Turing, Ampere, Ada, Hopper y Blackwell del ecosistema CUDAXceed.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno extensas gracias a su ventana de 1M tokens, manteniendo el historial completo del cliente sin truncamiento.
- Análisis de documentos largos con imágenes: combinando el contexto de 1M tokens con el codificador de visión Pixtral, permite procesar informes extensos con figuras, tablas o capturas y responder preguntas sobre ellos.
- Despliegue en infraestructura Volta existente: organizaciones con Tesla V100 o Titan V pueden ejecutar un modelo MoE de 95B sin migrar a hardware más reciente, gracias a la cuantización VTQ 1.0 nativa para sm_70.
- Generación de código asistida: el modelo puede integrarse en editores o pipelines de desarrollo para autocompletado y generación de funciones, aprovechando la decodificación especulativa MTP para reducir latencia.
- Traducción y procesamiento multilingüe: con soporte para 7 idiomas (incluido español), es adecuado para pipelines de traducción y resumen entre inglés, coreano, francés, alemán, español, japonés y chino.
- Investigación en cuantización: el modelo sirve como referencia reproducible de conversión MXFP4 a VTQ 1.0 sin calibración, útil para estudiar el impacto de la cuantización en modelos MoE grandes.
- Asistentes con razonamiento de varios pasos: la combinación de MTP y contexto largo permite tareas agénticas que requieren múltiples llamadas y memoria extensa del estado de la conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es el SQNR de la cuantización: 28,36 dB para los bloques VTQ_T5 up/down frente a la fuente MXFP4, y una media de 45,28 dB para las proyecciones densas en Q8_0.

## Requisitos de hardware

- VRAM estimada: los pesos VTQ ocupan 63,27 GB (58,93 GiB), más 2,15 GB del sidecar MTP y 3,34 GB del codificador de visión Pixtral, lo que supone un total de aproximadamente 68,8 GB. Se requiere al menos ese espacio más margen para la caché KV; con contexto de 1M tokens la caché KV puede crecer de forma significativa.
- GPUs recomendadas: Tesla V100 (32 GB o 16 GB) o Titan V para ejecución nativa sm_70 mediante VoltaXceed. Para el conjunto completo de pesos se necesitan varias GPUs (por ejemplo, 3 x V100 32 GB) o una configuración equivalente.
- Compatible con GPU consumer: no cabe en GPUs consumer de 24 GB ni de 32 GB; se necesita hardware de centro de datos con memoria agregada suficiente.
- Opciones de despliegue: VoltaXceed (nativo en Volta), CUDAXceed (hub unificado para sm_61..sm_121a) y forks TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | VX-NemoChonk-Nano-95B-VTQ-5.1bpw | mistralai/NemoChonk-Nano-95B-A7B-Preview | Otros modelos comparables |
|---|---|---|---|
| Parametros totales | 95,2B | 95,2B | no disponible |
| Parametros activos | 6,7B | 6,7B | no disponible |
| Contexto | 1M tokens | 1M tokens | no disponible |
| Cuantizacion | VTQ 1.0 5,32 bpw | MXFP4 nativo | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license | mistral-5-ecosystem-open-weight-license | no disponible |
| Hardware objetivo | NVIDIA Volta sm_70 (nativo) | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está cuantizado a 5,32 bpw, lo que introduce pérdida de precisión frente al modelo base (SQNR de 28,36 dB en las capas MoE).
- La ejecución requiere motores específicos del ecosistema CUDAXceed/VoltaXceed; no se documenta compatibilidad con runtimes estándar como llama.cpp, vLLM u Ollama.
- El contexto de 1M tokens implica un consumo de VRAM de caché KV elevado que puede limitar el contexto práctico según la configuración de hardware.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y puede imponer restricciones para uso comercial; es necesario revisar el fichero LICENSE.md antes de producción.
- El repositorio tiene 0 likes y 2010 descargas en el momento de la consulta; es un proyecto de terceros, no oficial de Mistral, lo que debe tenerse en cuenta en términos de soporte y mantenimiento.
- No se han publicado benchmarks de calidad ni evaluaciones de sesgo para esta cuantización.
- El modelo base es un preview, por lo que puede presentar limitaciones típicas de versiones preliminares.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
- Plantilla y gate de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
