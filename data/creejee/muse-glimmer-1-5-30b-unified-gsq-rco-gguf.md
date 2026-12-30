# CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B Unified GSQ-RCO GGUF es un repositorio de cuantizaciones GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario CreeJee el 26 de diciembre de 2026 y actualizado el 29 de diciembre de 2026. El paquete agrupa 18 ficheros GGUF correspondientes a tres variantes de comportamiento (General, Heretic y Heretic-Cyber) cruzadas con seis niveles de cuantización GSQ-RCO, e incluye elementos auxiliares como un borrador especulativo DFlash-2, proyectores de visión mmproj, adaptadores LoRA en F16 y un kit experimental de tokenización denominado strata-kit.

El motivo de su relevancia es práctico: permite ejecutar un modelo de 30.000 millones de parámetros en equipos con entre 16 GB y 32 GB de memoria unificada o VRAM mediante cuantizaciones de entre 10,90 GB y 14,35 GB, con soporte para llama.cpp, LM Studio y Ollama, y con decodificación especulativa que, según el autor, alcanza un factor de aceleración de 1,91x y velocidades de hasta 70,26 tok/s en un Apple M5 Max. El repositorio se organiza como un espejo Xet unificado, por lo que el autor advierte explícitamente de que no debe clonarse completo.

No se dispone de información sobre la arquitectura interna, el número de parámetros activos ni la longitud de contexto del modelo base, más allá de que el identificador indica 30B de parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (según el identificador del modelo; alcance del recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de uso emplean -c 8192) |
| Tipos de cuantizacion | GSQ-RCO en seis niveles: IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, Q3_K_XL; además DFlash-2 en Q4_K, mmproj en Q8_0 y BF16, LoRA en F16 y kit packed-int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura del modelo base (transformer denso, MoE, híbrido u otra), ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron fases de RLHF o DPO.

Sí se documentan detalles del proceso de cuantización y ajuste posterior. Las cuantizaciones se generan con el método GSQ-RCO y matrices de importancia (imatrix): las 72 matrices del escritor modificadas (capas 12 a 47 de o_proj y down_proj) están cuantizadas con Cyber-imatrix.gguf, con suelo Q3_K para los niveles IQ2_* y suelo Q4_K para IQ3_* y Q3_K_XL. Las tres variantes de comportamiento son: General (alineamiento de seguridad estándar, con etiquetas think y una reducción declarada del 7,7 % de tokens de razonamiento); Heretic (ortogonalización del rechazo, con 0 de 4 rechazos frontera en la prueba con M5 Max) y Heretic-Cyber (Heretic más una dirección defensiva de ciberseguridad de rango 1, con 8 de 8 en pruebas defensivas y de tool-calling). El autor indica que las tres están auditadas en FP64.

## Capacidades

- Generación de texto conversacional en el formato chat.
- Modo de razonamiento con etiquetas think, con menor consumo de tokens de razonamiento en la variante General.
- Capacidad multimodal de visión mediante proyectores mmproj (opcionales, en Q8_0 o BF16).
- Decodificación especulativa con el borrador DFlash-2 (Q4_K, 1,88 GB), con valor óptimo de --draft-max 7.
- Soporte de tool calling, validado explícitamente en la variante Heretic-Cyber (8 de 8 en pruebas defensivas y de llamada a herramientas).
- Variante Heretic orientada a escritura creativa y prompting sin restricciones, con rechazos frontera reducidos.
- Compatibilidad con endpoints y servidores estándar de llama.cpp y con LM Studio u Ollama; etiqueta endpoints_compatible.
- Capacidades multilingües: el autor menciona chat multilingüe en la descripción de la variante General, pero no se publica la lista de idiomas.

## Casos de uso

- Atención al cliente y chat multilingüe: la variante General incorpora alineamiento de seguridad estándar y un modo de razonamiento más conciso, adaptable a la ventana configurada en llama-server (los ejemplos usan 8192 tokens).
- Asistente de programación local: el modelo se sirve con llama-server o LM Studio en GPUs de 24 GB con la cuantización IQ3_S (14,28 GB), dejando margen para contexto adicional y el borrador especulativo.
- Detección y triaje en seguridad defensiva: la variante Heretic-Cyber está ajustada sobre una dirección de ciberseguridad defensiva de rango 1 y supera las pruebas de tool-calling, lo que la hace apta para automatizar consultas a herramientas de detección.
- Análisis de imágenes: mediante mmproj Q8_0 (2,06 GB) el modelo puede recibir entradas visuales además de texto en el mismo servidor.
- Escritura creativa e investigación con pocas restricciones: la variante Heretic presenta 0 de 4 rechazos frontera en las pruebas del autor.
- Despliegue en Apple Silicon y portátiles con 16 GB: con IQ2_S (12,15 GB) o IQ2_XXS (10,90 GB) cabe en memoria unificada, pensado para prototipado y uso personal sin GPU dedicada.
- Inferencia acelerada en producción ligera: el borrador DFlash-2 reduce la latencia de decodificación, con 1,91x de aceleración declarada y hasta 70,26 tok/s en M5 Max.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad del autor con llama.cpp sobre Apple M5 Max:

| Prueba | Resultado |
|---|---|
| IQ3_XXS General, Metal, prueba de humo | 33,07 tok/s (finish=stop) |
| IQ3_XXS Heretic, Metal, prueba de humo | 31,93 tok/s (finish=stop) |
| IQ3_XXS Heretic-Cyber, Metal, prueba de humo | 33,01 tok/s (finish=stop) |
| LoRA F16 Heretic-Cyber, prueba de humo | 37,38 tok/s (ok=True, finish=stop) |
| DFlash-2 con --draft-max 7 | 1,91x de aceleración; 70,26 tok/s |

## Requisitos de hardware

- VRAM o memoria unificada mínima de 16 GB con las cuantizaciones IQ2_XXS (10,90 GB), IQ2_XS (11,54 GB) o IQ2_S (12,15 GB); el autor recomienda IQ2_S como mejor calidad en ese margen.
- 24 GB es el punto óptimo según el autor: IQ3_XXS (13,54 GB), IQ3_S (14,28 GB) o Q3_K_XL (14,35 GB) dejan espacio para contexto y el borrador DFlash-2.
- 32 GB o más permiten añadir el borrador DFlash-2 (1,88 GB) y el proyector de visión mmproj Q8_0 (2,06 GB) o BF16 (3,85 GB), además de contexto más largo.
- GPUs orientativas según los márgenes de VRAM del autor: tarjetas de 16 GB (por ejemplo, RTX 4080 o similares), tarjetas de 24 GB (RTX 4090, RTX A5000) y Macs con memoria unificada de 24 a 32 GB o superior.
- Cabe en GPU de consumo: sí, en las de 16 GB y 24 GB con las cuantizaciones indicadas.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, y un kit experimental Strata 0.2.42 con empaquetado packed-int4; no se mencionan vLLM ni TGI.
- Latencia y rendimiento: hasta 70,26 tok/s en M5 Max con decodificación especulativa y --draft-max 7; en IQ3_XXS sin borrador, entre 31,93 y 33,07 tok/s en el mismo hardware.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni resultados de benchmarks que permitan establecer una comparación.

## Limitaciones y advertencias

- El recuento de parámetros indicado (30B) proviene del identificador y no está verificado según la propia ficha del repositorio.
- El repositorio ocupa 238,4 GB y agrupa 18 GGUF y varios elementos auxiliares: no debe clonarse completo ni descargarse sin --include.
- Los adaptadores LoRA en F16 solo sirven para GGUFs originales del modelo base; aplicarlos sobre los GGUFs de este repositorio provoca un error, ya que incorporan el ajuste fusionado.
- Strata 0.2.42 no tiene soporte nativo de muse-glimmer en strata_manifest.py; el kit strata-kit es experimental y requiere emparejarse con dflash-*.
- La variante Heretic reduce los rechazos frontera, lo que implica un riesgo mayor de generar contenido no filtrado; conviene restringir su uso en entornos de cara al público.
- Riesgo de alucinación: no se han publicado evaluaciones que permitan cuantificarlo.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no documenta las condiciones del modelo base ni de los datasets.
- No se documenta la longitud máxima de contexto ni la lista de idiomas soportados, lo que limita su uso en cargas multilingües críticas.
- Los datos de rendimiento proceden únicamente de pruebas de humo del autor en Apple M5 Max; el comportamiento en GPUs NVIDIA no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (no se ha encontrado la URL en la información disponible)
- strata-kit/README_STRATA.md dentro del repositorio
- No se han encontrado otros enlaces a papers, blogs, repositorios o demos en la información disponible.
