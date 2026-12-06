# AutomatosX/AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP8

## Resumen

AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP8 es un checkpoint cuantizado en formato MLX, publicado por AutomatosX, del modelo base tencent/Hy-MT2-30B-A3B. Se trata de una conversión de precisión mixta realizada con la herramienta propietaria AXQuant (AXQ) 2.1.0 directamente desde los pesos BF16 originales, orientada a ejecución en Apple Silicon mediante MLX-LM. El modelo conserva la arquitectura HYV3ForCausalLM de tipo mixture of experts (MoE) con 30.060 millones de parámetros lógicos y una ventana de contexto configurada de 262.144 tokens.

La propuesta de valor del paquete es el ahorro de memoria: el checkpoint declara un BPW medido de 8,25 (frente a los 16 bpw del origen BF16) y un tamaño de safetensors de 31,00 GB, lo que permite alojar un modelo de 30B en equipos con memoria unificada de gama alta. La cuantización aplica suelos de protección AXQuant: embeddings, normas y otros tensores sensibles permanecen en BF16 (216.960 parámetros), mientras que el resto del camino de texto se cuantiza a 8 bits con grupos de tamaño 32.

Es importante subrayar que el propio autor califica el paquete como «evidencia de desarrollo, no un certificado de calidad». No se publican métricas de retención de calidad frente a BF16, ni evidencias de velocidad de kernels, ni validación de contexto largo, y el repositorio anuncia una reconstrucción futura con una versión mejorada del toolkit. Por tanto, es un artefacto útil para experimentación en Apple Silicon, no para despliegues en producción que exijan garantías de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV3ForCausalLM, mixture of experts (MoE); camino de texto optimizado |
| Parametros totales | 30.064.719.872 (30,06B lógicos) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens configurados (límite práctico sujeto a memoria unificada; no validado) |
| Tipos de cuantizacion | MXFP8 (8 bits, grupos de 32, métodos affine y bf16); tensores protegidos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (no incluye PyTorch ni GGUF) |
| BPW medido (modelo principal) | 8,2501 |
| BPW medido (total) | 8,2501 |
| Tamano de safetensors | 31,00 GB |
| Descarga completa aproximada | 31,04 GB |
| Cuantizador | AXQuant 2.1.0 |
| Clase de presupuesto en Hub | MXFP8 |
| Clase de precisión base AXQuant | 16p0bpw |
| BPW planificado ajustado a almacenamiento | 9,0001 |
| MTP presente | False |
| Vision presente | False |
| Audio presente | False |
| Runtime principal | MLX-LM (registrado MLX 0.32.1, MLX-LM 0.31.3) |
| Version de AX Engine registrada | 7.6.3 |
| Repositorio | AutomatosX/AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP8 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts identificado como HYV3ForCausalLM, desarrollado por Tencent. El checkpoint aquí descrito no entrena nada nuevo: es una conversión de cuantización del modelo BF16 original (revisión `d3ead4dba61c09aac60a261a96ad1df3e705febb`), por lo que toda la arquitectura, los datos de preentrenamiento y el proceso de alineación (RLHF/DPO, si lo hubo) corresponden al modelo de Tencent y no se detallan en la información disponible. El número de parámetros activos por token, al ser un MoE, no está especificado en la model card.

La innovación técnica del paquete es el esquema AXQuant de precisión mixta: una política de roles que mantiene en BF16 los tensores críticos (normas, expert_bias y otros tensores protegidos, en total 216.960 parámetros) y cuantiza el resto a 8 bits con cuantización afín y grupos de 32. La asignación se basa en priors de arquitectura, sin calibración con datos. El proceso registró 18.433 de 18.433 conversiones de módulos correctas, con cero fallbacks. No se incluyen sidecars de MTP ni de visión, y el alcance de optimización se limita al camino de texto. El autor advierte que MLX-LM puede ignorar los metadatos de runtime de AXQuant y los sidecars opcionales, de modo que la compatibilidad con MLX-LM cubre inferencia de texto estándar pero no establece aceleración MTP ni calidad visión-lenguaje.

## Capacidades

- Generación de texto conversacional y continuaciones de texto estándar mediante MLX-LM.
- Razonamiento y generación de código heredados del modelo base Tencent Hy-MT2-30B-A3B (no verificados en esta cuantización).
- Capacidad multilingüe presumible del modelo base, aunque no se documenta lista de idiomas en este paquete.
- Ejecución nativa en Apple Silicon a través de MLX-LM, con soporte de cuantización de 8 bits y grupos de 32.
- No incluye tool calling ni function calling documentados en este checkpoint.
- No incluye soporte de agentes ni razonamiento multi-paso documentado.
- Sin capacidades de visión (no hay torre visual en el paquete).
- Sin capacidades de audio.
- Sin modo thinking documentado ni etiquetas think en la model card.
- Sin decodificación especulativa MTP (MTP presente: False).

## Casos de uso

- Experimentación local en Mac con memoria unificada: cargar un modelo de 30B en 8 bits (31 GB de pesos) en equipos Apple Silicon de gama alta para probar generación de texto sin depender de GPU dedicadas. Adecuado por el formato MLX nativo y el ahorro de memoria frente a BF16.
- Evaluación de técnicas de cuantización: servir como referencia práctica para comparar AXQ MXFP8 con el hermano MXFP4 y con el pack CUDA NVFP4 W4A16, midiendo retención de calidad con conjuntos de evaluación propios. El autor no publica estas métricas, por lo que el caso de uso natural es generarlas uno mismo.
- Prototipado de asistentes conversacionales de texto: usar MLX-LM con prompts multi-turno y temperatura 0 para pruebas de calidad lingüística antes de comprometerse con un despliegue mayor.
- Desarrollo de pipelines de inferencia en MLX: integrar el checkpoint en scripts de `mlx_lm.generate` para validar compatibilidad de artefactos, carga de safetensors y comportamiento de tensores protegidos en BF16.
- Investigación sobre arquitecturas MoE: inspeccionar la distribución de precisión (100% de pesos principales a 8 bits, 0,00% en BF16 salvo tensores protegidos) para estudiar el impacto de la política de roles AXQuant en modelos con mezcla de expertos.
- Base para conversiones posteriores: al estar publicado bajo Apache 2.0 y con el commit de origen fijado, sirve como punto de partida reproducible para re-cuantizaciones o para esperar la reconstrucción anunciada con el toolkit mejorado.
- Pruebas de contexto largo controladas: el contexto configurado de 262.144 tokens permite experimentar con ventanas extensas, siempre que la memoria unificada del equipo lo permita y asumiendo que la calidad en contexto largo no está validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publican evidencias de calidad frente a BF16 o baselines uniformes, ni de aceptación y velocidad de MTP, ni de velocidad de kernels de AX Engine, ni de calidad en contexto largo. El dato de 262.144 tokens es metadato de configuración, no una afirmación validada.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 31 GB solo para los pesos en MXFP8 (31,00 GB de safetensors, 31,04 GB de descarga completa). A esto hay que sumar la memoria para KV cache, que crece con la longitud de contexto y puede ser sustancial en ventanas de hasta 262.144 tokens.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo es Apple Silicon con memoria unificada. No es compatible de forma nativa con A100, H100 ni RTX 4090; para NVIDIA existe el hermano CUDA NVFP4 W4A16 del mismo autor.
- Cabe en consumer GPU: no en el sentido habitual de GPU dedicada; sí en equipos Apple Silicon con memoria unificada suficiente (configuraciones de 32 GB o más, con margen para KV cache y overhead del runtime).
- Opciones de despliegue: MLX-LM (runtime principal documentado); AX Engine es compatible pero requiere que este escriba `model-manifest.json` antes de servir, y el repositorio no lo incluye. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. El autor no reclama ninguna velocidad de runtime y marca la evidencia de kernels de AX Engine como «unmeasured».

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP8 (este) | 30,06B (MoE) | 262.144 configurados | MLX Safetensors, 8,25 BPW | Apache 2.0 | Hugging Face, 76 descargas |
| AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP4 (hermano) | 30,06B (MoE) | 262.144 configurados | MLX Safetensors, formato de bloque MXFP4 | Apache 2.0 | Hugging Face |
| AX-Hy-MT2-30B-A3B-CUDA-AXQ-NVFP4-W4A16 (hermano) | 30,06B (MoE) | no disponible | CUDA NVFP4 W4A16, activaciones BF16 | Apache 2.0 | Hugging Face |
| tencent/Hy-MT2-30B-A3B (base) | 30,06B (MoE) | no disponible en esta ficha | BF16 (16 bpw) | no disponible en esta ficha | Hugging Face |

Los tres packs de AutomatosX derivan del mismo modelo base BF16 y comparten política de roles AXQuant; la diferencia está en el formato de bloque y en el backend (MLX frente a CUDA). El pack MXFP8 prioriza mayor fidelidad de pesos a costa de tamaño, mientras que el MXFP4 reduce huella. El pack CUDA es una cuantización independiente desde BF16, no una recuantización de los pesos MLX. No se dispone de datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias

- Estado de evidencia: el autor declara explícitamente que el paquete es «evidencia de desarrollo, no un certificado de calidad»; no hay certificación de release.
- Sin métricas de calidad: no se publica retención de calidad frente a BF16 ni frente a baselines uniformes; la etiqueta AXQ no debe interpretarse como afirmación de benchmark.
- Sin validación de contexto largo: la ventana de 262.144 tokens es metadato de configuración, no una capacidad validada; el rendimiento real depende de la memoria unificada del equipo.
- Sin evidencias de velocidad: no se reclama velocidad de kernels de AX Engine ni de MTP; MTP no está presente en este checkpoint.
- Reconstrucción anunciada: el autor prevé reconstruir el paquete con un toolkit AXQuant mejorado y reemplazarlo como nueva revisión; conviene fijar un commit concreto en despliegues reproducibles.
- Compatibilidad limitada: MLX-LM puede ignorar metadatos de runtime y sidecars; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Idiomas: no se documenta la lista de idiomas soportados; el comportamiento multilingüe es presumible del modelo base pero no verificado en esta cuantización.
- Sesgos y alucinación: no documentados en la información disponible; al ser una cuantización de un modelo de lenguaje, persisten los riesgos habituales del modelo base, que no se detallan aquí.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de calidad ni de rendimiento para producción; el uso comercial debe evaluarse con validación propia.
- Sin capacidades de visión ni audio: no hay torre visual ni módulos de audio en el paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP8
- Modelo base: https://huggingface.co/tencent/Hy-MT2-30B-A3B/tree/d3ead4dba61c09aac60a261a96ad1df3e705febb
- Hermano MXFP4: https://huggingface.co/AutomatosX/AX-Hy-MT2-30B-A3B-MLX-AXQ-MXFP4
- Hermano CUDA NVFP4 W4A16: https://huggingface.co/AutomatosX/AX-Hy-MT2-30B-A3B-CUDA-AXQ-NVFP4-W4A16
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
