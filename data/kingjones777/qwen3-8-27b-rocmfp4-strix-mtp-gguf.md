# kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF

## Resumen

Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF es una familia de cuantizaciones GGUF del modelo base Qwen/Qwen3.8-27B (27.320.697.856 parámetros en peso completo), publicada por el usuario kingjones777 y optimizada específicamente para GPUs AMD con arquitectura Strix Halo (gfx1151), como el Ryzen AI Max+ 395 con Radeon 8060S. El repositorio ofrece ocho archivos GGUF en cuantizaciones de 4 y 8 bits con formatos propietarios del ecosistema AMD (ROCmFP4 y ROCmFPX), además de artefactos complementarios para decodificación especulativa con MTP (multi-token prediction) y visión (mmproj en BF16).

El problema que resuelve es ejecutar un modelo de 27B parámetros en hardware AMD de consumo y semi-profesional sin degradar excesivamente la coherencia respecto al modelo original en BF16. La cuantización COHERENT-w2, por ejemplo, alcanza un 96,35 % de coincidencia en la siguiente palabra respecto al modelo full-precision en 5.120 posiciones de texto conversacional, con una divergencia KL de 0,0059. Este tipo de cuantizaciones resulta relevante ahora porque el ecosistema llama.cpp con ROCm permite ya ejecutar modelos grandes en APUs con memoria unificada de 128 GB.

El repo incluye tres variantes etiquetadas por el autor como COHERENT [quality] (20,4 GB), FAST (15,7 GB) y LEAN (15,4 GB), diferenciadas por el equilibrio entre fidelidad al modelo original y velocidad. La licencia es Apache 2.0 y el repositorio acumula 6.776 descargas y 42 likes, con última actualización el 27 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3.8-27B (no detallada en la información disponible); la ficha del autor menciona capas feed-forward, atención y recurrentes (orientación híbrida) |
| Parámetros totales | 27.320.697.856 (27,3B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el autor evalúa hasta contextos de 32K en sus benchmarks) |
| Tipos de cuantización | ROCmFP4 (4 bits, 4,25-4,5 bits/peso), ROCmFPX 8 bits, Q5_K, Q6_K, Q8_0, Q4_0, BF16 (para mmproj), mixta 4-6 bits |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con safetensors implicados en el modelo base Qwen3.8-27B |
| Tamaño del repositorio | 157,0 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de 27,3B parámetros de la familia Qwen. La model card de esta cuantización menciona explícitamente tres tipos de capas: feed-forward, atención y recurrentes, lo que indica una arquitectura híbrida con componentes recurrentes, aunque no se detalla la proporción ni la innovación concreta. El autor también integra un cabezal de borrador (draft head) para decodificación especulativa mediante MTP (multi-token prediction), lo que sugiere capacidad de predicción en paralelo de varios tokens durante inferencia.

La cuantización se realizó con la herramienta `superroc-quant` a partir del modelo en BF16 usando una matriz de importancia (imatrix) y selección de valores de paso ajustada a los pesos; el redondeo tiene en cuenta las estadísticas de entrada del propio modelo. Los formatos ROCmFP4 y ROCmFPX son desarrollos específicos para GPUs AMD: ROCmFP4 usa 4,25 bits por peso con una escala por cada 32 pesos, o 4,5 bits por peso con dos escalas por cada 32 pesos. Todas las normas y escalas se conservan en FP32. Los archivos se distribuyen en tres niveles: COHERENT (feed-forward en 6 bits, resto en 4 bits), FAST (todo en 4 bits) y LEAN (4 bits con embedding en Q5_K). No se proporciona información sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational`).
- Razonamiento (etiqueta `reasoning`; la ficha menciona un modo "thinking" que se puede desactivar, con la generación en 0 con thinking off).
- Decodificación especulativa mediante MTP con cabezal draft integrado en varios archivos.
- Soporte multimodelo mediante `mmproj-Qwen3.8-27B-BF16.gguf` (proyección multimodal en BF16, 0,93 GB), lo que indica capacidad de visión.
- Generación de código (evaluado en benchmarks de "code 4K" y "code 32K").
- Integración en endpoints compatibles (etiqueta `endpoints_compatible`).
- Ejecución sobre GPUs AMD RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante una compilación preview.

## Casos de uso

- Asistente de chat local en Ryzen AI Max+ 395: el modelo se ejecuta con cuantización FAST (15,7 GB) sobre memoria unificada de 128 GB, permitiendo conversaciones multi-turno con thinking desactivado para reducir latencia (se miden 25,0 tok/s en prosa 4K y 50,6 tok/s en código 4K con el drafter DFlash2).
- Generación de código asistida en IDE sobre hardware AMD: la variante FAST rinde 50,6 tok/s en contexto de 4K y 43,8 tok/s en 32K, valores suficientes para completado de código interactivo sin GPU dedicada NVIDIA.
- Procesamiento de documentos largos de hasta 32K tokens: las variantes STRIX mantienen más de 38 tok/s en código y más de 19 tok/s en prosa con ese contexto, lo que permite análisis de repositorios o informes extensos.
- Pipelines de agentes con tool calling en local: la variante AGENT (28,2 GB, 8 bits) prioriza fidelidad para tareas encadenadas donde los errores se acumulan.
- Servidor de inferencia con endpoints compatibles (etiqueta `endpoints_compatible`): se puede exponer el GGUF desde llama.cpp y consumirlo desde clientes HTTP compatibles con OpenAI, útil en entornos sin conexión a la nube.
- Uso multimodal con el mmproj BF16: junto con el GGUF permite consultas sobre imágenes en local, escenario útil en prototipado de visión por computador sobre hardware AMD.
- Evaluación y prototipado de cuantizaciones ×formatos AMD: los ocho archivos permiten comparar fidelidad (KL, coincidencia de siguiente palabra) frente a velocidad, útil para ingeniería de inferencia en hardware RDNA.

## Benchmarks y rendimiento

Datos publicados por el autor sobre AMD Ryzen AI Max+ 395 (128 GB, ROCm 7.2.4, Super Roc 0.27.0), prompts públicos de Strix Benchmarks, 128 tokens generados, temperatura 0, thinking off, prompt cache vacía, mediana de tres servidores frescos:

### Coherencia respecto a BF16

| Variante | Tamaño | Divergencia KL | Coincidencia siguiente palabra |
|---|---:|---:|---:|
| COHERENT [quality] | 20,4 GB | 0,0059 | 96,35 % |
| FAST | 15,7 GB | 0,0173 | 94,26 % |
| LEAN | 15,4 GB | 0,0271 | 92,56 % |

### Generación (tok/s)

| Variante | Prosa 4K | Código 4K | Prosa 32K | Código 32K |
|---|---:|---:|---:|---:|
| COHERENT [quality] | 20,9 | 44,7 | 19,0 | 38,6 |
| FAST | 25,0 | 50,6 | 25,5 | 43,8 |
| LEAN | 26,9 | 55,5 | 23,7 | 40,2 |

### Procesamiento de prompt (tok/s)

| Variante | Prosa 4K | Código 4K | Prosa 32K | Código 32K |
|---|---:|---:|---:|---:|
| COHERENT [quality] | 632 | 606 | 560 | 530 |
| FAST | 669 | 640 | 587 | 550 |
| LEAN | 672 | (dato no disponible) | (dato no disponible) | (dato no disponible) |

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada mínima para inferencia: entre 14,3 GB (archivo 4 bits) y 28,2 GB (AGENT 8 bits), más overhead de contexto. Además, el autor ofrece `mtp-Qwen3.8-27B-Q4_0.gguf` (1,67 GB) y `mtp-Qwen3.8-27B-Q8_0.gguf` (3,15 GB) para decodificación especulativa.
- GPU recomendadas por el autor: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151) es el objetivo principal. También hay compilación preview para RDNA 3 (gfx1100-gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No se han publicado velocidades para esas otras GPUs.
- ¿Cabe en GPU de consumo? Sí para los archivos de 14-16 GB en GPUs con más de 16 GB de VRAM, y en APUs con memoria unificada (Ryzen AI Max+ 395 tiene 128 GB). El archivo AGENT de 28,2 GB requiere más de 32 GB de VRAM o respaldo en memoria del sistema (con caída de velocidad).
- Opciones de despliegue: llama.cpp con backend ROCm, y runtime Super Roc 0.27.0 o superior (necesario para los dos archivos nuevos, FAST y COHERENT). Para GPUs con menos memoria que el modelo, se puede repartir capas en memoria del sistema a menor velocidad.
- Latencia y throughput: ver tablas de benchmarks en la sección anterior (hasta 55,5 tok/s en código 4K con LEAN; 25,0 tok/s en prosa 4K con FAST; procesamiento de prompt de 530-672 tok/s según caso).

## Comparativa con modelos similares

No se proporciona información sobre otros modelos comparables en el material disponible. Los archivos del propio repositorio (COHERENT, FAST, LEAN, AGENT) constituyen la referencia interna de comparación en términos de tamaño, fidelidad y velocidad, con los datos ya tabulados más arriba. Alternativas como cuantizaciones GGUF de Qwen3.8-27B en formatos estándar (Q4_K_M, Q6_K, Q8_0 en llama.cpp oficial) no se han comparado en la información disponible.

## Limitaciones y advertencias

- Los formatos ROCmFP4 y ROCmFPX son propietarios del ecosistema Super Roc; Hugging Face no reconoce los tipos de tensor y muestra un tamaño o etiqueta incorrectos, según advierte el propio autor.
- Los dos archivos nuevos (FAST y COHERENT) requieren Super Roc 0.27.0 o superior; con versiones anteriores solo es utilizable el archivo LEAN.
- Solo hay velocidades publicadas para Strix Halo (gfx1151). El resto de GPUs AMD solo dispone de compilación preview sin benchmarks.
- Riesgo de alucinación inherente al modelo base: no se documenta en la información disponible. La cuantización introduce divergencia adicional (KL entre 0,0059 y 0,0271; coincidencia de hasta el 92,56 % en LEAN), que puede acumularse en generaciones largas.
- Sesgos: no se documentan en la información disponible, aunque hereda los del modelo base Qwen3.8-27B.
- Idiomas soportados no especificados: no se puede garantizar calidad multilingüe más allá de lo que garantice el modelo base.
- Licencia Apache 2.0 permite uso comercial sin restricciones conocidas, pero conviene verificar la licencia del modelo base Qwen3.8-27B por separado.
- El tamaño del repositorio (157 GB) y la cantidad de archivos hacen inviable descargar la familia completa en muchos entornos; conviene seleccionar uno de los 8 GGUF según balance fidelidad/velocidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Vídeo de demostración: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF/resolve/main/media/qwen3.8-27b.mp4
- Runtime Super Roc (preview AMD): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues del runtime (feedback de GPUs AMD): https://github.com/kingjones30/superroc/issues/4
- Strix Benchmarks (prompts empleados): https://github.com/JohannesBertens/strix-benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
