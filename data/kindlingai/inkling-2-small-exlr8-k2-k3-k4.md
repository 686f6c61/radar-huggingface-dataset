# kindlingai/inkling-2-small-exlr8-k2-k3-k4

## Resumen

Inkling-2-Small EXLR8 (K2/K3/K4, mul1) es una cuantización multi-ancho del modelo multimodal thinkingmachines/Inkling-2-Small-MXFP8, publicada por el usuario kindlingai. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de los pesos del modelo base en el formato propietario EXLR8 (trellis), con los expertos enrutados almacenados simultáneamente en tres anchos de trellis (K2, K3 y K4) para que el ancho de servicio pueda seleccionarse en tiempo de carga mediante un manifiesto.

El modelo subyacente es un Mixture-of-Experts multimodal no looped de 48 capas, con atención híbrida 5:1 local/global, ventana deslizante de 1024 tokens y un codificador de visión de 23 capas. Cada una de las 48 capas es una capa MoE con 384 expertos enrutados (top-8), lo que suma 18.432 slots de experto. Los pesos no-expertos (atención, convolución corta, normas, router, embeddings, LM head y consultas AttnRes) se preservan verbatim en BF16/FP32, igual que el torreón de visión y el drafter MTP de 5 capas.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de alta fidelidad con auditoría matemática explícita de los 18.432 expertos; por otro, advierte de que los pesos requieren un loader específico que decodifique los estados trellis con el codebook mul1 (0x83DCD12D) y redondee a FP8 E4M3 antes de aplicar la transformada de Hadamard y los vectores laterales. No es un checkpoint plug-and-play para transformers ni para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mixture-of-Experts no looped, 48 capas, atención híbrida 5:1 local/global con AttnRes y ventana deslizante de 1024 |
| Parametros totales | no disponible (el repo ocupa 683,1 GB, pero no se desglosa el recuento de parámetros) |
| Parametros activos | 384 expertos enrutados por capa, top-8 routing, 0 expertos compartidos (no se indica el total de parámetros activos) |
| Longitud de contexto | no disponible (ventana deslizante local de 1024 tokens; longitud máxima global no indicada) |
| Tipos de cuantizacion | Expertos enrutados en trellis EXLR8 con anchos K2, K3 y K4 (codebook mul1); pesos no-expertos y visión en BF16/FP32 verbatim; FP8 E4M3 como destino de redondeo en decodificación |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors con trellis EXLR8 alineado a 64 KiB, manifiestos exlr8-v4-manifest, sidecars .sha256 y SHA256SUMS; incluye mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Small (Inkling2ForConditionalGeneration, model_type "inkling2") es un MoE multimodal con hidden_size de 4608 e intermediate_size de 2304. Las 48 capas son MoE enrutadas con 384 expertos cada una, top-8 y sin expertos compartidos; cada proyección se organiza en 18 unidades de 128 canales y 36 bloques del lado oculto. La atención es híbrida: 40 capas locales con sliding_window_size de 1024 y 8 capas globales (L5, L11, L17, L23, L29, L35, L41, L47), con consultas de residual de atención por profundidad (AttnRes) preservadas en FP32. El codificador de visión tiene 23 capas y 422 tensores.

Esta publicación no entrena el modelo: cuantiza los expertos enrutados del checkpoint thinkingmachines/Inkling-2-Small-MXFP8 (revisión 14f2cb29a5d0f4c1fda8f645fa339e936c2147a2) con exlr8enc, usando codebook mul1, rotación de Hadamard por bloques de 128, Hessian shrinkage tau = 8000 y shrink_min_erank = 200. Los 18.432 slots de experto (48 capas x 384 expertos) se auditaron individualmente: 0 fallos duros, 0 inversiones de monotonicidad (K4 < K3 < K2) en las tres proyecciones (gate, up, down) y verificación independiente de decodificación contra los pesos MXFP8 de origen. El error relativo de Frobenius medio por spot-check es de 0,2618 en K2, 0,1320 en K3 y 0,0670 en K4 (p50), con medianas de herr por capa de 0,02961, 0,00734 y 0,00188 respectivamente. El paquete incluye además un drafter MTP de 5 capas copiado verbatim, lo que sugiere decodificación especulativa en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline image-text-to-text.
- Procesamiento de imagen y texto combinados gracias al torreón de visión de 23 capas preservado en BF16/FP32.
- Razonamiento multi-paso y modo conversacional (etiqueta conversational en el repo).
- Routing MoE top-8 sobre 384 expertos por capa, con 48 capas enrutadas.
- Decodificación especulativa potencial mediante el drafter MTP de 5 capas incluido en mtp.safetensors.
- Selección del ancho de cuantización (K2, K3 o K4) en tiempo de carga mediante manifiesto, lo que permite intercambiar calidad por tamaño.
- Soporte de tensor-parallel con índices pre-sliced para TP 1, 2, 3, 4 y 8.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Despliegue de un VLM MoE en producción con presupuesto de VRAM ajustable: el operador puede cargar el ancho K2 para maximizar el ahorro de memoria o K4 para priorizar fidelidad, usando los manifiestos exlr8-manifest-k2/k3/k4.json y sin reentrenar nada.
- Servicio de imagen-a-texto en inglés: el torreón de visión verbatim permite tareas de captioning, VQA y descripción de documentos, con la ventaja de que los pesos de visión no han sufrido cuantización.
- Inferencia multi-GPU con tensor-parallel: los índices pre-sliced para TP 2, 4 y 8 permiten repartir los 18.432 expertos entre varias GPUs sin tener que rebanar manualmente los ficheros.
- Evaluación comparativa de cuantizaciones: al incluir K2, K3 y K4 en el mismo repo, un equipo de investigación puede medir la degradación de calidad entre anchos sobre el mismo checkpoint y las mismas auditorías.
- Decodificación especulativa: el drafter MTP de 5 capas incluido permite acelerar la generación en despliegues que soporten MTP, reduciendo el coste por token en cargas conversacionales.
- Archivo y reproducibilidad: los sidecars .sha256 y SHA256SUMS permiten verificar la integridad de los 683,1 GB del repo antes de servirlos, algo crítico en pipelines regulados.
- Investigación sobre formatos trellis: el formato EXLR8 con codebook mul1 y rotación Hadamard es un caso de estudio para quienes trabajan en cuantización post-entrenamiento de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de pesos (error relativo de Frobenius y herr por capa), no evaluaciones de tareas como MMLU, HumanEval o GSM8K.

| Metrica de fidelidad | K2 | K3 | K4 |
|---|---:|---:|---:|
| Error Frobenius relativo (min / p50 / p95 / max) | 0,2617 / 0,2618 / 0,3234 / 0,3606 | 0,1320 / 0,1320 / 0,1642 / 0,1829 | 0,0669 / 0,0670 / 0,0834 / 0,0929 |
| Mediana de herr por capa (median / max-p95 / global-max) | 0,02961 / 0,04393 / 0,04741 | 0,00734 / 0,01104 / 0,01192 | 0,00188 / 0,00283 / 0,00306 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo completo ocupa 683,1 GB, pero al cargar un solo ancho (K2, K3 o K4) el espacio necesario se reduce. No se publica el desglose por ancho.
- GPU recomendadas: no disponibles en la información proporcionada. El soporte de tensor-parallel hasta TP 8 sugiere despliegues multi-GPU de gama alta.
- ¿Cabe en GPU de consumo? No se indica. Con 48 capas MoE y 384 expertos por capa, es previsible que no quepa en una sola GPU de consumo, pero no hay dato oficial.
- Opciones de despliegue: no se listan vLLM, llama.cpp, Ollama ni TGI. El formato EXLR8 requiere un loader específico que decodifique trellis con el codebook mul1 y redondee a FP8 E4M3; la librería declarada es trellis.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kindlingai/inkling-2-small-exlr8-k2-k3-k4 | no disponible (repo 683,1 GB) | no disponible (ventana local 1024) | Apache 2.0 | safetensors EXLR8 trellis | Cuantización multi-ancho K2/K3/K4 con auditoría de 18.432 expertos |
| thinkingmachines/Inkling-2-Small-MXFP8 | no disponible | no disponible | Apache 2.0 (heredada) | safetensors MXFP8 | Modelo base multimodal MoE del que deriva esta cuantización |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada modelos comparables de terceros |

## Limitaciones y advertencias

- No es un checkpoint estándar: requiere un loader que implemente EXLR8, decodifique trellis con el codebook mul1 (0x83DCD12D) y redondee a FP8 E4M3 (round-to-nearest-even, saturating finite) antes de la transformada de Hadamard y los vectores laterales.
- Solo inglés: el campo language del repo es únicamente "en"; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto limitado en las capas locales: ventana deslizante de 1024 tokens en 40 de las 48 capas; la longitud máxima global no se documenta.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de sesgos; al ser una cuantización, la fidelidad de pesos no garantiza el comportamiento del modelo base.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0, heredada del modelo base; se permite uso comercial, pero conviene revisar el fichero LICENSE del repo por si el modelo base añade condiciones adicionales.
- El repo pesa 683,1 GB: el almacenamiento, la verificación SHA256 y la transferencia son costosos; conviene descargar solo el ancho y el slicing de TP necesarios.
- El drafter MTP se copia verbatim del upstream; su compatibilidad con el formato EXLR8 no se detalla más allá de la inclusión del fichero.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/inkling-2-small-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Especificación del formato EXLR8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Repositorio EXLR8: https://github.com/kindlingai/exlr8
