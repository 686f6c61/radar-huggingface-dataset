# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k es una cuantización verificada en formato FITQ 2.0 (trellis, 3,24 bits por peso) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664. El pipeline declarado es image-text-to-text, por lo que el checkpoint acepta entradas de imagen y texto y produce respuestas conversacionales. El objetivo explícito del autor es ejecutar un modelo de la familia de 30.000 millones de parámetros en GPU de 16 GB de VRAM manteniendo una ventana de contexto de 32.000 tokens.

La cuantización emplea redondeo trellis de dos lados sobre `H_out` y se acompaña de una evaluación directa frente al modelo original en BF16 mediante la herramienta `fitq eval`. Según la model card, el texto ocupa 11,69 GiB de pesos en GPU, la torre de visión 1,35 GiB en formato fq6 y la caché KV de 32k consume 0,482 GiB en FP16 o 0,241 GiB en INT8. El repo completo pesa 14,0 GB.

Es relevante ahora porque permite desplegar un VLM de gran tamaño en hardware de consumo, aunque con una dependencia fuerte de un ecosistema de inferencia muy específico (CUDAXceed y sus forks por arquitectura de GPU) y sin datos públicos de benchmarks, idiomas soportados ni detalles del entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; cuantización trellis FITQ 2.0, código 15-code) |
| Parametros totales | 4.510.993.808 en los tensores del checkpoint cuantizado; el modelo base se denomina 30B (recuento de parámetros del base no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | FITQ 2.0 (`v2.0.1`), 3,24 bpw, redondeo trellis de dos lados `H_out`; torre de visión en fq6 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `trellis`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, atención, número de capas o si incorpora mecanismos híbridos). La model card únicamente confirma que se trata de un modelo multimodal de tipo image-text-to-text y que este repositorio es una versión cuantizada de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored con relación `quantized` respecto al base.

El proceso de cuantización sí está documentado: se generó con Morrowmake/fitq `v2.0.1` (código Apache-2.0, especificación de formato CC BY 4.0) usando un cuantizador trellis de 15 códigos en contenedor v2, con redondeo trellis de dos lados sobre `H_out`, y se evaluó contra el modelo BF16 original con `fitq eval`. No hay información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni sobre el procedimiento de fine-tuning "uncensored" aplicado al modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con hasta 32.000 tokens de contexto.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con una torre de visión cuantizada en fq6 de 1,35 GiB.
- Modo "uncensored": el modelo base está ajustado para reducir rechazos, según el nombre y las etiquetas del repositorio.
- Inferencia nativa con CUDAXceed y sus forks por arquitectura de GPU (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el Hub no declara idiomas).
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos con imágenes en GPU de 16 GB: el checkpoint permite procesar capturas, escaneos o diagramas junto a texto largo (hasta 32k tokens) en tarjetas consumer, con 11,69 GiB de pesos de texto y 1,35 GiB de visión.
- Asistente visual en estación de trabajo local: ejecutar un VLM conversacional sobre una RTX 4090 o similar sin depender de API externa, usando el formato fq6 para la torre de visión.
- Descripción y etiquetado de imágenes a escala: integración en un pipeline por lotes que genere descripciones o metadatos a partir de imágenes, aprovechando la ventana de 32k para procesar varias entradas por sesión.
- Investigación sobre cuantización trellis: el repositorio sirve como referencia reproducible de FITQ 2.0 con evaluación frente a BF16 vía `fitq eval`, útil para estudiar la pérdida de calidad a 3,24 bpw.
- Evaluación comparativa frente al base en BF16: investigadores que necesiten medir en su propio hardware la degradación de un VLM de la familia 30B tras cuantizarlo a 16 GB.
- Despliegue en clúster con forks por arquitectura: usar HopperXceed-Dense o AdaXceed-Dense para ejecutar el mismo checkpoint en H100 o RTX 40 con ejecución CUDA nativa documentada por el ecosistema CUDAXceed.
- Pruebas de alineación y seguridad: dado que el base es un fine-tune "uncensored", es un candidato para estudiar el comportamiento de modelos con filtros reducidos en tareas de red teaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de discusiones y benchmarks en el repositorio CUDAXceed (sección Discussions), pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: 11,69 GiB de pesos de texto + 1,35 GiB de torre de visión + caché KV de 0,482 GiB (FP16) o 0,241 GiB (INT8) para 32k de contexto. Total aproximado de 13,5-13,8 GiB en INT8, dentro del objetivo de 16 GB declarado por el autor.
- GPU recomendadas: cualquier NVIDIA con al menos 16 GB de VRAM; el ecosistema CUDAXceed cubre desde `sm_61` hasta `sm_121a`, con builds específicos para Volta (V100, Titan V), Turing (T4, 2080 Ti, Quadro RTX), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, RTX PRO 6000, RTX 50).
- Cabe en GPU consumer: sí, con 16 GB o más (por ejemplo RTX 4080/4090, RTX 5070 Ti/5080/5090); en tarjetas de 12 GB no hay margen suficiente según las cifras de la model card.
- Opciones de despliegue: CUDAXceed v1.1.0 y sus forks por arquitectura son el motor nativo documentado; también se ofrecen plantillas de despliegue en Vast.ai y RunPod. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato de ejecución |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k | 4,51 B en tensores (base etiquetado 30B) | 32k | imagen-texto | Apache-2.0 | FITQ 2.0 / CUDAXceed |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | etiquetado 30B (recuento exacto no disponible) | no disponible en la información | imagen-texto | Apache-2.0 (según el repo derivado) | safetensors BF16 |
| Otras alternativas VLM cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del base ni de terceros en la información proporcionada, por lo que la comparación cuantitativa no puede establecerse.

## Limitaciones y advertencias

- Al ser un fine-tune "uncensored", es previsible un menor filtrado de contenido sensible; requiere revisión y salvaguardas propias antes de exponerlo a usuarios finales.
- Riesgo de alucinación inherente a los modelos generativos y no cuantificado: no hay benchmarks ni evaluación de calidad tras la cuantización a 3,24 bpw.
- El recuento de parámetros del checkpoint (4.510.993.808) no coincide con el "30B" del nombre del base; conviene verificar la arquitectura real antes de planificar el despliegue.
- Idiomas soportados no declarados; el comportamiento multilingüe en castellano no está verificado.
- La ejecución depende de CUDAXceed y forks mantenidos por un único autor (wjsghk7664); no hay integración documentada con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad a producción.
- La model card incluye enlaces de afiliación (Vast.ai, RunPod) y un banner promocional; el contenido comercial no debe confundirse con documentación técnica.
- Licencia Apache-2.0 heredada del base, permisiva para uso comercial; el `LICENSE` se conserva literal en el repositorio.
- Sin datos de latencia, throughput ni de calidad de la torre de visión cuantizada en fq6.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Motor de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta de cuantización fitq: https://github.com/Morrowmake/fitq
- Plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
