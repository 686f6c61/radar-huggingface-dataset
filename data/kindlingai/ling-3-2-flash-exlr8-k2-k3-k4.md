# kindlingai/ling-3.2-flash-exlr8-k2-k3-k4

## Resumen

Ling-3.2-Flash EXLR8 v4 (K2/K3/K4, mul1) es una cuantizacion multi-ancho del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por kindlingai en formato trellis EXLR8 v4. El modelo base es un Mixture-of-Experts hibrido de atencion con 572,6B parametros totales y 24,9B activos por token, con 72 capas, torre de vision qwen3_moe_vit y una capa MoE adicional de Multi-Token Prediction (MTP) en L72. Esta cuantizacion comprime los 35.328 slots de expertos enrutados (69 capas x 512 expertos) a tres anchos de trellis seleccionables en tiempo de carga: K2, K3 y K4.

La relevancia de esta publicacion radica en que permite desplegar un MoE de mas de 570B parametros en infraestructura mucho mas modesta que los pesos originales, eligiendo el compromiso entre fidelidad y tamano segun el hardware disponible. El repositorio ocupa 650,9 GB e incluye indices pre-rebanados para tensor-parallel de 1, 2, 3, 4, 6 y 8 ranks, manifiestos de despliegue, checksums xxhash64 por unidad y SHA256SUMS, lo que facilita la integracion en pipelines de servicio distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3VLForConditionalGeneration (bailing_moe_v3_vl), transformer MoE hibrido con atencion KDA/MLA 7:1, capa MTP y torre de vision qwen3_moe_vit |
| Parametros totales | 572,6B (modelo base) |
| Parametros activos | 24,9B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis EXLR8 v4 multi-ancho K2/K3/K4 con codebook mul1 (0x83DCD12D); capas densas, expertos compartidos y atencion en FP8 block-128; embeddings, LM head y vision en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (exlr8-v4, alineacion 64 KiB) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-Flash tiene 72 capas. Las cuatro primeras (L0-L3) son capas densas con intermediate_size 10240. Las capas L4-L71 son MoE con hidden_size 4096, moe_intermediate_size 1280, 512 expertos enrutados por capa y routing top-8, mas una capa MoE MTP en L72. La atencion es hibrida: 63 capas de atencion lineal KDA y 9 capas MLA con compuerta, mas una capa MLA adicional en la MTP. Incorpora expertos compartidos en L4-L72 y una torre de vision de 27 bloques con proyector linear_proj. Las capas L64-L71 registran swiglu_limit = 10 en los metadatos.

La cuantizacion EXLR8 v4 se aplico con exlr8enc usando codebook mul1, rotacion Hadamard por bloques de 128 y Hessian shrinkage con tau = 8000. Los pesos trellis requieren redondeo FP8 E4M3 (round-to-nearest-even, saturacion finita) y la transformada Hadamard antes de aplicar los vectores laterales; cada tensor trellis lleva el sufijo .mul1. El proceso fue auditado sobre los 35.328 expertos: cero fallos duros, cero inversiones de monotonicidad (K4 < K3 < K2) y verificacion independiente por muestreo en las 69 capas MoE. No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante la torre de vision qwen3_moe_vit y el proyector.
- Razonamiento de multiples pasos y prediccion multi-token (capa MTP en L72).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue en produccion con presupuesto de VRAM ajustado: seleccionar K2 en el manifiesto de carga reduce el peso de los expertos enrutados a costa de mayor error de reconstruccion (error de Frobenius relativo mediano 0,2838), adecuado para tareas de baja sensibilidad como clasificacion o resumen.
- Servicio de alta fidelidad: cargar K4 (error de Frobenius relativo mediano 0,0728) cuando la precision sea critica, por ejemplo en generacion de codigo o razonamiento matematico, manteniendo el resto del modelo en FP8 block-128 y BF16.
- Atencion al cliente multimodal: el pipeline image-text-to-text permite gestionar conversaciones donde el usuario adjunta imagenes (capturas, documentos, fotos de producto) junto con texto en ingles o chino.
- Inferencia distribuida en cluster: los indices pre-rebanados para TP 1, 2, 3, 4, 6 y 8 permiten repartir los 35.328 slots de expertos entre varias GPU sin reindexar en tiempo de carga, integrable en vLLM o TGI con soporte de tensor-parallel.
- Analisis de documentos con imagenes: extraccion de informacion de capturas o escaneos combinando la torre de vision con el razonamiento del MoE, util en flujos de back-office.
- Evaluacion comparativa de cuantizaciones: los tres anchos K2/K3/K4 con manifiestos y checksums permiten medir en produccion el impacto real de la cuantizacion sobre calidad y latencia sin cambiar de modelo base.
- Plataformas de investigacion con restricciones de licencia: la licencia MIT del modelo base y de esta cuantizacion facilita su uso comercial y su redistribucion en entornos academicos o empresariales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de fidelidad de pesos de la cuantizacion:

| Ancho | Error de Frobenius relativo (min / p50 / p95 / max) | herr mediano por capa (mediana / max-p95 / max global) |
|---|---|---|
| K2 | 0,2668 / 0,2838 / 0,2916 / 0,3060 | 0,04362 / 0,05095 / 0,05363 |
| K3 | 0,1348 / 0,1434 / 0,1474 / 0,1553 | 0,01095 / 0,01282 / 0,01355 |
| K4 | 0,0684 / 0,0728 / 0,0748 / 0,0789 | 0,00281 / 0,00329 / 0,00348 |

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 650,9 GB, pero solo se carga un ancho por ejecucion. Con 24,9B parametros activos y el resto en FP8/trellis, la huella en memoria depende del ancho elegido y del numero de ranks de tensor-parallel; no hay cifras oficiales de VRAM por configuracion en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. El soporte de tensor-parallel hasta 8 ranks sugiere despliegue en nodos multi-GPU de centro de datos.
- GPU de consumo: no disponible; el tamano del modelo base (572,6B parametros) hace improbable su ejecucion en una unica GPU de consumo.
- Opciones de despliegue: vLLM, TGI y otros servidores con soporte de tensor-parallel y carga de formato exlr8-v4; la libreria indicada en el repo es trellis. No se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-Flash EXLR8 v4 (esta ficha) | 572,6B / 24,9B | no disponible | MIT | Hugging Face (kindlingai) |
| inclusionAI/Ling-3.2-flash (original) | 572,6B / 24,9B | no disponible | MIT | Hugging Face (inclusionAI) |
| Otras cuantizaciones de Ling-3.2-flash | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre el modelo original y esta cuantizacion, ni de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se soportan ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion introduce error de reconstruccion en los expertos enrutados: incluso en K4 el error de Frobenius relativo mediano es 0,0728, y en K2 asciende a 0,2838, lo que puede degradar tareas sensibles a la precision.
- Los pesos trellis exigen un loader compatible con EXLR8 v4 que decodifique con el codebook mul1 (0x83DCD12D) y aplique redondeo FP8 E4M3 antes de la transformada Hadamard; un loader incorrecto produce resultados silenciosamente erroneos.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de seguridad o sesgos del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base inclusionAI/Ling-3.2-flash y de la torre de vision qwen3_moe_vit.
- El repositorio de 650,9 GB requiere almacenamiento y ancho de banda considerables; la verificacion de integridad con sha256sum -c hashes/SHA256SUMS es recomendable antes del despliegue.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/ling-3.2-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Formato EXLR8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Plataforma de codificacion Campfire: https://campfire.kindlingai.dev
