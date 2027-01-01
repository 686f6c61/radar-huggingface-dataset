# gzmo/GZ-Muse-Glimmer-30B-GGUF

## Resumen

GZ-Muse-Glimmer-30B-GGUF es un empaquetado de cuantización en formato GGUF del modelo Muse-Glimmer-1.5-30B, publicado por el autor gzmo con fecha del 29 de diciembre de 2026. El paquete combina tres artefactos: el modelo principal en cuantización GSQ-RCO IQ3_XXS (12,63 GB), un borrador especulativo DFlash-2 en Q4_K (1,88 GB) y un proyector multimodal Q8_0 para visión (2,06 GB).

Se trata de una build modificada: parte del modelo base meta-models/Muse-Glimmer-1.5-30B, aplica sobre él la cuantización de precisión mixta no uniforme de ISTA-DASLab y una ablación quirúrgica de capas (20 a 40) tomada de la variante abliterated de huihui-ai. El resultado es un modelo de aproximadamente 27.850 millones de parámetros de pesos (según metadatos del Hub) orientado a despliegue en una sola GPU de 16 GiB con contexto de 131.072 tokens.

Es relevante para desarrolladores que necesitan servir un modelo de 30B con contexto largo en hardware de gama de consumo o profesional de gama media (por ejemplo, una RTX 5070 Ti), añadiendo decodificación especulativa DFlash-2 para acelerar la inferencia y un proyector multimodal para capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida: 52 capas con esquema 3:1 de SWA-2048 a Global NoPE, 2 cabezas KV |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Modelo principal: GSQ-RCO IQ3_XXS; borrador especulativo: Q4_K; proyector multimodal: Q8_0; caché KV: q4_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 52 capas con un patrón de atención híbrido 3:1: tres capas de ventana deslizante (SWA-2048) por cada capa de atención global sin codificación posicional (Global NoPE). Utiliza 2 cabezas KV. Esta combinación reduce el coste de memoria de la caché KV a contexto largo, permitiendo servir 131.072 tokens con caché en q4_0 dentro de una GPU de 16 GiB.

El paquete aplica dos transformaciones sobre el modelo base. Por un lado, la cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab, que emplea precisión mixta no uniforme con calibración imatrix. Por otro, una ablación quirúrgica de capas intermedias (20 a 40) tomada de la variante abliterated de huihui-ai, aplicada con el patch-unsloth-all sobre attn_output y ffn_down estrictamente en ese rango de capas, preservando las capas tempranas de sintaxis y representación y las finales de calibración de salida. No se especifican en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático: la model card reporta MATH-500 nivel 4-5 con un 78,24% (205/262) y AIME 2024/2025 con un 46,67% (28/60) en el contexto de la configuración Hydra Tier-3.
- Generación de código: LCB v5/v6 con un 44,74% (153/342) y LCB-40 con 19/40 en la configuración con decodificación especulativa.
- Contexto largo verificado: RULER 16K con 100/100.
- Capacidades de visión mediante el proyector multimodal Q8_0 (mmproj).
- Decodificación especulativa DFlash-2 mediante el borrador Q4_K incluido, con parámetros --spec-draft-n-max 8..15 y block_size=16.
- Modo de razonamiento multimodelo orquestado: la model card describe su uso como "Math Authority" en un sistema Hydra de cuatro niveles, con una precisión de 492/912 (53,95%) en un conjunto de evaluación de 912 casos.
- Comportamiento sin rechazo excesivo (over-refusal) gracias a la ablación de capas 20 a 40.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el formato de plantillas Jinja (--jinja).

## Casos de uso

- Servicio de inferencia local de un modelo de 30B con 128K de contexto en una sola GPU de 16 GiB: el paquete IQ3_XXS más la caché KV q4_0 y el token_embd en CPU permite servir contexto completo en una RTX 5070 Ti, útil para análisis de documentos largos en entornos sin clúster.
- Asistente de razonamiento matemático: los resultados reportados en MATH-500 y AIME lo hacen adecuado para tutoría o resolución de problemas de competición, especialmente integrado como componente "Math Authority" en pipelines de agentes.
- Generación de código asistida con decodificación especulativa: usar el borrador DFlash-2 para reducir latencia (1,70× tok/s y -49,1% de energía según el autor) en entornos interactivos de autocompletado o revisión de código.
- Análisis multimodal de documentos e imágenes: el proyector mmproj Q8_0 permite pasar imágenes al modelo junto con texto para tareas de descripción, extracción o pregunta-respuesta sobre capturas.
- Evaluación de seguridad y red-teaming: la ablación de sobre-rechazo hace que el modelo responda a peticiones que otros modelos rechazan, útil para estudiar comportamiento de modelos sin capa de negativa, con las advertencias de seguridad correspondientes.
- Orquestación multi-agente con contexto largo: los 131.072 tokens y la compatibilidad con tool calling (según tags de pipeline conversacional y compatibilidad con endpoints) permiten mantener historiales largos de varios agentes en un mismo proceso llama-server.
- Investigación sobre cuantización de precisión mixta: servir el modelo y medir calidad frente al original permite estudiar el impacto de GSQ-RCO IQ3_XXS en tareas de razonamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| MATH-500 nivel 4-5 | 78,24% (205/262) | Configuración Hydra Tier-3 con DFlash-2 |
| AIME 2024/2025 | 46,67% (28/60) | Configuración Hydra Tier-3 con DFlash-2 |
| LCB v5/v6 | 44,74% (153/342) | Configuración Hydra Tier-3 con DFlash-2 |
| LCB-40 | 19/40 (vs 16/40 sin especulación) | Con DFlash-2 Q4_K |
| RULER 16K | 100/100 | Contexto largo |
| Conjunto sellado 912 casos | 492/912 (53,95%) | Modelo + DFlash-2 como autoridad matemática |
| Velocidad con DFlash-2 | 103,5 → 175,7 tok/s (1,70×) | RTX con NVML, block_size=16, spec-draft-n-max 8..15 |
| Energía con DFlash-2 | 1.056,2 → 537,7 J (-49,1%) | Medición NVML |
| Eficiencia energética | 2,31× corr/kJ | Medición NVML |

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GiB para el paquete completo con contexto de 131.072 tokens, caché KV q4_0 y token_embd en CPU (configuración validada por el autor en una RTX 5070 Ti de 16 GiB).
- GPU recomendadas: RTX 5070 Ti (16 GiB) como mínimo validado; tarjetas de 24 GiB (RTX 4090, RTX 3090) o superiores (A100, H100) ofrecen margen para cache en RAM o mayor precisión de caché KV.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GiB o más con la receta recomendada; por debajo de 16 GiB habría que reducir contexto o mover más pesos a CPU.
- Opciones de despliegue: llama.cpp con llama-server (receta proporcionada por el autor), con soporte de decodificación especulativa (--spec-type draft-dflash), --flash-attn on, --jinja y proyector multimodal (--mmproj).
- Latencia y throughput estimados: 175,7 tok/s con DFlash-2 frente a 103,5 tok/s sin especulación, según la model card, en una GPU con medición NVML.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gzmo/GZ-Muse-Glimmer-30B-GGUF | ~27,85B | 131.072 | Apache 2.0 | GGUF | Ablación L20–L40, DFlash-2 y mmproj incluidos |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | ~27,85B | No disponible | Apache 2.0 | GGUF | Mismo modelo base, sin ablación; origen de la cuantización GSQ-RCO |
| huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF | ~27,85B | No disponible | No disponible | GGUF | Variante abliterated completa, origen del patch L20–L40 |
| meta-models/Muse-Glimmer-1.5-30B | ~27,85B | No disponible | Apache 2.0 | safetensors | Modelo base original sin cuantizar ni modificar |

## Limitaciones y advertencias

- Solo soporta inglés; no se declara soporte multilingüe en los metadatos.
- La ablación de capas 20 a 40 elimina el comportamiento de rechazo en algunos dominios, lo que puede producir respuestas a solicitudes sensibles; no es adecuado para despliegues sin filtros de seguridad adicionales.
- La cuantización IQ3_XXS es agresiva (3 bits por parámetro en peso efectivo); puede degradar el rendimiento en tareas de razonamiento complejo respecto al modelo en precisión completa o Q4/Q8.
- La decodificación especulativa DFlash-2 depende de una versión concreta de llama.cpp (llama-qwen4) con --spec-draft-n-max; en versiones distintas puede haber incompatibilidades o cambios de parámetros.
- La model card no detalla datos de entrenamiento ni sesgos conocidos del modelo base; se debe asumir riesgo de alucinación típico de modelos de 30B sin RLHF documentado.
- Los benchmarks reportados corresponden a configuraciones específicas (Hydra Tier-3, conjuntos sellados propios) no reproducibles de forma independiente; no equivalen a evaluaciones estándar aisladas del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ablación introduce cambios funcionales no presentes en el modelo base; se recomienda revisar las condiciones del repositorio de huihui-ai.

## Enlaces

- Página del modelo: https://huggingface.co/gzmo/GZ-Muse-Glimmer-30B-GGUF
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Variante abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF
- GitHub del autor: https://github.com/maximilianwruhs-cyber/gzmo-foundry
- Página del laboratorio: https://www.gzmo.at
- Space interactivo del autor: https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Perfil en X: https://x.com/MaxMohnfeld
- Ko-fi del autor: https://ko-fi.com/gzmo_ai
