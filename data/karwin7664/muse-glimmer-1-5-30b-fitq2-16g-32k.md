# karwin7664/Muse-Glimmer-1.5-30B-FITQ2-16G-32k

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-16G-32k es un checkpoint cuantizado del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario `karwin7664`. Se trata de una cuantización FITQ 2.0 (v2.0.1) basada en un esquema de trellis con un bitrate efectivo de 3,24 bpw, diseñada específicamente para caber en GPUs de 16 GB de VRAM. El repositorio ocupa 14,0 GB y contiene 5 shards en formato safetensors, con 4.510.993.808 parámetros en los metadatos del Hub.

El modelo resuelve el problema de desplegar un modelo de visión y lenguaje de 30B de escala en hardware de consumo: según la model card, los pesos totales en GPU son 13,04 GiB (14,00 GB), de los que 11,69 GiB corresponden al componente de texto y 1,35 GiB a la visión en fq6, dejando margen para una caché KV de 32K–128K (0,48 GiB en FP16 o 0,24 GiB en INT8 a 32K de contexto). Es relevante para desarrolladores que quieran ejecutar un VLM conversacional grande en tarjetas como la RTX 4090 o similares.

La cuantización se ha validado con `fitq eval` frente al modelo original en BF16, según declara el autor, e incluye verificación de escalas por fila (`--heal`) con redondeo trellis bilateral `H_out`. La inferencia nativa del formato está soportada por el ecosistema CUDAXceed a partir de la versión prevista v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de la arquitectura no publicados en la información disponible) |
| Parametros totales | 4.510.993.808 parámetros en los metadatos del Hub (modelo base denominado 30B; posible disparidad no explicada en la información) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K en la variante 16G-32k (margen declarado para caché KV de 32K–128K) |
| Tipos de cuantizacion | FITQ 2.0 (`v2.0.1`), trellis, 3,24 bpw efectivos; componente de visión en fq6 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, formato FITQ 2.0) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna del modelo base en la información proporcionada: la model card describe únicamente el proceso de cuantización. Lo que sí se especifica es el método de compresión: cuantización FITQ 2.0 (`v2.0.1`) con esquema trellis de 15 códigos, redondeo bilateral `H_out` y comprobación de curación de escalas por fila (`--heal`) con `+0 B` de deriva. El bitrate efectivo es de 3,24 bpw, con los pesos de texto ocupando 11,69 GiB y el módulo de visión 1,35 GiB en cuantización fq6.

La cuantización se generó con la herramienta `Morrowmake/fitq` (código Apache-2.0, especificación de formato CC BY 4.0) y se evaluó contra el modelo original en BF16 mediante `fitq eval`. No se publican datos sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones técnicas del modelo base.

## Capacidades

- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Conversación multi-turno (`conversational`).
- Generación de texto condicionada por imágenes.
- Longitud de contexto de 32K tokens.
- Soporte nativo de inferencia mediante el ecosistema CUDAXceed (previsto para v1.1), con forks específicos por arquitectura de GPU (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- Capacidades de tool calling, agentes, razonamiento, código o matemáticas: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente visual conversacional en estación de trabajo: con 13,04 GiB de pesos totales y margen para caché KV de 32K a 128K, encaja en una GPU de 16 GB y permite sesiones de preguntas y respuestas sobre imágenes con historial largo.
- Análisis de documentos con imágenes: el pipeline image-text-to-text y el contexto de 32K permiten alimentar capturas, gráficos o páginas escaneadas junto a instrucciones textuales extensas.
- Descripción y etiquetado de imágenes por lotes: el componente de visión en fq6 (1,35 GiB) hace viable procesar colecciones de imágenes con prompts estandarizados en hardware de gama alta de consumo.
- Prototipado de aplicaciones multimodales en local: al ser un formato cuantizado de 14 GB con licencia Apache-2.0, se puede integrar en entornos de desarrollo sin depender de API externas.
- Evaluación de cuantizaciones: el repositorio incluye la metodología de verificación con `fitq eval` frente a BF16, útil como referencia para comparar calidad de cuantización trellis en tareas de visión y lenguaje.
- Despliegue con CUDAXceed en flotas heterogéneas: los forks por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell) permiten ejecutar el mismo checkpoint en GPU desde V100/T4 hasta B200 con kernels nativos.
- Investigación en compresión de modelos: el bitrate de 3,24 bpw con redondeo trellis y curación de escalas sirve como caso de estudio replicable con la herramienta `fitq`, de código abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación con `fitq eval` frente al modelo BF16, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni métricas multimodales en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: 13,04 GiB de pesos totales en GPU (11,69 GiB de texto más 1,35 GiB de visión en fq6); caché KV adicional de 0,48 GiB en FP16 o 0,24 GiB en INT8 a 32K de contexto.
- GPUs recomendadas: el checkpoint está dimensionado para GPUs de 16 GB; el ecosistema CUDAXceed ofrece soporte nativo para arquitecturas desde `sm_61` hasta `sm_121a`, con forks para V100/Titan V, Turing (T4, 2080 Ti), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell (B200, RTX 50).
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (por ejemplo, RTX 4090 de 24 GB, RTX 4080 de 16 GB, RTX 50 con 16 GB o más, según los perfiles de arquitectura soportados).
- Opciones de despliegue: motor CUDAXceed v1.1 y sus forks por arquitectura (VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense, así como las variantes completas MoE + Dense). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; la model card reclama ejecución a velocidad nativa de Tensor Core con CUDAXceed v1.1, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-16G-32k (esta ficha) | 4.510.993.808 según metadatos del Hub (base denominada 30B) | 32K | FITQ 2.0, 3,24 bpw, 13,04 GiB en GPU | Apache-2.0 | Hugging Face; inferencia vía CUDAXceed v1.1 |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | no disponible | no disponible | BF16 (original) | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Disparidad de tamaño sin explicar: los metadatos del Hub indican 4.510.993.808 parámetros, mientras que el nombre del repositorio y el modelo base aluden a 30B; conviene verificar la configuración real antes de asumir el tamaño.
- Ids y autoría: el repositorio pertenece a un usuario individual (`karwin7664`) que reempaqueta un modelo de `meta-models`; la cadena de confianza de la cuantización depende de la herramienta `fitq` y del ecosistema CUDAXceed, no del publicador del modelo base.
- Formato propietario de facto: la inferencia nativa requiere CUDAXceed v1.1 o sus forks; no se documenta compatibilidad con motores de uso común como vLLM, llama.cpp u Ollama, lo que limita la integración en pilas estándar.
- Madurez del soporte: la model card indica que CUDAXceed v1.1 está en desarrollo para soporte nativo FITQ 2.0, por lo que el rendimiento y la estabilidad en producción pueden variar.
- Idiomas no declarados: no se especifican idiomas soportados, así que la calidad multilingüe no se puede garantizar.
- Riesgo de alucinación: inherente a los modelos generativos multimodales; no se publican tasas de error de débil fiabilidad. No hay datos de evaluación de calidad tras la cuantización.
- Licencia: Apache-2.0 en este repositorio y en el modelo base, con la licencia preservada íntegra; la herramienta `fitq` es Apache-2.0 y su especificación de formato es CC BY 4.0, lo que puede requerir atribución en productos derivados.
- Número de descargas bajo (731) y ausencia de «likes»: la validación comunitaria es limitada.
- No hay información sobre sesgos, límites de contexto en multimodalidad ni requisitos de precisión para visión (fq6).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ2-16G-32k
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta de cuantización FITQ: https://github.com/Morrowmake/fitq
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X de CUDAXceed: https://x.com/CudaXceed
- Repositorios por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Repositorios completos MoE + Dense: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
- Patrocinio del autor de CUDAXceed: https://github.com/sponsors/wjsghk7664
