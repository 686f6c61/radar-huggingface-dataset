# Krom0/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt

## Resumen
Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt es un empaquetado de terceros en formato Basalt v2 (`.basalt`) con cuantización NVFP4 (RTN) y Q8 derivado del modelo BF16 `HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16`, a su vez basado en `Qwen/Qwen4-35B-A3B`. Lo publica el usuario Krom0, de forma independiente, y mantiene el pipeline `image-text-to-text` del modelo original, por lo que conserva capacidades multimodales de visión y texto.

El modelo es un MoE (Mixture of Experts) de 35B parámetros totales con 3B activos, según la nomenclatura del ID (`35B-A3B`); el repo de cuantización ocupa 44,5 GB. La conversión se ha realizado con la herramienta `jesdga95/basalt` a partir de los pesos safetensors BF16 verificados (33 shards con SHA-256 documentados) y añade un drafter DFlash 2 convertido para decodificación especulativa.

Su relevancia actual radica en que ofrece una alternativa cuantizada y sin filtros de contenido al modelo Qwen4 base, con una licencia que exige atribución pública a HauhauCS en uso comercial, y con un layout canónico Basalt orientado a optimizar memoria y throughput en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer multimodal, pipeline image-text-to-text) |
| Parametros totales | 35B (según nomenclatura del ID; dato exacto no disponible) |
| Parametros activos | 3B (según nomenclatura del ID) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (RTN, sin calibración) para expertos enrutados; Q8 (`--ple-q q8_0`), `dense-i8`, `head-i8`, `hc-fp8` para proyecciones densas, cabeza de salida y hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-hauhaucs-addendum |
| Formato de pesos | Basalt v2 (`.basalt`), layout one-copy canónico; fuente original en safetensors BF16 (33 shards) |
| Tamano del repositorio | 44,5 GB |
| Pipeline | image-text-to-text |
| Modelo base | HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 y Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento
La arquitectura subyacente es un modelo MoE multimodal de Qwen4 (familia Qwen4, variante 35B-A3B) en configuración image-text-to-text. La cuantización se ha efectuado con la herramienta Basalt v2 mediante round-to-nearest (RTN) over BF16 para los 40 expertos enrutados x 256, sin calibración de activaciones ni pase GPTQ (`--expert-device cuda --expert-batch 64`). Se ha aplicado un layout canónico "one-copy" con `--ple-q q8_0`, `--dense-i8 only`, `--head-i8`, `--hc-fp8`, de modo que las proyecciones densas, la cabeza de salida y las hyper-connections quedan en formatos Q8/FP8 seleccionados.

El paquete incluye además un drafter DFlash 2 convertido desde `RadixArk/Qwen4-35B-A3B-Dflash2` (licencia Apache 2.0), habilitando decodificación especulativa para acelerar la inferencia. Los tags incluyen `mtp` (multi-token prediction) y `vision`, lo que indica soporte de predicción multi-token y visión. No se dispone de datos de entrenamiento, número de tokens, composición del dataset ni etapa de RLHF/DPO en la información proporcionada.

## Capacidades
- Generación de texto multimodal: entrada de imagen y texto con salida de texto (pipeline image-text-to-text).
- Razonamiento y generación de código y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B (no detalladas en la información disponible).
- Visión: soporte de comprensión de imágenes según el tag `vision` y el pipeline.
- Decodificación especulativa mediante el drafter DFlash 2 incluido, que acelera la generación de tokens.
- Multi-token prediction (tag `mtp`).
- Modelo "uncensored": la familia HauhauCS Aggressive reduce los rechazos por contenido sensible.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso
- Análisis de documentos con imágenes: usar el pipeline image-text-to-text para extraer y resumir información de capturas, formularios o diagramas técnicos, combinando visión y texto en un solo paso.
- Investigación en alineación y seguridad: evaluar un modelo sin filtros de contenido para estudiar comportamientos en dominios restringidos o estudiar los efectos de la uncensoring en salidas.
- Generación de código asistida con contexto visual: integrar el modelo en un asistente de programación que acepte capturas de errores o interfaces de usuario y devuelva código o correcciones.
- Prototipos de agentes multimodales: desplegar el modelo como núcleo de un agente que procese imágenes y texto en tareas iterativas, aprovechando la decodificación especulativa DFlash 2 para reducir latencia.
- Servicios de análisis de contenido en producción con requisitos estrictos de no filtrado: escenarios donde el filtrado por defecto de modelos alineados genera rechazos espurios (por ejemplo, análisis de contenido sensible o investigación de riesgos).
- Evaluación de infraestructura de cuantización NVFP4: usar el paquete Basalt como referencia para medir rendimiento y calidad frente a BF16 en hardware con soporte FP4.
- Generación de descripciones de producto a partir de imágenes: modelos image-text-to-text que generan texto comercial a partir de fotos, dentro de un pipeline de catálogo.
- Búsqueda y anotación visual: etiquetado automático de imágenes con texto adicional de contexto, sin límite de filtrado comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 44,5 GB en disco; la inferencia requiere aproximadamente esa cifra de memoria más overhead del runtime (no disponible exacto). Con cuantización NVFP4 en expertos y Q8/FP8 en proyecciones densas, el uso de VRAM debería ser inferior al de BF16.
- GPU recomendadas: hardware NVIDIA con soporte nativo FP4 (generaciones Blackwell o posteriores) para aprovechar NVFP4. GPUs como A100 o H100 no ejecutan NVFP4 de forma nativa; sería necesaria de-cuantización o soporte de emulación (no documentado). RTX 4090: no cabe en una sola tarjeta por el tamaño de los pesos, aunque con cuantización adicional o descarga parcial a CPU podría ser viable (no disponible).
- ¿Cabe en consumer GPU?: probablemente no en una sola tarjeta de 24 GB como la RTX 4090; podría ejecutarse en setups multi-GPU o con offloading a RAM.
- Opciones de despliegue: runtime Basalt (`jesdga95/basalt`); el formato propietario `.basalt` no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI (no disponible en la información).
- Latencia y throughput: no disponibles. La inclusión del drafter DFlash 2 se orienta a reducir la latencia vía decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Krom0 Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt | 35B totales / 3B activos | no disponible | NVFP4 + Q8/FP8 | apache-2.0-with-hauhaucs-addendum | `.basalt` (Basalt v2) |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales / 3B activos | no disponible | BF16 sin cuantizar | apache-2.0-with-hauhaucs-addendum | safetensors (33 shards) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (oficial) | licencia Qwen (no disponible) | safetensors |

El paquete Basalt se diferencia de las otras dos variantes por la cuantización NVFP4/Q8 y el layout Basalt, que reduce la huella de memoria a costa de requerir el runtime Basalt. Frente a BF16, el modelo original ofrece mayor precisión pero mayor uso de VRAM.

## Limitaciones y advertencias
- Al ser una cuantización RTN sin calibración ni GPTQ, puede haber degradación de calidad en comparación con BF16, especialmente en tareas sensibles a la precisión numérica.
- El modelo está etiquetado como "uncensored": puede producir contenido sensible, ofensivo o inseguro que los modelos alineados rechazarían. No es adecuado para aplicaciones orientadas al consumidor sin moderación adicional.
- Riesgo de alucinación: no disponible dato específico; como modelo generativo multimodal, es esperable.
- Limitaciones de idioma: la lista de idiomas soportados no está disponible en la información proporcionada.
- Restricción de licencia: el uso comercial exige atribución pública destacada a HauhauCS, enlace directo al release oficial y divulgación de los valores SHA-256 upstream; revisar LICENSE y NOTICE del repositorio.
- El runtime Basalt (`.basalt`) no es estándar: no funciona con el ecosistema habitual (llama.cpp, vLLM, Ollama, TGI) sin soporte específico.
- El manifiesto firmado (`HauhauCS-RELEASE-MANIFEST.json`) cubre solo el release BF16 original, no los archivos cuantizados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica muy poca validación comunitaria.
- Advertencia de entorno de inspección: el paquete incluye un drafter DFlash 2 bajo licencia Apache 2.0 ajena a la licencia principal.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Krom0/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt
- Modelo base BF16 HauhauCS: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo base oficial Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de conversión Basalt: https://github.com/jesdga95/basalt
- Drafter RadixArk DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache 2.0 del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/blob/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8/LICENSE
