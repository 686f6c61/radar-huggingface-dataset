# karwin7664/VX-P6-Uncensored-VTQ-3.7bpw

## Resumen

VX-P6-Uncensored-VTQ-3.7bpw es una cuantización GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. Se trata de un modelo MoE de 48 capas con 176.943.899.520 parámetros totales según los metadatos del Hub, cuantizado a 3,82 bits por peso (bpw) sin calibración (zero-imatrix) y diseñado específicamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V).

La relevancia de esta ficha radica en que no es un GGUF convencional: utiliza tipos de tensor propietarios VTQ_T2 a VTQ_T5 (identificadores 64 a 69) que solo decodifica el motor VoltaXceed, y no llama.cpp estándar. El paquete se compone de 60,08 GB de shards GPU en formato VTQ más 28,80 GB de PLE (embeddings posicionales) en IQ4_NL residentes en RAM, e incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa. El modelo está orientado a despliegues multi-GPU Volta de 64 a 80 GB, un nicho poco cubierto por las cuantizaciones mainstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp, 48 capas) con decodificacion especulativa MTP |
| Parametros totales | 176.943.899.520 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona KV f16 de 128K para el tier 3.4bpw) |
| Tipos de cuantizacion | VTQ_T3P5 (gate/up y down de expertos MoE), Q8_0 sin perdida en proyecciones densas, BF16 en router, IQ4_NL en PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3 con tipos de tensor VTQ propietarios (64-69), no compatible con llama.cpp estandar |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next en su variante Uncensored, con arquitectura MoE de 48 capas. Esta ficha no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos se consideran no disponibles. La cuantización se realizó sin imatrix ni dataset de calibración, aplicando la receta VTQ 1.0: VTQ_T3P5 en las proyecciones gate/up y down de los expertos enrutados (SQNR medido de 18,93 dB en ambos casos), Q8_0 sin pérdida en proyecciones densas y BF16 en el router.

La innovación técnica principal es el diseño para Volta sm_70: los bloques GGUF de 128 elementos (Layer 1) se reordenan en tiempo de carga mediante memcpy O(1) a super-tiles Quadpair [M=8 × K=128] compatibles con mma.sync.aligned.m8n8k4 (Layer 2). Esto elimina el staging en memoria compartida (0 B SMEM), las barreras de warp, las multiplicaciones IMUL de 32 bits y los planos residuales xsum, con un residual central exacto de 0.0f en Direct-HMMA. El paquete incluye además un drafter universal mtp.vxd (1,89 GB) con vocabulario de borrador de 64K y es compatible con drafters auxiliares 4+1.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y matemáticas (capacidad heredada del modelo base Qwen3.8-Flash-Next, sin benchmarks publicados en esta ficha).
- Generación de código (no verificada con datos en la información disponible).
- Decodificación especulativa nativa mediante MTP y drafter mtp.vxd incluido.
- Compatibilidad con endpoints tipo OpenAI/Ollama a través del servidor HTTP de VoltaXceed.
- Variante sin censura (uncensored), orientada a reducir rechazos en dominios sensibles.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Inferencia en clústeres Volta heredados: el modelo está optimizado para Tesla V100-16GB y V100-32GB, permitiendo aprovechar GPUs sin soporte de BF16 nativo o Tensor Cores de generaciones posteriores mediante el formato VTQ y el motor VoltaXceed.
- Despliegue multi-GPU de 64 a 80 GB: con 60,08 GB de shards GPU más 28,80 GB de PLE en RAM, encaja en configuraciones de 4 a 5 V100-16GB o 3 V100-32GB, un rango habitual en infraestructura de investigación universitaria.
- Servicio conversacional multilingüe (en/ko/zh): el servidor HTTP de VoltaXceed expone una API compatible con OpenAI/Ollama, adecuada para integrar el modelo en aplicaciones de chat en esos tres idiomas.
- Decodificación especulativa de baja latencia: el drafter mtp.vxd incluido y la compatibilidad con drafters auxiliares 4+1 permiten acelerar la generación en entornos donde la latencia por token es crítica.
- Investigación sobre cuantización extrema: con 3,82 bpw y SQNR medido de 18,93 dB, sirve como punto de referencia para estudiar el compromiso entre tamaño y fidelidad en modelos MoE de gran escala.
- Experimentación con modelos sin censura: para proyectos que requieren evaluar el comportamiento de un MoE grande con filtros reducidos en tareas de redacción creativa o análisis de contenido sensible, siempre dentro de los términos de la licencia Qwen Community License 1.0.
- Reproducción de pipelines de cuantización VTQ: el repositorio VTQ y la escalera de 7 tiers publicada permiten comparar recetas (VTQ_T2 a VTQ_T5) y validar el impacto del SQNR en tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización (SQNR): 18,93 dB para gate/up y 18,93 dB para down en este tier, frente a 10,22/10,21 dB en el tier 2.2bpw y 28,37/28,37 dB en el tier 5.1bpw.

## Requisitos de hardware

- VRAM estimada: 60,08 GB de shards GPU en formato VTQ, más 28,80 GB de PLE IQ4_NL residentes en RAM del host.
- GPU recomendadas: 4 a 5 Tesla V100-16GB o 3 Tesla V100-32GB (64-80 GB totales). El formato está diseñado exclusivamente para sm_70 (Volta).
- Cabe en consumer GPU: no, el tamaño de 60 GB más 28,8 GB de RAM excede cualquier GPU de consumo actual.
- Opciones de despliegue: exclusivamente VoltaXceed (comandos `vx chat` y `vx serve`). No es compatible con llama.cpp estándar, vLLM, TGI ni Ollama nativos; para un tier compatible con llama.cpp existe VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-3.7bpw | 176.943.899.520 | no disponible | VTQ_T3P5 / Q8_0 / IQ4_NL (3,82 bpw) | qwen-community-license-1.0 | Solo VoltaXceed |
| VX-P6-Uncensored-VTQ-3.4bpw | no disponible | 128K f16 KV | VTQ_T3 / VTQ_T3P5 (3,50 bpw) | qwen-community-license-1.0 | Solo VoltaXceed |
| VX-P6-Uncensored-VTQ-5.1bpw | no disponible | no disponible | VTQ_T5 / VTQ_T5 (5,26 bpw) | qwen-community-license-1.0 | Solo VoltaXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | no disponible | IQ4_XS / IQ4_NL | qwen-community-license-1.0 | llama.cpp estandar |

La escalera completa de tiers VTQ (2.2, 2.8, 3.4, 3.7, 4.2, 4.5 y 5.1 bpw) permite ajustar el compromiso entre VRAM y SQNR; el tier 3.7bpw se sitúa en el punto medio-alto de fidelidad con un requisito de 64-80 GB.

## Limitaciones y advertencias

- Dependencia total de VoltaXceed: los tipos de tensor VTQ (64-69) no son decodificables por llama.cpp estándar ni por motores convencionales; el despliegue en producción queda atado a un motor mantenido por un único desarrollador.
- Licencia Qwen Community License 1.0: requiere revisar los términos antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Variante uncensored: al reducir los filtros de seguridad, aumenta el riesgo de generar contenido dañino o inapropiado, lo que exige controles adicionales en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para esta cuantización; el SQNR de 18,93 dB es una métrica de reconstrucción de pesos, no de calidad generativa.
- Idiomas limitados a inglés, coreano y chino; no se documenta soporte de castellano.
- Contexto no especificado en esta ficha (la model card solo cita 128K f16 KV para el tier 3.4bpw).
- Requiere 28,80 GB de RAM del host adicionales para el PLE, lo que puede ser un cuello de botella en nodos con memoria limitada.
- Hardware restringido a Volta (sm_70); no funciona en Ampere, Ada ni Hopper sin adaptación.
- El repo ocupa 90,8 GB, por lo que la descarga y el almacenamiento requieren planificación.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.4bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-5.1bpw
- Repositorio VTQ: https://github.com/wjsghk7664/VTQ
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar alternativo: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
