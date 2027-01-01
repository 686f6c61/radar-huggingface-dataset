# DarkOcean7/Velvet-Tempest-74B-A9B-EXL3

## Resumen

Velvet-Tempest-74B-A9B-EXL3 es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por DarkOcean7, derivado del modelo base NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 de NVIDIA. El modelo procesa entradas de texto e imagen (pipeline image-text-to-text) y responde en modo conversacional, con la particularidad de ser un ajuste "uncensored" y "abliterated" que busca eliminar los rechazos sistematicos del modelo original manteniendo la arquitectura MoE con componentes Mamba del modelo Nemotron.

La versión publicada está cuantizada a 3 bits en formato EXL3 (ExLlamaV3), lo que reduce el tamaño del repositorio a 30,9 GB frente a los pesos completos de 74B parámetros. Los metadatos del Hub reportan 15.406.304.264 parámetros en los pesos publicados, correspondientes al modelo activado en formato cuantizado. Con 9B de parámetros activos por token y soporte para seis idiomas (ingles, español, frances, aleman, italiano y japones), está orientado a despliegue local y servidores de inferencia con GPU.

El modelo es especialmente relevante porque combina arquitectura híbrida Mamba/MoE con cuantización de bajo bit y capacidades de visión, un perfil poco frecuente en modelos abliterated. La licencia OpenMDW-1.1 y el acceso restringido (gated) en Hugging Face condicionan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con componentes Mamba (nemotron_h_omni) |
| Parametros totales | 74B (base); 15.406.304.264 en los pesos cuantizados publicados |
| Parametros activos | 9B (según el identificador A9B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3 bits (exl3) |
| Idiomas soportados | Ingles, español, frances, aleman, italiano, japones |
| Licencia | OpenMDW-1.1 (otros términos) |
| Formato de pesos | safetensors, transformers con custom_code |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 30,9 GB |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida del base NVIDIA-Nemotron-3.5-Bolt-74B-A9B, que combina capas de atención con capas Mamba dentro de un diseño Nemotron H Omni. Como MoE, activa aproximadamente 9B de parámetros por token sobre un total de 74B, lo que reduce el coste computacional por token manteniendo la capacidad del modelo completo. La rama Omni indica soporte de entrada multimodal (texto e imagen).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación del modelo base. Este ajuste por parte de DarkOcean7 se describe explícitamente como "uncensored" y "abliterated", lo que indica una intervención sobre los pesos para suprimir la tendencia a rechazar peticiones, en lugar de un ciclo de RLHF o DPO convencional. La cuantización EXL3 a 3 bits se aplicó sobre el modelo base BF16.

## Capacidades

- Generación de texto conversacional multilingüe (en, es, fr, de, it, ja).
- Procesamiento de imágenes para tareas de razonamiento visual (capacidad image-text-to-text del pipeline).
- Razonamiento y generación de código no documentados explícitamente en la información disponible.
- Comportamiento "uncensored"/"abliterated": sin rechazos sistemáticos ante contenido sensible según la intención declarada del ajuste.
- Compatibilidad con transformers mediante custom_code y con formatos de servidor (endpoints_compatible).
- Capacidades de tool calling y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo abliterated frente a su base, analizando qué rechazos se eliminan y con qué efectos secundarios.
- Generación de contenido creativo sin filtros editoriales: escritura de ficción, guiones o escenas con contenido sensible que el modelo base rechazaría.
- Análisis visual en flujos locales: al ser image-text-to-text, puede describir o razonar sobre imágenes en despliegues con GPU de gama alta y formato EXL3.
- Despliegue de inferencia multimodal en servidor propio: la cuantización a 3 bits reduce el requisito de VRAM respecto a un modelo de 74B en BF16, permitiendo servirlo en GPUs de 48–80 GB.
- Evaluación comparativa de arquitecturas híbridas Mamba/MoE: útil para medir rendimiento de la arquitectura Nemotron Omni en tareas visuales y de texto.
- Multilingüismo conversacional heterodoxo: atención o generación en seis idiomas con un modelo base adaptado y sin las salvaguardas del original.
- No se recomienda su uso en productos de cara al público sin revisión legal: la naturaleza abliterated y la licencia restringida imponen condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar en EXL3 3 bits, aproximadamente 24–32 GB de memoria para los pesos y estado del modelo, más KV cache según longitud de contexto (no disponible).
- GPUs recomendadas: NVIDIA RTX 4090 (24 GB) o A6000/L40S/A100/H100 (48–80 GB) para servicio con más contexto o concurrencia.
- Cabe en GPU consumer: potencialmente en RTX 4090 (24 GB) con margen ajustado; probablemente requiere offload parcial o contexto reducido.
- Opciones de despliegue: ExLlamaV3 (formato nativo exl3), Transformers con custom_code; llama.cpp/Ollama/vLLM no están confirmados para EXL3, aunque el tag endpoints_compatible sugiere compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Velvet-Tempest-74B-A9B-EXL3 | 74B (9B activos) | no disponible | OpenMDW-1.1 | Gated en HF |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (base) | 74B (9B activos) | no disponible | según model card de NVIDIA | Público en HF |
| Velvet-Tempest sin cuantizar | no disponible | no disponible | OpenMDW-1.1 | no disponible |
| Otros modelos MoE de ~70B (p. ej. Mixtral) | 47B (13B activos) | 32k (referencia) | Apache 2.0 | Público |

La comparativa detallada con otros modelos uncensored/abliterated no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored"/"abliterated" elimina rechazos de seguridad, lo que aumenta el riesgo de generar contenido dañino o inapropiado.
- Riesgo de alucinación y degradación de calidad tras la ablación no cuantificada; se recomienda evaluar en la tarea concreta.
- La longitud de contexto no está documentada.
- La cuantización EXL3 a 3 bits puede provocar pérdida de precisión frente al modelo BF16 original.
- Licencia OpenMDW-1.1 con acceso restringido (gated): requiere aceptar condiciones en Hugging Face; revisar si permite uso comercial antes de desplegarlo.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia comunitaria de validación.
- El autor indica solo seis idiomas; el rendimiento en idiomas fuera de esa lista no está garantizado.
- Hereda los sesgos del modelo base NVIDIA, agravados potencialmente por la ablación.

## Enlaces

- Hugging Face: https://huggingface.co/DarkOcean7/Velvet-Tempest-74B-A9B-EXL3
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW-1.1: https://huggingface.co/openmdw/openmdw-1.1
- No se encontraron otros enlaces (papers, blogs, demos) en la información proporcionada.
