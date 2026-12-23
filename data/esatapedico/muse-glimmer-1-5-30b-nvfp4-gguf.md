# esatapedico/Muse-Glimmer-1.5-30B-NVFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-GGUF es una familia de siete ficheros GGUF derivados del checkpoint oficial NVFP4 de Muse-Glimmer-1.5-30B, un modelo vision-language denso de 30.000 millones de parámetros publicado por Meta. La conversión la firma el usuario `esatapedico` y está orientada a hardware Blackwell (`sm_120`), manteniendo el backbone en formato NVFP4 nativo y variando únicamente las dos matrices de cabeza (`lm_head` y `token_embd`) entre niveles de cuantización.

El modelo combina un transformer de 52 capas con un patrón de atención repetido [Local, Local, Local, Global], atención con compuertas (*gated attention*) y un codificador de percepción ViT-G/14. La configuración declara `max_position_embeddings` de 1.048.576 tokens, lo que sitúa la ventana de contexto en el orden del millón de tokens. El repo incluye además un proyector de visión `mmproj` en INT4 y un borrador DFlash2 para decodificación especulativa.

Su relevancia práctica reside en que permite ejecutar un modelo multimodal de 30B con backbone NVFP4 en GPU de consumo Blackwell de 16 GB mediante reparto automático entre dos tarjetas, con un rango de perplexity muy estrecho (1,5947 a 1,6078) entre los siete niveles, de modo que la elección de tier depende más del tamaño en disco y del coste de decodificación que de la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas, patron de atencion [Local, Local, Local, Global], gated attention, encoder de vision ViT-G/14 |
| Parametros totales | 30B (modelo base); 2.772.159.780 parametros de pesos completos reportados en metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings` en la config) |
| Tipos de cuantizacion | Backbone NVFP4; cabezas en Q3_K/Q2_K, Q5_0/Q4_K, Q8_0/Q6_K, Q8_0/Q8_0, BF16/Q6_K, BF16/Q8_0 y BF16/BF16 segun tier; proyector de vision INT4 |
| Idiomas soportados | Ingles y multilingue (segun etiquetas del modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat embebida en cada fichero |

## Arquitectura y entrenamiento

El backbone es un transformer denso de 52 capas con un patrón de atención que repite tres capas locales por cada capa global, junto con atención con compuertas. El componente visual es un codificador ViT-G/14 que se conecta al modelo de lenguaje mediante el proyector `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` (1,66 GB). La conversión parte del checkpoint NVFP4 oficial de Meta para Blackwell (`sm_120`) y sustituye las dos matrices de cabeza por tensores BF16 extraídos del checkpoint BF16 de Meta, lo que da lugar al padre quirúrgico (`ORIG`, 1.303 tensores) del que derivan todos los tiers.

El reparto de tensores del padre es el siguiente: 416 tensores NVFP4 (260 de atención, cinco por capa: q/k/v/o/gate; y 156 de MLP, tres por capa: gate/up/down), 885 tensores F32 para normas y escalas, y 2 tensores BF16 para `lm_head` y `token_embd`. Los 1.301 tensores no-cabeza son byte-idénticos en los siete tiers; solo cambian las dos matrices de cabeza. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El repo incluye un borrador DFlash2 (`Muse-Glimmer-1.5-30B-NVFP4-DFlash2.gguf`, 1,88 GB) para decodificación especulativa con llama.cpp.

## Capacidades

- Generación de texto y razonamiento conversacional, con plantilla de chat embebida en cada fichero GGUF.
- Procesamiento de imagen y texto (*image-text-to-text*) mediante el proyector de visión INT4; la model card reporta que una imagen de prueba en rojo sólido fue respondida con `Red` y parada nativa en el tier MID-HIGH.
- Comprensión multimodal: el pipeline declarado es `image-text-to-text` y el codificador ViT-G/14 aporta percepción visual.
- Capacidades multilingües según las etiquetas del modelo (inglés y multilingüe).
- Decodificación especulativa mediante el borrador DFlash2 incluido en el repo.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente multimodal en local sobre GPU de consumo: con el tier MID-HIGH (17,03 GB) y el proyector INT4 (1,66 GB) se puede desplegar un modelo de visión y lenguaje de 30B en dos tarjetas Blackwell de 16 GB con reparto automático, sin depender de APIs externas.
- Análisis de documentos con imágenes: la ventana de contexto de 1.048.576 tokens permite procesar lotes extensos de páginas escaneadas o capturas junto con texto de referencia en una sola pasada.
- Generación de descripciones y etiquetado de imágenes a escala: el pipeline `image-text-to-text` y el proyector INT4 hacen viable un servicio de captioning por lotes con latencia controlada mediante el borrador DFlash2.
- Despliegue con llama.cpp en entornos Blackwell: los siete tiers permiten ajustar el tamaño en disco entre 15,19 GB y 19,55 GB según el espacio disponible, manteniendo el backbone NVFP4 idéntico y una perplexity en el rango 1,5947-1,6078.
- Integración en pipelines conversacionales compatibles con endpoints: la etiqueta `endpoints_compatible` y la plantilla de chat embebida facilitan servir el modelo tras una capa de API compatible con OpenAI.
- Evaluación comparativa de cuantizaciones: al ser los 1.301 tensores no-cabeza byte-idénticos entre tiers, el repo sirve como banco de pruebas controlado para medir el efecto de la precisión de las cabezas en calidad y velocidad de decodificación.
- Aceleración de inferencia con decodificación especulativa: el borrador DFlash2 (1,88 GB) se usa junto al modelo principal para reducir la latencia de decodificación en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento reportados son de perplexity y de tamaño de fichero por tier, medidos en dos tarjetas de 16 GB (RTX 5070 Ti y RTX 5060 Ti) con reparto automático y llama.cpp build `055a5ff6d`:

| Tier | Tamano en disco | lm_head | token_embd | Perplexity reportada |
|---|---|---|---|---|
| VERY-LOW | 15,19 GB | Q3_K | Q2_K | 1,5947-1,6078 (banda global de la familia) |
| LOW | 15,85 GB | Q5_0 | Q4_K | 1,5947-1,6078 (banda global de la familia) |
| MEDIUM | 16,71 GB | Q8_0 | Q6_K | 1,5947-1,6078 (banda global de la familia) |
| MID-HIGH | 17,03 GB | Q8_0 | Q8_0 | 1,5947-1,6078 (banda global de la familia) |
| HIGH | 17,97 GB | BF16 | Q6_K | 1,5947-1,6078 (banda global de la familia) |
| VERY-HIGH | 18,29 GB | BF16 | Q8_0 | 1,5947-1,6078 (banda global de la familia) |
| HIGHEST | 19,55 GB | BF16 | BF16 | 1,5947-1,6078 (banda global de la familia) |

La model card indica que la velocidad de decodificación baja a partir de HIGH, cuando `lm_head` pasa a BF16. No se reportan valores concretos de tokens por segundo ni de latencia.

## Requisitos de hardware

- VRAM estimada: los ficheros de modelo ocupan entre 15,19 GB y 19,55 GB en disco; hay que sumar el proyector de visión (1,66 GB) si se usa multimodalidad y el borrador DFlash2 (1,88 GB) si se activa decodificación especulativa.
- GPU recomendadas: Blackwell `sm_120` es el objetivo declarado del backbone NVFP4; las mediciones se hicieron en una RTX 5070 Ti y una RTX 5060 Ti de 16 GB con reparto automático.
- Cabe en GPU de consumo: sí, en dos tarjetas Blackwell de 16 GB; la model card indica explícitamente que no se probó una configuración de una sola tarjeta.
- Opciones de despliegue: llama.cpp (build `055a5ff6d` en las pruebas), con `--mmproj` para el proyector de visión y el borrador DFlash2 para decodificación especulativa; el repo está marcado como `endpoints_compatible`.
- Latencia y throughput: no se han publicado cifras concretas; solo se indica cualitativamente que la decodificación se ralentiza al pasar a cabezas BF16 en HIGH y superiores.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-GGUF | 30B (denso) | 1.048.576 | Apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El backbone NVFP4 está pensado para Blackwell (`sm_120`); no se ha verificado su funcionamiento en una sola GPU ni en arquitecturas anteriores.
- Las mediciones de la model card se realizaron únicamente en dos tarjetas de 16 GB con reparto automático y sin tensor split explícito; el rendimiento en otras configuraciones es desconocido.
- Los datos de entrenamiento, la composición del dataset y el proceso de alineación (RLHF/DPO) no están documentados en la información disponible.
- No se han publicado benchmarks estandar, por lo que no hay evidencia cuantitativa de calidad fuera de la perplexity y de la prueba cualitativa de visión.
- El modelo declara soporte de inglés y multilingüe, pero no se detalla la lista concreta de idiomas ni su calidad relativa.
- El tamaño del repo es de 124,1 GB al incluir los siete tiers, el proyector y el borrador; la descarga completa puede ser inviable en discos pequeños.
- Aunque la licencia es Apache-2.0, el modelo deriva de un checkpoint de Meta y conviene revisar los términos del modelo base antes de uso comercial.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/esatapedico/Muse-Glimmer-1.5-30B-NVFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Sitio del autor: https://www.esatapedico.com
