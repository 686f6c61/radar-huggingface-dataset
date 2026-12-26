# ilmmatias/NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF es un repositorio de cuantizaciones GGUF de alta fidelidad del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un transformer con arquitectura Mixture-of-Experts (MoE) de 95.192.439.439 parametros totales y 6.7B activos, con 1M de contexto y capacidad de vision. El repositorio, publicado por el usuario ilmmatias el 19 de diciembre de 2026, ha acumulado 181.841 descargas.

Incluye cuantizaciones dinamicas ZNQ (empleando una importance matrix de covarianza de rango 32 sobre 5,73M de tokens), un backbone GGUF BF16/MXFP4 sin perdida, cabezal MTP, proyector de vision (mmproj), logits de referencia BF16 precalculados para evaluacion KLD y los corpus de calibracion y de evaluacion held-out. Su relevancia radica en el alto ratio de fidelidad por bit: la cuantizacion ZNQ3_M (46,00 GB) mantiene un 96,96% de coincidencia top-1 y KLD 0,00777 frente al BF16, mientras que las variantes ZNQ2_S y ZNQ2_XS bajan a 32,7 GB y 29,9 GB respectivamente, lo que permite ejecutar un MoE de 95B en hardware de consumo.

Las cuantizaciones ZNQ requieren un build de llama.cpp modificado, lo que condiciona su despliegue practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion completa y capas SSM (tensores ssm_beta_alpha); backbone BF16 + expertos enrutados MXFP4 nativos |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6.7B (segun la model card) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | GGUF: BF16, ZNQ7_L, ZNQ3_L, ZNQ3_M, ZNQ3_S, ZNQ2_L, ZNQ2_M, ZNQ2_S, ZNQ2_XS, MXFP4 (expertos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Otros artefactos del repositorio: cabezal MTP (BF16 5,11 GB / ZNQ6_M 2,61 GB), proyector de vision Pixtral ViT de 30 capas y 1,7B (mmproj BF16 3,38 GB / ZNQ6_M 1,43 GB), imatrix GGUF de 4,80 GB (569 tensores, cobertura del 99,958% de expertos enrutados) y logits de referencia BF16 en formato .kld (152 GB).

## Arquitectura y entrenamiento

El modelo base combina capas de atencion completa con capas tipo SSM (se referencian tensores `ssm_beta_alpha` que, segun la model card, aparecen fusionados en el GGUF junto con `attn_qkv` y `attn_qkv_gate`) y una arquitectura MoE con 6.7B parametros activos sobre 95.2B totales. Los expertos enrutados usan MXFP4 nativo en el checkpoint oficial; el resto del tronco se convierte a BF16 sin perdida. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion principal del repositorio es el esquema de cuantizacion ZNQ aplicado con una importance matrix de covarianza de rango 32 construida sobre 5.734.400 tokens (2.800 x 2.048, corpus `imatrix-5M-tekken.txt`). Se publica tambien un corpus held-out de evaluacion de 581.632 tokens (284 x 2.048, `eval-500K-tekken.txt`) y los logits BF16 de referencia para reproducir la evaluacion KLD con `llama-perplexity --kl-divergence`. El repositorio incluye un cabezal MTP (multitoken prediction) como archivo separado, util para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline declarado como "conversational").
- Capacidad multimodal de vision mediante el proyector `mmproj` (Pixtral ViT de 30 capas, 1,7B parametros).
- Decodificacion especulativa habilitada por el cabezal MTP publicado aparte.
- Arquitectura MoE con 6.7B parametros activos, orientada a alto rendimiento por token generado.
- Contexto extendido de hasta 1M de tokens (segun la model card).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multi-turno de contexto muy largo: el modelo soporta hasta 1M de tokens de contexto segun la model card, lo que permite mantener historiales extensos de conversaciones y documentacion adjunta en una sola sesion sin truncamiento.
- Analisis de documentos extensos con imagenes: combinando el tronco de texto con el proyector `mmproj` (Pixtral ViT), se pueden procesar informes, contratos o capturas de pantalla en flujos de extraccion de informacion estructurada.
- Despliegue en hardware de consumo: las variantes ZNQ2_S (32,67 GB) y ZNQ2_XS (29,92 GB) caben en configuraciones de 32 GB de RAM + 12 GB de VRAM que la model card senala como punto optimo para ZNQ2_S, con perdida medida de +4,45% y +8,21% de PPL respectivamente frente al BF16.
- Servidor de alta fidelidad en una unica GPU de 80 GB: ZNQ3_L (49,28 GB) o ZNQ7_L (52,94 GB) dejan margen para KV cache en GPUs como A100 80GB o H100 80GB, con KLD 0,00450 y 0,00123 y coincidencia top-1 del 97,70% y 98,72%.
- Evaluacion reproducible de cuantizaciones: el repositorio publica el corpus de calibracion (`imatrix-5M-tekken.txt`), el corpus held-out (`eval-500K-tekken.txt`) y los logits de referencia BF16 (`.kld`), lo que permite reproducir exactamente los valores de PPL y KLD de la model card con `llama-perplexity --kl-divergence`.
- Compresion de un modelo de 95B para distribucion: frente a los 58,00 GB del BF16 GGUF, las variantes ZNQ permiten reducir el artefacto hasta 29,92 GB manteniendo un 89,78% de coincidencia top-1, lo que facilita la distribucion en entornos con cuotas de almacenamiento o ancho de banda limitados.
- Generacion acelerada con decodificacion especulativa: el cabezal MTP en BF16 (5,11 GB) o ZNQ6_M (2,61 GB) se carga como componente adicional para reducir la latencia por token en llama.cpp.

## Benchmarks y rendimiento

Los datos publicados corresponden a PPL y KLD evaluados sobre `eval-500K-tekken.txt` (284 chunks x 2.048 tokens = 581.632 tokens) contra el BF16 de referencia (Mean PPL base = 3,262545 ± 0,013101). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Cuantizacion | Tamano (GB) | PPL media | Variacion PPL | KLD media | KLD 99% | KLD max | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 58,00 | 3,2625 | 0,000% | 0,00000 | 0,000 | 0,00 | 100,00% |
| AtomicChat MXFP4_MOE | 53,38 | 3,2646 | +0,064% | 0,00125 | 0,015 | 1,93 | 98,68% |
| ZNQ7_L | 52,94 | 3,2647 | +0,065% | 0,00123 | 0,015 | 0,78 | 98,72% |
| Unsloth UD-Q3_K_XL | 49,91 | 3,2759 | +0,409% | 0,00600 | no disponible | 11,15 | 97,26% |
| ZNQ3_L | 49,28 | 3,2717 | +0,280% | 0,00450 | 0,059 | 4,02 | 97,70% |
| AtomicChat Q3_K_M | 47,57 | 3,4587 | +6,014% | 0,06845 | 0,804 | 11,30 | 90,85% |
| ZNQ3_M | 46,00 | 3,2825 | +0,612% | 0,00777 | 0,102 | 4,35 | 96,96% |
| ZNQ3_S | 41,60 | 3,2971 | +1,058% | 0,01525 | 0,198 | 4,34 | 95,83% |
| Unsloth UD-IQ3_XXS | 41,40 | 3,3424 | +2,449% | 0,02941 | no disponible | 10,66 | 94,31% |
| Unsloth UD-Q2_K_XL | 38,33 | 3,3632 | +3,084% | 0,03691 | no disponible | 10,55 | 93,62% |
| ZNQ2_L | 38,13 | 3,3235 | +1,868% | 0,02383 | 0,301 | 9,27 | 94,76% |
| ZNQ2_M | 35,79 | 3,3503 | +2,691% | 0,03250 | 0,387 | 11,94 | 93,75% |
| AtomicChat IQ2_M | 34,71 | 6,5427 | +100,540% | 0,77935 | 5,245 | 15,60 | 69,53% |
| ZNQ2_S | 32,67 | 3,4078 | +4,452% | 0,05331 | 0,643 | 12,29 | 92,06% |
| ZNQ2_XS | 29,92 | 3,5304 | +8,211% | 0,09165 | 1,106 | 13,44 | 89,78% |
| AtomicChat IQ2_S | 28,79 | 6,1223 | +87,655% | 0,69917 | 5,434 | 17,31 | 71,25% |

## Requisitos de hardware

- VRAM/RAM estimada segun el archivo: BF16 58,00 GB; ZNQ7_L 52,94 GB; ZNQ3_L 49,28 GB; ZNQ3_M 46,00 GB; ZNQ3_S 41,60 GB; ZNQ2_L 38,13 GB; ZNQ2_M 35,79 GB; ZNQ2_S 32,67 GB; ZNQ2_XS 29,92 GB. A estos valores hay que sumar la KV cache (no cuantificada en la informacion disponible) y, si se usa vision, el `mmproj` (3,38 GB en BF16 o 1,43 GB en ZNQ6_M), y el MTP si se activa la decodificacion especulativa (5,11 GB BF16 o 2,61 GB ZNQ6_M).
- GPU de servidor recomendadas: A100 80 GB u H100 80 GB para ZNQ3_L y ZNQ7_L con margen para contexto largo. Las demas variantes requieren configuraciones multi-GPU o descarga parcial a memoria del sistema.
- Hardware de consumo: la model card senala ZNQ2_S (32,67 GB) como punto optimo para 32 GB de RAM + 12 GB de VRAM, y ZNQ3_S (41,60 GB) como punto optimo para 48 GB de RAM. ZNQ2_XS (29,92 GB) es la unica variante por debajo de 30 GB.
- Opciones de despliegue: llama.cpp (obligatorio para las cuantizaciones ZNQ, usando el build modificado del autor; las piezas BF16, el MTP BF16, el mmproj BF16, la imatrix y los corpus deberian funcionar con llama.cpp upstream si los tensores fusionados se separan o el build los soporta). No se indica soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no se han publicado mediciones de tokens por segundo ni de latencia en la informacion disponible.

## Comparativa con modelos similares

| Cuantizacion | Tamano (GB) | PPL media | KLD media | Top-1 | Licencia | Runtime |
|---|---:|---:|---:|---:|---|---|
| ZNQ7_L | 52,94 | 3,2647 | 0,00123 | 98,72% | Apache 2.0 | llama.cpp ZNQ |
| AtomicChat MXFP4_MOE | 53,38 | 3,2646 | 0,00125 | 98,68% | no disponible | llama.cpp |
| Unsloth UD-Q3_K_XL | 49,91 | 3,2759 | 0,00600 | 97,26% | no disponible | llama.cpp |
| ZNQ3_M | 46,00 | 3,2825 | 0,00777 | 96,96% | Apache 2.0 | llama.cpp ZNQ |
| AtomicChat Q3_K_M | 47,57 | 3,4587 | 0,06845 | 90,85% | no disponible | llama.cpp |
| ZNQ2_L | 38,13 | 3,3235 | 0,02383 | 94,76% | Apache 2.0 | llama.cpp ZNQ |
| Unsloth UD-IQ3_XXS | 41,40 | 3,3424 | 0,02941 | 94,31% | no disponible | llama.cpp |
| AtomicChat IQ2_M | 34,71 | 6,5427 | 0,77935 | 69,53% | no disponible | llama.cpp |

Todas las cuantizaciones comparadas se midieron sobre el mismo corpus y frente a los mismos logits BF16 de referencia. En el segmento de ~30 GB, ZNQ2_XS (29,92 GB, PPL 3,5304) frente a AtomicChat IQ2_S (28,79 GB, PPL 6,1223) muestra una diferencia de calidad de mas de 2,5 puntos de PPL a favor de ZNQ, con tan solo 1,13 GB adicionales.

## Limitaciones y advertencias

- Dependencia de un runtime modificado: las cuantizaciones ZNQ solo funcionan con el build de llama.cpp del autor (ilmmatias/llama.cpp); no se garantiza compatibilidad con revertidos ni con otras herramientas (Ollama, vLLM, TGI).
- Tensores fusionados: la conversion mezcla `attn_qkv`, `attn_qkv_gate` y `ssm_beta_alpha`; el uso con llama.cpp upstream requiere separarlos o disponer de un build que los soporte.
- El visor GGUF de Hugging Face muestra celdas de precision vacias para los tipos de tensor ZNQ personalizados; las recetas por tensor estan en la model card.
- Idiomas soportados no documentados: no disponible, lo que impide asegurar cobertura multilingue en produccion.
- Licencia Apache 2.0 declarada para este repositorio, pero no se documenta la licencia del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview en la informacion proporcionada; conviene verificar mercancias y condiciones antes de uso comercial.
- Riesgo de alucinacion, sesgos y comportamiento en contextos de 1M tokens: no documentados en la informacion proporcionada.
- El archivo de logits de referencia (.kld) ocupa 152 GB y es solo para evaluacion; no debe desplegarse en inferencia.
- Los corpus de calibracion y evaluacion (`imatrix-5M-tekken.txt` y `eval-500K-tekken.txt`) son para analisis; no se documenta su licencia ni su procedencia.
- Los datos de MMLU, HumanEval, GSM8K y similares no estan disponibles; no hay garantia directa de rendimiento en tareas especificas de codigo o matematicas mas alla del KLD frente al BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ilmmatias/NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build ZNQ de llama.cpp: https://github.com/ilmmatias/llama.cpp
- Autor en Hugging Face: https://huggingface.co/ilmmatias
