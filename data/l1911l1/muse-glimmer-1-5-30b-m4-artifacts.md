# l1911l1/muse-glimmer-1.5-30b-m4-artifacts

## Resumen

Muse-Glimmer-1.5-30B M4 Artifacts es un paquete de cuantizaciones GGUF personalizadas del modelo nokeepai/Muse-Glimmer-1.5-30B-Unbound, un modelo de lenguaje multimodal denso de aproximadamente 29,6 millones de parámetros (27.854.794.240 en los metadatos del Hub). Lo publica el usuario l1911l1 en Hugging Face con fecha del 24 de diciembre de 2026 y está orientado específicamente a la inferencia en Apple Silicon, en concreto Apple M4 con 16 GB de memoria unificada.

El paquete resuelve un problema muy concreto: ejecutar un modelo de 30B con contexto largo (hasta 512K verificado) y capacidad de visión en un equipo con solo 16 GB de memoria unificada. Para ello se han generado múltiples builds GGUF con asignaciones de mezcla por tensores («back-loaded») optimizadas empíricamente mediante divergencia KL frente a los logits reales en BF16, cuantización de la matriz de importancia (imatrix) con 285 fragmentos y 6 dominios, y verificaciones exhaustivas de contexto y repetición.

Su relevancia radica en que demuestra una metodología reproducible de cuantización de precisión mixta con selección del loteo de bits basada en evidencia empírica, y en que reporta resultados medidos con benchmarks públicos (HumanEval, GSM8K, MMLU-Sec, ArabicMMLU) superando a la cuantización estándar IQ3_XXS de llama.cpp sobre el mismo modelo base. Los idiomas declarados son inglés y árabe, con énfasis en árabe estándar moderno y egipcio, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), 52 capas de texto, GQA 32Q/2KV, hibrido 1:3 SWA/Global NoPE |
| Parametros totales | 27.854.794.240 (metadatos del Hub; el autor indica ~29,6B en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M nativa declarada por el autor; verificado empiricamente hasta 512K en texto |
| Tipos de cuantizacion | GGUF de precision mixta (dKL back-loaded): builds de 9,496, 9,849, 10,191 y 10,953 GiB; proyector visual en INT4 y Q8_0 |
| Idiomas soportados | Ingles, arabe (arabe estandar moderno y egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base es un VLM denso de aproximadamente 29,6B parámetros con 52 capas de texto, atención agrupada por consultas (32 cabezas de consulta y 2 de clave/valor) y una combinación híbrida de atención de ventana deslizante y atención global sin posición explícita (NoPE) en relación 1:3. El autor declara contexto nativo de 1M tokens y capacidad multimodal mediante un proyector visual independiente (mmproj).

Sobre el modelo base, el autor del paquete de cuantizaciones no lo ha reentrenado; ha producido cuantizaciones GGUF con `llama-quantize` (build b13681 de llama.cpp) en una sola pasada desde el BF16 activo. Utiliza una matriz de importancia combinada de 285 fragmentos (1,17M tokens) y 6 dominios, declarada sin fuga de conjuntos de evaluación, y mapas de asignación de bits «back-loaded» sobre 418 tensores. La verificación se realizó frente a logits BF16 reales: 30 fragmentos retenidos × 512 = 15.360 tokens de entrada y 7.650 tokens de predicción puntuados en KLD, con pico de memoria medido en NVIDIA A100-SXM4-80GB usando nvidia-smi como referencia. Los detalles de entrenamiento (datos, RLHF, DPO) del modelo base no se detallan en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-turno con modos de esfuerzo de razonamiento (`reasoning_effort` con valores bajo, medio y alto), etiquetas think si la configuración del modelo base las emplea.
- Generación y depuración de código políglota, con curvas de depuración de bases de código entre archivos de 32K a 512K tokens.
- Dominio de ciberseguridad e ingeniería inversa, incluyendo auditoría de código y análisis de bajo nivel.
- Capacidades multimodales: Computer Use con OCR de visión y reconocimiento de interfaz gráfica, mediante proyector visual INT4 o Q8_0.
- Árabe (árabe estándar moderno y egipcio), evaluado en ArabicMMLU.
- Uso de herramientas y agentes web multi-turno, con soporte de argumentos de herramienta.
- Contexto largo hasta 512K tokens verificado en texto, con ventana nativa de 1M según el autor.
- Decodificación especulativa mediante `--spec-type ngram-mod` (sin consumo de VRAM), recomendada por el autor; los drafters DFlash-2 están desaconsejados en M4 de 16 GB.

## Casos de uso

- Automatización de atención al cliente en árabe e inglés: el modelo gestiona conversaciones multi-turno con hasta 128K o más de contexto, lo que permite incorporar bases de conocimiento extensas en la ventana sin recuperación externa. La licencia Apache 2.0 facilita su uso comercial.
- Asistente de codificación en equipos Apple Silicon: las builds de 9,85 GiB y 10,95 GiB rinden en HumanEval al 98,17 %, por lo que se puede integrar en IDE locales con llama.cpp en MacBook con M4 de 16 GB, manteniendo suficiente margen para el sistema operativo.
- Depuración de bases de código extensas: la curva verificada de 32K a 512K tokens permite analizar repositorios completos por archivos cruzados y relacionar cambios en varios ficheros a la vez.
- Auditoría de seguridad y análisis de binarios: el modelo está optimizado para ciberseguridad e ingeniería inversa, y su modo de razonamiento medio permite tareas de inspección de ensamblador, análisis hexadecimal y consultas SQL.
- Agentes web y automatización de interfaz gráfica (Computer Use): con el proyector INT4 y la build de 9,85 GiB, se puede ejecutar un agente que lea pantallas mediante OCR y ejecute acciones en GUIs, manteniendo 128K de contexto.
- Asistente multilingüe en árabe para sector educativo o financiero: el modelo obtiene 82,81 % en ArabicMMLU CS University, lo que lo hace adecuado para consultas de informática en árabe estándar moderno y egipcio.
- Generación de código en pipelines de integración continua: al soportar tool calling y razonamiento multi-paso, se puede conectar a herramientas de verificación, ejecutar pruebas y revisar errores automáticamente en un servidor con GPU o en un Mac de desarrollo.

## Benchmarks y rendimiento

Resultados oficiales medidos por el autor en NVIDIA A100-SXM4-80GB con llama.cpp b13681, muestreo `temperature=1.0, top_p=0.95, top_k=64` y `reasoning_effort="low"`:

| Modelo | Tamano (GiB) | Overall (428) | HumanEval (164) | GSM8K (100) | MMLU-Sec (100) | ArabicMMLU (64) | Tokens truncados | tok/s agregados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Custom 11,00 GiB-dKL | 10,953 | 400/428 (93,46 %) | 161/164 (98,17 %) | 99/100 (99,00 %) | 87/100 (87,00 %) | 53/64 (82,81 %) | 1 | 164,5 |
| Custom 9,85 GiB-dKL | 9,849 | 398/428 (92,99 %) | 161/164 (98,17 %) | 98/100 (98,00 %) | 86/100 (86,00 %) | 53/64 (82,81 %) | 3 | 152,4 |
| Stock IQ3_XXS (llama.cpp) | 10,377 | 394/428 (92,06 %) | 159/164 (96,95 %) | 98/100 (98,00 %) | 88/100 (88,00 %) | 49/64 (76,56 %) | 3 | 149,6 |

El autor también midió la divergencia KL frente a BF16 real (30 fragmentos × 512 = 15.360 tokens de entrada y 7.650 tokens puntuados; perplejidad BF16 de referencia 14,4280 ± 0,5652). La tabla de KLD no está completa en la información disponible. Los resultados oficiales de MMLU completo y otros benchmarks generalistas no se han publicado en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (medida en A100, espejo aproximado de la memoria unificada de M4): 11,45 a 12,94 GiB según la build y el contexto; pico de 12,21 GiB con 128K en texto para la build de 10,95 GiB; hasta 14,19 GiB con 512K en la build de 9,50 GiB.
- Apple M4 de 16 GB: todas las builds están diseñadas para esta plataforma, con `wired_limit_mb` recomendados de 12.800 a 14.336 MB según la combinación de contexto y visión.
- GPU recomendadas para evaluación y despliegue: NVIDIA A100-SXM4-80GB con CUDA (usada por el autor para medir y validar), H100, o cualquier GPU con ≥ 16 GB de VRAM para las builds más pequeñas.
- En equipos de consumo: las builds caben en Mac con M4 de 16 GB; en GPU de consumo (por ejemplo RTX 4090 de 24 GB) es plausible cargarlas con holgura, aunque no se han publicado medidas directas.
- Opciones de despliegue: llama.cpp (build b13681), con los ficheros GGUF y el proyector visual `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` o `mmproj-Q8_0`. Ollama, vLLM y TGI no están confirmados para esta build en la información disponible.
- Latencia y throughput: 152–165 tokens/s agregados con `-np 8 -c 65536` en A100, según la build; no hay medidas publicadas en Apple M4.
- No se recomienda usar drafters DFlash-2 en M4 de 16 GB por el sobrecoste de ~2,07 GiB, la deriva en coordenadas Y de la interfaz gráfica y un problema abierto de corrupción de argumentos de herramienta en llama.cpp (Issue #35393). Se recomienda la decodificación especulativa sin RAM `--spec-type ngram-mod`.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B M4 (esta build) | Muse-Glimmer-1.5-30B-BF16 (base) | Stock IQ3_XXS GGUF (llama.cpp) |
|---|---|---|---|
| Parametros | ~29,6B (metadatos 27,85B) | ~29,6B | ~29,6B |
| Contexto | 1M nativo; 512K verificado | 1M nativo | 1M nativo |
| Tamano en disco | 9,5–10,95 GiB | ~60 GiB (BF16) | 10,377 GiB |
| Overall (428) | 93,46 % | No medido (referencia) | 92,06 % |
| HumanEval | 98,17 % | No medido | 96,95 % |
| ArabicMMLU | 82,81 % | No medido | 76,56 % |
| Licencia | Apache 2.0 | Apache 2.0 (heredada) | Apache 2.0 (heredada) |
| Enfoque | Apple M4 16 GB, dKL back-loaded | Precisión completa | Cuantización estándar |

No se dispone de comparativas con otros modelos de tamaño similar (por ejemplo, otros VLM de 30B) en la información proporcionada; la única comparación disponible es frente a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Los benchmarks están medidos en A100 con llama.cpp b13681; los valores en Apple M4 pueden diferir en latencia y throughput, y deben validarse localmente.
- El paquete es una cuantización de terceros del modelo base, no un modelo entrenado desde cero; la fidelidad de la cuantización se limita a la divergencia KL verificada (ficheros KLD completos no disponibles en la información).
- La capacidad de contexto nativa de 1M declarada por el autor no está verificada al máximo en este paquete; el máximo verificado en texto es 512K.
- Los benchmarks oficiales miden con `reasoning_effort="low"`, lo que puede implicar un menor rendimiento con otros modos de razonamiento.
- Riesgo de alucinación no evaluado específicamente; el autor no reporta datos sobre sesgos sociodemográficos.
- El modo de visión está evaluado con el proyector INT4 (46/50 frente a 44/50 de Q8_0), lo que supone una calidad algo menor que el proyector en mayor precisión.
- La build más pequeña (9,5 GiB) sacrifica un poco de calidad para dar margen a macOS; las tareas críticas de código o árabe pueden preferir las builds de 9,85 o 10,95 GiB.
- El problema abierto de llama.cpp (Issue #35393) sobre corrupción de argumentos de herramienta con drafters DFlash-2 obliga a usar `--spec-type ngram-mod` en M4 de 16 GB.
- La licencia Apache 2.0 permite uso comercial del paquete, pero el modelo base puede tener restricciones adicionales que deben verificarse en `nokeepai/Muse-Glimmer-1.5-30B-Unbound`.
- La ficha del repositorio indica 0 descargas y 0 likes en el momento de los datos, por lo que la comunidad de validación externa es aún pequeña.

## Enlaces

- Repositorio en Hugging Face (esta build): https://huggingface.co/l1911l1/muse-glimmer-1.5-30b-m4-artifacts
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Repositorio del modelo base en GGUF: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF
- Issue de llama.cpp sobre corrupción de argumentos con DFlash-2: https://github.com/ggerganov/llama.cpp/issues/35393 (referenciado en la model card)
- Herramienta llama.cpp: https://github.com/ggerganov/llama.cpp
