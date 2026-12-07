# kusuriya-labs/PLaMo-3-Translate-2B-EXL3-INT8-4.05bpw

## Resumen

PLaMo-3-Translate-2B-EXL3-INT8-4.05bpw es una versión cuantizada del modelo de traducción `pfnet/plamo-3-translate-2b` de Preferred Networks, publicada por el usuario kusuriya-labs. No se trata de un modelo nuevo entrenado desde cero, sino de una derivación que aplica la cuantización EXL3 (formato trellis con rejilla INT8 fija, variante mul24) sobre los pesos originales en BF16, reduciendo el decoder a una media de 4,047 bits por peso. El objetivo es doble: reducir el espacio en disco y la memoria necesaria para inferencia, y habilitar la ejecución sobre GPUs AMD mediante el runtime `shelf`, desarrollado por el mismo autor y compatible con ROCm.

El modelo base es un transformer especializado en traducción japonés-inglés e inglés-japonés, con aproximadamente 1.012 millones de parámetros totales (unos 1,01 B) y un límite de contexto de 2.048 tokens impuesto por la implementación de inferencia incluida. La cuantización mantiene `lm_head` a 8 bits, deja las embeddings y las capas RMSNorm en BF16 y usa 128 filas × 1.024 columnas de texto paralelo inglés-japonés del corpus Tatoeba como calibración. La relevancia actual radica en que demuestra un flujo de cuantización EXL3 funcional sobre hardware AMD RDNA, un nicho poco cubierto por las herramientas habituales centradas en CUDA.

El checkpoint no es cargable con Transformers de forma directa: el formato mul24 requiere un motor que lo soporte, como `shelf`. El tokenizador y la plantilla de traducción deben tomarse del modelo original. La licencia es la PLaMo Community License Agreement, no una licencia de código abierto estándar, con condiciones específicas para uso comercial a partir de cierto volumen de facturación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base plamo-3-translate-2b), cuantizado en formato EXL3 |
| Parametros totales | 1.012.023.296 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (límite del runtime de inferencia) |
| Tipos de cuantizacion | EXL3-INT8 mul24, 4,047 bpw en decoder; `lm_head` a 8 bits; embeddings y RMSNorm en BF16; `embed_tokens` pre-cuantizado `int8_w32_fp16_g32` |
| Idiomas soportados | japones e ingles (modelo de traduccion bilingue; no se detalla lista completa) |
| Licencia | PLaMo Community License Agreement (license: other) |
| Formato de pesos | safetensors (con `quantization_config.json` y `recipe-4.05bpw.json`) |

## Arquitectura y entrenamiento

El modelo base `pfnet/plamo-3-translate-2b` es un transformer de aproximadamente 1,01 B de parámetros orientado a traducción bidireccional japonés-inglés. La model card del derivado no detalla la composición del dataset de entrenamiento original ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo fuente, incluida en el repositorio como `SOURCE_MODEL_CARD.md` y `SOURCE_MODEL_CARD_ja.md`, pero no se reproduce aquí.

La innovación del checkpoint es la cuantización EXL3 en su variante mul24, que emplea codificación trellis con una rejilla INT8 fija y multiplicadores de 24 bits. La asignación de bits por tensor está en `recipe-4.05bpw.json` y el formato por tensor en `quantization_config.json`. La calibración usó 128 filas × 1.024 columnas de `sentence-transformers/parallel-sentences-tatoeba` (en-ja). La conversión se hizo con la serie EXL3 1.5.0 en su versión ROCm (`rocm_exl3_forme`) sobre la revisión `cf66d22fbe6202c56b8e5d283691aa1da53d05af` del modelo original. Además, `embed_tokens` viene pre-cuantizado en formato `int8_w32_fp16_g32` (grupo 32, escalas FP16), lo que reduce ese tensor de 525,0 MiB a 278,9 MiB y el total de safetensors de 2.006.936.944 a 1.748.884.484 bytes.

## Capacidades

- Traducción bidireccional japonés-inglés e inglés-japonés, con plantilla de traducción propia del modelo base.
- Generación de texto condicionada a la plantilla de traducción (pipeline `translation`).
- Inferencia por lotes concurrentes: el runtime soporta peticiones simultáneas con throughput agregado medido.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas a los dos idiomas del modelo base según la información disponible.
- Ejecución sobre GPUs AMD RDNA mediante `shelf`; no ejecutable con Transformers de forma aislada.

## Casos de uso

- Traducción automática JA-EN y EN-JA en producción: el modelo está entrenado específicamente para este par y el checkpoint permite servir traducciones con un consumo de memoria reducido (decoder a ~4 bpw) en GPUs AMD.
- Servicio de traducción de alta concurrencia: con 64 peticiones simultáneas el runtime alcanza 3.279,04 tok/s agregados, adecuado para APIs de traducción con picos de carga.
- Traducción de documentación técnica y fichas de producto: el contexto de 2.048 tokens cubre párrafos y secciones cortas, suficiente para descripciones y manuales fragmentados.
- Localización de interfaces y textos de aplicación: el bajo coste por token y la latencia en GPUs consumer RDNA permiten integrarlo en pipelines de CI/CD de localización.
- Despliegue en infraestructura AMD existente: al requerir `shelf` sobre ROCm, encaja en clústeres con GPUs RDNA donde no se quiere depender de CUDA.
- Evaluación e investigación de cuantización EXL3: sirve como referencia reproducible de cuantización a 4,05 bpw con métricas de KLD y acuerdo top-1 frente a BF16.
- Traducción por lotes offline: el throughput agregado a 64 peticiones concurrentes lo hace viable para procesar corpus grandes en ventanas de tiempo acotadas.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad frente a BF16 y de throughput, no de calidad de traducción humana. Medición con `shelf` `main` (`1fb31fd9`), una R9700, KV en BF16 y sin decodificación especulativa; comparación de distribuciones del siguiente token sobre 18 frases y 875 posiciones por dirección.

| Metrica | JA → EN | EN → JA |
|---|---:|---:|
| KLD media | 0,018016 | 0,015160 |
| Acuerdo top-1 | 92,91 % | 93,71 % |

| Carga (32 entradas, bucle cerrado) | Throughput agregado |
|---|---:|
| 1 petición concurrente | 155,78 tok/s |
| 4 peticiones concurrentes | 554,09 tok/s |
| 64 peticiones concurrentes | 3.279,04 tok/s |

Cada valor es la media de dos ventanas de 90 segundos tras el calentamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 3,8 GB y los safetensors 1.748.884.484 bytes (~1,63 GiB); con overhead de runtime y KV en BF16 a 2.048 tokens, el consumo debe situarse en el rango de pocos GB, aunque no se publica una cifra exacta de VRAM en uso.
- GPU recomendadas: AMD RDNA (la medición se hizo en una R9700). No se documenta soporte para NVIDIA ni CUDA.
- GPU consumer: por el tamaño del checkpoint (~1,6 GiB de pesos) es plausible en GPUs consumer con suficiente VRAM, pero solo si son AMD RDNA y el runtime `shelf` las soporta; no se detalla lista de modelos compatibles.
- Opciones de despliegue: `shelf` (`main`, revisión `255e8dfc` o posterior para el `embed_tokens` pre-cuantizado; `1fb31fd9` para el soporte de 4,05 bpw y LM head de 8 bits). No es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible; Transformers solo se usa para el tokenizador y la plantilla.
- Latencia y throughput: 155,78 tok/s con 1 petición, 554,09 con 4 y 3.279,04 con 64 en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| PLaMo-3-Translate-2B-EXL3-INT8-4.05bpw | ~1,01 B | 2.048 | EXL3 4,05 bpw | PLaMo Community License | shelf (ROCm) |
| pfnet/plamo-3-translate-2b (base) | ~1,01 B | no disponible en esta ficha | BF16 | PLaMo Community License | Transformers |
| Alternativas de traduccion JA-EN de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de traducción en la información proporcionada.

## Limitaciones y advertencias

- No es cargable con Transformers de forma directa: el formato mul24 exige un motor compatible como `shelf`; usar Transformers solo para tokenizar.
- Contexto limitado a 2.048 tokens por el runtime, insuficiente para documentos largos sin fragmentación.
- Solo cubre japonés e inglés; no se documentan otros idiomas.
- La licencia PLaMo Community License Agreement no es de código abierto estándar e incluye condiciones para uso comercial (por ejemplo, facturación anual superior a 1.000 millones de yenes); hay que revisar `LICENSE/en` y `LICENSE/ja`.
- Las métricas publicadas miden fidelidad frente a BF16 (KLD, acuerdo top-1), no calidad de traducción humana; no hay evaluación BLEU/COMET.
- Riesgo de alucinación y sesgos del modelo base no evaluado en esta ficha; dependen del entrenamiento original.
- Dependencia de un runtime joven (`shelf`) y de hardware AMD RDNA; menor ecosistema y soporte que las alternativas CUDA.
- El `embed_tokens` pre-cuantizado requiere `shelf` `main` (`255e8dfc`) o posterior; versiones anteriores no lo cargan.
- Sin garantías de soporte a largo plazo por parte de un autor individual (kusuriya-labs), a diferencia del modelo base de Preferred Networks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/PLaMo-3-Translate-2B-EXL3-INT8-4.05bpw
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Documentación de soporte PLaMo 3 en shelf: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/developer/plamo3.md
- Registro de benchmarks: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/research/20261112/plamo3_exl3_linear2.md
- Herramienta de conversión ROCm EXL3: https://github.com/jyohukuchan/rocm_exl3_forme
- Licencia PLaMo Community (EN): https://plamo.preferredai.jp/info/plamo-community-license-en
- Dataset de calibración: https://huggingface.co/datasets/sentence-transformers/parallel-sentences-tatoeba
