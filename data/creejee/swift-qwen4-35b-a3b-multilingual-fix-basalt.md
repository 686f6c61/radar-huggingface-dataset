# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt es un paquete de pesos cuantizados en formato Basalt para el modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Lo publica el usuario CreeJee en Hugging Face y deriva de la fusión de cuatro modelos base: UkisAI Swift-Qwen4-35B-A3B (optimización de tokens de razonamiento), Baguvics langleak-fix-LoRA (corrección de fugas en contextos largos) y LPFchan Multilingual-Fix v3.2 (corrección multilingüe, con foco en coreano).

El repositorio no contiene un modelo nuevo entrenado desde cero, sino una matriz de cinco cuantizaciones empaquetadas para el runtime Basalt sobre GPU NVIDIA Blackwell (arquitectura sm_120, serie RTX 50). Incluye además soporte de visión (pipeline image-text-to-text), decodificación especulativa con los borradores DFlash2 y MTP, y verificación de similitud coseno por sección. Es relevante porque permite ejecutar un MoE de 35B con cuantizaciones de 3,25 a 8 bits por peso en GPUs de consumo, algo que en BF16 requeriría del orden de 70 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con soporte de visión y MTP |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (según ejemplo de despliegue; no se especifica el máximo nativo) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bpw), GSQ-RCO IQ3_S (3,50 bpw), NVFP4, NVFP4-Q8PLE, MXFP8; PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponible (la model card menciona corrección multilingüe y foco en coreano, sin lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), con componentes GGUF y BF16 internos |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 35B totales con 3B activos, derivado de la familia Qwen4. Sobre esa base se aplican dos LoRA fusionadas en una sola pasada en FP32 desde BF16 puro: langleak-fix (escala 1,0) y Multilingual-Fix v3.2 (rango 37, escala 0,80), además de la optimización Swift de UkisAI, que según la model card reduce los tokens de razonamiento en un 54,2 % en mediana.

Los pesos se empaquetan en formato Basalt para sm_120 (Blackwell). El repositorio distribuye cinco variantes: dos con cuantización GSQ-RCO (IQ3_XXS e IQ3_S) que mantienen el tronco y la cabeza en Q8_0, dos con expertos en NVFP4 calibrado con GPTQ (una con PLE en IQ4_NL y otra en Q8_0) y una variante MXFP8 de 8 bits nativa de Blackwell. Todas incluyen el proyector de visión (mmproj), el borrador DFlash2 y MTP 1207 para decodificación especulativa. La verificación reportada indica similitud coseno mínima de 0,999943 en las variantes GSQ-RCO y de 0,999004 en la cabeza de salida de MXFP8.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), optimizado para reducir tokens de razonamiento.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante proyector de visión incluido.
- Generación de código y matemáticas, propio de la familia Qwen4.
- Soporte multilingüe mejorado respecto al modelo base, con corrección específica para coreano.
- Decodificación especulativa con borradores DFlash2 y MTP para acelerar la inferencia.
- Corrección de fugas en contextos largos (langleak-fix) para conversaciones multi-turno extensas.
- No se documenta explícitamente soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Asistente conversacional multilingüe en producción: el modelo corrige los problemas de idioma del base y gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, adecuado para atención al cliente en varios idiomas.
- Inferencia en GPU de consumo: las variantes IQ3_XXS e IQ3_S caben en 12-16 GB de VRAM (RTX 5070, 5070 Ti, 5080), lo que permite desplegar un MoE de 35B en equipos de escritorio.
- Análisis de imágenes con texto: el pipeline image-text-to-text permite describir capturas, extraer información de documentos escaneados o responder preguntas sobre imágenes.
- Razonamiento con presupuesto de tokens reducido: la optimización Swift recorta los tokens de pensamiento, útil en pipelines donde el coste por consulta depende de la longitud de la respuesta.
- Servicio de alto rendimiento en RTX 5090: la variante NVFP4-Q8PLE con PLE en RAM del host y decodificación especulativa DFlash2 está pensada para 24-32 GB de VRAM más 64 GB de RAM.
- Despliegue de máxima precisión en estaciones de trabajo: la variante MXFP8 (57,63 GiB) para GPUs de 48 GB o más (RTX PRO 6000, Blackwell de 96 GB) ofrece expertos en 8 bits nativos.
- Contextos largos de código o documentación: la corrección langleak-fix evita degradaciones en ventanas extensas, útil para revisión de repositorios o resúmenes de documentación larga.

## Benchmarks y rendimiento

La model card incluye una gráfica de benchmarks (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) pero no se han transcrito los valores numéricos en la información disponible. El único dato cuantitativo publicado es la reducción del 54,2 % en mediana de tokens de razonamiento atribuida a la optimización Swift.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada según variante: IQ3_XXS 29,08 GiB (12-16 GB VRAM con PLE en IQ4_NL de 10,73 GiB); IQ3_S 30,01 GiB (16-24 GB VRAM); NVFP4 32,03 GiB (24-32 GB VRAM); NVFP4-Q8PLE 41,56 GiB (24-32 GB VRAM más 64 GB de RAM); MXFP8 57,63 GiB (48 GB o más de VRAM o descarga parcial a host).
- GPUs recomendadas: RTX 5070, 5070 Ti y 5080 para las variantes IQ3; RTX 5090 para NVFP4 y NVFP4-Q8PLE; RTX PRO 6000 o Blackwell de 96 GB para MXFP8.
- Cabe en GPU de consumo: sí, en la serie RTX 50 con arquitectura sm_120; las variantes de 3 bits caben desde 12 GB.
- Opciones de despliegue: runtime Basalt (`bin/basalt serve`), con flags `--kv int8`, `--ple-io ram`, `--drafter dflash` o `--drafter mtp`, `--spec 4` y `--checkpoint-pool-mib 512`. La matriz del autor también publica variantes para Apple Silicon en MLX y oMLX.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash2 y MTP está pensada para reducirla, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt | 35B totales / 3B activos | 65.536 tokens (según ejemplo) | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Familia Qwen |
| UkisAI Swift-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Hugging Face |
| LPFchan Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre 35B-A3B | No disponible | No disponible | Hugging Face |

Las alternativas directas son las propias fuentes de la fusión, que no incluyen empaquetado Basalt ni la matriz de cuantizaciones para Blackwell. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una fusión de LoRA y cuantizaciones, no un modelo entrenado de nuevo; los sesgos y limitaciones del Qwen4-35B-A3B base se heredan.
- Riesgo de alucinación estándar en modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- La lista completa de idiomas soportados no está disponible; la corrección multilingüe se centra en coreano según las etiquetas.
- Dependencia de hardware Blackwell (sm_120): las variantes NVFP4 y MXFP8 requieren instrucciones específicas de la serie RTX 50 o GPUs posteriores; las variantes GSQ-RCO son más portables.
- Las variantes NVFP4-Q8PLE y MXFP8 requieren RAM del host (64 GB o más) o descarga a host, lo que añade latencia y complejidad de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y LoRA fusionados.
- El contexto máximo nativo no está documentado; el valor de 65.536 tokens aparece solo en un ejemplo de despliegue.
- No se documenta soporte explícito de tool calling ni de agentes, por lo que su uso en pipelines agénticos requeriría validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Basalt base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Variante MLX oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante MLX 4bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante MLX oQ5e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante MLX oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante MLX oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante oMLX oQ2h-ngram: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
